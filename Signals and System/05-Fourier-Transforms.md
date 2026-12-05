---
subject: "Signals and Systems"
topic: 5
status: complete
tags:
  - ec
  - signals-and-systems
---

[[EC-Concepts|← Syllabus]] | [[04-Fourier-Series|← Previous]] | [[06-Signal-Transmission-Through-Linear-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 5: Fourier Transforms

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Fourier Transforms))
    CTFS to CTFT
      Aperiodic signals as T0 to infinity
      Continuous spectrum X of omega
      Spectral density units V per Hz
    Magnitude and Phase
      Cartesian vs Polar form
      Conjugate symmetry for real signals
      Even magnitude and odd phase
    Existence Conditions
      Dirichlet L1 conditions
      Finite energy L2 signals
      Distributional impulses for power signals
    Standard Pairs and Properties
      12 fundamental transform pairs
      17 CTFT properties and proofs
      Duality and Parseval energy theorem
    Periodic Signals and LTI Systems
      Impulse train at harmonics
      Frequency response H of omega
      Differential equations to algebra
    Hilbert Transform
      All-pass quadrature phase shifter
      Analytic signal one-sided spectrum
```

## 5.1 Introduction

In Chapter 4, we saw that any **periodic** continuous-time signal $x_p(t)$ with period $T_0$ can be decomposed into a discrete sum of harmonically related complex exponentials $e^{jn\omega_0 t}$ (where $\omega_0 = \frac{2\pi}{T_0}$) using the **Continuous-Time Fourier Series (CTFS)**. Its spectrum is a **line spectrum**: energy exists only at discrete frequencies $\omega = n\omega_0$ ($n = 0, \pm 1, \pm 2, \ldots$).

However, most real-world signals—a spoken word, a radar pulse, a transient voltage spike, a single musical note—are **non-periodic (aperiodic)**: they do not repeat endlessly in time. How do we analyse the frequency content of a signal that never repeats?

The **Continuous-Time Fourier Transform (CTFT)** answers this question by treating a non-periodic signal $x(t)$ as the limiting case of a periodic signal whose period $T_0 \to \infty$. As the period grows without bound:
- The fundamental frequency spacing $\omega_0 = \frac{2\pi}{T_0} \to 0$ (becomes an infinitesimal $d\omega$).
- The discrete harmonic frequencies $n\omega_0$ merge into a **continuous frequency variable $\omega$**.
- The discrete Fourier series sum turns into a **Fourier integral**, and the discrete line spectrum becomes a **continuous spectrum** $X(\omega)$.

> [!important] Key Fact
> > - **CTFS** maps a **periodic** time-domain signal $\longleftrightarrow$ **discrete** frequency-domain spectrum (line spectrum).
> - **CTFT** maps an **aperiodic** time-domain signal $\longleftrightarrow$ **continuous** frequency-domain spectrum (spectral density).

---

## 5.2 Fourier Transform Representation of Non-periodic Functions

### 5.2.1 Derivation of the Fourier Transform of a Non-periodic Signal from the Fourier Series of a Periodic Signal

Consider an aperiodic signal $x(t)$ of finite duration (or decaying sufficiently fast as $|t| \to \infty$). Let us construct a periodic extension $x_{T_0}(t)$ by repeating $x(t)$ every $T_0$ seconds:

$$x_{T_0}(t) = \sum_{k=-\infty}^{\infty} x(t - kT_0)$$

For sufficiently large $T_0$ (greater than the duration of $x(t)$ so adjacent copies do not overlap), inside the central interval $-T_0/2 < t < T_0/2$ we have $x_{T_0}(t) = x(t)$, and in the limit:

$$\lim_{T_0 \to \infty} x_{T_0}(t) = x(t)$$

![Figure 5.1](./assets/Figure-5.1.png)
> *Figure 5.1: (a) An aperiodic pulse $x(t)$; (b) its periodic extension $x_{T_0}(t)$ with period $T_0$; (c) as $T_0 \to \infty$, the neighbouring repetitions move away to $\pm\infty$, leaving $x(t)$ isolated.*

Because $x_{T_0}(t)$ is periodic with period $T_0$ and fundamental angular frequency $\omega_0 = \frac{2\pi}{T_0}$, it admits an exponential Fourier series representation:

$$x_{T_0}(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$$

where the Fourier series coefficients $c_n$ are given by:

$$c_n = \frac{1}{T_0} \int_{-T_0/2}^{T_0/2} x_{T_0}(t)\, e^{-jn\omega_0 t}\, dt$$

Since $x_{T_0}(t) = x(t)$ on $(-T_0/2,\, T_0/2)$ (and $x(t) = 0$ outside this window for large $T_0$), we can replace $x_{T_0}(t)$ by $x(t)$ and extend the limits of integration to $(-\infty, \infty)$:

$$c_n = \frac{1}{T_0} \int_{-\infty}^{\infty} x(t)\, e^{-jn\omega_0 t}\, dt$$

Now define the **envelope function** $X(\omega)$ by:

$$X(\omega) = \int_{-\infty}^{\infty} x(t)\, e^{-j\omega t}\, dt$$

Comparing this with the expression for $c_n$, we observe that:

$$c_n = \frac{1}{T_0} X(n\omega_0) \quad \Longleftrightarrow \quad T_0\, c_n = X(n\omega_0)$$

Substitute $c_n = \frac{1}{T_0} X(n\omega_0)$ back into the synthesis equation for $x_{T_0}(t)$, and use $\frac{1}{T_0} = \frac{\omega_0}{2\pi}$:

$$x_{T_0}(t) = \sum_{n=-\infty}^{\infty} \left[\frac{1}{T_0} X(n\omega_0)\right] e^{jn\omega_0 t} = \frac{1}{2\pi} \sum_{n=-\infty}^{\infty} X(n\omega_0)\, e^{jn\omega_0 t}\, \omega_0$$

Now take the limit as $T_0 \to \infty$:
1. $x_{T_0}(t) \longrightarrow x(t)$.
2. $\omega_0 = \frac{2\pi}{T_0} \longrightarrow d\omega$ (an infinitesimal frequency increment).
3. $n\omega_0 \longrightarrow \omega$ (a continuous frequency variable).
4. The Riemann sum $\sum_{n=-\infty}^{\infty} (\cdots)\,\omega_0$ converges to the definite integral $\int_{-\infty}^{\infty} (\cdots)\, d\omega$.

![Figure 5.2](./assets/Figure-5.2.png)
> *Figure 5.2: Transition from the discrete line spectrum $T_0 c_n = X(n\omega_0)$ with spacing $\omega_0 = 2\pi/T_0$ to the continuous spectrum $X(\omega)$ as $T_0 \to \infty$ and $\omega_0 \to d\omega$.*

Applying these limits yields the **Inverse Continuous-Time Fourier Transform**:

$$x(t) = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(\omega)\, e^{j\omega t}\, d\omega$$

#### The CTFT Analysis and Synthesis Pair

| Equation | Name | Formula (in $\omega$, rad/s) | Formula (in $f = \omega/2\pi$, Hz) |
|---|---|---|---|
| **Analysis (Forward FT)** | $\mathcal{F}\{x(t)\} = X(\omega)$ | $X(\omega) = \displaystyle\int_{-\infty}^{\infty} x(t)\, e^{-j\omega t}\, dt$ | $X(f) = \displaystyle\int_{-\infty}^{\infty} x(t)\, e^{-j2\pi f t}\, dt$ |
| **Synthesis (Inverse FT)** | $\mathcal{F}^{-1}\{X(\omega)\} = x(t)$ | $x(t) = \displaystyle\frac{1}{2\pi} \int_{-\infty}^{\infty} X(\omega)\, e^{j\omega t}\, d\omega$ | $x(t) = \displaystyle\int_{-\infty}^{\infty} X(f)\, e^{j2\pi f t}\, df$ |

We denote a Fourier transform pair compactly by:

$$x(t) \stackrel{\mathcal{F}}{\longleftrightarrow} X(\omega)$$

> **Key Fact (Units & Physical Meaning):** Notice that $c_n$ has the same units as $x(t)$ (e.g., Volts), whereas $X(\omega) = T_0 c_n$ has units of $\text{V}\cdot\text{s} = \text{V/Hz}$. Thus $X(\omega)$ is a **spectral density** (amplitude per unit frequency), not an amplitude at a single frequency. The contribution to $x(t)$ from an infinitesimal band $d\omega$ around $\omega$ is $\frac{1}{2\pi} X(\omega) d\omega$.

```mermaid
flowchart LR
  A["Periodic Extension x_T0(t)"] --> B["CTFS Coefficients c_n"]
  B --> C["Envelope Relation T0 * c_n = X(n * omega_0)"]
  C --> D["Limit as T0 -> inf and omega_0 -> d_omega"]
  D --> E["Forward CTFT Integral X(omega)"]
  E --> F["Inverse CTFT Integral x(t)"]
```

---

## 5.3 Magnitude and Phase Representation of Fourier Transform

In general, $X(\omega)$ is a **complex-valued** function of the real variable $\omega$. It can be written in **Cartesian (rectangular)** form or **Polar** form:

$$X(\omega) = \text{Re}\{X(\omega)\} + j\,\text{Im}\{X(\omega)\} = |X(\omega)|\, e^{j\angle X(\omega)}$$

where:
- **Magnitude spectrum:**
  $$|X(\omega)| = \sqrt{\big[\text{Re}\{X(\omega)\}\big]^2 + \big[\text{Im}\{X(\omega)\}\big]^2}$$
- **Phase spectrum:**
  $$\angle X(\omega) = \phi(\omega) = \tan^{-1}\!\left(\frac{\text{Im}\{X(\omega)\}}{\text{Re}\{X(\omega)\}}\right) \quad (\text{four-quadrant }\operatorname{atan2})$$

Note carefully that **when $X(\omega)$ is purely real** (for instance, $X(\omega) = \tau\,\text{sinc}(\frac{\omega\tau}{2\pi})$), it can take negative values. In polar form:
- $|X(\omega)|$ is always non-negative ($|X(\omega)| \ge 0$).
- Whenever $X(\omega) < 0$, the phase jumps by $\pm \pi$ radians ($\pm 180^\circ$), because $-|X(\omega)| = |X(\omega)| e^{\pm j\pi}$.

#### Symmetry for Real-Valued Time Signals
If $x(t)$ is **real** ($x^*(t) = x(t)$), then:

$$X(-\omega) = \int_{-\infty}^{\infty} x(t)\, e^{j\omega t}\, dt = \left(\int_{-\infty}^{\infty} x(t)\, e^{-j\omega t}\, dt\right)^* = X^*(\omega)$$

This **conjugate symmetry** immediately implies:
1. $\text{Re}\{X(-\omega)\} = \text{Re}\{X(\omega)\}$ — **even** function of $\omega$.
2. $\text{Im}\{X(-\omega)\} = -\text{Im}\{X(\omega)\}$ — **odd** function of $\omega$.
3. $|X(-\omega)| = |X(\omega)|$ — the **magnitude spectrum is even**.
4. $\angle X(-\omega) = -\angle X(\omega)$ — the **phase spectrum is odd**.

![Figure 5.3](./assets/Figure-5.3.png)
> *Figure 5.3: Illustration of conjugate symmetry for a real signal $x(t)$: even magnitude spectrum $|X(\omega)| = |X(-\omega)|$ and odd phase spectrum $\angle X(-\omega) = -\angle X(\omega)$.*

---

## 5.4 Existence of Fourier Transforms

Does every signal $x(t)$ possess a Fourier transform? Not necessarily—the integral $\int_{-\infty}^{\infty} x(t) e^{-j\omega t} dt$ may fail to converge. There are two classical frameworks for existence, plus a distributional extension.

### 1. Dirichlet Conditions (Sufficient Conditions for Pointwise Convergence)
A signal $x(t)$ is guaranteed to have a Fourier transform if it satisfies the **three Dirichlet conditions**:
1. **Absolute integrability ($L^1$ condition):**
   $$\int_{-\infty}^{\infty} |x(t)|\, dt < \infty$$
   *(Since $|x(t) e^{-j\omega t}| = |x(t)|$, absolute integrability guarantees that $X(\omega)$ exists and is bounded and continuous for all $\omega$.)*
2. **Finite number of maxima and minima** in any finite time interval (i.e., $x(t)$ is of bounded variation on finite intervals; functions like $\sin(1/t)$ near $t=0$ violate this).
3. **Finite number of discontinuities** in any finite time interval, and every discontinuity must be **finite** (no infinite spikes like $1/t$ at $t=0$).

At any point of continuity $t$, the inverse FT converges to $x(t)$. At a jump discontinuity $t_0$, the inverse FT converges to the midpoint:

$$\frac{1}{2}\big[x(t_0^+) + x(t_0^-)\big]$$

### 2. Finite-Energy Signals ($L^2$ Condition)
The Dirichlet conditions are **sufficient, not necessary**. Some important signals are not absolutely integrable yet still have finite energy:

$$E_x = \int_{-\infty}^{\infty} |x(t)|^2\, dt < \infty$$

For example, $x(t) = \frac{\sin(\omega_c t)}{\pi t}$ (the ideal low-pass impulse response) decays as $1/t$, so $\int_{-\infty}^{\infty} |x(t)| dt = \infty$, violating Dirichlet condition 1. However, $\int_{-\infty}^{\infty} |x(t)|^2 dt < \infty$, so its FT exists in the **mean-square ($L^2$) sense** (it is the rectangular pulse in frequency).

### 3. Distribution / Impulse-Based Fourier Transforms
Many essential signals in Signals & Systems—such as constants ($1$), unit step ($u(t)$), signum ($\text{sgn}(t)$), complex exponentials ($e^{j\omega_0 t}$), sinusoids ($\cos\omega_0 t$, $\sin\omega_0 t$), and periodic signals—have **infinite energy** (they are **power signals**) and violate both $L^1$ and $L^2$.

Yet we can assign them well-defined Fourier transforms by:
- Allowing **Dirac delta (impulse) functions** $\delta(\omega - \omega_0)$ and generalized functions (tempered distributions) in $X(\omega)$, and/or
- Multiplying $x(t)$ by a convergence factor $e^{-a|t|}$ (or $e^{-at}u(t)$) with $a > 0$, computing the ordinary FT, and taking the limit $a \to 0^+$ in the sense of distributions.

> [!important] Key Fact
> If $x(t)$ is absolutely integrable, $X(\omega)$ is a smooth, bounded, ordinary function. If $x(t)$ is a power signal or periodic signal, $X(\omega)$ contains **impulses** $\delta(\omega - \omega_0)$ (or $\frac{1}{j\omega}$ singularities).

---


![Figure 5.20](./assets/Figure-5.20.png)
> *Figure 5.20: Dirichlet integrability conditions illustrating absolutely integrable signals ($\int |x(t)|dt < \infty$) versus non-integrable signals requiring impulse transforms.*

## 5.5 Fourier Transforms of Standard Signals

We now derive the Fourier transforms of the 11 fundamental signals step by step.

---

### 5.5.1 Impulse Function $\delta(t)$

**Definition:** The unit impulse $\delta(t)$ satisfies $\delta(t) = 0$ for $t \ne 0$, $\int_{-\infty}^{\infty} \delta(t)\, dt = 1$, and the **sifting property** $\int_{-\infty}^{\infty} f(t)\delta(t - t_0)\, dt = f(t_0)$.

**Derivation:**

$$X(\omega) = \int_{-\infty}^{\infty} \delta(t)\, e^{-j\omega t}\, dt = \left. e^{-j\omega t} \right|_{t=0} = e^0 = 1$$

- **Magnitude spectrum:** $|X(\omega)| = 1$ for all $\omega$ (flat, all frequencies equally present!).
- **Phase spectrum:** $\angle X(\omega) = 0$ for all $\omega$.

$$\boxed{\delta(t) \stackrel{\mathcal{F}}{\longleftrightarrow} 1}$$

**Shifted impulse $\delta(t - t_0)$:**

$$\int_{-\infty}^{\infty} \delta(t - t_0)\, e^{-j\omega t}\, dt = e^{-j\omega t_0} \quad \Longrightarrow \quad \boxed{\delta(t - t_0) \stackrel{\mathcal{F}}{\longleftrightarrow} e^{-j\omega t_0}}$$

with $|X(\omega)| = 1$ and linear phase $\angle X(\omega) = -\omega t_0$.

![Figure 5.4](./assets/Figure-5.4.png)
> *Figure 5.4: Unit impulse $\delta(t)$ in the time domain and its flat magnitude spectrum $|X(\omega)| = 1$ and zero phase spectrum $\angle X(\omega) = 0$.*

---

### 5.5.2 Single-sided Real Exponential Function $e^{-at} u(t)$

Assume $a > 0$ (so the signal decays and is absolutely integrable: $\int_0^\infty e^{-at} dt = \frac{1}{a} < \infty$).

**Derivation:**

$$X(\omega) = \int_{-\infty}^{\infty} e^{-at} u(t)\, e^{-j\omega t}\, dt = \int_0^\infty e^{-(a + j\omega)t}\, dt = \left[ \frac{e^{-(a + j\omega)t}}{-(a + j\omega)} \right]_0^\infty$$

Since $a > 0$, $\lim_{t\to\infty} |e^{-(a+j\omega)t}| = \lim_{t\to\infty} e^{-at} = 0$. Evaluating at $t = 0$ gives $1$:

$$X(\omega) = 0 - \left(\frac{1}{-(a + j\omega)}\right) = \frac{1}{a + j\omega}$$

Multiply numerator and denominator by $(a - j\omega)$ to separate real and imaginary parts:

$$X(\omega) = \frac{a - j\omega}{a^2 + \omega^2} = \frac{a}{a^2 + \omega^2} - j\frac{\omega}{a^2 + \omega^2}$$

- **Magnitude spectrum:**
  $$|X(\omega)| = \frac{1}{\sqrt{a^2 + \omega^2}}$$
  (Maximum at $\omega = 0$ where $|X(0)| = \frac{1}{a}$; $-3\text{ dB}$ corner frequency at $\omega = a$ where $|X(a)| = \frac{1}{\sqrt{2}a}$.)
- **Phase spectrum:**
  $$\angle X(\omega) = -\tan^{-1}\!\left(\frac{\omega}{a}\right)$$
  (Ranges from $+\frac{\pi}{2}$ as $\omega \to -\infty$, through $0$ at $\omega = 0$, to $-\frac{\pi}{2}$ as $\omega \to +\infty$.)

$$\boxed{e^{-at} u(t) \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{1}{a + j\omega}, \qquad a > 0}$$

*(Note: For $a \le 0$, $e^{-at}u(t)$ does not decay and its CTFT does not exist.)*

![Figure 5.5](./assets/Figure-5.5.png)
> *Figure 5.5: Single-sided decaying exponential $x(t) = e^{-at}u(t)$ ($a > 0$), its even magnitude spectrum $|X(\omega)| = 1/\sqrt{a^2+\omega^2}$, and its odd phase spectrum $\angle X(\omega) = -\tan^{-1}(\omega/a)$.*

---

### 5.5.3 Double-sided Real Exponential Function $e^{-a|t|}$

Assume $a > 0$. By definition of $|t|$:

$$x(t) = e^{-a|t|} = \begin{cases} e^{at}, & t < 0 \\ e^{-at}, & t \ge 0 \end{cases}$$

**Derivation:**

$$X(\omega) = \int_{-\infty}^{0} e^{at} e^{-j\omega t}\, dt + \int_{0}^{\infty} e^{-at} e^{-j\omega t}\, dt = \int_{-\infty}^{0} e^{(a - j\omega)t}\, dt + \int_{0}^{\infty} e^{-(a + j\omega)t}\, dt$$

Evaluating each integral (since $a > 0$, $e^{at} \to 0$ as $t \to -\infty$ and $e^{-at} \to 0$ as $t \to +\infty$):

$$X(\omega) = \left[ \frac{e^{(a - j\omega)t}}{a - j\omega} \right]_{-\infty}^{0} + \left[ \frac{e^{-(a + j\omega)t}}{-(a + j\omega)} \right]_{0}^{\infty} = \frac{1}{a - j\omega} + \frac{1}{a + j\omega}$$

Combining over a common denominator:

$$X(\omega) = \frac{(a + j\omega) + (a - j\omega)}{(a - j\omega)(a + j\omega)} = \frac{2a}{a^2 + \omega^2}$$

Notice that $X(\omega)$ is **real, even, and strictly positive** for all $\omega$ (consistent with $x(t)$ being real and even!).
- **Magnitude spectrum:** $|X(\omega)| = \dfrac{2a}{a^2 + \omega^2}$.
- **Phase spectrum:** $\angle X(\omega) = 0$ for all $\omega$.

$$\boxed{e^{-a|t|} \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{2a}{a^2 + \omega^2}, \qquad a > 0}$$

![Figure 5.6](./assets/Figure-5.6.png)
> *Figure 5.6: Double-sided exponential $x(t) = e^{-a|t|}$ ($a > 0$) and its purely real, positive, even Lorentzian spectrum $X(\omega) = 2a/(a^2+\omega^2)$.*

---

### 5.5.4 Complex Exponential Function $e^{j\omega_0 t}$

The signal $x(t) = e^{j\omega_0 t}$ is not absolutely integrable, so we find its transform using the **inverse FT** of a shifted impulse $X(\omega) = 2\pi \delta(\omega - \omega_0)$:

$$\mathcal{F}^{-1}\{2\pi \delta(\omega - \omega_0)\} = \frac{1}{2\pi} \int_{-\infty}^{\infty} 2\pi \delta(\omega - \omega_0)\, e^{j\omega t}\, d\omega = \int_{-\infty}^{\infty} \delta(\omega - \omega_0)\, e^{j\omega t}\, d\omega = e^{j\omega_0 t}$$

By uniqueness of the Fourier transform pair:

$$\boxed{e^{j\omega_0 t} \stackrel{\mathcal{F}}{\longleftrightarrow} 2\pi \delta(\omega - \omega_0)}$$

- **Magnitude spectrum:** An impulse of area $2\pi$ located at $\omega = \omega_0$.
- **Phase spectrum:** $0$ at $\omega = \omega_0$ (undefined elsewhere since $|X(\omega)| = 0$).

![Figure 5.7](./assets/Figure-5.7.png)
> *Figure 5.7: Spectrum of the complex exponential $e^{j\omega_0 t}$: a single Dirac impulse $2\pi\delta(\omega - \omega_0)$ at $\omega = \omega_0$.*

---

### 5.5.5 Constant Amplitude ($1$)

A constant signal $x(t) = 1$ (DC signal) is simply $e^{j\omega_0 t}$ with $\omega_0 = 0$. Setting $\omega_0 = 0$ in the result of Section 5.5.4 gives:

$$\boxed{1 \stackrel{\mathcal{F}}{\longleftrightarrow} 2\pi \delta(\omega)}$$

*(In Hz: $1 \stackrel{\mathcal{F}}{\longleftrightarrow} \delta(f)$.)*

Physically, a constant signal has zero rate of change, so **all** of its spectral content is concentrated at $\omega = 0$ (DC).

![Figure 5.8](./assets/Figure-5.8.png)
> *Figure 5.8: Constant signal $x(t) = 1$ and its Fourier transform $X(\omega) = 2\pi\delta(\omega)$, an impulse of weight $2\pi$ at the origin.*

---

### 5.5.6 Signum Function $\text{sgn}(t)$

**Definition:**

$$\text{sgn}(t) = \begin{cases} +1, & t > 0 \\ 0, & t = 0 \\ -1, & t < 0 \end{cases}$$

Because $\text{sgn}(t)$ does not decay as $|t| \to \infty$, we cannot integrate $\int_{-\infty}^\infty \text{sgn}(t) e^{-j\omega t} dt$ directly. Instead, we multiply by the convergence factor $e^{-a|t|}$ ($a > 0$) and take the limit $a \to 0^+$:

$$x_a(t) = e^{-a|t|} \text{sgn}(t) = \begin{cases} e^{-at}, & t > 0 \\ -e^{at}, & t < 0 \end{cases}$$

Clearly, $\lim_{a \to 0^+} x_a(t) = \text{sgn}(t)$. Now compute $X_a(\omega)$:

$$X_a(\omega) = \int_{-\infty}^{0} (-e^{at}) e^{-j\omega t}\, dt + \int_{0}^{\infty} e^{-at} e^{-j\omega t}\, dt$$

$$X_a(\omega) = -\int_{-\infty}^{0} e^{(a - j\omega)t}\, dt + \int_{0}^{\infty} e^{-(a + j\omega)t}\, dt = -\frac{1}{a - j\omega} + \frac{1}{a + j\omega}$$

Combine over a common denominator:

$$X_a(\omega) = \frac{-(a + j\omega) + (a - j\omega)}{a^2 + \omega^2} = \frac{-2j\omega}{a^2 + \omega^2}$$

Now take the limit as $a \to 0^+$ (for $\omega \ne 0$):

$$X(\omega) = \lim_{a \to 0^+} \frac{-2j\omega}{a^2 + \omega^2} = \frac{-2j\omega}{\omega^2} = \frac{-2j}{\omega} = \frac{2}{j\omega}$$

*(At $\omega = 0$, $X_a(0) = 0$ for all $a > 0$, so in the principal-value sense $X(0) = 0$.)*

- **Magnitude spectrum:** $|X(\omega)| = \dfrac{2}{|\omega|}$ (even, diverges at $\omega = 0$).
- **Phase spectrum:** Since $X(\omega) = -j\frac{2}{\omega}$:
  - For $\omega > 0$: $X(\omega) = -j\frac{2}{\omega} \implies \angle X(\omega) = -\frac{\pi}{2}$.
  - For $\omega < 0$: $X(\omega) = +j\frac{2}{|\omega|} \implies \angle X(\omega) = +\frac{\pi}{2}$.
  - Compactly: $\angle X(\omega) = -\frac{\pi}{2}\text{sgn}(\omega)$.

$$\boxed{\text{sgn}(t) \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{2}{j\omega}}$$

![Figure 5.9](./assets/Figure-5.9.png)
> *Figure 5.9: Signum function $\text{sgn}(t)$, its approximating function $e^{-a|t|}\text{sgn}(t)$, its magnitude spectrum $|X(\omega)| = 2/|\omega|$, and its phase spectrum $\angle X(\omega) = -(\pi/2)\text{sgn}(\omega)$.*

---

### 5.5.7 Unit Step Function $u(t)$

**Why naive integration fails:** If we try $\int_0^\infty e^{-j\omega t} dt = \left[\frac{e^{-j\omega t}}{-j\omega}\right]_0^\infty$, the upper limit oscillates and does not converge, and we would completely miss the DC impulse at $\omega = 0$!

**Rigorous derivation:** Express $u(t)$ in terms of the constant $1$ and $\text{sgn}(t)$:

$$u(t) = \frac{1}{2} + \frac{1}{2}\,\text{sgn}(t)$$

*(Check: for $t > 0$, $\frac{1}{2} + \frac{1}{2}(1) = 1$; for $t < 0$, $\frac{1}{2} + \frac{1}{2}(-1) = 0$; at $t = 0$, $\frac{1}{2}$.)*

Using linearity together with $1 \leftrightarrow 2\pi\delta(\omega)$ (Section 5.5.5) and $\text{sgn}(t) \leftrightarrow \frac{2}{j\omega}$ (Section 5.5.6):

$$U(\omega) = \frac{1}{2}\big(2\pi\delta(\omega)\big) + \frac{1}{2}\left(\frac{2}{j\omega}\right) = \pi\delta(\omega) + \frac{1}{j\omega}$$

- **Magnitude spectrum:** $|U(\omega)| = \pi\delta(\omega) + \dfrac{1}{|\omega|}$ (an impulse of weight $\pi$ at $\omega = 0$ plus $1/|\omega|$).
- **Phase spectrum:** $\angle U(\omega) = -\frac{\pi}{2}\text{sgn}(\omega)$ for $\omega \ne 0$, and $0$ at $\omega = 0$.

$$\boxed{u(t) \stackrel{\mathcal{F}}{\longleftrightarrow} \pi\delta(\omega) + \frac{1}{j\omega}}$$

![Figure 5.10](./assets/Figure-5.10.png)
> *Figure 5.10: Unit step function $u(t) = \frac{1}{2} + \frac{1}{2}\text{sgn}(t)$, its magnitude spectrum $|U(\omega)| = \pi\delta(\omega) + 1/|\omega|$, and its phase spectrum $\angle U(\omega) = -(\pi/2)\text{sgn}(\omega)$.*

---

### 5.5.8 Rectangular Pulse (Gate pulse) $\Pi(t/\tau)$ or $\text{rect}(t/\tau)$

**Definition:** A rectangular pulse of unit height and total width $\tau$ centred at $t = 0$:

$$x(t) = \text{rect}\!\left(\frac{t}{\tau}\right) = \Pi\!\left(\frac{t}{\tau}\right) = \begin{cases} 1, & |t| < \tau/2 \\ 0, & |t| > \tau/2 \end{cases}$$

**Derivation:**

$$X(\omega) = \int_{-\tau/2}^{\tau/2} 1 \cdot e^{-j\omega t}\, dt = \left[ \frac{e^{-j\omega t}}{-j\omega} \right]_{-\tau/2}^{\tau/2} = \frac{e^{j\omega\tau/2} - e^{-j\omega\tau/2}}{j\omega}$$

Using Euler's identity $\sin\theta = \frac{e^{j\theta} - e^{-j\theta}}{2j}$:

$$X(\omega) = \frac{2\sin(\omega\tau/2)}{\omega} = \tau\,\frac{\sin(\omega\tau/2)}{\omega\tau/2}$$

Using the normalized sinc function $\text{sinc}(u) = \frac{\sin(\pi u)}{\pi u}$ (so $\frac{\sin(\omega\tau/2)}{\omega\tau/2} = \text{sinc}\!\left(\frac{\omega\tau}{2\pi}\right)$):

$$\boxed{\text{rect}\!\left(\frac{t}{\tau}\right) \stackrel{\mathcal{F}}{\longleftrightarrow} \tau\,\frac{\sin(\omega\tau/2)}{\omega\tau/2} = \tau\,\text{sinc}\!\left(\frac{\omega\tau}{2\pi}\right)}$$

**Key features of the spectrum:**
- **Peak value:** At $\omega = 0$, $\lim_{\omega \to 0} \frac{\sin(\omega\tau/2)}{\omega\tau/2} = 1$, so $X(0) = \tau$ (which equals the area of the pulse).
- **Zero crossings:** $X(\omega) = 0$ when $\frac{\omega\tau}{2} = n\pi$ ($n = \pm 1, \pm 2, \ldots$), i.e., at:
  $$\omega = \pm\frac{2\pi}{\tau},\; \pm\frac{4\pi}{\tau},\; \pm\frac{6\pi}{\tau},\; \ldots \qquad \left(f = \pm\frac{1}{\tau},\; \pm\frac{2}{\tau},\; \ldots\right)$$
- **Main lobe width:** $\Delta\omega = \frac{4\pi}{\tau}$ ($\Delta f = \frac{2}{\tau}$). Notice the **time–frequency inverse relation**: making the pulse narrower ($\tau \downarrow$) spreads the spectrum wider ($\Delta\omega \uparrow$).
- **Phase spectrum:** Since $X(\omega)$ is real, $\angle X(\omega) = 0$ where $X(\omega) > 0$, and jumps to $\pm\pi$ in lobes where $X(\omega) < 0$.

![Figure 5.11](./assets/Figure-5.11.png)
> *Figure 5.11: Rectangular pulse $\text{rect}(t/\tau)$, its real spectrum $X(\omega) = \tau\,\text{sinc}(\omega\tau/2\pi)$ showing zero crossings at $\pm 2\pi/\tau, \pm 4\pi/\tau$, its magnitude spectrum $|X(\omega)|$, and its phase spectrum alternating between $0$ and $\pm\pi$.*

---

### 5.5.9 Triangular Pulse $\Delta(t/\tau)$

**Definition:** Let $\Delta(t/\tau)$ be the unit-height triangular pulse of base width $2\tau$ (or width $\tau$ depending on convention; here we use the standard symmetric triangle of height $1$ on $[-\tau, \tau]$, i.e. $\Delta(t/2\tau)$ or $\Lambda(t/\tau)$):

$$x(t) = \Lambda\!\left(\frac{t}{\tau}\right) = \begin{cases} 1 - \dfrac{|t|}{\tau}, & |t| \le \tau \\ 0, & |t| > \tau \end{cases}$$

*(Note: Some texts write $\Delta(t/2\tau)$ for base width $2\tau$, or $\Delta(t/\tau)$ for base width $\tau$ where $\tau_{\text{half}} = \tau/2$. Simply replace $\tau$ by $\tau/2$ in the formula below if your course defines $\Delta(t/\tau)$ with support $[-\tau/2, \tau/2]$.)*

**Derivation (via convolution of two rectangular pulses):**
Observe that the convolution of $\text{rect}(t/\tau)$ with itself is:

$$\text{rect}\!\left(\frac{t}{\tau}\right) * \text{rect}\!\left(\frac{t}{\tau}\right) = \tau\,\Lambda\!\left(\frac{t}{\tau}\right) \quad \Longrightarrow \quad \Lambda\!\left(\frac{t}{\tau}\right) = \frac{1}{\tau}\left[\text{rect}\!\left(\frac{t}{\tau}\right) * \text{rect}\!\left(\frac{t}{\tau}\right)\right]$$

By the Convolution Property (Section 5.6.9):

$$X(\omega) = \frac{1}{\tau}\left[\tau\,\frac{\sin(\omega\tau/2)}{\omega\tau/2}\right]^2 = \tau\left[\frac{\sin(\omega\tau/2)}{\omega\tau/2}\right]^2 = \tau\,\text{sinc}^2\!\left(\frac{\omega\tau}{2\pi}\right)$$

*(If $\Delta(t/\tau)$ is defined with total base width $\tau$, i.e. support $[-\tau/2, \tau/2]$, then $\Delta(t/\tau) \leftrightarrow \frac{\tau}{2}\operatorname{sinc}^2\!\left(\frac{\omega\tau}{4\pi}\right)$.)*

- **Magnitude spectrum:** Since $\text{sinc}^2(\cdot) \ge 0$ everywhere, $|X(\omega)| = X(\omega) = \tau\,\text{sinc}^2\!\left(\frac{\omega\tau}{2\pi}\right)$.
- **Phase spectrum:** $\angle X(\omega) = 0$ for all $\omega$!
- **Decay rate:** Sidelobes decay as $1/\omega^2$ (much faster than the $1/\omega$ decay of the rectangular pulse, because the triangle is continuous whereas the rectangle has jump discontinuities).

$$\boxed{\Lambda\!\left(\frac{t}{\tau}\right) \stackrel{\mathcal{F}}{\longleftrightarrow} \tau\,\text{sinc}^2\!\left(\frac{\omega\tau}{2\pi}\right)}$$

![Figure 5.12](./assets/Figure-5.12.png)
> *Figure 5.12: Triangular pulse $\Lambda(t/\tau)$ of height $1$ and support $[-\tau, \tau]$, and its non-negative, real spectrum $X(\omega) = \tau\,\text{sinc}^2(\omega\tau/2\pi)$ with zero phase everywhere.*

---

### 5.5.10 Cosine Wave $\cos(\omega_0 t)$

**Derivation:** Using Euler's formula $\cos(\omega_0 t) = \frac{1}{2}\big(e^{j\omega_0 t} + e^{-j\omega_0 t}\big)$ and the result $e^{j\omega_0 t} \leftrightarrow 2\pi\delta(\omega - \omega_0)$:

$$X(\omega) = \frac{1}{2}\Big[2\pi\delta(\omega - \omega_0) + 2\pi\delta(\omega + \omega_0)\Big] = \pi\big[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)\big]$$

- **Magnitude spectrum:** Two impulses of weight $\pi$ at $\omega = +\omega_0$ and $\omega = -\omega_0$.
- **Phase spectrum:** $0$ at $\omega = \pm\omega_0$.

$$\boxed{\cos(\omega_0 t) \stackrel{\mathcal{F}}{\longleftrightarrow} \pi\big[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)\big]}$$

![Figure 5.13](./assets/Figure-5.13.png)
> *Figure 5.13: Cosine wave $\cos(\omega_0 t)$ and its real, even spectrum consisting of two positive impulses of area $\pi$ at $\omega = \pm\omega_0$.*

---

### 5.5.11 Sine Wave $\sin(\omega_0 t)$

**Derivation:** Using Euler's formula $\sin(\omega_0 t) = \frac{1}{2j}\big(e^{j\omega_0 t} - e^{-j\omega_0 t}\big)$:

$$X(\omega) = \frac{1}{2j}\Big[2\pi\delta(\omega - \omega_0) - 2\pi\delta(\omega + \omega_0)\Big] = \frac{\pi}{j}\big[\delta(\omega - \omega_0) - \delta(\omega + \omega_0)\big] = j\pi\big[\delta(\omega + \omega_0) - \delta(\omega - \omega_0)\big]$$

Notice that $X(\omega)$ is **purely imaginary and odd** (consistent with $\sin(\omega_0 t)$ being real and odd!).
- **Magnitude spectrum:** Two impulses of weight $\pi$ at $\omega = +\omega_0$ and $\omega = -\omega_0$ (identical magnitude to $\cos(\omega_0 t)$!).
- **Phase spectrum:** $-\frac{\pi}{2}$ at $\omega = +\omega_0$ (since $-j = e^{-j\pi/2}$) and $+\frac{\pi}{2}$ at $\omega = -\omega_0$ (since $+j = e^{+j\pi/2}$).

$$\boxed{\sin(\omega_0 t) \stackrel{\mathcal{F}}{\longleftrightarrow} j\pi\big[\delta(\omega + \omega_0) - \delta(\omega - \omega_0)\big]}$$

![Figure 5.14](./assets/Figure-5.14.png)
> *Figure 5.14: Sine wave $\sin(\omega_0 t)$, its magnitude spectrum (impulses of weight $\pi$ at $\pm\omega_0$), and its phase spectrum ($+\pi/2$ at $-\omega_0$ and $-\pi/2$ at $+\omega_0$).*

---

### Summary Table of Standard Fourier Transform Pairs

| # | Time-Domain Signal $x(t)$ | Fourier Transform $X(\omega)$ | Condition / Notes |
|---|---|---|---|
| 1 | $\delta(t)$ | $1$ | All $\omega$ |
| 2 | $\delta(t - t_0)$ | $e^{-j\omega t_0}$ | Linear phase |
| 3 | $e^{-at} u(t)$ | $\dfrac{1}{a + j\omega}$ | $a > 0$ |
| 4 | $e^{-a|t|}$ | $\dfrac{2a}{a^2 + \omega^2}$ | $a > 0$ |
| 5 | $e^{j\omega_0 t}$ | $2\pi\delta(\omega - \omega_0)$ | Distributional |
| 6 | $1$ | $2\pi\delta(\omega)$ | Distributional |
| 7 | $\text{sgn}(t)$ | $\dfrac{2}{j\omega}$ | Distributional |
| 8 | $u(t)$ | $\pi\delta(\omega) + \dfrac{1}{j\omega}$ | Distributional |
| 9 | $\text{rect}(t/\tau)$ | $\tau\,\text{sinc}\!\left(\dfrac{\omega\tau}{2\pi}\right)$ | Support $[-\tau/2, \tau/2]$ |
| 10 | $\Lambda(t/\tau)$ | $\tau\,\text{sinc}^2\!\left(\dfrac{\omega\tau}{2\pi}\right)$ | Support $[-\tau, \tau]$ |
| 11 | $\cos(\omega_0 t)$ | $\pi\big[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)\big]$ | Even, real |
| 12 | $\sin(\omega_0 t)$ | $j\pi\big[\delta(\omega + \omega_0) - \delta(\omega - \omega_0)\big]$ | Odd, imaginary |

---

## 5.6 Properties of Continuous Time Fourier Transform

Let $x(t) \stackrel{\mathcal{F}}{\longleftrightarrow} X(\omega)$, $x_1(t) \stackrel{\mathcal{F}}{\longleftrightarrow} X_1(\omega)$, and $x_2(t) \stackrel{\mathcal{F}}{\longleftrightarrow} X_2(\omega)$. Below are all 17 fundamental properties with complete proofs.

---

### 5.6.1 Linearity Property

**Statement:** For any constants $a_1, a_2 \in \mathbb{C}$:

$$a_1 x_1(t) + a_2 x_2(t) \stackrel{\mathcal{F}}{\longleftrightarrow} a_1 X_1(\omega) + a_2 X_2(\omega)$$

**Proof:** By linearity of the integral:

$$\mathcal{F}\{a_1 x_1(t) + a_2 x_2(t)\} = \int_{-\infty}^{\infty} \big[a_1 x_1(t) + a_2 x_2(t)\big] e^{-j\omega t}\, dt = a_1 \int_{-\infty}^{\infty} x_1(t) e^{-j\omega t}\, dt + a_2 \int_{-\infty}^{\infty} x_2(t) e^{-j\omega t}\, dt = a_1 X_1(\omega) + a_2 X_2(\omega)$$

---

### 5.6.2 Time Shifting Property

**Statement:** For any real time shift $t_0 \in \mathbb{R}$:

$$x(t - t_0) \stackrel{\mathcal{F}}{\longleftrightarrow} e^{-j\omega t_0} X(\omega)$$

**Proof:** Let $\tau = t - t_0$, so $t = \tau + t_0$ and $dt = d\tau$:

$$\mathcal{F}\{x(t - t_0)\} = \int_{-\infty}^{\infty} x(t - t_0) e^{-j\omega t}\, dt = \int_{-\infty}^{\infty} x(\tau) e^{-j\omega(\tau + t_0)}\, d\tau = e^{-j\omega t_0} \int_{-\infty}^{\infty} x(\tau) e^{-j\omega\tau}\, d\tau = e^{-j\omega t_0} X(\omega)$$

**Physical interpretation:** Shifting a signal in time does **not** change its magnitude spectrum ($|e^{-j\omega t_0} X(\omega)| = |X(\omega)|$), because $|e^{-j\omega t_0}| = 1$. It only adds a **linear phase shift** $-\omega t_0$.

---

### 5.6.3 Frequency Shifting Property (Multiplication by an Exponential)

**Statement:** For any real frequency shift $\omega_0 \in \mathbb{R}$:

$$e^{j\omega_0 t} x(t) \stackrel{\mathcal{F}}{\longleftrightarrow} X(\omega - \omega_0)$$

**Proof:**

$$\mathcal{F}\{e^{j\omega_0 t} x(t)\} = \int_{-\infty}^{\infty} x(t) e^{j\omega_0 t} e^{-j\omega t}\, dt = \int_{-\infty}^{\infty} x(t) e^{-j(\omega - \omega_0)t}\, dt = X(\omega - \omega_0)$$

**Physical interpretation:** Multiplying a signal by $e^{j\omega_0 t}$ translates its entire spectrum to the right by $\omega_0$. This is the basis of **frequency-division multiplexing (FDM)** and **carrier modulation**.

---

### 5.6.4 Time Reversal Property

**Statement:**

$$x(-t) \stackrel{\mathcal{F}}{\longleftrightarrow} X(-\omega)$$

**Proof:** Let $\tau = -t$, so $t = -\tau$ and $dt = -d\tau$ (and the limits reverse from $(-\infty, \infty)$ to $(\infty, -\infty)$):

$$\mathcal{F}\{x(-t)\} = \int_{-\infty}^{\infty} x(-t) e^{-j\omega t}\, dt = \int_{\infty}^{-\infty} x(\tau) e^{j\omega \tau}\, (-d\tau) = \int_{-\infty}^{\infty} x(\tau) e^{-j(-\omega)\tau}\, d\tau = X(-\omega)$$

---

### 5.6.5 Time Scaling Property

**Statement:** For any nonzero real constant $a \in \mathbb{R}\setminus\{0\}$:

$$x(at) \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{1}{|a|} X\!\left(\frac{\omega}{a}\right)$$

**Proof:** Let $\tau = at$, so $t = \tau/a$ and $dt = d\tau / a$:
- **Case 1 ($a > 0$):** Limits remain $-\infty$ to $+\infty$:
  $$\mathcal{F}\{x(at)\} = \int_{-\infty}^{\infty} x(\tau) e^{-j\omega (\tau/a)} \frac{d\tau}{a} = \frac{1}{a} \int_{-\infty}^{\infty} x(\tau) e^{-j(\omega/a)\tau}\, d\tau = \frac{1}{a} X\!\left(\frac{\omega}{a}\right)$$
- **Case 2 ($a < 0$):** Limits reverse from $(-\infty, \infty)$ to $(\infty, -\infty)$, introducing a minus sign that turns $\frac{1}{a}$ into $-\frac{1}{a} = \frac{1}{|a|}$:
  $$\mathcal{F}\{x(at)\} = \int_{\infty}^{-\infty} x(\tau) e^{-j(\omega/a)\tau} \frac{d\tau}{a} = -\frac{1}{a} \int_{-\infty}^{\infty} x(\tau) e^{-j(\omega/a)\tau}\, d\tau = \frac{1}{|a|} X\!\left(\frac{\omega}{a}\right)$$

Combining both cases gives $\frac{1}{|a|} X(\omega/a)$. *(Setting $a = -1$ recovers Time Reversal!)*

**Physical interpretation (Uncertainty / Bandwidth–Duration Principle):** Compressing a signal in time ($|a| > 1$) **expands** its spectrum in frequency (and scales amplitude by $1/|a|$), while stretching it in time ($0 < |a| < 1$) **compresses** its spectrum.

---

### 5.6.6 Differentiation in Time Domain Property

**Statement:**

$$\frac{dx(t)}{dt} \stackrel{\mathcal{F}}{\longleftrightarrow} j\omega X(\omega)$$

More generally, for the $n$-th derivative ($n \ge 1$):

$$\frac{d^n x(t)}{dt^n} \stackrel{\mathcal{F}}{\longleftrightarrow} (j\omega)^n X(\omega)$$

**Proof:** Differentiate the inverse FT synthesis equation $x(t) = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(\omega) e^{j\omega t} d\omega$ with respect to $t$:

$$\frac{dx(t)}{dt} = \frac{1}{2\pi} \int_{-\infty}^{\infty} \big[j\omega X(\omega)\big]\, e^{j\omega t}\, d\omega$$

By uniqueness of the inverse FT, $\mathcal{F}\!\left\{\frac{dx(t)}{dt}\right\} = j\omega X(\omega)$. Applying this $n$ times inductively yields $(j\omega)^n X(\omega)$.

**Application:** Converts linear constant-coefficient **differential equations** in $t$ into **algebraic equations** in $\omega$!

---

### 5.6.7 Differentiation in Frequency Domain Property

**Statement:**

$$t\, x(t) \stackrel{\mathcal{F}}{\longleftrightarrow} j\frac{dX(\omega)}{d\omega} \qquad \text{or equivalently} \qquad (-jt)\, x(t) \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{dX(\omega)}{d\omega}$$

More generally, for $n \ge 1$:

$$t^n x(t) \stackrel{\mathcal{F}}{\longleftrightarrow} j^n \frac{d^n X(\omega)}{d\omega^n}$$

**Proof:** Differentiate the forward FT $X(\omega) = \int_{-\infty}^{\infty} x(t) e^{-j\omega t} dt$ with respect to $\omega$:

$$\frac{dX(\omega)}{d\omega} = \int_{-\infty}^{\infty} x(t)\, (-jt)\, e^{-j\omega t}\, dt = \mathcal{F}\{-jt\, x(t)\}$$

Multiplying both sides by $j$ (since $j(-j) = 1$) gives $\mathcal{F}\{t\, x(t)\} = j\frac{dX(\omega)}{d\omega}$.

---

### 5.6.8 Time Integration Property

**Statement:** Let $y(t) = \int_{-\infty}^{t} x(\tau)\, d\tau$. Then:

$$\int_{-\infty}^{t} x(\tau)\, d\tau \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{X(\omega)}{j\omega} + \pi X(0)\,\delta(\omega)$$

**Proof:** Express the running integral as a convolution of $x(t)$ with the unit step $u(t)$:

$$y(t) = \int_{-\infty}^{t} x(\tau)\, d\tau = \int_{-\infty}^{\infty} x(\tau)\, u(t - \tau)\, d\tau = x(t) * u(t)$$

Now apply the Convolution Property (Section 5.6.9) and $U(\omega) = \pi\delta(\omega) + \frac{1}{j\omega}$ (Section 5.5.7):

$$Y(\omega) = X(\omega)\, U(\omega) = X(\omega)\left(\pi\delta(\omega) + \frac{1}{j\omega}\right) = \frac{X(\omega)}{j\omega} + \pi X(0)\,\delta(\omega)$$

where we used the sampling property $X(\omega)\delta(\omega) = X(0)\delta(\omega)$.

> [!important] Key Fact
> The $\pi X(0)\delta(\omega)$ term accounts for the DC (average) value of $x(t)$: if $X(0) = \int_{-\infty}^\infty x(t)dt \ne 0$, then $\int_{-\infty}^t x(\tau)d\tau$ approaches a non-zero constant $X(0)$ as $t \to \infty$, producing an impulse at $\omega = 0$. If $X(0) = 0$, the formula simplifies to $\frac{X(\omega)}{j\omega}$.

---

### 5.6.9 Convolution Property or Theorem

**Statement:** Convolution in the time domain corresponds to **multiplication** in the frequency domain:

$$x_1(t) * x_2(t) = \int_{-\infty}^{\infty} x_1(\tau)\, x_2(t - \tau)\, d\tau \stackrel{\mathcal{F}}{\longleftrightarrow} X_1(\omega)\, X_2(\omega)$$

**Proof:**

$$\mathcal{F}\{x_1(t) * x_2(t)\} = \int_{-\infty}^{\infty} \left[\int_{-\infty}^{\infty} x_1(\tau)\, x_2(t - \tau)\, d\tau\right] e^{-j\omega t}\, dt$$

Interchange the order of integration:

$$= \int_{-\infty}^{\infty} x_1(\tau) \left[\int_{-\infty}^{\infty} x_2(t - \tau)\, e^{-j\omega t}\, dt\right] d\tau$$

By the Time Shifting Property, the inner integral is $e^{-j\omega \tau} X_2(\omega)$:

$$= \int_{-\infty}^{\infty} x_1(\tau)\, e^{-j\omega \tau} X_2(\omega)\, d\tau = X_2(\omega) \int_{-\infty}^{\infty} x_1(\tau)\, e^{-j\omega \tau}\, d\tau = X_1(\omega)\, X_2(\omega)$$

---

### 5.6.10 Multiplication Property or Theorem

**Statement:** Multiplication in the time domain corresponds to **convolution** in the frequency domain (scaled by $\frac{1}{2\pi}$):

$$x_1(t)\, x_2(t) \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{1}{2\pi} \big[X_1(\omega) * X_2(\omega)\big] = \frac{1}{2\pi} \int_{-\infty}^{\infty} X_1(\theta)\, X_2(\omega - \theta)\, d\theta$$

**Proof:** Express $x_1(t)$ via its inverse FT and substitute into the forward FT of $x_1(t)x_2(t)$:

$$\mathcal{F}\{x_1(t)x_2(t)\} = \int_{-\infty}^{\infty} \left[\frac{1}{2\pi} \int_{-\infty}^{\infty} X_1(\theta)\, e^{j\theta t}\, d\theta\right] x_2(t)\, e^{-j\omega t}\, dt$$

Interchange the order of integration:

$$= \frac{1}{2\pi} \int_{-\infty}^{\infty} X_1(\theta) \left[\int_{-\infty}^{\infty} x_2(t)\, e^{-j(\omega - \theta)t}\, dt\right] d\theta = \frac{1}{2\pi} \int_{-\infty}^{\infty} X_1(\theta)\, X_2(\omega - \theta)\, d\theta = \frac{1}{2\pi} \big[X_1(\omega) * X_2(\omega)\big]$$

---

### 5.6.11 Duality (Symmetry) Property

**Statement:** If $x(t) \stackrel{\mathcal{F}}{\longleftrightarrow} X(\omega)$, then:

$$X(t) \stackrel{\mathcal{F}}{\longleftrightarrow} 2\pi\, x(-\omega)$$

**Proof:** Write the inverse FT with $t$ and $\omega$ swapped in roles. Start with:

$$x(t) = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(\omega)\, e^{j\omega t}\, d\omega \quad \Longrightarrow \quad 2\pi\, x(-t) = \int_{-\infty}^{\infty} X(\omega)\, e^{-j\omega t}\, d\omega$$

Now simply rename the dummy variable $\omega \to t'$ and the parameter $t \to \omega'$ (then drop the primes):

$$2\pi\, x(-\omega) = \int_{-\infty}^{\infty} X(t)\, e^{-j\omega t}\, dt = \mathcal{F}\{X(t)\}$$

**Example (Sinc $\longleftrightarrow$ Rect):** Since $\text{rect}(t/\tau) \leftrightarrow \tau\,\text{sinc}\!\left(\frac{\omega\tau}{2\pi}\right)$, duality immediately gives:

$$\tau\,\text{sinc}\!\left(\frac{t\tau}{2\pi}\right) \stackrel{\mathcal{F}}{\longleftrightarrow} 2\pi\,\text{rect}\!\left(\frac{-\omega}{\tau}\right) = 2\pi\,\text{rect}\!\left(\frac{\omega}{\tau}\right)$$

---

### 5.6.12 Modulation Property

**Statement:** Multiplying $x(t)$ by a sinusoidal carrier $\cos(\omega_0 t)$ or $\sin(\omega_0 t)$ shifts its spectrum to $\pm \omega_0$:

$$x(t)\cos(\omega_0 t) \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{1}{2}\big[X(\omega - \omega_0) + X(\omega + \omega_0)\big]$$

$$x(t)\sin(\omega_0 t) \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{1}{2j}\big[X(\omega - \omega_0) - X(\omega + \omega_0)\big]$$

**Proof:** Write $\cos(\omega_0 t) = \frac{1}{2}(e^{j\omega_0 t} + e^{-j\omega_0 t})$ and apply Linearity + Frequency Shifting (Section 5.6.3):

$$\mathcal{F}\{x(t)\cos(\omega_0 t)\} = \frac{1}{2}\mathcal{F}\{e^{j\omega_0 t}x(t)\} + \frac{1}{2}\mathcal{F}\{e^{-j\omega_0 t}x(t)\} = \frac{1}{2}\big[X(\omega - \omega_0) + X(\omega + \omega_0)\big]$$

Similarly, $\sin(\omega_0 t) = \frac{1}{2j}(e^{j\omega_0 t} - e^{-j\omega_0 t})$ gives $\frac{1}{2j}[X(\omega - \omega_0) - X(\omega + \omega_0)]$.

![Figure 5.15](./assets/Figure-5.15.png)
> *Figure 5.15: Amplitude modulation in the frequency domain: a baseband spectrum $X(\omega)$ of bandwidth $B$ is shifted to $+\omega_0$ and $-\omega_0$ with half the amplitude when multiplied by $\cos(\omega_0 t)$.*

---

### 5.6.13 Conjugation Property

**Statement:**

$$x^*(t) \stackrel{\mathcal{F}}{\longleftrightarrow} X^*(-\omega)$$

**Proof:**

$$\mathcal{F}\{x^*(t)\} = \int_{-\infty}^{\infty} x^*(t)\, e^{-j\omega t}\, dt = \left(\int_{-\infty}^{\infty} x(t)\, e^{j\omega t}\, dt\right)^* = \left(\int_{-\infty}^{\infty} x(t)\, e^{-j(-\omega)t}\, dt\right)^* = X^*(-\omega)$$

*(Corollary: $x^*(-t) \stackrel{\mathcal{F}}{\longleftrightarrow} X^*(\omega)$.)*

---

### 5.6.14 Autocorrelation Property

**Definition:** The autocorrelation of an energy signal $x(t)$ is:

$$R_{xx}(\tau) = \int_{-\infty}^{\infty} x(t)\, x^*(t - \tau)\, dt = x(\tau) * x^*(-\tau)$$

**Statement:**

$$R_{xx}(\tau) \stackrel{\mathcal{F}}{\longleftrightarrow} |X(\omega)|^2 = \Psi_x(\omega)$$

where $\Psi_x(\omega) = |X(\omega)|^2$ is the **Energy Spectral Density (ESD)** of $x(t)$.

**Proof:** Since $R_{xx}(\tau) = x(\tau) * x^*(-\tau)$, apply the Convolution Property (5.6.9) and the Conjugation + Time Reversal result $x^*(-\tau) \leftrightarrow X^*(\omega)$:

$$\mathcal{F}\{R_{xx}(\tau)\} = X(\omega)\, X^*(\omega) = |X(\omega)|^2$$

---

### 5.6.15 Parseval's Relation or Theorem or Property

**Statement (Energy Theorem):** The total energy $E_x$ of a signal can be computed identically in either the time domain or the frequency domain:

$$E_x = \int_{-\infty}^{\infty} |x(t)|^2\, dt = \frac{1}{2\pi} \int_{-\infty}^{\infty} |X(\omega)|^2\, d\omega = \int_{-\infty}^{\infty} |X(f)|^2\, df$$

**Proof:** Evaluate the inverse FT of $R_{xx}(\tau) \leftrightarrow |X(\omega)|^2$ at $\tau = 0$:

$$R_{xx}(0) = \int_{-\infty}^{\infty} x(t)\, x^*(t)\, dt = \int_{-\infty}^{\infty} |x(t)|^2\, dt$$

On the other hand, from the inverse FT:

$$R_{xx}(0) = \left.\frac{1}{2\pi} \int_{-\infty}^{\infty} |X(\omega)|^2\, e^{j\omega\tau}\, d\omega\right|_{\tau = 0} = \frac{1}{2\pi} \int_{-\infty}^{\infty} |X(\omega)|^2\, d\omega$$

Equating the two expressions proves Parseval's relation.

---

### 5.6.16 Area under the Curve

**Statement:**
1. **Area in time = DC value of spectrum:**
   $$\int_{-\infty}^{\infty} x(t)\, dt = X(0)$$
2. **Area in frequency = $2\pi$ times initial time value:**
   $$\frac{1}{2\pi} \int_{-\infty}^{\infty} X(\omega)\, d\omega = x(0) \qquad \Longleftrightarrow \qquad \int_{-\infty}^{\infty} X(\omega)\, d\omega = 2\pi\, x(0)$$

**Proof:**
1. Set $\omega = 0$ in the forward FT: $X(0) = \int_{-\infty}^{\infty} x(t)\, e^{0}\, dt = \int_{-\infty}^{\infty} x(t)\, dt$.
2. Set $t = 0$ in the inverse FT: $x(0) = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(\omega)\, e^{0}\, d\omega = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(\omega)\, d\omega$.

---

### 5.6.17 Fourier Transform of Complex and Real Functions

Any signal $x(t)$ can be decomposed into its **even** and **odd** parts ($x(t) = x_e(t) + x_o(t)$) and its **real** and **imaginary** parts ($x(t) = x_r(t) + j x_i(t)$).

#### A. Real Signal $x(t)$ ($x^*(t) = x(t)$)
From Section 5.6.13, $x(t) = x^*(t) \implies X(\omega) = X^*(-\omega)$ (**conjugate symmetry**). Expanding $X(\omega) = \int_{-\infty}^{\infty} x(t)(\cos\omega t - j\sin\omega t)\, dt$:

$$\text{Re}\{X(\omega)\} = \int_{-\infty}^{\infty} x(t)\cos(\omega t)\, dt = \mathcal{F}\{x_e(t)\} \quad (\text{real and even})$$

$$j\,\text{Im}\{X(\omega)\} = -j \int_{-\infty}^{\infty} x(t)\sin(\omega t)\, dt = \mathcal{F}\{x_o(t)\} \quad (\text{imaginary and odd})$$

Thus, for a **real** signal $x(t)$:
- If $x(t)$ is **real and even** ($x_o(t) = 0$) $\implies X(\omega)$ is **real and even**.
- If $x(t)$ is **real and odd** ($x_e(t) = 0$) $\implies X(\omega)$ is **purely imaginary and odd**.

#### B. Purely Imaginary Signal $x(t) = j x_i(t)$
- If $x(t)$ is **imaginary and even** $\implies X(\omega)$ is **purely imaginary and even**.
- If $x(t)$ is **imaginary and odd** $\implies X(\omega)$ is **real and odd**.

#### C. General Complex Signal $x(t) = x_r(t) + j x_i(t)$
By linearity, $X(\omega) = \mathcal{F}\{x_r(t)\} + j\mathcal{F}\{x_i(t)\}$, which in general has no conjugate symmetry ($X(-\omega) \ne X^*(\omega)$).

---

### Summary Table of CTFT Properties

| # | Property | Time Domain | Frequency Domain |
|---|---|---|---|
| 1 | Linearity | $a_1 x_1(t) + a_2 x_2(t)$ | $a_1 X_1(\omega) + a_2 X_2(\omega)$ |
| 2 | Time Shifting | $x(t - t_0)$ | $e^{-j\omega t_0} X(\omega)$ |
| 3 | Frequency Shifting | $e^{j\omega_0 t} x(t)$ | $X(\omega - \omega_0)$ |
| 4 | Time Reversal | $x(-t)$ | $X(-\omega)$ |
| 5 | Time Scaling | $x(at)$ | $\dfrac{1}{|a|} X\!\left(\dfrac{\omega}{a}\right)$ |
| 6 | Time Differentiation | $\dfrac{d^n x(t)}{dt^n}$ | $(j\omega)^n X(\omega)$ |
| 7 | Frequency Differentiation | $t^n x(t)$ | $j^n \dfrac{d^n X(\omega)}{d\omega^n}$ |
| 8 | Time Integration | $\displaystyle\int_{-\infty}^t x(\tau)\,d\tau$ | $\dfrac{X(\omega)}{j\omega} + \pi X(0)\delta(\omega)$ |
| 9 | Convolution | $x_1(t) * x_2(t)$ | $X_1(\omega) X_2(\omega)$ |
| 10 | Multiplication | $x_1(t) x_2(t)$ | $\dfrac{1}{2\pi}\big[X_1(\omega) * X_2(\omega)\big]$ |
| 11 | Duality | $X(t)$ | $2\pi x(-\omega)$ |
| 12 | Modulation | $x(t)\cos(\omega_0 t)$ | $\dfrac{1}{2}\big[X(\omega - \omega_0) + X(\omega + \omega_0)\big]$ |
| 13 | Conjugation | $x^*(t)$ | $X^*(-\omega)$ |
| 14 | Autocorrelation | $R_{xx}(\tau) = x(\tau) * x^*(-\tau)$ | $|X(\omega)|^2$ |
| 15 | Parseval's Theorem | $\displaystyle\int_{-\infty}^\infty |x(t)|^2 dt$ | $\dfrac{1}{2\pi}\displaystyle\int_{-\infty}^\infty |X(\omega)|^2 d\omega$ |
| 16 | Area under Curve | $\displaystyle\int_{-\infty}^\infty x(t)dt = X(0)$ | $\displaystyle\int_{-\infty}^\infty X(\omega)d\omega = 2\pi x(0)$ |
| 17 | Real & Even / Odd | $x_e(t)$ (real) / $x_o(t)$ (real) | $\text{Re}\{X(\omega)\}$ / $j\,\text{Im}\{X(\omega)\}$ |

---

## 5.7 Fourier Transform of a Periodic Signal

A periodic signal $x_p(t)$ with period $T_0$ and fundamental frequency $\omega_0 = \frac{2\pi}{T_0}$ is not absolutely integrable, yet it has a clean distributional Fourier transform built from its **Continuous-Time Fourier Series (CTFS)**.

Write $x_p(t)$ as its exponential Fourier series:

$$x_p(t) = \sum_{n=-\infty}^{\infty} c_n\, e^{jn\omega_0 t}, \qquad c_n = \frac{1}{T_0} \int_{-T_0/2}^{T_0/2} x_p(t)\, e^{-jn\omega_0 t}\, dt$$

Now take the Fourier transform term by term using Linearity and $e^{jn\omega_0 t} \stackrel{\mathcal{F}}{\longleftrightarrow} 2\pi\delta(\omega - n\omega_0)$:

$$\boxed{X_p(\omega) = 2\pi \sum_{n=-\infty}^{\infty} c_n\, \delta(\omega - n\omega_0)}$$

**Interpretation:** The Fourier transform of a periodic signal is an **infinite train of impulses** located at the harmonic frequencies $\omega = n\omega_0$, with the area (weight) of the $n$-th impulse equal to $2\pi c_n$.

#### Special Case: The Impulse Train (Comb Function)
Let $\delta_{T_0}(t) = \sum_{n=-\infty}^{\infty} \delta(t - nT_0)$. Its CTFS coefficients are:

$$c_n = \frac{1}{T_0} \int_{-T_0/2}^{T_0/2} \delta(t)\, e^{-jn\omega_0 t}\, dt = \frac{1}{T_0} \quad \text{for all } n$$

Therefore:

$$\boxed{\sum_{n=-\infty}^{\infty} \delta(t - nT_0) \stackrel{\mathcal{F}}{\longleftrightarrow} \omega_0 \sum_{k=-\infty}^{\infty} \delta(\omega - k\omega_0), \qquad \omega_0 = \frac{2\pi}{T_0}}$$

An impulse train in time transforms to an impulse train in frequency!

![Figure 5.16](./assets/Figure-5.16.png)
> *Figure 5.16: A periodic impulse train $\sum \delta(t - nT_0)$ with spacing $T_0$ and its Fourier transform $\omega_0 \sum \delta(\omega - k\omega_0)$ with spacing $\omega_0 = 2\pi/T_0$.*

---

## 5.8 System Analysis with Fourier Transform

Consider a Continuous-Time Linear Time-Invariant (LTI) system with impulse response $h(t)$ and **frequency response** $H(\omega) = \mathcal{F}\{h(t)\}$.

For any input $x(t)$ with Fourier transform $X(\omega)$, the output is $y(t) = x(t) * h(t)$. By the **Convolution Property** (Section 5.6.9):

$$\boxed{Y(\omega) = H(\omega)\, X(\omega)}$$

Thus:
- **Magnitude relation:** $|Y(\omega)| = |H(\omega)|\,|X(\omega)|$
- **Phase relation:** $\angle Y(\omega) = \angle H(\omega) + \angle X(\omega)$

![Figure 5.17](./assets/Figure-5.17.png)
> *Figure 5.17: Block diagram of an LTI system in the time domain ($y(t) = h(t) * x(t)$) and in the frequency domain ($Y(\omega) = H(\omega)X(\omega)$).*

#### Systems Described by Linear Constant-Coefficient Differential Equations
Many physical LTI systems (RLC circuits, mechanical spring-damper systems) are governed by:

$$\sum_{k=0}^{N} a_k \frac{d^k y(t)}{dt^k} = \sum_{m=0}^{M} b_m \frac{d^m x(t)}{dt^m}$$

Taking the Fourier transform of both sides using the **Time Differentiation Property** (Section 5.6.6):

$$\left(\sum_{k=0}^{N} a_k (j\omega)^k\right) Y(\omega) = \left(\sum_{m=0}^{M} b_m (j\omega)^m\right) X(\omega)$$

Solving for the frequency response $H(\omega) = \frac{Y(\omega)}{X(\omega)}$:

$$H(\omega) = \frac{\sum_{m=0}^{M} b_m (j\omega)^m}{\sum_{k=0}^{N} a_k (j\omega)^k}$$

---

## 5.9 Introduction to Hilbert Transform

The **Hilbert Transform** of a real-valued signal $x(t)$, denoted $\hat{x}(t)$ or $\mathcal{H}\{x(t)\}$, is a fundamental tool in communications (single-sideband modulation, envelope detection, and analytic signal representation).

### Definition (Time Domain)
The Hilbert transform is defined as the convolution of $x(t)$ with $h_{\mathcal{H}}(t) = \frac{1}{\pi t}$:

$$\hat{x}(t) = \mathcal{H}\{x(t)\} = x(t) * \frac{1}{\pi t} = \frac{1}{\pi}\, \text{P.V.} \int_{-\infty}^{\infty} \frac{x(\tau)}{t - \tau}\, d\tau$$

where $\text{P.V.}$ denotes the **Cauchy Principal Value** (necessary because $\frac{1}{t - \tau}$ has a singularity at $\tau = t$):

$$\text{P.V.} \int_{-\infty}^{\infty} \frac{x(\tau)}{t - \tau}\, d\tau = \lim_{\varepsilon \to 0^+} \left[ \int_{-\infty}^{t - \varepsilon} \frac{x(\tau)}{t - \tau}\, d\tau + \int_{t + \varepsilon}^{\infty} \frac{x(\tau)}{t - \tau}\, d\tau \right]$$

### Frequency-Domain Interpretation ($90^\circ$ Phase Shifter)
To find the frequency response $H_{\mathcal{H}}(\omega) = \mathcal{F}\!\left\{\frac{1}{\pi t}\right\}$, recall from Section 5.5.6 that:

$$\text{sgn}(t) \stackrel{\mathcal{F}}{\longleftrightarrow} \frac{2}{j\omega}$$

Apply the **Duality Property** (Section 5.6.11): $X(t) \stackrel{\mathcal{F}}{\longleftrightarrow} 2\pi x(-\omega)$:

$$\frac{2}{jt} \stackrel{\mathcal{F}}{\longleftrightarrow} 2\pi\,\text{sgn}(-\omega) = -2\pi\,\text{sgn}(\omega)$$

Divide both sides by $2\pi$ and multiply by $j$ (using $\frac{1}{j} = -j$):

$$\frac{1}{\pi t} \stackrel{\mathcal{F}}{\longleftrightarrow} -j\,\text{sgn}(\omega)$$

Therefore, in the frequency domain, the Hilbert transform is simply:

$$\boxed{\hat{X}(\omega) = H_{\mathcal{H}}(\omega)\, X(\omega), \qquad H_{\mathcal{H}}(\omega) = -j\,\text{sgn}(\omega) = \begin{cases} -j = e^{-j\pi/2}, & \omega > 0 \\ 0, & \omega = 0 \\ +j = e^{+j\pi/2}, & \omega < 0 \end{cases}}$$

- **Magnitude response:** $|H_{\mathcal{H}}(\omega)| = 1$ for all $\omega \ne 0$ (an **all-pass** filter).
- **Phase response:** $\angle H_{\mathcal{H}}(\omega) = -\frac{\pi}{2}$ for $\omega > 0$ and $+\frac{\pi}{2}$ for $\omega < 0$.

Thus, the Hilbert transformer is an ideal **quadrature ($-90^\circ$) phase shifter**! For example:

$$\mathcal{H}\{\cos(\omega_0 t)\} = \cos(\omega_0 t - \tfrac{\pi}{2}) = \sin(\omega_0 t), \qquad \mathcal{H}\{\sin(\omega_0 t)\} = \sin(\omega_0 t - \tfrac{\pi}{2}) = -\cos(\omega_0 t)$$

![Figure 5.18](./assets/Figure-5.18.png)
> *Figure 5.18: Frequency response of the Hilbert transformer: flat all-pass magnitude $|H_{\mathcal{H}}(\omega)| = 1$ ($\omega \ne 0$) and phase $\angle H_{\mathcal{H}}(\omega) = -(\pi/2)\text{sgn}(\omega)$.*

### Key Properties of the Hilbert Transform
1. **Double Hilbert Transform:** Applying $\mathcal{H}$ twice shifts positive frequencies by $-180^\circ$ and negative frequencies by $+180^\circ$, which negates the signal:
   $$\mathcal{H}\{\hat{x}(t)\} = -x(t) \qquad \text{since } [-j\,\text{sgn}(\omega)]^2 = -1 \quad (\omega \ne 0)$$
   Hence the inverse Hilbert transform is $\mathcal{H}^{-1}\{\hat{x}(t)\} = -\mathcal{H}\{\hat{x}(t)\}$.
2. **Energy Preservation:** Since $|H_{\mathcal{H}}(\omega)| = 1$ almost everywhere, $|\hat{X}(\omega)| = |X(\omega)|$, so by Parseval's theorem $x(t)$ and $\hat{x}(t)$ have the **same energy**:
   $$\int_{-\infty}^{\infty} |\hat{x}(t)|^2\, dt = \int_{-\infty}^{\infty} |x(t)|^2\, dt$$
3. **Orthogonality:** A real signal $x(t)$ and its Hilbert transform $\hat{x}(t)$ are **orthogonal**:
   $$\int_{-\infty}^{\infty} x(t)\,\hat{x}(t)\, dt = 0$$
   *(Proof via Parseval's inner product: $\frac{1}{2\pi}\int_{-\infty}^\infty X(\omega) \hat{X}^*(\omega) d\omega = \frac{1}{2\pi}\int_{-\infty}^\infty j\,\text{sgn}(\omega)|X(\omega)|^2 d\omega = 0$, because the integrand is odd!)*

### The Analytic Signal (Pre-Envelope)
Given a real signal $x(t)$, its **analytic signal** $z(t)$ is the complex signal:

$$z(t) = x(t) + j\hat{x}(t)$$

Taking the Fourier transform:

$$Z(\omega) = X(\omega) + j\big[-j\,\text{sgn}(\omega) X(\omega)\big] = \big[1 + \text{sgn}(\omega)\big] X(\omega) = 2\, u(\omega)\, X(\omega) = \begin{cases} 2 X(\omega), & \omega > 0 \\ X(0), & \omega = 0 \\ 0, & \omega < 0 \end{cases}$$

**Why is $z(t)$ so useful?**
- $z(t)$ has **zero negative-frequency content** (a one-sided spectrum), while still preserving all information about $x(t)$ since $x(t) = \text{Re}\{z(t)\}$.
- It allows us to uniquely define the **instantaneous envelope** $A(t) = |z(t)| = \sqrt{x^2(t) + \hat{x}^2(t)}$ and **instantaneous phase** $\theta(t) = \angle z(t) = \tan^{-1}(\hat{x}(t)/x(t))$ of any real bandpass signal, and is the mathematical foundation of **Single-Sideband (SSB)** modulation.

![Figure 5.19](./assets/Figure-5.19.png)
> *Figure 5.19: Spectrum of a real signal $X(\omega)$ (two-sided) vs. the spectrum of its analytic signal $Z(\omega) = 2u(\omega)X(\omega)$ (one-sided, negative frequencies suppressed).*

```mermaid
flowchart TD
  A["Signum Pair: sgn(t) <-> 2 / (j * omega)"] -->|"Apply Duality Property"| B["Hilbert Kernel: 1 / (pi * t) <-> -j * sgn(omega)"]
  C["Real Signal x(t) with Spectrum X(omega)"] --> D["Hilbert Transform: x_hat(t) = x(t) * 1/(pi*t)"]
  B --> D
  D --> E["Frequency Domain: X_hat(omega) = -j * sgn(omega) * X(omega)"]
  C --> F["Analytic Signal: z(t) = x(t) + j * x_hat(t)"]
  D --> F
  F --> G["One-Sided Spectrum: Z(omega) = 2 * u(omega) * X(omega)"]
```

---

[[EC-Concepts|← Syllabus]] | [[04-Fourier-Series|← Previous]] | [[06-Signal-Transmission-Through-Linear-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]
