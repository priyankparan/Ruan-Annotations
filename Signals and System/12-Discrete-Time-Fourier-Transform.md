# Chapter 12: Discrete-Time Fourier Transform

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see a block like **[ INSERT FIGURE HERE ]** followed by an italic caption. Insert the image at that spot.

---

## 12.1 Introduction

In the study of discrete-time signals and LTI systems, we have two primary transform-domain tools:

1. **The Discrete-Time Fourier Series (DTFS)**, which represents *periodic* discrete-time signals $x[n] = x[n+N]$ as a finite sum of harmonically related complex exponentials at discrete frequencies $\omega_k = \frac{2\pi k}{N}$.
2. **The Z-transform**, which represents general (including unstable and growing) discrete-time sequences $x[n]$ as a function of a complex variable $z = r e^{j\omega}$ over a Region of Convergence (ROC).

However, most real-world discrete-time signals—such as a finite-length speech utterance, an impulse response $h[n]$ of a digital filter, or a transient sensor measurement—are **aperiodic** (non-periodic). To analyze the frequency content of aperiodic discrete-time signals and to study the **steady-state frequency response** of LTI systems, we need the **Discrete-Time Fourier Transform (DTFT)**.

### Conceptual Origin: From DTFS to DTFT

Consider an aperiodic discrete-time signal $x[n]$ of finite duration (or decaying amplitude). We can construct a periodic extension $\tilde{x}[n]$ with period $N$ by repeating $x[n]$ every $N$ samples. Its DTFS coefficients are:

$$c_k = \frac{1}{N}\sum_{n=-N/2}^{N/2 - 1} \tilde{x}[n]\,e^{-j\frac{2\pi k}{N}n}$$

As the period $N \to \infty$:
- $\tilde{x}[n]$ approaches the original aperiodic signal $x[n]$.
- The fundamental frequency $\omega_0 = \frac{2\pi}{N} \to d\omega$ becomes infinitesimally small.
- The discrete harmonic frequencies $\omega_k = k\omega_0$ merge into a **continuous frequency variable $\omega$**.
- The discrete spectrum $N c_k$ becomes a continuous, **$2\pi$-periodic** function of $\omega$, denoted $X(e^{j\omega})$.

> **[ INSERT FIGURE HERE ]**
> *Figure 12.1: Transition from the DTFS discrete line spectrum (period $N$, spacing $2\pi/N$) to the continuous, $2\pi$-periodic DTFT spectrum $X(e^{j\omega})$ as $N \to \infty$.*

### Where the DTFT Sits Among Signal Transforms

| Transform | Time Domain | Frequency / Complex Variable | Spectrum Nature |
|---|---|---|---|
| **CTFT** | Continuous, aperiodic $x(t)$ | $\omega \in (-\infty, \infty)$ | Continuous, aperiodic $X(j\omega)$ |
| **DTFS** | Discrete, periodic $x[n]$ | $k \in \{0, 1, \dots, N-1\}$ | Discrete, $N$-periodic $c_k$ |
| **DTFT** | Discrete, aperiodic $x[n]$ | $\omega \in [-\pi, \pi]$ (or $[0, 2\pi]$) | **Continuous, $2\pi$-periodic** $X(e^{j\omega})$ |
| **Z-Transform** | Discrete, general $x[n]$ | $z = r e^{j\omega} \in \mathbb{C}$ | Complex function $X(z)$ with ROC |

> **Key Fact:** Discretizing time ($t \to nT_s$) always causes **periodicity in frequency** (period $2\pi$ in normalized radian frequency $\omega$). Making a signal aperiodic in time makes its spectrum **continuous** in frequency.

---

## 12.2 Discrete-time Fourier Transform (DTFT)

### Definition (Analysis Equation)

The **Discrete-Time Fourier Transform (DTFT)** of a discrete-time sequence $x[n]$ is defined as:

$$X(e^{j\omega}) = \mathcal{F}\{x[n]\} = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n}$$

Here:
- $x[n]$ is the discrete-time signal ($n \in \mathbb{Z}$).
- $\omega$ is the **normalized angular frequency** in **radians per sample** ($\text{rad/sample}$). If $x[n]$ was obtained by sampling a continuous-time signal $x(t)$ at sampling period $T_s$ (sampling frequency $f_s = 1/T_s$), then $\omega = \Omega T_s = 2\pi f / f_s$.
- $X(e^{j\omega})$ is in general a **complex-valued** continuous function of $\omega$.

### Why Write $X(e^{j\omega})$ Instead of $X(\omega)$?

Although some texts write $X(\omega)$, the standard DSP notation $X(e^{j\omega})$ serves two crucial purposes:
1. It immediately reminds us that the DTFT is **$2\pi$-periodic** in $\omega$, because $e^{j(\omega + 2\pi)} = e^{j\omega}$.
2. It explicitly shows that the DTFT is the **Z-transform $X(z)$ evaluated on the unit circle $z = e^{j\omega}$**.

### Rectangular and Polar Forms

Because $X(e^{j\omega})$ is complex, we can express it in either rectangular or polar form:

$$X(e^{j\omega}) = \operatorname{Re}\{X(e^{j\omega})\} + j\,\operatorname{Im}\{X(e^{j\omega})\} = |X(e^{j\omega})|\,e^{j\angle X(e^{j\omega})}$$

where:
- $|X(e^{j\omega})| = \sqrt{\big[\operatorname{Re}\{X(e^{j\omega})\}\big]^2 + \big[\operatorname{Im}\{X(e^{j\omega})\}\big]^2}$ is the **magnitude spectrum**.
- $\angle X(e^{j\omega}) = \operatorname{atan2}\!\big(\operatorname{Im}\{X(e^{j\omega})\},\, \operatorname{Re}\{X(e^{j\omega})\}\big)$ is the **phase spectrum**.

### Fundamental $2\pi$-Periodicity

For any integer $k \in \mathbb{Z}$:

$$X(e^{j(\omega + 2\pi k)}) = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j(\omega + 2\pi k)n} = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n}\,\underbrace{e^{-j 2\pi k n}}_{=\,1} = X(e^{j\omega})$$

Therefore, all unique frequency information of any discrete-time signal lies within a single $2\pi$ interval—most commonly $\omega \in [-\pi, \pi]$ (baseband view) or $\omega \in [0, 2\pi]$. In discrete time:
- **Low frequencies** are near $\omega = 0$ (and $2\pi, 4\pi, \dots$).
- **High frequencies** are near $\omega = \pm\pi$ (since $e^{j\pi n} = (-1)^n$ oscillates at the fastest possible rate of one sign flip per sample).

---

### Standard DTFT Pairs (Derived Step-by-Step)

#### 1. Unit Impulse $\delta[n]$ and Shifted Impulse $\delta[n - n_0]$

For $x[n] = \delta[n]$:

$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} \delta[n]\,e^{-j\omega n} = 1 \cdot e^{-j\omega(0)} = 1$$

For $x[n] = \delta[n - n_0]$:

$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} \delta[n - n_0]\,e^{-j\omega n} = e^{-j\omega n_0}$$

Notice that $|\mathcal{F}\{\delta[n]\}| = 1$ for all $\omega$: an impulse in time contains **all frequencies with equal magnitude and zero phase**.

---

#### 2. Causal Exponential $x[n] = a^n u[n]$ ($|a| < 1$)

$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} a^n u[n]\,e^{-j\omega n} = \sum_{n=0}^{\infty} \left(a e^{-j\omega}\right)^n$$

Since $|a e^{-j\omega}| = |a|\,|e^{-j\omega}| = |a| < 1$, this infinite geometric series converges:

$$X(e^{j\omega}) = \frac{1}{1 - a e^{-j\omega}}$$

To find the magnitude and phase spectra, expand $e^{-j\omega} = \cos\omega - j\sin\omega$:

$$1 - a e^{-j\omega} = (1 - a\cos\omega) + j(a\sin\omega)$$

Therefore:

$$|X(e^{j\omega})| = \frac{1}{\sqrt{(1 - a\cos\omega)^2 + (a\sin\omega)^2}} = \frac{1}{\sqrt{1 - 2a\cos\omega + a^2}}$$

$$\angle X(e^{j\omega}) = -\arctan\!\left(\frac{a\sin\omega}{1 - a\cos\omega}\right)$$

- When $0 < a < 1$: $|X(e^{j\omega})|$ peaks at $\omega = 0$ with value $\frac{1}{1-a}$ and reaches a minimum at $\omega = \pm\pi$ with value $\frac{1}{1+a}$ (low-pass character).
- When $-1 < a < 0$: $|X(e^{j\omega})|$ is minimum at $\omega = 0$ and peaks at $\omega = \pm\pi$ (high-pass character, because $(-1)^n |a|^n$ alternates in sign).

> **[ INSERT FIGURE HERE ]**
> *Figure 12.2: Magnitude $|X(e^{j\omega})|$ and phase $\angle X(e^{j\omega})$ of $x[n] = a^n u[n]$ over $\omega \in [-2\pi, 2\pi]$ for $a = 0.6$ (low-pass) and $a = -0.6$ (high-pass), illustrating $2\pi$-periodicity.*

---

#### 3. Two-Sided Exponential $x[n] = a^{|n|}$ ($|a| < 1$)

Split the sum into $n \ge 0$ and $n \le -1$:

$$X(e^{j\omega}) = \sum_{n=0}^{\infty} a^n e^{-j\omega n} + \sum_{n=-\infty}^{-1} a^{-n} e^{-j\omega n}$$

In the second sum, let $m = -n$ (so $m$ runs from $1$ to $\infty$):

$$X(e^{j\omega}) = \sum_{n=0}^{\infty} \left(a e^{-j\omega}\right)^n + \sum_{m=1}^{\infty} \left(a e^{j\omega}\right)^m = \frac{1}{1 - a e^{-j\omega}} + \frac{a e^{j\omega}}{1 - a e^{j\omega}}$$

Combine over a common denominator:

$$X(e^{j\omega}) = \frac{(1 - a e^{j\omega}) + a e^{j\omega}(1 - a e^{-j\omega})}{(1 - a e^{-j\omega})(1 - a e^{j\omega})} = \frac{1 - a^2}{1 - a(e^{j\omega} + e^{-j\omega}) + a^2} = \frac{1 - a^2}{1 - 2a\cos\omega + a^2}$$

Notice that $X(e^{j\omega})$ is **purely real and even** because $x[n] = a^{|n|}$ is real and even.

---

#### 4. Symmetric Rectangular Pulse

Consider the finite-length rectangular pulse of width $2M + 1$:

$$x[n] = \begin{cases} 1, & |n| \le M \\ 0, & |n| > M \end{cases}$$

Its DTFT is:

$$X(e^{j\omega}) = \sum_{n=-M}^{M} e^{-j\omega n}$$

Factor out $e^{j\omega M}$ and use the finite geometric series $\sum_{k=0}^{2M} r^k = \frac{1 - r^{2M+1}}{1 - r}$ (for $\omega \neq 2\pi k$):

$$X(e^{j\omega}) = e^{j\omega M} \sum_{k=0}^{2M} e^{-j\omega k} = e^{j\omega M} \frac{1 - e^{-j\omega(2M+1)}}{1 - e^{-j\omega}}$$

Factor out half-angles $e^{-j\omega(M + 1/2)}$ from the numerator and $e^{-j\omega/2}$ from the denominator:

$$X(e^{j\omega}) = e^{j\omega M} \frac{e^{-j\omega(M + 1/2)}\big(e^{j\omega(M + 1/2)} - e^{-j\omega(M + 1/2)}\big)}{e^{-j\omega/2}\big(e^{j\omega/2} - e^{-j\omega/2}\big)} = \frac{\sin\!\left(\omega\left(M + \frac{1}{2}\right)\right)}{\sin(\omega / 2)}$$

At $\omega = 2\pi k$, L'Hôpital's rule (or direct substitution into the sum) gives $X(e^{j 2\pi k}) = 2M + 1$. This function is the **Dirichlet kernel** (or **aliased sinc** function). Unlike the continuous-time $\text{sinc}$ function, it is $2\pi$-periodic.

> **[ INSERT FIGURE HERE ]**
> *Figure 12.3: Symmetric rectangular pulse $x[n]$ for $M = 3$ (length $7$) and its DTFT $X(e^{j\omega}) = \frac{\sin(3.5\omega)}{\sin(\omega/2)}$ over $\omega \in [-2\pi, 2\pi]$, showing the main lobe of height $7$ and $2\pi$-periodicity.*

---

### Summary Table of Standard DTFT Pairs

| Time-Domain Sequence $x[n]$ | DTFT $X(e^{j\omega})$ | Condition / Notes |
|---|---|---|
| $\delta[n]$ | $1$ | All $\omega$ |
| $\delta[n - n_0]$ | $e^{-j\omega n_0}$ | $n_0 \in \mathbb{Z}$ |
| $a^n u[n]$ | $\dfrac{1}{1 - a e^{-j\omega}}$ | $|a| < 1$ |
| $-a^n u[-n-1]$ | $\dfrac{1}{1 - a e^{-j\omega}}$ | $|a| > 1$ |
| $(n+1)a^n u[n]$ | $\dfrac{1}{(1 - a e^{-j\omega})^2}$ | $|a| < 1$ |
| $a^{|n|}$ | $\dfrac{1 - a^2}{1 - 2a\cos\omega + a^2}$ | $|a| < 1$ |
| $u[n] - u[n - N]$ (causal rect, length $N$) | $e^{-j\omega\frac{N-1}{2}}\dfrac{\sin(\omega N / 2)}{\sin(\omega / 2)}$ | $N \ge 1$ |
| $u[n + M] - u[n - M - 1]$ (symmetric rect) | $\dfrac{\sin\big(\omega(M + 1/2)\big)}{\sin(\omega / 2)}$ | $M \ge 0$ |
| $\dfrac{\sin(\omega_c n)}{\pi n}$ | $\begin{cases} 1, & |\omega| \le \omega_c \\ 0, & \omega_c < |\omega| \le \pi \end{cases}$ | $0 < \omega_c < \pi$, $2\pi$-periodic |
| $1$ | $2\pi \displaystyle\sum_{k=-\infty}^{\infty} \delta(\omega - 2\pi k)$ | Impulse-based (power signal) |
| $e^{j\omega_0 n}$ | $2\pi \displaystyle\sum_{k=-\infty}^{\infty} \delta(\omega - \omega_0 - 2\pi k)$ | Impulse-based |
| $\cos(\omega_0 n)$ | $\pi \displaystyle\sum_{k=-\infty}^{\infty} \big[\delta(\omega - \omega_0 - 2\pi k) + \delta(\omega + \omega_0 - 2\pi k)\big]$ | Impulse-based |
| $\sin(\omega_0 n)$ | $\dfrac{\pi}{j} \displaystyle\sum_{k=-\infty}^{\infty} \big[\delta(\omega - \omega_0 - 2\pi k) - \delta(\omega + \omega_0 - 2\pi k)\big]$ | Impulse-based |
| $u[n]$ | $\dfrac{1}{1 - e^{-j\omega}} + \pi \displaystyle\sum_{k=-\infty}^{\infty} \delta(\omega - 2\pi k)$ | Impulse-based |

---

## 12.3 Existence of DTFT

Because the DTFT $X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n] e^{-j\omega n}$ is an **infinite series**, we must ask: *when does this series converge?* Unlike finite sums, an infinite sum can diverge (e.g., $x[n] = 2^n u[n]$) or converge only in a weaker sense. There are three distinct regimes of existence.

### 1. Absolute Summability (Sufficient Condition — Uniform Convergence)

A sequence $x[n]$ is **absolutely summable** if:

$$\sum_{n=-\infty}^{\infty} |x[n]| < \infty$$

**Proof of convergence:** By the triangle inequality, since $|e^{-j\omega n}| = 1$ for all real $\omega$:

$$|X(e^{j\omega})| = \left|\sum_{n=-\infty}^{\infty} x[n] e^{-j\omega n}\right| \le \sum_{n=-\infty}^{\infty} |x[n]|\,|e^{-j\omega n}| = \sum_{n=-\infty}^{\infty} |x[n]| < \infty$$

By the Weierstrass M-test, the series converges **uniformly** for all $\omega \in \mathbb{R}$, and the resulting DTFT $X(e^{j\omega})$ is guaranteed to be **continuous and bounded** everywhere.

- **Examples:** All finite-duration sequences, $a^n u[n]$ for $|a| < 1$, $a^{|n|}$ for $|a| < 1$.

### 2. Square Summability (Finite-Energy Signals — Mean-Square Convergence)

What about signals that are *not* absolutely summable, such as the ideal low-pass filter impulse response $h[n] = \frac{\sin(\omega_c n)}{\pi n}$? Because $|h[n]|$ decays as $1/|n|$ (like the harmonic series), $\sum_{n=-\infty}^{\infty} |h[n]| = \infty$.

However, $h[n]$ has **finite energy**, meaning it is **square summable**:

$$\sum_{n=-\infty}^{\infty} |x[n]|^2 < \infty$$

For any square-summable sequence, the truncated partial sums

$$X_N(e^{j\omega}) = \sum_{n=-N}^{N} x[n]\,e^{-j\omega n}$$

converge to $X(e^{j\omega})$ in the **mean-square ($L^2$) sense**:

$$\lim_{N \to \infty} \int_{-\pi}^{\pi} \big|X(e^{j\omega}) - X_N(e^{j\omega})\big|^2 \, d\omega = 0$$

> **Key Fact (Gibbs Phenomenon):** When a signal is square summable but *not* absolutely summable, its DTFT $X(e^{j\omega})$ can have **jump discontinuities** (such as the brick-wall edges at $\pm\omega_c$ of an ideal filter). Near any jump discontinuity, the truncated sum $X_N(e^{j\omega})$ exhibits oscillatory overshoot/undershoot of approximately **9% of the jump height** that does not vanish as $N \to \infty$ (the ripples merely compress toward the discontinuity).

> **[ INSERT FIGURE HERE ]**
> *Figure 12.4: Gibbs phenomenon in the DTFT approximation $X_N(e^{j\omega})$ of the ideal low-pass filter ($\omega_c = \pi/2$) for $N = 10, 30, 100$, showing the persistent ~9% overshoot near $\omega = \pm\omega_c$.*

### 3. Impulse-Based DTFTs (Power and Non-Decaying Signals)

Many important signals—such as $x[n] = 1$, $e^{j\omega_0 n}$, $\cos(\omega_0 n)$, and $u[n]$—are **neither absolutely summable nor square summable**. Their ordinary sums diverge. However, if we allow **Dirac delta impulses $\delta(\omega)$** in the frequency domain (generalized functions / distributions), their DTFTs exist and are extraordinarily useful.

Let us verify the fundamental impulse-based pair:

$$x[n] = e^{j\omega_0 n} \quad \Longleftrightarrow \quad X(e^{j\omega}) = 2\pi \sum_{k=-\infty}^{\infty} \delta(\omega - \omega_0 - 2\pi k)$$

**Verification via IDTFT:** Substitute $X(e^{j\omega})$ into the inverse DTFT integral over $[-\pi, \pi]$ (assuming without loss of generality that $\omega_0 \in (-\pi, \pi]$ so only $k = 0$ falls inside $[-\pi, \pi]$):

$$\frac{1}{2\pi} \int_{-\pi}^{\pi} \left[2\pi \sum_{k=-\infty}^{\infty} \delta(\omega - \omega_0 - 2\pi k)\right] e^{j\omega n}\,d\omega = \int_{-\pi}^{\pi} \delta(\omega - \omega_0)\,e^{j\omega n}\,d\omega = e^{j\omega_0 n}$$

Using Euler's formulas $\cos(\omega_0 n) = \frac{1}{2}(e^{j\omega_0 n} + e^{-j\omega_0 n})$ and $\sin(\omega_0 n) = \frac{1}{2j}(e^{j\omega_0 n} - e^{-j\omega_0 n})$, we immediately obtain:

$$\mathcal{F}\{1\} = 2\pi \sum_{k=-\infty}^{\infty} \delta(\omega - 2\pi k) \qquad (\omega_0 = 0)$$

$$\mathcal{F}\{\cos(\omega_0 n)\} = \pi \sum_{k=-\infty}^{\infty} \big[\delta(\omega - \omega_0 - 2\pi k) + \delta(\omega + \omega_0 - 2\pi k)\big]$$

$$\mathcal{F}\{\sin(\omega_0 n)\} = \frac{\pi}{j} \sum_{k=-\infty}^{\infty} \big[\delta(\omega - \omega_0 - 2\pi k) - \delta(\omega + \omega_0 - 2\pi k)\big]$$

#### DTFT of the Unit Step $u[n]$

The unit step $u[n]$ is tricky: one might naively set $a = 1$ in $\frac{1}{1 - a e^{-j\omega}}$ to get $\frac{1}{1 - e^{-j\omega}}$, **but this is incomplete!** Why? Because $u[n]$ has a non-zero DC average of $1/2$:

$$u[n] = \frac{1}{2} + \frac{1}{2}\operatorname{sgn}[n]$$

where $\operatorname{sgn}[n] = 1$ for $n \ge 0$ and $-1$ for $n < 0$ (actually $\frac{1}{2} + \frac{1}{2}(2u[n] - 1)$). Using the fact that $u[n] - u[n-1] = \delta[n]$:
- Taking the DTFT of $u[n] - u[n-1] = \delta[n]$ gives $(1 - e^{-j\omega})U(e^{j\omega}) = 1$.
- Dividing by $(1 - e^{-j\omega})$ is valid everywhere *except* where $1 - e^{-j\omega} = 0$ (i.e., $\omega = 2\pi k$), where we may add an impulse train $C \sum_k \delta(\omega - 2\pi k)$ because $(1 - e^{-j\omega})\delta(\omega - 2\pi k) = 0$.
- Since $u[n]$ has an average value (DC component) of $1/2$, the impulse weight must equal $\mathcal{F}\{1/2\} = \pi \sum_k \delta(\omega - 2\pi k)$.

Thus, the complete DTFT of the unit step is:

$$\mathcal{F}\{u[n]\} = \frac{1}{1 - e^{-j\omega}} + \pi \sum_{k=-\infty}^{\infty} \delta(\omega - 2\pi k)$$

> **[ INSERT FIGURE HERE ]**
> *Figure 12.5: Impulse-based DTFT spectra over $\omega \in [-2\pi, 2\pi]$ for (a) $x[n] = 1$, (b) $x[n] = e^{j\omega_0 n}$, and (c) $x[n] = \cos(\omega_0 n)$, showing periodic Dirac delta trains with period $2\pi$.*

---

## 12.4 Relation between Z-transform and Fourier Transform

Recall the bilateral Z-transform of a sequence $x[n]$:

$$X(z) = \sum_{n=-\infty}^{\infty} x[n]\,z^{-n}, \qquad z \in \text{ROC}$$

Express the complex variable $z$ in polar form as $z = r e^{j\omega}$, where $r = |z|$ is the radius and $\omega = \angle z$ is the angle:

$$X(r e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n]\,(r e^{j\omega})^{-n} = \sum_{n=-\infty}^{\infty} \big(x[n]\,r^{-n}\big)\,e^{-j\omega n}$$

This reveals a fundamental insight:
> **The Z-transform $X(r e^{j\omega})$ is the DTFT of the exponentially weighted sequence $x[n]\,r^{-n}$.**

When we set $r = 1$, $z = e^{j\omega}$ lies on the **unit circle** $|z| = 1$ in the complex $z$-plane, and the Z-transform reduces to the DTFT:

$$X(e^{j\omega}) = X(z)\Big|_{z = e^{j\omega}} = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n}$$

### The Crucial ROC Condition

Does the DTFT always equal $X(z)\big|_{z = e^{j\omega}}$? **No!**

The Z-transform series converges absolutely for $r = 1$ if and only if $\sum_{n=-\infty}^{\infty} |x[n]|\,(1)^{-n} = \sum_{n=-\infty}^{\infty} |x[n]| < \infty$. Therefore:

> **Key Fact:** The DTFT $X(e^{j\omega})$ exists and equals $X(z)\big|_{z = e^{j\omega}}$ **if and only if the Region of Convergence (ROC) of $X(z)$ includes the unit circle $|z| = 1$.**

Let us examine the three possible cases for the unit circle relative to the ROC:

1. **ROC strictly includes $|z| = 1$:**
   - *Example:* $x[n] = (0.5)^n u[n] \implies X(z) = \frac{1}{1 - 0.5 z^{-1}}$, ROC: $|z| > 0.5$.
   - The unit circle $|z| = 1$ is inside the ROC. The DTFT exists and is simply $X(e^{j\omega}) = \frac{1}{1 - 0.5 e^{-j\omega}}$.

2. **ROC excludes $|z| = 1$:**
   - *Example:* $x[n] = 2^n u[n] \implies X(z) = \frac{1}{1 - 2 z^{-1}}$, ROC: $|z| > 2$.
   - Even though you can algebraically plug $z = e^{j\omega}$ into $\frac{1}{1 - 2z^{-1}}$, **the resulting expression is NOT the DTFT of $2^n u[n]$**! In fact, $\frac{1}{1 - 2e^{-j\omega}}$ is the DTFT of the *anti-causal* sequence $-2^n u[-n-1]$ (whose ROC is $|z| < 2$, which *does* include $|z| = 1$). The causal sequence $2^n u[n]$ has no DTFT.

3. **Poles lie ON the unit circle $|z| = 1$:**
   - *Example:* $x[n] = u[n] \implies X(z) = \frac{1}{1 - z^{-1}}$, ROC: $|z| > 1$.
   - The unit circle is on the boundary of the ROC. Simply substituting $z = e^{j\omega}$ gives $\frac{1}{1 - e^{-j\omega}}$, which **misses the Dirac delta term** $\pi \sum_k \delta(\omega - 2\pi k)$ at the pole $z = 1$ ($\omega = 0$).

> **[ INSERT FIGURE HERE ]**
> *Figure 12.6: Complex $z$-plane showing (a) the unit circle $|z| = 1$ inside the ROC $|z| > |a|$ for $|a| < 1$ (DTFT exists), (b) $|z| = 1$ outside the ROC $|z| > |a|$ for $|a| > 1$ (DTFT does not exist), and (c) pole-zero vectors from poles/zeros to the point $z = e^{j\omega}$ on the unit circle.*

---

## 12.5 Inverse Discrete-time Fourier Transform

Given the spectrum $X(e^{j\omega})$, how do we recover the original discrete-time sequence $x[n]$?

### Statement (Synthesis Equation)

$$x[n] = \mathcal{F}^{-1}\{X(e^{j\omega})\} = \frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{j\omega})\,e^{j\omega n}\,d\omega$$

Because both $X(e^{j\omega})$ and $e^{j\omega n}$ are $2\pi$-periodic in $\omega$, the integral can be taken over **any interval of length $2\pi$** (such as $[0, 2\pi]$ or $[-\pi, \pi]$).

### Complete Step-by-Step Derivation

Start with the DTFT analysis equation (using dummy summation index $m$ to avoid confusion with $n$):

$$X(e^{j\omega}) = \sum_{m=-\infty}^{\infty} x[m]\,e^{-j\omega m}$$

Multiply both sides by $\frac{1}{2\pi} e^{j\omega n}$ and integrate over one full period $[-\pi, \pi]$:

$$\frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{j\omega})\,e^{j\omega n}\,d\omega = \frac{1}{2\pi} \int_{-\pi}^{\pi} \left(\sum_{m=-\infty}^{\infty} x[m]\,e^{-j\omega m}\right) e^{j\omega n}\,d\omega$$

Assuming uniform (or $L^2$) convergence, interchange the order of summation and integration:

$$\frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{j\omega})\,e^{j\omega n}\,d\omega = \sum_{m=-\infty}^{\infty} x[m] \left[\frac{1}{2\pi} \int_{-\pi}^{\pi} e^{j\omega(n - m)}\,d\omega\right]$$

Now evaluate the inner integral using the **orthogonality of complex exponentials**:
- **Case 1 ($m = n$):** $e^{j\omega(0)} = 1$, so
  $$\frac{1}{2\pi} \int_{-\pi}^{\pi} 1\,d\omega = \frac{2\pi}{2\pi} = 1$$
- **Case 2 ($m \neq n$):** Since $n - m$ is a non-zero integer,
  $$\frac{1}{2\pi} \int_{-\pi}^{\pi} e^{j\omega(n - m)}\,d\omega = \frac{1}{2\pi} \left[\frac{e^{j\omega(n-m)}}{j(n-m)}\right]_{-\pi}^{\pi} = \frac{e^{j\pi(n-m)} - e^{-j\pi(n-m)}}{2\pi j(n-m)} = \frac{\sin\big(\pi(n-m)\big)}{\pi(n-m)} = 0$$

Thus, the bracketed integral equals the Kronecker delta $\delta[n - m]$:

$$\sum_{m=-\infty}^{\infty} x[m]\,\delta[n - m] = x[n]$$

which completes the derivation:

$$x[n] = \frac{1}{2\pi} \int_{-\pi}^{\pi} X(e^{j\omega})\,e^{j\omega n}\,d\omega \qquad \blacksquare$$

---

### Worked Examples of IDTFT

#### Example 12.1: Ideal Low-Pass Filter (Sinc Sequence)

Find the impulse response $h[n]$ of an ideal low-pass filter with cutoff frequency $\omega_c$ ($0 < \omega_c < \pi$), whose frequency response over $[-\pi, \pi]$ is:

$$H(e^{j\omega}) = \begin{cases} 1, & |\omega| \le \omega_c \\ 0, & \omega_c < |\omega| \le \pi \end{cases}$$

**Solution:** Apply the IDTFT synthesis equation:

$$h[n] = \frac{1}{2\pi} \int_{-\pi}^{\pi} H(e^{j\omega})\,e^{j\omega n}\,d\omega = \frac{1}{2\pi} \int_{-\omega_c}^{\omega_c} 1 \cdot e^{j\omega n}\,d\omega$$

- For $n = 0$:
  $$h[0] = \frac{1}{2\pi} \int_{-\omega_c}^{\omega_c} 1\,d\omega = \frac{2\omega_c}{2\pi} = \frac{\omega_c}{\pi}$$
- For $n \neq 0$:
  $$h[n] = \frac{1}{2\pi} \left[\frac{e^{j\omega n}}{jn}\right]_{-\omega_c}^{\omega_c} = \frac{e^{j\omega_c n} - e^{-j\omega_c n}}{2\pi j n} = \frac{\sin(\omega_c n)}{\pi n}$$

Combining both cases:

$$h[n] = \frac{\sin(\omega_c n)}{\pi n} = \frac{\omega_c}{\pi}\,\operatorname{sinc}\!\left(\frac{\omega_c n}{\pi}\right), \qquad -\infty < n < \infty$$

Notice two critical physical facts about this ideal filter:
1. $h[n]$ is **non-causal** ($h[n] \neq 0$ for $n < 0$) and **infinite in duration**, so an ideal brick-wall filter is physically unrealizable in real time.
2. Zero crossings occur at $n = \pm \frac{\pi k}{\omega_c}$ ($k = 1, 2, \dots$).

> **[ INSERT FIGURE HERE ]**
> *Figure 12.7: Ideal low-pass filter frequency response $H(e^{j\omega})$ (periodic brick-wall with cutoff $\omega_c = \pi/3$) and its corresponding sinc impulse response $h[n] = \frac{\sin(\pi n / 3)}{\pi n}$.*

#### Example 12.2: Ideal High-Pass Filter via Complement

Find the impulse response $h_{\text{HP}}[n]$ of an ideal high-pass filter with cutoff $\omega_c$, defined over $[-\pi, \pi]$ as $H_{\text{HP}}(e^{j\omega}) = 1$ for $\omega_c < |\omega| \le \pi$ and $0$ for $|\omega| \le \omega_c$.

**Solution:** Notice that $H_{\text{HP}}(e^{j\omega}) = 1 - H_{\text{LP}}(e^{j\omega})$. By linearity of the IDTFT:

$$h_{\text{HP}}[n] = \delta[n] - \frac{\sin(\omega_c n)}{\pi n}$$

---

## 12.6 Properties of Discrete-time Fourier Transform

Throughout this section, let $x[n] \longleftrightarrow X(e^{j\omega})$, $x_1[n] \longleftrightarrow X_1(e^{j\omega})$, and $x_2[n] \longleftrightarrow X_2(e^{j\omega})$ denote valid DTFT pairs.

### 12.6.1 Linearity Property

**Statement:** For any complex constants $a$ and $b$:

$$a\,x_1[n] + b\,x_2[n] \quad \longleftrightarrow \quad a\,X_1(e^{j\omega}) + b\,X_2(e^{j\omega})$$

**Proof:**

$$\mathcal{F}\{a\,x_1[n] + b\,x_2[n]\} = \sum_{n=-\infty}^{\infty} \big(a\,x_1[n] + b\,x_2[n]\big)e^{-j\omega n} = a\sum_{n=-\infty}^{\infty} x_1[n]e^{-j\omega n} + b\sum_{n=-\infty}^{\infty} x_2[n]e^{-j\omega n} = a\,X_1(e^{j\omega}) + b\,X_2(e^{j\omega}) \quad \blacksquare$$

---

### 12.6.2 Periodicity Property

**Statement:** The DTFT of any discrete-time signal is always periodic in $\omega$ with period $2\pi$:

$$X(e^{j(\omega + 2\pi k)}) = X(e^{j\omega}), \qquad \forall k \in \mathbb{Z}$$

**Proof:**

$$X(e^{j(\omega + 2\pi k)}) = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j(\omega + 2\pi k)n} = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n}\,e^{-j 2\pi k n} = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n} \cdot 1 = X(e^{j\omega}) \quad \blacksquare$$

---

### 12.6.3 Time Shifting Property

**Statement:** Shifting a sequence by an integer $n_0 \in \mathbb{Z}$ multiplies its DTFT by a linear-phase complex exponential:

$$x[n - n_0] \quad \longleftrightarrow \quad e^{-j\omega n_0}\,X(e^{j\omega})$$

**Proof:** Let $m = n - n_0$ (so $n = m + n_0$):

$$\mathcal{F}\{x[n - n_0]\} = \sum_{n=-\infty}^{\infty} x[n - n_0]\,e^{-j\omega n} = \sum_{m=-\infty}^{\infty} x[m]\,e^{-j\omega(m + n_0)} = e^{-j\omega n_0}\sum_{m=-\infty}^{\infty} x[m]\,e^{-j\omega m} = e^{-j\omega n_0}\,X(e^{j\omega}) \quad \blacksquare$$

**Interpretation:** Time shifting **does not change the magnitude spectrum** ($|e^{-j\omega n_0} X(e^{j\omega})| = |X(e^{j\omega})|$), but adds a **linear phase shift** of $-n_0 \omega$ radians.

---

### 12.6.4 Frequency Shifting Property

**Statement:** Multiplying a sequence by $e^{j\omega_0 n}$ shifts its DTFT by $\omega_0$ in frequency:

$$e^{j\omega_0 n}\,x[n] \quad \longleftrightarrow \quad X(e^{j(\omega - \omega_0)})$$

**Proof:**

$$\mathcal{F}\{e^{j\omega_0 n} x[n]\} = \sum_{n=-\infty}^{\infty} \big(e^{j\omega_0 n} x[n]\big) e^{-j\omega n} = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j(\omega - \omega_0)n} = X(e^{j(\omega - \omega_0)}) \quad \blacksquare$$

**Interpretation:** This is the basis of **frequency translation / modulation**. Because $X(e^{j\omega})$ is $2\pi$-periodic, shifting by $\omega_0 = \pi$ (multiplying by $(-1)^n$) swaps low frequencies ($\omega = 0$) and high frequencies ($\omega = \pi$)—turning a low-pass filter into a high-pass filter!

---

### 12.6.5 Time Reversal Property

**Statement:**

$$x[-n] \quad \longleftrightarrow \quad X(e^{-j\omega})$$

**Proof:** Let $m = -n$:

$$\mathcal{F}\{x[-n]\} = \sum_{n=-\infty}^{\infty} x[-n]\,e^{-j\omega n} = \sum_{m=-\infty}^{\infty} x[m]\,e^{-j\omega(-m)} = \sum_{m=-\infty}^{\infty} x[m]\,e^{-j(-\omega)m} = X(e^{-j\omega}) \quad \blacksquare$$

If $x[n]$ is **real**, then $X(e^{-j\omega}) = X^*(e^{j\omega})$, so time reversal corresponds to **complex conjugation** of the spectrum (same magnitude, negated phase).

---

### 12.6.6 Differentiation in the Frequency Domain Property

**Statement:**

$$n\,x[n] \quad \longleftrightarrow \quad j\,\frac{dX(e^{j\omega})}{d\omega}$$

**Proof:** Differentiate the DTFT definition with respect to $\omega$:

$$\frac{dX(e^{j\omega})}{d\omega} = \frac{d}{d\omega}\sum_{n=-\infty}^{\infty} x[n]\,e^{-j\omega n} = \sum_{n=-\infty}^{\infty} x[n]\,(-jn)\,e^{-j\omega n} = -j \sum_{n=-\infty}^{\infty} \big(n\,x[n]\big)\,e^{-j\omega n}$$

Multiply both sides by $j$ (noting $j(-j) = 1$):

$$j\,\frac{dX(e^{j\omega})}{d\omega} = \sum_{n=-\infty}^{\infty} \big(n\,x[n]\big)\,e^{-j\omega n} = \mathcal{F}\{n\,x[n]\} \quad \blacksquare$$

**Worked Example:** Find the DTFT of $y[n] = (n+1)a^n u[n]$ ($|a| < 1$).
- We know $a^n u[n] \longleftrightarrow \frac{1}{1 - a e^{-j\omega}}$.
- By frequency differentiation:
  $$\mathcal{F}\{n\,a^n u[n]\} = j\,\frac{d}{d\omega}\left(1 - a e^{-j\omega}\right)^{-1} = j\left[-(1 - a e^{-j\omega})^{-2}\cdot (j a e^{-j\omega})\right] = \frac{a e^{-j\omega}}{(1 - a e^{-j\omega})^2}$$
- Adding $\mathcal{F}\{a^n u[n]\}$ by linearity:
  $$\mathcal{F}\{(n+1)a^n u[n]\} = \frac{a e^{-j\omega}}{(1 - a e^{-j\omega})^2} + \frac{1 - a e^{-j\omega}}{(1 - a e^{-j\omega})^2} = \frac{1}{(1 - a e^{-j\omega})^2}$$

---

### 12.6.7 Time Convolution Property

**Statement:** Convolution in the discrete-time domain corresponds to **pointwise multiplication** in the frequency domain:

$$y[n] = x_1[n] * x_2[n] = \sum_{k=-\infty}^{\infty} x_1[k]\,x_2[n - k] \quad \longleftrightarrow \quad Y(e^{j\omega}) = X_1(e^{j\omega})\,X_2(e^{j\omega})$$

**Proof:**

$$Y(e^{j\omega}) = \sum_{n=-\infty}^{\infty} \left(\sum_{k=-\infty}^{\infty} x_1[k]\,x_2[n - k]\right) e^{-j\omega n} = \sum_{k=-\infty}^{\infty} x_1[k] \left(\sum_{n=-\infty}^{\infty} x_2[n - k]\,e^{-j\omega n}\right)$$

By the Time Shifting property, the inner sum is $e^{-j\omega k} X_2(e^{j\omega})$:

$$Y(e^{j\omega}) = \left(\sum_{k=-\infty}^{\infty} x_1[k]\,e^{-j\omega k}\right) X_2(e^{j\omega}) = X_1(e^{j\omega})\,X_2(e^{j\omega}) \quad \blacksquare$$

**Significance:** This is the cornerstone of LTI system analysis: $y[n] = x[n] * h[n] \iff Y(e^{j\omega}) = H(e^{j\omega})\,X(e^{j\omega})$.

---

### 12.6.8 Frequency Convolution Property

**Statement:** Pointwise multiplication in the time domain corresponds to **periodic convolution** (scaled by $\frac{1}{2\pi}$) in the frequency domain:

$$x_1[n]\,x_2[n] \quad \longleftrightarrow \quad \frac{1}{2\pi} \int_{-\pi}^{\pi} X_1(e^{j\theta})\,X_2(e^{j(\omega - \theta)})\,d\theta$$

**Proof:** Express $x_1[n]$ using its IDTFT:

$$\mathcal{F}\{x_1[n]\,x_2[n]\} = \sum_{n=-\infty}^{\infty} \left[\frac{1}{2\pi} \int_{-\pi}^{\pi} X_1(e^{j\theta})\,e^{j\theta n}\,d\theta\right] x_2[n]\,e^{-j\omega n}$$

Interchange the sum and integral:

$$\mathcal{F}\{x_1[n]\,x_2[n]\} = \frac{1}{2\pi} \int_{-\pi}^{\pi} X_1(e^{j\theta}) \left[\sum_{n=-\infty}^{\infty} x_2[n]\,e^{-j(\omega - \theta)n}\right] d\theta = \frac{1}{2\pi} \int_{-\pi}^{\pi} X_1(e^{j\theta})\,X_2(e^{j(\omega - \theta)})\,d\theta \quad \blacksquare$$

**Engineering Application (Windowing):** When we truncate an infinite signal $x[n]$ to a finite length using a window $w[n]$ (i.e., $x_w[n] = x[n]w[n]$), the spectrum $X_w(e^{j\omega})$ is the periodic convolution of $X(e^{j\omega})$ with the window's spectrum $W(e^{j\omega})$, causing **spectral smearing and sidelobe leakage**.

> **[ INSERT FIGURE HERE ]**
> *Figure 12.8: Windowing in time ($x_w[n] = x[n]w[n]$) and periodic convolution in frequency, illustrating how multiplying a sinusoid by a rectangular window smears its impulse spectrum into Dirichlet-kernel main lobes and sidelobes.*

---

### 12.6.9 The Correlation Theorem

Let the **cross-correlation** of two finite-energy sequences $x[n]$ and $y[n]$ be:

$$r_{xy}[l] = \sum_{n=-\infty}^{\infty} x[n]\,y^*[n - l] = x[l] * y^*[-l]$$

**Statement:**

$$r_{xy}[l] \quad \longleftrightarrow \quad R_{xy}(e^{j\omega}) = X(e^{j\omega})\,Y^*(e^{j\omega})$$

In particular, for **autocorrelation** ($y[n] = x[n]$):

$$r_{xx}[l] = \sum_{n=-\infty}^{\infty} x[n]\,x^*[n - l] \quad \longleftrightarrow \quad S_{xx}(e^{j\omega}) = |X(e^{j\omega})|^2$$

where $S_{xx}(e^{j\omega}) = |X(e^{j\omega})|^2$ is the **Energy Spectral Density (ESD)** of $x[n]$.

**Proof:** First note that $\mathcal{F}\{y^*[-n]\} = \sum_{n} y^*[-n]e^{-j\omega n} = \sum_{m} y^*[m]e^{j\omega m} = \left(\sum_m y[m]e^{-j\omega m}\right)^* = Y^*(e^{j\omega})$. Since $r_{xy}[l] = x[l] * y^*[-l]$, applying the Time Convolution property yields:

$$R_{xy}(e^{j\omega}) = X(e^{j\omega})\,Y^*(e^{j\omega}) \quad \blacksquare$$

---

### 12.6.10 The Modulation Theorem

**Statement:** Multiplying a signal $x[n]$ by a real sinusoid splits its spectrum into two half-amplitude copies shifted to $+\omega_0$ and $-\omega_0$:

$$x[n]\cos(\omega_0 n) \quad \longleftrightarrow \quad \frac{1}{2}\big[X(e^{j(\omega - \omega_0)}) + X(e^{j(\omega + \omega_0)})\big]$$

$$x[n]\sin(\omega_0 n) \quad \longleftrightarrow \quad \frac{1}{2j}\big[X(e^{j(\omega - \omega_0)}) - X(e^{j(\omega + \omega_0)})\big]$$

**Proof:** Write $\cos(\omega_0 n) = \frac{1}{2}(e^{j\omega_0 n} + e^{-j\omega_0 n})$ and apply Linearity + Frequency Shifting:

$$\mathcal{F}\{x[n]\cos(\omega_0 n)\} = \frac{1}{2}\mathcal{F}\{e^{j\omega_0 n}x[n]\} + \frac{1}{2}\mathcal{F}\{e^{-j\omega_0 n}x[n]\} = \frac{1}{2}\big[X(e^{j(\omega - \omega_0)}) + X(e^{j(\omega + \omega_0)})\big] \quad \blacksquare$$

The proof for $\sin(\omega_0 n) = \frac{1}{2j}(e^{j\omega_0 n} - e^{-j\omega_0 n})$ follows identically.

> **[ INSERT FIGURE HERE ]**
> *Figure 12.9: Modulation theorem: baseband spectrum $X(e^{j\omega})$ (bandlimited to $|\omega| \le \omega_m$) and the modulated spectrum $\frac{1}{2}[X(e^{j(\omega-\omega_0)}) + X(e^{j(\omega+\omega_0)})]$ of $x[n]\cos(\omega_0 n)$.*

---

### 12.6.11 Parseval's Theorem

**Statement:** The total energy of a sequence $x[n]$ is conserved between the time and frequency domains:

$$E_x = \sum_{n=-\infty}^{\infty} |x[n]|^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} |X(e^{j\omega})|^2\,d\omega$$

More generally, for two finite-energy sequences $x_1[n]$ and $x_2[n]$ (**Generalized Parseval's / Plancherel's Theorem**):

$$\sum_{n=-\infty}^{\infty} x_1[n]\,x_2^*[n] = \frac{1}{2\pi} \int_{-\pi}^{\pi} X_1(e^{j\omega})\,X_2^*(e^{j\omega})\,d\omega$$

**Proof:** Set $l = 0$ in the Correlation Theorem ($r_{xx}[0] = \sum_{n} |x[n]|^2$), or derive directly:

$$\sum_{n=-\infty}^{\infty} x_1[n]\,x_2^*[n] = \sum_{n=-\infty}^{\infty} x_1[n]\left[\frac{1}{2\pi}\int_{-\pi}^{\pi} X_2(e^{j\omega})\,e^{j\omega n}\,d\omega\right]^* = \frac{1}{2\pi}\int_{-\pi}^{\pi} X_2^*(e^{j\omega})\left[\sum_{n=-\infty}^{\infty} x_1[n]\,e^{-j\omega n}\right] d\omega = \frac{1}{2\pi}\int_{-\pi}^{\pi} X_1(e^{j\omega})\,X_2^*(e^{j\omega})\,d\omega$$

Setting $x_1[n] = x_2[n] = x[n]$ yields $\sum_{n=-\infty}^{\infty} |x[n]|^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi} |X(e^{j\omega})|^2\,d\omega$. $\blacksquare$

**Worked Example:** Evaluate $S = \sum_{n=-\infty}^{\infty} \left(\frac{\sin(\omega_c n)}{\pi n}\right)^2$.
- Let $x[n] = \frac{\sin(\omega_c n)}{\pi n}$, whose DTFT is $X(e^{j\omega}) = 1$ for $|\omega| \le \omega_c$ and $0$ for $\omega_c < |\omega| \le \pi$.
- By Parseval's theorem:
  $$S = \sum_{n=-\infty}^{\infty} |x[n]|^2 = \frac{1}{2\pi} \int_{-\omega_c}^{\omega_c} 1^2\,d\omega = \frac{2\omega_c}{2\pi} = \frac{\omega_c}{\pi}$$

---

### 12.6.12 Symmetry Properties

1. **Conjugate Signal:**
   $$\mathcal{F}\{x^*[n]\} = \sum_{n=-\infty}^{\infty} x^*[n]\,e^{-j\omega n} = \left(\sum_{n=-\infty}^{\infty} x[n]\,e^{-j(-\omega)n}\right)^* = X^*(e^{-j\omega})$$

2. **Real-Valued Signal ($x[n] = x^*[n]$):**
   From (1), $X(e^{j\omega}) = X^*(e^{-j\omega})$, which is **conjugate symmetry**:
   - $\operatorname{Re}\{X(e^{j\omega})\} = \operatorname{Re}\{X(e^{-j\omega})\}$ (**even**)
   - $\operatorname{Im}\{X(e^{j\omega})\} = -\operatorname{Im}\{X(e^{-j\omega})\}$ (**odd**)
   - $|X(e^{j\omega})| = |X(e^{-j\omega})|$ (**even**)
   - $\angle X(e^{j\omega}) = -\angle X(e^{-j\omega})$ (**odd**)

3. **Even and Odd Parts of a Real Signal:**
   Any real sequence decomposes into $x[n] = x_e[n] + x_o[n]$ where $x_e[n] = \frac{1}{2}(x[n] + x[-n])$ and $x_o[n] = \frac{1}{2}(x[n] - x[-n])$.
   - Since $x[-n] \longleftrightarrow X(e^{-j\omega}) = X^*(e^{j\omega})$:
     $$x_e[n] \longleftrightarrow \frac{1}{2}\big[X(e^{j\omega}) + X^*(e^{j\omega})\big] = \operatorname{Re}\{X(e^{j\omega})\}$$
     $$x_o[n] \longleftrightarrow \frac{1}{2}\big[X(e^{j\omega}) - X^*(e^{j\omega})\big] = j\,\operatorname{Im}\{X(e^{j\omega})\}$$
   - Consequently:
     - **Real and Even** $x[n] \iff$ **Real and Even** $X(e^{j\omega})$.
     - **Real and Odd** $x[n] \iff$ **Purely Imaginary and Odd** $X(e^{j\omega})$.

---

### Summary Table of All 12 DTFT Properties

| # | Property | Time Domain | Frequency Domain |
|---|---|---|---|
| 1 | **Linearity** | $a x_1[n] + b x_2[n]$ | $a X_1(e^{j\omega}) + b X_2(e^{j\omega})$ |
| 2 | **Periodicity** | $x[n]$ | $X(e^{j(\omega + 2\pi k)}) = X(e^{j\omega})$ |
| 3 | **Time Shifting** | $x[n - n_0]$ | $e^{-j\omega n_0} X(e^{j\omega})$ |
| 4 | **Frequency Shifting** | $e^{j\omega_0 n} x[n]$ | $X(e^{j(\omega - \omega_0)})$ |
| 5 | **Time Reversal** | $x[-n]$ | $X(e^{-j\omega})$ |
| 6 | **Frequency Differentiation** | $n\,x[n]$ | $j\,\dfrac{dX(e^{j\omega})}{d\omega}$ |
| 7 | **Time Convolution** | $x_1[n] * x_2[n]$ | $X_1(e^{j\omega})\,X_2(e^{j\omega})$ |
| 8 | **Frequency Convolution** | $x_1[n]\,x_2[n]$ | $\dfrac{1}{2\pi}\displaystyle\int_{-\pi}^{\pi} X_1(e^{j\theta})X_2(e^{j(\omega - \theta)})\,d\theta$ |
| 9 | **Correlation** | $r_{xy}[l] = \sum_n x[n]y^*[n-l]$ | $X(e^{j\omega})\,Y^*(e^{j\omega})$ |
| 10 | **Modulation** | $x[n]\cos(\omega_0 n)$ | $\frac{1}{2}\big[X(e^{j(\omega - \omega_0)}) + X(e^{j(\omega + \omega_0)})\big]$ |
| 11 | **Parseval's Theorem** | $\displaystyle\sum_{n=-\infty}^{\infty} |x[n]|^2$ | $\dfrac{1}{2\pi}\displaystyle\int_{-\pi}^{\pi} |X(e^{j\omega})|^2\,d\omega$ |
| 12 | **Symmetry (Real $x[n]$)** | $x[n] \in \mathbb{R}$ | $X(e^{-j\omega}) = X^*(e^{j\omega})$ |

---

## 12.7 Transfer Function

Consider a discrete-time LTI system characterized by a linear constant-coefficient difference equation (LCCDE):

$$\sum_{k=0}^{N} a_k\,y[n - k] = \sum_{k=0}^{M} b_k\,x[n - k]$$

Assuming $a_0 = 1$ (normalizing the equation if necessary):

$$y[n] + \sum_{k=1}^{N} a_k\,y[n - k] = \sum_{k=0}^{M} b_k\,x[n - k]$$

Take the DTFT of both sides using the **Linearity** and **Time Shifting** properties ($\mathcal{F}\{y[n-k]\} = e^{-j\omega k} Y(e^{j\omega})$):

$$Y(e^{j\omega}) + \sum_{k=1}^{N} a_k\,e^{-j\omega k}\,Y(e^{j\omega}) = \sum_{k=0}^{M} b_k\,e^{-j\omega k}\,X(e^{j\omega})$$

Factor out $Y(e^{j\omega})$ and $X(e^{j\omega})$:

$$Y(e^{j\omega})\left(1 + \sum_{k=1}^{N} a_k\,e^{-j\omega k}\right) = X(e^{j\omega})\left(\sum_{k=0}^{M} b_k\,e^{-j\omega k}\right)$$

Dividing $Y(e^{j\omega})$ by $X(e^{j\omega})$ defines the **frequency-domain transfer function** (also called the **frequency response**) $H(e^{j\omega})$:

$$H(e^{j\omega}) = \frac{Y(e^{j\omega})}{X(e^{j\omega})} = \frac{\displaystyle\sum_{k=0}^{M} b_k\,e^{-j\omega k}}{1 + \displaystyle\sum_{k=1}^{N} a_k\,e^{-j\omega k}}$$

### Connection to Impulse Response and Z-Domain Transfer Function

1. **Impulse Response:** Since $y[n] = x[n] * h[n] \iff Y(e^{j\omega}) = H(e^{j\omega})X(e^{j\omega})$, $H(e^{j\omega})$ is the DTFT of the system's impulse response $h[n]$:
   $$H(e^{j\omega}) = \sum_{n=-\infty}^{\infty} h[n]\,e^{-j\omega n}$$
   This exists (uniformly) whenever the system is **BIBO stable** ($\sum_{n=-\infty}^{\infty} |h[n]| < \infty$).
2. **Z-Domain Transfer Function:** Comparing with $H(z) = \frac{\sum_{k=0}^{M} b_k z^{-k}}{1 + \sum_{k=1}^{N} a_k z^{-k}}$, we see that:
   $$H(e^{j\omega}) = H(z)\Big|_{z = e^{j\omega}}$$
   For a **causal** LTI system, $H(e^{j\omega})$ exists and equals $H(z)\big|_{z=e^{j\omega}}$ if and only if all poles of $H(z)$ lie **strictly inside the unit circle** ($|p_k| < 1$).

---

## 12.8 Frequency Response of Discrete-time Systems

### Eigenfunction Property of Complex Exponentials

Suppose we feed a complex exponential $x[n] = e^{j\omega_0 n}$ ($-\infty < n < \infty$) into a BIBO-stable LTI system with impulse response $h[n]$:

$$y[n] = \sum_{k=-\infty}^{\infty} h[k]\,x[n - k] = \sum_{k=-\infty}^{\infty} h[k]\,e^{j\omega_0(n - k)} = e^{j\omega_0 n} \sum_{k=-\infty}^{\infty} h[k]\,e^{-j\omega_0 k} = H(e^{j\omega_0})\,e^{j\omega_0 n}$$

In polar form, $H(e^{j\omega_0}) = |H(e^{j\omega_0})|\,e^{j\angle H(e^{j\omega_0})}$, so:

$$y[n] = |H(e^{j\omega_0})|\,e^{j\big(\omega_0 n + \angle H(e^{j\omega_0})\big)}$$

Thus, $e^{j\omega_0 n}$ is an **eigenfunction** of every LTI system, and $H(e^{j\omega_0})$ is the corresponding **eigenvalue**.

### Sinusoidal Steady-State Response

For a real-valued LTI system ($h[n] \in \mathbb{R}$, so $H(e^{-j\omega_0}) = H^*(e^{j\omega_0})$) driven by a real sinusoid $x[n] = A\cos(\omega_0 n + \phi)$:

$$y[n] = A\,|H(e^{j\omega_0})|\,\cos\!\big(\omega_0 n + \phi + \angle H(e^{j\omega_0})\big)$$

The system **scales the amplitude** by $|H(e^{j\omega_0})|$ and **shifts the phase** by $\angle H(e^{j\omega_0})$ without creating any new frequencies!

### Magnitude Response, Phase Response, and Group Delay

- **Magnitude Response:** $|H(e^{j\omega})|$ (often plotted in decibels as $20\log_{10}|H(e^{j\omega})|$ dB). If $h[n]$ is real, $|H(e^{j\omega})|$ is an **even**, $2\pi$-periodic function of $\omega$.
- **Phase Response:** $\angle H(e^{j\omega})$ (in radians or degrees). If $h[n]$ is real, $\angle H(e^{j\omega})$ is an **odd**, $2\pi$-periodic function of $\omega$.
- **Group Delay:** Measures the effective delay (in samples) experienced by a narrowband signal centered at frequency $\omega$:
  $$\tau_g(\omega) = -\frac{d}{d\omega}\angle H(e^{j\omega})$$
  A **linear-phase** filter ($\angle H(e^{j\omega}) = -\alpha \omega$) has constant group delay $\tau_g(\omega) = \alpha$, meaning all frequency components are delayed equally without phase distortion.

### Geometric Evaluation from Pole-Zero Plot

If $H(z) = b_0 \frac{\prod_{k=1}^{M} (1 - z_k z^{-1})}{\prod_{k=1}^{N} (1 - p_k z^{-1})} = b_0 z^{N-M} \frac{\prod_{k=1}^{M} (z - z_k)}{\prod_{k=1}^{N} (z - p_k)}$, then at $z = e^{j\omega}$:

$$|H(e^{j\omega})| = |b_0|\,\frac{\prod_{k=1}^{M} |e^{j\omega} - z_k|}{\prod_{k=1}^{N} |e^{j\omega} - p_k|} = |b_0|\,\frac{\text{Product of lengths of zero vectors to } e^{j\omega}}{\text{Product of lengths of pole vectors to } e^{j\omega}}$$

$$\angle H(e^{j\omega}) = \angle b_0 + (N - M)\omega + \sum_{k=1}^{M} \angle(e^{j\omega} - z_k) - \sum_{k=1}^{N} \angle(e^{j\omega} - p_k)$$

- Placing a **pole** close to the unit circle at angle $\omega_0$ makes $|e^{j\omega} - p_k|$ small near $\omega_0$, creating a **resonance peak** in $|H(e^{j\omega})|$.
- Placing a **zero** on the unit circle at angle $\omega_0$ makes $|e^{j\omega} - z_k| = 0$ at $\omega_0$, creating a **notch (null)** in $|H(e^{j\omega})|$.

---

### Worked Examples

#### Example 12.3: First-Order IIR Filter

Consider the causal LTI system governed by:

$$y[n] - a\,y[n - 1] = x[n], \qquad |a| < 1$$

1. **Transfer Function:** Taking the DTFT of both sides:
   $$(1 - a e^{-j\omega})Y(e^{j\omega}) = X(e^{j\omega}) \implies H(e^{j\omega}) = \frac{1}{1 - a e^{-j\omega}}$$
2. **Magnitude and Phase Response:**
   $$|H(e^{j\omega})| = \frac{1}{\sqrt{1 - 2a\cos\omega + a^2}}, \qquad \angle H(e^{j\omega}) = -\arctan\!\left(\frac{a\sin\omega}{1 - a\cos\omega}\right)$$
   - For $a = 0.8$: $|H(e^{j0})| = \frac{1}{0.2} = 5$ and $|H(e^{j\pi})| = \frac{1}{1.8} \approx 0.556$ (**low-pass filter**).
   - For $a = -0.8$: $|H(e^{j0})| = \frac{1}{1.8} \approx 0.556$ and $|H(e^{j\pi})| = \frac{1}{0.2} = 5$ (**high-pass filter**).
3. **Steady-State Output:** Let $a = 0.8$ and $x[n] = 4 + 3\cos\!\left(\frac{\pi}{2}n\right)$.
   - At $\omega = 0$ (DC): $H(e^{j0}) = \frac{1}{1 - 0.8} = 5$, so $|H(e^{j0})| = 5$, $\angle H(e^{j0}) = 0$.
   - At $\omega = \frac{\pi}{2}$: $H(e^{j\pi/2}) = \frac{1}{1 - 0.8(-j)} = \frac{1}{1 + j0.8}$.
     $$|H(e^{j\pi/2})| = \frac{1}{\sqrt{1 + 0.64}} = \frac{1}{\sqrt{1.64}} \approx 0.781, \qquad \angle H(e^{j\pi/2}) = -\arctan(0.8) \approx -0.675\text{ rad } (-38.66^\circ)$$
   - By linearity:
     $$y[n] = 4(5) + 3(0.781)\cos\!\left(\frac{\pi}{2}n - 0.675\right) = 20 + 2.343\cos\!\left(\frac{\pi}{2}n - 0.675\right)$$

> **[ INSERT FIGURE HERE ]**
> *Figure 12.10: Magnitude response $|H(e^{j\omega})|$ and phase response $\angle H(e^{j\omega})$ over $\omega \in [-\pi, \pi]$ for the first-order IIR system $H(e^{j\omega}) = \frac{1}{1 - ae^{-j\omega}}$ with $a = 0.8$ (low-pass) and $a = -0.8$ (high-pass).*

---

#### Example 12.4: Two-Point Moving Average FIR Filter

Consider the causal FIR system:

$$y[n] = \frac{1}{2}\big(x[n] + x[n - 1]\big)$$

1. **Transfer Function:**
   $$H(e^{j\omega}) = \frac{1}{2}\big(1 + e^{-j\omega}\big)$$
2. **Factor out the half-angle** $e^{-j\omega/2}$:
   $$H(e^{j\omega}) = e^{-j\omega/2}\left(\frac{e^{j\omega/2} + e^{-j\omega/2}}{2}\right) = e^{-j\omega/2}\cos\!\left(\frac{\omega}{2}\right)$$
3. **Magnitude and Phase Response** (for $\omega \in [-\pi, \pi]$, where $\cos(\omega/2) \ge 0$):
   $$|H(e^{j\omega})| = \left|\cos\!\left(\frac{\omega}{2}\right)\right|, \qquad \angle H(e^{j\omega}) = -\frac{\omega}{2}$$
   - At $\omega = 0$: $|H(e^{j0})| = 1$ (DC passes unattenuated).
   - At $\omega = \pm\pi$: $|H(e^{\pm j\pi})| = 0$ (the highest discrete-time frequency $(-1)^n$ is completely blocked, because averaging two consecutive samples of $(-1)^n$ gives $0$).
   - The phase is strictly linear, giving a constant group delay $\tau_g(\omega) = -\frac{d}{d\omega}(-\omega/2) = 0.5$ samples.

> **[ INSERT FIGURE HERE ]**
> *Figure 12.11: Magnitude response $|H(e^{j\omega})| = |\cos(\omega/2)|$ and linear phase response $\angle H(e^{j\omega}) = -\omega/2$ over $\omega \in [-\pi, \pi]$ for the 2-point moving average filter.*
