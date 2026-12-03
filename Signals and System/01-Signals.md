---
subject: "Signals and Systems"
topic: 1
status: figures-pending
tags:
  - ec
  - signals-and-systems
---

[[EC-Concepts|← Syllabus]] | ← Start | [[02-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 1: Signals

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Chapter 1 Signals))
    Representations
      Continuous-time and Discrete-time
      Graphical Stem Plot
      Functional and Tabular
      Sequence Notation
    Elementary Signals
      Singularity Functions
        Unit Step
        Unit Ramp
        Unit Parabolic
        Unit Impulse
      Periodic and Exponential
        Sinusoidal
        Real Exponential
        Complex Exponential
      Pulse and Special
        Rectangular and Triangular
        Signum
        Sinc and Gaussian
    Basic Operations
      Independent Variable
        Time Shifting
        Time Reversal
        Time Scaling
      Dependent Variable
        Amplitude Scaling
        Addition and Multiplication
        Differentiation and Integration
    Signal Classification
      Deterministic vs Random
      Periodic vs Non-periodic
      Energy vs Power
      Causal vs Non-causal
      Even vs Odd
```

## 1.1 Introduction

### Signal
A **signal** is a function that carries information about the behaviour or nature of some physical phenomenon. Mathematically it is a function of one or more independent variables.

- Independent variable can be **time** (speech, ECG), **space** (an image is a function of $x, y$), or both (video).
- In this subject we mostly deal with **one independent variable: time**.

**Examples of signals:**
- Speech / audio: acoustic pressure vs time
- ECG / EEG: bio-potentials vs time
- Voltage or current in a circuit
- Temperature variation, stock-market index
- Images (2-D), video (3-D)
- Radar / sonar echoes, seismic signals

### System
A **system** is a physical device or algorithm that operates on an input signal (excitation) and produces an output signal (response).

$$y(t) = \mathcal{T}\{x(t)\}$$

### Signal processing
Operations such as filtering, amplification, modulation, sampling, noise removal, compression carried out on a signal.

### Major classes of signals (overview)
| Basis of classification | Classes |
|---|---|
| Time axis | Continuous-time (CT), Discrete-time (DT) |
| Amplitude | Analog, Digital (quantised) |
| Predictability | Deterministic, Random |
| Repetition | Periodic, Non-periodic |
| Size | Energy, Power |
| Time of existence | Causal, Anti-causal, Non-causal |
| Symmetry | Even, Odd |
| Value | Real, Complex |

### Continuous-time vs discrete-time vs digital

| Type | Time | Amplitude | Notation |
|---|---|---|---|
| Analog (CT) | continuous | continuous | $x(t)$ |
| Discrete-time | discrete (integers $n$) | continuous | $x[n]$ |
| Digital | discrete | discrete (quantised) | $x[n]$ |

![Figure 1.1](./assets/Figure-1.1.png)
> *Figure 1.1: A continuous-time signal x(t), the sampled discrete-time signal x[n], and the quantised digital signal.*

### Sampling relation
A DT signal is often obtained by sampling a CT signal every $T_s$ seconds:

$$x[n] = x(t)\big|_{t = nT_s} = x(nT_s)$$

---

## 1.2 Representation of Discrete-time Signals

A discrete-time signal is defined **only at integer values of $n$**. It is *not* zero between integers — it is simply undefined there. Four standard ways of representing it:

### 1.2.1 Graphical Representation
- Drawn as a **stem plot (lollipop plot)**: a vertical line of height $x[n]$ at each integer $n$ with a dot on top.
- Horizontal axis: $n$ (integer). Vertical axis: amplitude.

![Figure 1.2](./assets/Figure-1.2.png)
> *Figure 1.2: Graphical (stem) representation of the sequence x[n] = {1, 2, 3, 2, 1}.*

### 1.2.2 Functional Representation
Give a formula, usually piece-wise:

$$x[n] = \begin{cases} 1, & n = 1, 3 \\ 4, & n = 2 \\ 0, & \text{otherwise} \end{cases}$$

### 1.2.3 Tabular Representation
List $n$ against $x[n]$:

| $n$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|---|---|
| $x[n]$ | 0 | 0 | 1 | 4 | 1 | 0 |

### 1.2.4 Sequence Representation
Write the values in braces in order. An **up-arrow ($\uparrow$)** marks the sample at $n = 0$.

- **Infinite-duration** sequence: $x[n] = \{\ldots, 0, 1, \underset{\uparrow}{4}, 1, 0, \ldots\}$
- **Finite-duration** sequence: $x[n] = \{1, 4, \underset{\uparrow}{1}\}$
- If no arrow is shown, the **first sample is taken at $n = 0$**.

> [!tip] Tip
> The four representations carry identical information; choose whichever is most convenient for the problem.

---


![Figure 1.23](./assets/Figure-1.23.png)
> *Figure 1.23: Side-by-side beginner comparison of Continuous-Time $x(t)$, Discrete-Time $x[n]$ (sampled in time), and Digital (sampled and amplitude-quantized) signals.*

## 1.3 Elementary Signals

These are the standard "building blocks"; most practical signals are combinations of them.

### 1.3.1 Unit Step Function

**Continuous-time:**
$$u(t) = \begin{cases} 1, & t \ge 0 \\ 0, & t < 0 \end{cases}$$
(Value at $t = 0$ is undefined/discontinuous; many books take $u(0) = \tfrac12$.)

**Discrete-time:**
$$u[n] = \begin{cases} 1, & n \ge 0 \\ 0, & n < 0 \end{cases}$$
(Here $u[0] = 1$ exactly.)

![Figure 1.3](./assets/Figure-1.3.png)
> *Figure 1.3: Unit step functions u(t) and u[n]; delayed step u(t − a) and advanced step u(t + a).*

**Shifted versions**
- $u(t - a)$: starts at $t = a$ (delayed)
- $u(t + a)$: starts at $t = -a$ (advanced)
- $u(-t)$: 1 for $t \le 0$ (left-sided step)

**Applications**
- Represents switching ON at $t = 0$.
- Converts any signal into a **causal** signal: $x(t)u(t)$.
- Builds a rectangular pulse: $\text{pulse}(t) = u(t) - u(t - T)$.
- Builds a **gate** from $a$ to $b$: $u(t - a) - u(t - b)$.
- Relation: $u(t) = \displaystyle\int_{-\infty}^{t}\delta(\tau)\,d\tau$ and $u[n] = \displaystyle\sum_{k=-\infty}^{n}\delta[k]$.

### 1.3.2 Unit Ramp Function

**Continuous-time:**
$$r(t) = t\,u(t) = \begin{cases} t, & t \ge 0 \\ 0, & t < 0 \end{cases}$$

**Discrete-time:**
$$r[n] = n\,u[n]$$

- Slope of $r(t)$ is $1$ (unit slope). A general ramp $A\,r(t)$ has slope $A$.
- $r(t) = \displaystyle\int_{-\infty}^{t} u(\tau)\,d\tau$ and $u(t) = \dfrac{dr(t)}{dt}$.
- $r[n] = \displaystyle\sum_{k=-\infty}^{n-1} u[k]$ and $u[n] = r[n+1] - r[n]$.
- Shifted ramp: $r(t - a) = (t - a)\,u(t - a)$.

![Figure 1.4](./assets/Figure-1.4.png)
> *Figure 1.4: Unit ramp function r(t) and r[n]; delayed ramp r(t − a).*

### 1.3.3 Unit Parabolic Function

**Continuous-time (standard definition):**
$$p(t) = \frac{t^2}{2}\,u(t)$$
(Some textbooks define it as $t^2 u(t)$; the $\tfrac12$ form is chosen so that $p(t) = \int r(t)\,dt$.)

**Discrete-time:**
$$p[n] = \frac{n^2}{2}\,u[n]$$

- Successive derivatives: $\dfrac{dp}{dt} = r(t)$, $\dfrac{d^2p}{dt^2} = u(t)$, $\dfrac{d^3p}{dt^3} = \delta(t)$.

![Figure 1.5](./assets/Figure-1.5.png)
> *Figure 1.5: Unit parabolic function p(t).*

### 1.3.4 Unit Impulse Function

**Continuous-time (Dirac delta):**
$$\delta(t) = 0 \ (t \ne 0), \qquad \int_{-\infty}^{\infty}\delta(t)\,dt = 1$$

It is a "generalised function" – a tall, infinitely narrow pulse of unit area. Can be viewed as the limit of a rectangular pulse of width $\Delta$ and height $1/\Delta$ as $\Delta \to 0$.

**Discrete-time (Kronecker delta / unit sample):**
$$\delta[n] = \begin{cases} 1, & n = 0 \\ 0, & n \ne 0 \end{cases}$$

![Figure 1.6](./assets/Figure-1.6.png)
> *Figure 1.6: Unit impulse δ(t) shown as an arrow of unit strength; δ[n]; and the limiting rectangular pulse of width Δ and height 1/Δ.*

**Important properties (CT)**

| Property | Statement |
|---|---|
| Area | $\int_{-\infty}^{\infty}\delta(t)dt = 1$ |
| Sampling (multiplication) | $x(t)\,\delta(t - t_0) = x(t_0)\,\delta(t - t_0)$ |
| Sifting | $\int_{-\infty}^{\infty} x(t)\,\delta(t - t_0)\,dt = x(t_0)$ |
| Scaling | $\delta(at) = \dfrac{1}{\lvert a\rvert}\delta(t)$ |
| Even | $\delta(-t) = \delta(t)$ |
| Derivative of step | $\delta(t) = \dfrac{du(t)}{dt}$ |
| Integral | $\int_{-\infty}^{t}\delta(\tau)d\tau = u(t)$ |
| Convolution identity | $x(t) * \delta(t) = x(t)$ |
| Unit doublet | $\delta'(t)$ : $\int x(t)\delta'(t - t_0)dt = -x'(t_0)$ |

**Discrete-time properties**
- $x[n]\delta[n - k] = x[k]\delta[n - k]$
- $\displaystyle\sum_{n=-\infty}^{\infty} x[n]\delta[n - k] = x[k]$
- $\delta[n] = u[n] - u[n - 1]$
- Any sequence: $x[n] = \displaystyle\sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k]$ (**basis of convolution sum**)
- $\delta[an] = \delta[n]$ for any integer $a \neq 0$ (no scaling factor in DT).

### 1.3.5 Sinusoidal Signal

**Continuous-time:**
$$x(t) = A\sin(\omega_0 t + \phi) \quad\text{or}\quad A\cos(\omega_0 t + \phi)$$

- $A$ = amplitude, $\omega_0 = 2\pi f_0$ = angular frequency (rad/s), $\phi$ = phase (rad).
- Period $T_0 = \dfrac{2\pi}{\omega_0} = \dfrac{1}{f_0}$. **Always periodic.**
- $\cos(\omega_0 t) = \sin(\omega_0 t + \pi/2)$.

**Discrete-time:**
$$x[n] = A\cos(\Omega_0 n + \phi)$$

- $\Omega_0$ in rad/sample (digital frequency); $\Omega_0 = \omega_0 T_s$.
- **Periodic only if** $\dfrac{\Omega_0}{2\pi} = \dfrac{m}{N}$ is a rational number; fundamental period $N = $ smallest integer such that $N\Omega_0 = 2\pi m$ (with $m, N$ co-prime).
- Frequencies $\Omega_0$ and $\Omega_0 + 2\pi k$ give **identical** sequences (ambiguity/aliasing). Distinct range: $0 \le \Omega_0 < 2\pi$ (or $-\pi \le \Omega_0 < \pi$).

![Figure 1.7](./assets/Figure-1.7.png)
> *Figure 1.7: CT sinusoid with amplitude A, period T0 and phase φ; DT sinusoid cos(πn/6) showing 12-sample period.*

**Euler's identities**
$$\cos\theta = \frac{e^{j\theta} + e^{-j\theta}}{2}, \qquad \sin\theta = \frac{e^{j\theta} - e^{-j\theta}}{2j}$$

### 1.3.6 Real Exponential Signal

**Continuous-time:** $x(t) = A e^{at}$ ($A, a$ real)

| Value of $a$ | Behaviour |
|---|---|
| $a > 0$ | Growing (rising) exponential |
| $a < 0$ | Decaying exponential |
| $a = 0$ | Constant (DC) |

- Time constant of decaying exponential: $\tau = 1/|a|$; signal falls to $36.8\%$ ($e^{-1}$) at $t = \tau$ and is practically zero after $\approx 5\tau$.

**Discrete-time:** $x[n] = A\alpha^{n}$

| Value of $\alpha$ | Behaviour |
|---|---|
| $\alpha > 1$ | Growing, monotonic |
| $0 < \alpha < 1$ | Decaying, monotonic |
| $-1 < \alpha < 0$ | Decaying, alternating sign |
| $\alpha < -1$ | Growing, alternating sign |
| $\alpha = 1$ | Constant |
| $\alpha = -1$ | Alternates $\pm A$ |

Note: $\alpha^n = e^{n\ln\alpha}$ (for $\alpha>0$).

![Figure 1.8](./assets/Figure-1.8.png)
> *Figure 1.8: Growing and decaying real exponentials in CT; the DT cases α > 1, 0 < α < 1, −1 < α < 0, α < −1.*

### 1.3.7 Complex Exponential Signal

**Continuous-time:** $x(t) = Ae^{st}$ with complex $s = \sigma + j\omega_0$:

$$x(t) = Ae^{\sigma t}e^{j\omega_0 t} = Ae^{\sigma t}\left[\cos\omega_0 t + j\sin\omega_0 t\right]$$

- Real part $= Ae^{\sigma t}\cos\omega_0 t$, imaginary part $= Ae^{\sigma t}\sin\omega_0 t$.
- $\sigma = 0$: pure periodic complex exponential $e^{j\omega_0 t}$ (period $2\pi/\omega_0$).
- $\sigma < 0$: **damped** sinusoid (decaying envelope); $\sigma > 0$: growing sinusoid.
- $|e^{j\omega_0 t}| = 1$.

**Discrete-time:** $x[n] = A r^{n}e^{j\Omega_0 n}$ (with $z_0 = re^{j\Omega_0}$, $x[n] = Az_0^{n}$)

- $e^{j\Omega_0 n}$ is periodic **only if** $\Omega_0/2\pi$ is rational (unlike CT).
- Harmonically related DT exponentials $e^{j k (2\pi/N) n}$ are distinct only for $k = 0, 1, \ldots, N-1$.

![Figure 1.9](./assets/Figure-1.9.png)
> *Figure 1.9: Real and imaginary parts of a damped complex exponential e^{(−σ + jω0)t}; rotating phasor in the complex plane.*

### 1.3.8 Rectangular Pulse Function

$$\text{rect}\!\left(\frac{t}{\tau}\right) = \Pi\!\left(\frac{t}{\tau}\right) = \begin{cases} 1, & |t| \le \tau/2 \\ 0, & |t| > \tau/2 \end{cases}$$

- Width $\tau$, height 1, centred at origin; even signal.
- In terms of unit steps: $\Pi(t/\tau) = u\!\left(t + \tfrac{\tau}{2}\right) - u\!\left(t - \tfrac{\tau}{2}\right)$.
- Also called **gate function**; area $= \tau$; energy $= \tau$.
- Discrete version: $x[n] = 1$ for $|n| \le M$, else $0$ (length $2M+1$).

![Figure 1.10](./assets/Figure-1.10.png)
> *Figure 1.10: Rectangular (gate) pulse of width τ centred at the origin.*

### 1.3.9 Triangular Pulse Function

$$\Lambda\!\left(\frac{t}{\tau}\right) = \text{tri}\!\left(\frac{t}{\tau}\right) = \begin{cases} 1 - \dfrac{|t|}{\tau}, & |t| \le \tau \\ 0, & |t| > \tau \end{cases}$$

(Total base width $2\tau$, peak 1 at $t = 0$.) Some books define $\Delta(t/\tau)$ with base $\tau$ (i.e. $1 - 2|t|/\tau$ for $|t| \le \tau/2$) – always check the definition used.

- Even signal; energy $= \tfrac{2\tau}{3}$ (for base-$2\tau$ definition).
- A triangle is the **convolution of two equal rectangular pulses**.

![Figure 1.11](./assets/Figure-1.11.png)
> *Figure 1.11: Triangular pulse of unit height.*

### 1.3.10 Signum Function

$$\text{sgn}(t) = \begin{cases} 1, & t > 0 \\ 0, & t = 0 \\ -1, & t < 0 \end{cases}$$

- $\text{sgn}(t) = 2u(t) - 1$ and $= \dfrac{t}{|t|}$; odd function.
- Derivative: $\dfrac{d}{dt}\text{sgn}(t) = 2\delta(t)$.
- $\text{sgn}(t)$ is the limit of $\dfrac{2}{\pi}\tan^{-1}(at)$ as $a \to \infty$.

![Figure 1.12](./assets/Figure-1.12.png)
> *Figure 1.12: Signum function sgn(t).*

### 1.3.11 Sinc Function

**Normalised sinc (used in communication / DSP):**
$$\text{sinc}(t) = \frac{\sin(\pi t)}{\pi t}, \qquad \text{sinc}(0) = 1$$

**Sampling function (un-normalised):**
$$\text{Sa}(t) = \frac{\sin t}{t}$$

- Even function; zeros at $t = \pm 1, \pm 2, \ldots$ for sinc (at $\pm\pi, \pm 2\pi, \ldots$ for Sa).
- Main lobe width $= 2$ (for sinc), side lobes decay as $1/t$.
- $\int_{-\infty}^{\infty}\text{sinc}(t)\,dt = 1$ ; $\int_{-\infty}^{\infty}\text{sinc}^2(t)\,dt = 1$.
- Fourier transform of sinc is a rectangular pulse (see Chapter 5); basis for ideal reconstruction (Chapter 8).

![Figure 1.13](./assets/Figure-1.13.png)
> *Figure 1.13: Sinc function showing main lobe, side lobes and zero crossings.*

### 1.3.12 Gaussian Function

$$x(t) = e^{-a t^{2}} \quad(a>0), \qquad \text{or}\quad x(t) = \frac{1}{\sqrt{2\pi}\sigma}e^{-t^{2}/(2\sigma^{2})}$$

- Bell-shaped, even, positive, smooth.
- $\int_{-\infty}^{\infty}e^{-\pi t^{2}}dt = 1$ ; in general $\int e^{-at^2}dt = \sqrt{\pi/a}$.
- Its Fourier transform is also a Gaussian (self-reciprocal).
- Used in probability (normal distribution), filter design, pulse shaping.

![Figure 1.14](./assets/Figure-1.14.png)
> *Figure 1.14: Gaussian pulse.*

### Summary table of elementary signals
| Signal | CT | DT |
|---|---|---|
| Step | $u(t)$ | $u[n]$ |
| Ramp | $t\,u(t)$ | $n\,u[n]$ |
| Parabola | $\tfrac{t^2}{2}u(t)$ | $\tfrac{n^2}{2}u[n]$ |
| Impulse | $\delta(t)$ | $\delta[n]$ |
| Sinusoid | $A\cos(\omega_0t+\phi)$ | $A\cos(\Omega_0n+\phi)$ |
| Real exponential | $Ae^{at}$ | $A\alpha^n$ |
| Complex exponential | $Ae^{st}$ | $Az^n$ |

```mermaid
flowchart LR
    P["Unit Parabolic p(t)"] -->|"Differentiate d/dt"| R["Unit Ramp r(t)"]
    R -->|"Differentiate d/dt"| U["Unit Step u(t)"]
    U -->|"Differentiate d/dt"| D["Unit Impulse delta(t)"]
    D -->|"Integrate"| U
    U -->|"Integrate"| R
    R -->|"Integrate"| P
    U -->|"2u(t) - 1"| SGN["Signum sgn(t)"]
    U -->|"u(t + tau/2) - u(t - tau/2)"| RECT["Rectangular Pulse rect(t/tau)"]
    RECT -->|"Convolve with self"| TRI["Triangular Pulse tri(t/tau)"]
```

---

## 1.4 Basic Operations on Signals

Operations are of two kinds: on the **independent variable** (time shifting, reversal, scaling) and on the **dependent variable / amplitude** (scaling, addition, multiplication).

### 1.4.1 Time Shifting
$$y(t) = x(t - t_0), \qquad y[n] = x[n - n_0]$$

- $t_0 > 0$ (or $n_0>0$): **delay** — waveform shifts to the **right** (later).
- $t_0 < 0$: **advance** — waveform shifts to the **left** (earlier).
- Shape and area unchanged; only position changes.

![Figure 1.15](./assets/Figure-1.15.png)
> *Figure 1.15: A signal x(t), its delayed version x(t − 2) and advanced version x(t + 1).*

### 1.4.2 Time Reversal (Folding / Reflection)
$$y(t) = x(-t), \qquad y[n] = x[-n]$$

- The signal is **mirrored about the vertical axis** ($t = 0$).
- Causal signal becomes anti-causal and vice-versa.
- Even signals are unchanged; odd signals change sign.

![Figure 1.16](./assets/Figure-1.16.png)
> *Figure 1.16: A signal x(t) and its time-reversed version x(−t).*

### 1.4.3 Amplitude Scaling
$$y(t) = A\,x(t), \qquad y[n] = A\,x[n]$$

- $|A| > 1$: amplification; $0 < |A| < 1$: attenuation; $A < 0$: inversion plus scaling.
- Time axis unaffected.

### 1.4.4 Time Scaling
$$y(t) = x(at)$$

- $a > 1$: **compression** (signal speeds up, duration shrinks by $1/a$).
- $0 < a < 1$: **expansion** (signal slows down, duration stretches by $1/a$).
- $a < 0$: scaling plus time reversal.
- Every point $t$ of $x$ maps to $t/a$ in $y$.

**Discrete-time scaling**
- **Down-sampling (decimation):** $y[n] = x[Mn]$ — keeps every $M$-th sample (information may be lost).
- **Up-sampling (expansion):** $y[n] = x[n/L]$ if $n$ is a multiple of $L$, else $0$.
- DT scaling by non-integers is not defined directly.

![Figure 1.17](./assets/Figure-1.17.png)
> *Figure 1.17: A signal x(t) with its compressed version x(2t) and expanded version x(t/2).*

### Combined operations: $x(at + b)$
Two equivalent procedures:

**Method A (shift first, then scale):**
1. Shift: $v(t) = x(t + b)$
2. Scale: $y(t) = v(at) = x(at + b)$

**Method B (scale first, then shift) – careful:**
1. Scale: $w(t) = x(at)$
2. Shift **by $b/a$**: $y(t) = w(t + b/a) = x(at + b)$

![Figure 1.18](./assets/Figure-1.18.png)
> *Figure 1.18: Step-by-step construction of x(−2t + 3) from x(t).*

### 1.4.5 Signal Addition
$$z(t) = x(t) + y(t), \qquad z[n] = x[n] + y[n]$$
- Add amplitudes **point by point** at every instant.
- Sum of two periodic signals is periodic only if the ratio of their periods is rational.

### 1.4.6 Signal Multiplication
$$z(t) = x(t)\,y(t), \qquad z[n] = x[n]\,y[n]$$
- Multiply amplitudes point by point.
- Used in **modulation** ($m(t)\cos\omega_ct$), **windowing**, and gating ($x(t)\,[u(t)-u(t-T)]$).

![Figure 1.19](./assets/Figure-1.19.png)
> *Figure 1.19: Addition and multiplication of two signals (e.g. sine + ramp, and sine × rectangular pulse).*

*Other related amplitude operations:* differentiation $y(t)=dx/dt$, integration $y(t)=\int_{-\infty}^{t}x(\tau)d\tau$; DT analogues are the **first difference** $y[n]=x[n]-x[n-1]$ and the **accumulator** $y[n]=\sum_{k=-\infty}^{n}x[k]$.

---

## 1.5 Classification of Signals

```mermaid
flowchart TD
    S["Signal x(t) or x[n]"] --> P{"Predictable by formula?"}
    P -->|"Yes"| DET["Deterministic Signal"]
    P -->|"No (statistical)"| RND["Random Signal"]
    DET --> PER{"Repeats every T0 or N0?"}
    PER -->|"Yes"| PS["Periodic Signal (Power Signal)"]
    PER -->|"No"| NPS["Non-periodic Signal"]
    NPS --> EP{"Total Energy E finite?"}
    EP -->|"0 < E < inf"| ES["Energy Signal (P = 0)"]
    EP -->|"E = inf, 0 < P < inf"| PWS["Power Signal"]
    EP -->|"E = inf, P = inf"| NEI["Neither Energy nor Power"]
    DET --> CAU["Time Support: Causal / Anti-causal / Non-causal"]
    DET --> SYM["Symmetry: Even / Odd / Decomposed xe + xo"]
```

### 1.5.1 Deterministic and Random Signals

| | Deterministic | Random (stochastic) |
|---|---|---|
| Value at any time | Exactly known / given by formula | Not predictable; only statistics known |
| Description | Mathematical expression, graph or table | Probability distribution, mean, variance, autocorrelation |
| Examples | $\sin t$, step, ramp | Noise, speech, ECG, stock price |
| Analysis | Fourier / Laplace methods | Statistical methods, PSD |

### 1.5.2 Periodic and Non-periodic Signals

**CT periodic:** $x(t) = x(t + T_0)$ for all $t$. **Fundamental period** $T_0$ = smallest positive $T$. Fundamental frequency $f_0 = 1/T_0$.

**DT periodic:** $x[n] = x[n + N]$ for all $n$, $N$ a positive integer; smallest $N = N_0$.

**Key facts**
- Periodic signals extend from $-\infty$ to $+\infty$. Any signal that exists only for $t \ge 0$ is non-periodic.
- Constant $x(t)=c$ is periodic with **undefined (arbitrary) fundamental period**.
- Periods of common signals: $A\sin(\omega_0t)$: $2\pi/\omega_0$; $|\sin t|$: $\pi$; $\sin^2t$: $\pi$; $\cos(\omega_0 t)\cdot$const: same.
- **Sum of two periodic signals** $x_1(t)$ (period $T_1$) and $x_2(t)$ (period $T_2$) is periodic **iff** $T_1/T_2$ is a **rational number** $= m/n$. Then $T_0 = \text{LCM}(T_1, T_2)$ $= nT_1 = mT_2$.
- For DT: $\cos(\Omega_0n)$ is periodic iff $\Omega_0/2\pi$ is rational.
- Sum of DT periodic signals with periods $N_1, N_2$ is **always** periodic with $N = \text{LCM}(N_1,N_2)$.
- Product of periodic signals: period $=$ LCM as well (if ratio rational).

![Figure 1.20](./assets/Figure-1.20.png)
> *Figure 1.20: A periodic CT waveform with its fundamental period T0 marked, and a non-periodic signal for comparison.*

### 1.5.3 Energy and Power Signals

**Continuous-time**
$$E = \int_{-\infty}^{\infty}|x(t)|^{2}dt, \qquad P = \lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}|x(t)|^{2}dt$$

**Discrete-time**
$$E = \sum_{n=-\infty}^{\infty}|x[n]|^{2}, \qquad P = \lim_{N\to\infty}\frac{1}{2N+1}\sum_{n=-N}^{N}|x[n]|^{2}$$

**Periodic signal power (over one period):**
$$P = \frac{1}{T_0}\int_{T_0}|x(t)|^{2}dt, \qquad P = \frac{1}{N_0}\sum_{n=0}^{N_0-1}|x[n]|^{2}$$

**Classification**

| Type | Condition |
|---|---|
| **Energy signal** | $0 < E < \infty$ (and therefore $P = 0$) |
| **Power signal** | $0 < P < \infty$ (and therefore $E = \infty$) |
| **Neither** | $E = \infty$ and $P = \infty$ (e.g. ramp, $e^{t}$) |

**Rules of thumb**
- Non-periodic, finite-duration, bounded signals → **energy signals**.
- All periodic signals (bounded) → **power signals**.
- A signal cannot be both an energy and a power signal.
- Growing exponentials, ramps, parabolas → neither.
- RMS value $= \sqrt{P}$.

**Energy of a sum:** if $x$ and $y$ are orthogonal (Chapter 3), $E_{x+y} = E_x + E_y$.

### 1.5.4 Causal and Non-causal Signals

| Class | Definition | Example |
|---|---|---|
| **Causal** (right-sided) | $x(t) = 0$ for $t < 0$ | $u(t)$, $e^{-t}u(t)$ |
| **Anti-causal** (left-sided) | $x(t) = 0$ for $t > 0$ | $u(-t)$ |
| **Non-causal** (two-sided) | Non-zero for both $t<0$ and $t>0$ | $\cos t$, $e^{-|t|}$ |

- DT: causal if $x[n] = 0$ for $n < 0$.
- Making a signal causal: multiply by $u(t)$.
- Strictly, "non-causal" often includes anti-causal.

![Figure 1.21](./assets/Figure-1.21.png)
> *Figure 1.21: Examples of causal, anti-causal and non-causal signals.*

### 1.5.5 Even and Odd Signals

**Definitions**

| | CT | DT |
|---|---|---|
| Even (symmetric) | $x(t) = x(-t)$ | $x[n] = x[-n]$ |
| Odd (anti-symmetric) | $x(t) = -x(-t)$ | $x[n] = -x[-n]$ |

- Even: symmetric about the vertical axis (e.g. $\cos t$, $t^2$, rect, triangle, $\delta(t)$, sinc).
- Odd: symmetric about origin (e.g. $\sin t$, $t$, $t^3$, sgn$(t)$, $\delta'(t)$). An odd signal must satisfy $x(0) = 0$.

**Decomposition:** every signal is the sum of an even part and an odd part:
$$x(t) = x_e(t) + x_o(t), \quad x_e(t) = \frac{x(t) + x(-t)}{2}, \quad x_o(t) = \frac{x(t) - x(-t)}{2}$$

**Algebra of even/odd signals**

| Operation | Result |
|---|---|
| even $\pm$ even | even |
| odd $\pm$ odd | odd |
| even $\pm$ odd | neither |
| even $\times$ even | even |
| odd $\times$ odd | even |
| even $\times$ odd | odd |
| derivative of even | odd |
| derivative of odd | even |

**Integral properties**
- Even: $\int_{-a}^{a}x(t)dt = 2\int_{0}^{a}x(t)dt$.
- Odd: $\int_{-a}^{a}x(t)dt = 0$.

**Conjugate symmetry (complex signals):** conjugate-symmetric $x(t) = x^{*}(-t)$ (real part even, imaginary part odd); conjugate-antisymmetric $x(t) = -x^{*}(-t)$.

![Figure 1.22](./assets/Figure-1.22.png)
> *Figure 1.22: A signal x(t) decomposed into its even part xe(t) and odd part xo(t).*

---

### Quick revision checklist for Chapter 1
- [ ] Know definitions and sketches of all 12 elementary signals
- [ ] Impulse properties (sifting, scaling, derivative of step)
- [ ] Procedure for $x(at+b)$
- [ ] Test for periodicity and LCM rule
- [ ] Energy vs power classification and formulas
- [ ] Even–odd decomposition

---

[[EC-Concepts|← Syllabus]] | ← Start | [[02-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]
