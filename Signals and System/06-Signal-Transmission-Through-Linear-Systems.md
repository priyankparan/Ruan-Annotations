---
subject: "Signals and Systems"
topic: 6
status: figures-pending
tags:
  - ec
  - signals-and-systems
---

[[EC-Concepts|← Syllabus]] | [[05-Fourier-Transforms|← Previous]] | [[07-Convolution-and-Correlation|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 6: Signal Transmission through Linear Systems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root(("Chapter 6 - Signal Transmission"))
    "LTI Systems"
      "Linearity and Time-Invariance"
      "Impulse Response h(t) and h[n]"
      "Convolution Integral and Sum"
      "Unit Step Response s(t)"
    "System Properties"
      "Commutative, Distributive, Associative"
      "Memoryless vs Memory"
      "Causality - h(t) = 0 for t less than 0"
      "BIBO Stability - Absolutely Integrable"
      "Invertibility"
    "Frequency Domain"
      "Eigenfunctions and H(s), H(w)"
      "Magnitude and Phase Response"
      "Poles and Zeros"
    "Transmission and Filtering"
      "Distortionless Transmission"
      "Phase Delay and Group Delay"
      "Signal vs System Bandwidth"
      "Ideal Filters - Non-Causal"
      "Paley-Wiener Criterion"
      "Rise Time and Bandwidth Trade-off"
```

## 6.1 Introduction

In the preceding chapters we focused on representing and analysing **signals** in the time domain (via elementary functions) and in the frequency domain (via Fourier series and the Fourier transform). In real engineering applications—such as audio amplifiers, wireless communication channels, biomedical instrumentation, and control loops—signals do not exist in isolation; they are **transmitted through physical systems**.

When an input signal $x(t)$ passes through a system, the system reshapes it into an output signal $y(t)$:
- Sometimes we want the system to **preserve** the waveform shape as faithfully as possible (e.g., an audio amplifier or a coaxial cable).
- Other times we want the system to **selectively modify** the signal (e.g., a low-pass filter removing high-frequency sensor noise, or a band-pass filter tuning to a single radio station).

This chapter builds the complete mathematical and physical framework for understanding how **Linear Time-Invariant (LTI)** systems transmit, distort, and filter signals—bridging time-domain impulse/step responses with frequency-domain transfer functions, bandwidth, causality, and transient speed.

---

## 6.2 Systems

### Definition of a System
A **system** is any physical device, circuit, process, or mathematical operator $\mathcal{T}$ that maps an **input signal (excitation)** $x(t)$ to an **output signal (response)** $y(t)$:

$$y(t) = \mathcal{T}\{x(t)\} \qquad \text{(continuous-time)}$$
$$y[n] = \mathcal{T}\{x[n]\} \qquad \text{(discrete-time)}$$

![Figure 6.1](./assets/Figure-6.1.png)
> *Figure 6.1: Black-box representation of a continuous-time system $\mathcal{T}$ transforming input $x(t)$ into output $y(t)$, and a discrete-time system transforming $x[n]$ into $y[n]$.*

### Linearity and Time-Invariance (LTI)
Two properties make system analysis mathematically tractable and physically ubiquitous:

1. **Linearity (Superposition):** A system is linear if it satisfies both **additivity** and **homogeneity (scaling)**. For any inputs $x_1(t), x_2(t)$ and any scalars $a_1, a_2 \in \mathbb{C}$:
   $$\mathcal{T}\{a_1 x_1(t) + a_2 x_2(t)\} = a_1 \mathcal{T}\{x_1(t)\} + a_2 \mathcal{T}\{x_2(t)\} = a_1 y_1(t) + a_2 y_2(t)$$

2. **Time-Invariance (Shift-Invariance):** A system is time-invariant if a time shift in the input produces an identical time shift in the output. If $y(t) = \mathcal{T}\{x(t)\}$, then for any $t_0 \in \mathbb{R}$:
   $$\mathcal{T}\{x(t - t_0)\} = y(t - t_0)$$
   (In discrete time: $\mathcal{T}\{x[n - n_0]\} = y[n - n_0]$ for any $n_0 \in \mathbb{Z}$.)

A system that is **both linear and time-invariant** is called an **LTI system**.

---

### Impulse Response and Derivation of the LTI Convolution Integral & Sum

The most important consequence of linearity and time-invariance is that an LTI system is **completely characterized** by its response to a single elementary input: the **unit impulse**.

Let $h(t)$ denote the **impulse response** of a continuous-time LTI system (and $h[n]$ for discrete-time):
$$h(t) = \mathcal{T}\{\delta(t)\}, \qquad h[n] = \mathcal{T}\{\delta[n]\}$$

#### Derivation 1: Discrete-Time Convolution Sum
Any discrete-time signal $x[n]$ can be written as a weighted sum of shifted unit impulses using the sifting property:
$$x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k]$$

Apply the system operator $\mathcal{T}\{\cdot\}$ to both sides:
$$y[n] = \mathcal{T}\{x[n]\} = \mathcal{T}\left\{\sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k]\right\}$$

1. **By Linearity** (treating $x[k]$ as scalar weights and $\delta[n-k]$ as basis signals):
   $$y[n] = \sum_{k=-\infty}^{\infty} x[k]\,\mathcal{T}\{\delta[n - k]\}$$

2. **By Time-Invariance** (since $\mathcal{T}\{\delta[n]\} = h[n]$, shifting the input by $k$ shifts the output by $k$, so $\mathcal{T}\{\delta[n - k]\} = h[n - k]$):
   $$y[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k] = x[n] * h[n]$$

This is the **discrete-time convolution sum**.

#### Derivation 2: Continuous-Time Convolution Integral
Any continuous-time signal $x(t)$ can be expressed via the sifting property of the Dirac delta $\delta(t)$ as a continuous superposition (integral) of weighted, shifted impulses:
$$x(t) = \int_{-\infty}^{\infty} x(\tau)\,\delta(t - \tau)\,d\tau$$

*(Intuitively, we can approximate $x(t)$ as a staircase of narrow rectangular pulses of width $\Delta\tau$ and height $x(k\Delta\tau)$; in the limit $\Delta\tau \to 0$, the sum becomes the integral above.)*

Apply the system operator $\mathcal{T}\{\cdot\}$:
$$y(t) = \mathcal{T}\{x(t)\} = \mathcal{T}\left\{\int_{-\infty}^{\infty} x(\tau)\,\delta(t - \tau)\,d\tau\right\}$$

1. **By Linearity** (assuming the integral converges and $\mathcal{T}$ commutes with integration):
   $$y(t) = \int_{-\infty}^{\infty} x(\tau)\,\mathcal{T}\{\delta(t - \tau)\}\,d\tau$$

2. **By Time-Invariance** (since $\mathcal{T}\{\delta(t)\} = h(t)$, we have $\mathcal{T}\{\delta(t - \tau)\} = h(t - \tau)$):
   $$y(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau = x(t) * h(t)$$

This is the **continuous-time convolution integral**.

> [!important] Key Fact
> Knowing *only* $h(t)$ (or $h[n]$) allows us to compute the output $y(t)$ (or $y[n]$) for **any** input $x(t)$ (or $x[n]$) without ever needing to look inside the system's internal differential equations or circuit schematic.

---

## 6.3 Properties of Linear Time Invariant Systems

Because every LTI system operates via convolution ($y = x * h$), all algebraic and physical properties of LTI systems translate directly into properties of convolution and conditions on the impulse response $h(t)$ or $h[n]$.

### 6.3.1 The Commutative Property

Convolution is **commutative**: the order of the input signal and the impulse response does not matter:
$$x(t) * h(t) = h(t) * x(t) \qquad \text{and} \qquad x[n] * h[n] = h[n] * x[n]$$

**Proof (Continuous-Time):**
Start from the definition:
$$x(t) * h(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau$$
Perform the change of variables $u = t - \tau$, so $\tau = t - u$ and $d\tau = -du$. As $\tau: -\infty \to +\infty$, $u: +\infty \to -\infty$:
$$x(t) * h(t) = \int_{+\infty}^{-\infty} x(t - u)\,h(u)\,(-du) = \int_{-\infty}^{\infty} h(u)\,x(t - u)\,du = h(t) * x(t)$$

**Proof (Discrete-Time):**
Let $m = n - k$, so $k = n - m$. As $k$ runs from $-\infty$ to $+\infty$, $m$ also runs over all integers:
$$x[n] * h[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k] = \sum_{m=-\infty}^{\infty} h[m]\,x[n - m] = h[n] * x[n]$$

**System Interpretation:** An LTI system with impulse response $h(t)$ driven by input $x(t)$ produces the exact same output as an LTI system with impulse response $x(t)$ driven by input $h(t)$.

![Figure 6.2](./assets/Figure-6.2.png)
> *Figure 6.2: Commutative property of LTI systems: swapping the input $x(t)$ and impulse response $h(t)$ yields the identical output $y(t)$.*

---

### 6.3.2 The Distributive Property

Convolution **distributes over addition**:
$$x(t) * \big(h_1(t) + h_2(t)\big) = x(t) * h_1(t) + x(t) * h_2(t)$$
$$x[n] * \big(h_1[n] + h_2[n]\big) = x[n] * h_1[n] + x[n] * h_2[n]$$

**Proof (Continuous-Time):**
$$\begin{aligned}
x(t) * \big(h_1(t) + h_2(t)\big) &= \int_{-\infty}^{\infty} x(\tau)\,\big[h_1(t - \tau) + h_2(t - \tau)\big]\,d\tau \\
&= \int_{-\infty}^{\infty} x(\tau)\,h_1(t - \tau)\,d\tau + \int_{-\infty}^{\infty} x(\tau)\,h_2(t - \tau)\,d\tau \\
&= x(t) * h_1(t) + x(t) * h_2(t)
\end{aligned}$$
*(The discrete-time proof follows identically by splitting the summation.)*

**System Interpretation (Parallel Interconnection):** Two LTI systems with impulse responses $h_1(t)$ and $h_2(t)$ connected in **parallel** (receiving the same input $x(t)$ and having their outputs summed) are equivalent to a single LTI system whose impulse response is the sum:
$$h_{\text{eq}}(t) = h_1(t) + h_2(t)$$

![Figure 6.3](./assets/Figure-6.3.png)
> *Figure 6.3: Distributive property: two LTI systems $h_1(t)$ and $h_2(t)$ in parallel simplify to a single LTI system $h_{\text{eq}}(t) = h_1(t) + h_2(t)$.*

---

### 6.3.3 The Associative Property

Convolution is **associative**:
$$\big(x(t) * h_1(t)\big) * h_2(t) = x(t) * \big(h_1(t) * h_2(t)\big)$$
$$\big(x[n] * h_1[n]\big) * h_2[n] = x[n] * \big(h_1[n] * h_2[n]\big)$$

**Proof (Continuous-Time):**
Let $w(t) = x(t) * h_1(t) = \int_{-\infty}^{\infty} x(\tau)\,h_1(t - \tau)\,d\tau$. Then:
$$\begin{aligned}
\big(x(t) * h_1(t)\big) * h_2(t) &= \int_{-\infty}^{\infty} w(\sigma)\,h_2(t - \sigma)\,d\sigma \\
&= \int_{-\infty}^{\infty} \left[\int_{-\infty}^{\infty} x(\tau)\,h_1(\sigma - \tau)\,d\tau\right] h_2(t - \sigma)\,d\sigma
\end{aligned}$$
Interchanging the order of integration (assuming absolute integrability) and substituting $u = \sigma - \tau$ ($\sigma = \tau + u$, $d\sigma = du$):
$$\begin{aligned}
&= \int_{-\infty}^{\infty} x(\tau) \left[\int_{-\infty}^{\infty} h_1(u)\,h_2(t - \tau - u)\,du\right] d\tau \\
&= \int_{-\infty}^{\infty} x(\tau)\,\big(h_1 * h_2\big)(t - \tau)\,d\tau = x(t) * \big(h_1(t) * h_2(t)\big)
\end{aligned}$$

**System Interpretation (Cascade / Series Interconnection):**
1. Two LTI systems in **cascade** ($h_1$ followed by $h_2$) are equivalent to a single LTI system with impulse response:
   $$h_{\text{eq}}(t) = h_1(t) * h_2(t)$$
2. Combining **associativity and commutativity**, the order of cascaded LTI systems can be interchanged without changing the overall input-output behavior:
   $$h_1(t) * h_2(t) = h_2(t) * h_1(t)$$
   *(Note: This holds only for LTI systems! Non-linear or time-varying systems generally do **not** commute in cascade.)*

![Figure 6.4](./assets/Figure-6.4.png)
> *Figure 6.4: Associative and commutative properties for cascaded LTI systems: $h_1$ followed by $h_2$ is equivalent to $h_2$ followed by $h_1$, and both equal a single system $h_{\text{eq}} = h_1 * h_2$.*

---

### 6.3.4 Systems with and without Memory

A system is **memoryless (static)** if its output at any time $t$ depends *only* on the input at that exact same instant $t$ (and not on past or future values of the input). Otherwise, it is a **system with memory (dynamic)**.

**Condition on the Impulse Response:**
- **Continuous-time:** An LTI system is memoryless if and only if
  $$h(t) = c\,\delta(t)$$
  for some constant $c \in \mathbb{C}$.
  *Proof:* In $y(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t-\tau)\,d\tau$, for $y(t)$ to depend only on $x(t)$ (i.e. $\tau = t$), we must have $h(t - \tau) = 0$ whenever $t - \tau \neq 0$, meaning $h(\lambda) = 0$ for all $\lambda \neq 0$. The only distribution supported solely at $\lambda = 0$ that produces a finite non-trivial output is $h(t) = c\,\delta(t)$, which gives $y(t) = c\,x(t)$.
- **Discrete-time:** An LTI system is memoryless if and only if
  $$h[n] = c\,\delta[n]$$
  which gives $y[n] = c\,x[n]$.

**Examples:**
- **Memoryless:** Ideal resistor $v(t) = R\,i(t)$ ($h(t) = R\,\delta(t)$), ideal amplifier $y(t) = A\,x(t)$.
- **With memory:** Capacitor $v(t) = \frac{1}{C}\int_{-\infty}^t i(\tau)\,d\tau$ ($h(t) = \frac{1}{C}u(t)$), delay line $y(t) = x(t - t_0)$ ($h(t) = \delta(t - t_0)$), moving-average filter $y[n] = \frac{1}{2}(x[n] + x[n-1])$.

---

### 6.3.5 Causality

A system is **causal (non-anticipative)** if the output at any time $t_0$ depends *only* on the input for $t \le t_0$ (present and past inputs), and never on future inputs ($t > t_0$).

**Condition on the Impulse Response:**
- **Continuous-time:** An LTI system is causal if and only if
  $$h(t) = 0 \quad \text{for all } t < 0$$
- **Discrete-time:** An LTI system is causal if and only if
  $$h[n] = 0 \quad \text{for all } n < 0$$

**Proof (Continuous-Time):**
Write the convolution integral using the commutative form:
$$y(t) = \int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau = \underbrace{\int_{-\infty}^{0^-} h(\tau)\,x(t - \tau)\,d\tau}_{\text{depends on } x(t-\tau) \text{ for } \tau < 0 \implies t-\tau > t \text{ (future!)}} + \underbrace{\int_{0^-}^{\infty} h(\tau)\,x(t - \tau)\,d\tau}_{\text{depends on } x(t-\tau) \text{ for } \tau \ge 0 \implies t-\tau \le t \text{ (present/past)}}$$
For $y(t)$ to be completely independent of future values of $x$ for *all* possible inputs $x$, the first integral must vanish identically, which requires:
$$h(\tau) = 0 \quad \text{for all } \tau < 0$$
When this holds, the convolution integral simplifies to:
$$y(t) = \int_{0^-}^{\infty} h(\tau)\,x(t - \tau)\,d\tau = \int_{-\infty}^{t} x(\tau)\,h(t - \tau)\,d\tau$$

> [!important] Key Fact
> All **real-time** physical systems operating in time are causal—they cannot respond to an impulse before the impulse arrives! Non-causal systems can still be implemented **offline** on pre-recorded signals (e.g., stored audio, images, or seismic data) where "future" samples are already in memory.

![Figure 6.5](./assets/Figure-6.5.png)
> *Figure 6.5: Impulse response of a causal LTI system ($h(t) = 0$ for $t < 0$) versus a non-causal LTI system ($h(t) \neq 0$ for $t < 0$).*

---

### 6.3.6 Stability

A system is **BIBO (Bounded-Input, Bounded-Output) stable** if *every* bounded input produces a bounded output. Formally:
$$|x(t)| \le M_x < \infty \;\;\forall t \implies |y(t)| \le M_y < \infty \;\;\forall t$$

**Necessary and Sufficient Condition on the Impulse Response:**
- **Continuous-time:** An LTI system is BIBO stable **if and only if** its impulse response is **absolutely integrable**:
  $$\int_{-\infty}^{\infty} |h(\tau)|\,d\tau < \infty$$
- **Discrete-time:** An LTI system is BIBO stable **if and only if** its impulse response is **absolutely summable**:
  $$\sum_{k=-\infty}^{\infty} |h[k]| < \infty$$

**Complete Proof (Continuous-Time):**
1. **Sufficiency ($\Leftarrow$):** Suppose $\int_{-\infty}^{\infty} |h(\tau)|\,d\tau = S < \infty$, and let $|x(t)| \le M_x < \infty$ for all $t$. Then:
   $$|y(t)| = \left|\int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau\right| \le \int_{-\infty}^{\infty} |h(\tau)|\,|x(t - \tau)|\,d\tau \le M_x \int_{-\infty}^{\infty} |h(\tau)|\,d\tau = M_x S < \infty$$
   Thus $y(t)$ is bounded by $M_y = M_x S$.

2. **Necessity ($\Rightarrow$):** We prove the contrapositive: if $\int_{-\infty}^{\infty} |h(\tau)|\,d\tau = \infty$, we can construct a bounded input that produces an unbounded output. Choose the input at $t = 0$ (or shifted) as:
   $$x(-\tau) = \begin{cases} \dfrac{h^*(\tau)}{|h(\tau)|}, & h(\tau) \neq 0 \\ 0, & h(\tau) = 0 \end{cases}$$
   (For real $h(\tau)$, this is simply $x(-\tau) = \operatorname{sgn}(h(\tau))$.) Clearly $|x(t)| \le 1 < \infty$ for all $t$, so $x(t)$ is bounded. However, the output at $t = 0$ is:
   $$y(0) = \int_{-\infty}^{\infty} h(\tau)\,x(-\tau)\,d\tau = \int_{-\infty}^{\infty} \frac{|h(\tau)|^2}{|h(\tau)|}\,d\tau = \int_{-\infty}^{\infty} |h(\tau)|\,d\tau = \infty$$
   Thus the output blows up at $t = 0$, so the system is **not** BIBO stable. $\blacksquare$

**Example:**
- Ideal integrator $h(t) = u(t)$: $\int_{-\infty}^{\infty} |u(\tau)|\,d\tau = \int_0^{\infty} 1\,d\tau = \infty$ $\implies$ **Unstable** (a bounded constant input $x(t) = u(t)$ yields $y(t) = t\,u(t) \to \infty$).
- RC low-pass filter $h(t) = \frac{1}{RC}e^{-t/(RC)}u(t)$: $\int_0^{\infty} \frac{1}{RC}e^{-\tau/(RC)}d\tau = 1 < \infty$ $\implies$ **BIBO Stable**.

---

### 6.3.7 Invertibility

A system $\mathcal{T}$ is **invertible** if distinct inputs always produce distinct outputs—meaning there exists an **inverse system** $\mathcal{T}^{-1}$ such that cascading $\mathcal{T}$ with $\mathcal{T}^{-1}$ recovers the original input exactly:
$$\mathcal{T}^{-1}\{\mathcal{T}\{x(t)\}\} = x(t)$$

**Condition on the Impulse Response:**
For an LTI system with impulse response $h(t)$, its LTI inverse system has impulse response $h_{\text{inv}}(t)$ satisfying:
$$h(t) * h_{\text{inv}}(t) = \delta(t) \qquad \text{or in DT:} \qquad h[n] * h_{\text{inv}}[n] = \delta[n]$$
In the frequency domain (using the convolution property of the Fourier/Laplace transform):
$$H(\omega)\,H_{\text{inv}}(\omega) = 1 \implies H_{\text{inv}}(\omega) = \frac{1}{H(\omega)}$$

> [!important] Key Fact
> If $H(\omega) = 0$ at any frequency $\omega_0$ (for example, an ideal low-pass filter that completely zeros out high frequencies), then $H_{\text{inv}}(\omega_0)$ would require division by zero—so **frequency-selective filters that completely eliminate a band are non-invertible** (information in the stopband is permanently lost).

**Examples:**
- **Time delay:** $y(t) = x(t - t_0)$, $h(t) = \delta(t - t_0)$. Inverse is time advance $h_{\text{inv}}(t) = \delta(t + t_0)$, since $\delta(t - t_0) * \delta(t + t_0) = \delta(t)$.
- **Accumulator (DT):** $y[n] = \sum_{k=-\infty}^n x[k]$, $h[n] = u[n]$. Inverse is first-difference $h_{\text{inv}}[n] = \delta[n] - \delta[n-1]$, because $u[n] * (\delta[n] - \delta[n-1]) = u[n] - u[n-1] = \delta[n]$.
- **Squaring system:** $y(t) = x^2(t)$ is **not invertible** (both $+x(t)$ and $-x(t)$ give the same output).

---

### 6.3.8 The Unit Step Response

The **unit step response**, denoted $s(t)$ (or $s[n]$ in discrete time), is the output of an LTI system when the input is the unit step function $u(t)$ (or $u[n]$):
$$s(t) = \mathcal{T}\{u(t)\} = u(t) * h(t), \qquad s[n] = \mathcal{T}\{u[n]\} = u[n] * h[n]$$

#### Step-by-Step Derivation of $s(t)$ and $h(t)$ Relationship (CT)
Using the commutative property of convolution ($u(t) * h(t) = h(t) * u(t)$):
$$s(t) = \int_{-\infty}^{\infty} h(\tau)\,u(t - \tau)\,d\tau$$
Recall the definition of the shifted unit step $u(t - \tau)$:
$$u(t - \tau) = \begin{cases} 1, & t - \tau > 0 \iff \tau < t \\ 0, & t - \tau < 0 \iff \tau > t \end{cases}$$
Therefore, the upper limit of integration truncates at $\tau = t$:
$$s(t) = \int_{-\infty}^{t} h(\tau)\,d\tau$$

Differentiating both sides with respect to $t$ (by the Fundamental Theorem of Calculus):
$$h(t) = \frac{d s(t)}{dt}$$

*(Alternatively, since $\delta(t) = \frac{du(t)}{dt}$ and an LTI system commutes with differentiation, $\mathcal{T}\{\delta(t)\} = \frac{d}{dt}\mathcal{T}\{u(t)\} = \frac{ds(t)}{dt}$.)*

#### Discrete-Time Counterpart
$$s[n] = \sum_{k=-\infty}^{\infty} h[k]\,u[n - k] = \sum_{k=-\infty}^{n} h[k]$$
Taking the first difference recovers the impulse response:
$$h[n] = s[n] - s[n - 1]$$

**Why is $s(t)$ so useful?**
In a lab, generating a true Dirac impulse $\delta(t)$ (infinite height, zero width) is impossible, whereas generating a unit step $u(t)$ (flipping a switch from $0\text{ V}$ to $1\text{ V}$) is trivial. Engineers measure $s(t)$ on an oscilloscope and differentiate it to obtain $h(t)$.

![Figure 6.6](./assets/Figure-6.6.png)
> *Figure 6.6: Impulse response $h(t) = 3e^{-2t}u(t)$ and its corresponding unit step response $s(t) = \frac{3}{2}(1 - e^{-2t})u(t)$, illustrating that $s(t)$ is the running integral of $h(t)$.*

---

### Summary Table: LTI System Properties in Time and Frequency Domains

| Property | Continuous-Time Condition on $h(t)$ | Discrete-Time Condition on $h[n]$ |
|---|---|---|
| **Memoryless** | $h(t) = c\,\delta(t)$ | $h[n] = c\,\delta[n]$ |
| **Causal** | $h(t) = 0,\; t < 0$ | $h[n] = 0,\; n < 0$ |
| **BIBO Stable** | $\int_{-\infty}^{\infty} |h(\tau)|\,d\tau < \infty$ | $\sum_{k=-\infty}^{\infty} |h[k]| < \infty$ |
| **Invertible** | $\exists h_{\text{inv}}(t): h(t) * h_{\text{inv}}(t) = \delta(t)$ | $\exists h_{\text{inv}}[n]: h[n] * h_{\text{inv}}[n] = \delta[n]$ |
| **Step Response** | $s(t) = \int_{-\infty}^{t} h(\tau)\,d\tau,\;\; h(t) = \frac{ds}{dt}$ | $s[n] = \sum_{k=-\infty}^{n} h[k],\;\; h[n] = s[n] - s[n-1]$ |

---

## 6.4 Transfer Function of an LTI System

While convolution completely solves LTI systems in the time domain, evaluating integrals can be tedious and obscures how a system treats different frequencies. Transforming to the **frequency domain ($j\omega$)** or **complex frequency domain ($s$)** turns convolution into simple multiplication.

### 1. Derivation via Eigenfunctions ($e^{j\omega t}$ and $e^{st}$)
Consider feeding a complex exponential $x(t) = e^{st}$ (where $s = \sigma + j\omega \in \mathbb{C}$) into an LTI system with impulse response $h(t)$:
$$y(t) = \int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau = \int_{-\infty}^{\infty} h(\tau)\,e^{s(t - \tau)}\,d\tau = e^{st} \int_{-\infty}^{\infty} h(\tau)\,e^{-s\tau}\,d\tau$$

Define the **Laplace-domain Transfer Function** $H(s)$ as:
$$H(s) \triangleq \int_{-\infty}^{\infty} h(\tau)\,e^{-s\tau}\,d\tau$$
(valid for all $s$ in the **Region of Convergence (ROC)** where the integral converges). Then:
$$y(t) = H(s)\,e^{st}$$

Thus, **$e^{st}$ is an eigenfunction** of every LTI system, and **$H(s)$ is the corresponding eigenvalue**: the output is the exact same complex exponential multiplied by a complex constant $H(s)$!

Setting $s = j\omega$ (provided the $j\omega$-axis lies inside the ROC, which is guaranteed for any BIBO-stable system) gives the **Frequency Response** (or Fourier-domain Transfer Function) $H(\omega)$:
$$H(\omega) = H(j\omega) = \int_{-\infty}^{\infty} h(t)\,e^{-j\omega t}\,dt = \mathcal{F}\{h(t)\}$$
For a sinusoidal/complex-exponential input $x(t) = e^{j\omega t}$, the output is:
$$y(t) = H(\omega)\,e^{j\omega t} = |H(\omega)|\,e^{j(\omega t + \theta(\omega))}$$

### 2. Derivation via Fourier & Laplace Transforms (General Inputs)
By the **Time-Convolution Theorem** of the Fourier Transform:
$$y(t) = x(t) * h(t) \;\xleftrightarrow{\;\mathcal{F}\;}\; Y(\omega) = H(\omega)\,X(\omega) \implies H(\omega) = \frac{Y(\omega)}{X(\omega)}$$
And in the Laplace domain (assuming zero initial conditions):
$$Y(s) = H(s)\,X(s) \implies H(s) = \frac{Y(s)}{X(s)}$$

*(In discrete time, the exact analogues are the DTFT frequency response $H(e^{j\omega}) = \sum_{n=-\infty}^{\infty} h[n]e^{-j\omega n}$ and the z-transform transfer function $H(z) = \sum_{n=-\infty}^{\infty} h[n]z^{-n}$.)*

### 3. Magnitude and Phase Responses
Since $H(\omega)$ is in general a **complex** function of $\omega$, it is expressed in polar form:
$$H(\omega) = |H(\omega)|\,e^{j\theta(\omega)}$$
- **Magnitude Response:** $|H(\omega)|$ — gives the **gain** (amplification or attenuation) applied to frequency $\omega$. For real $h(t)$, $|H(-\omega)| = |H(\omega)|$ (**even** symmetry).
- **Phase Response:** $\theta(\omega) = \angle H(\omega)$ — gives the **phase shift** (in radians) imparted to frequency $\omega$. For real $h(t)$, $\theta(-\omega) = -\theta(\omega)$ (**odd** symmetry).

### 4. Transfer Function from Linear Constant-Coefficient Differential Equations
For a physical lumped-parameter LTI system (such as an RLC circuit) described by:
$$\sum_{k=0}^{N} a_k \frac{d^k y(t)}{dt^k} = \sum_{m=0}^{M} b_m \frac{d^m x(t)}{dt^m}$$
Taking the Laplace transform with zero initial conditions ($\frac{d^k}{dt^k} \leftrightarrow s^k$):
$$H(s) = \frac{Y(s)}{X(s)} = \frac{\sum_{m=0}^{M} b_m s^m}{\sum_{k=0}^{N} a_k s^k} = \frac{B(s)}{A(s)}$$
- Roots of $B(s) = 0$ are the **zeros** of the system (frequencies blocked by the system).
- Roots of $A(s) = 0$ are the **poles** of the system (natural modes; for a causal LTI system to be BIBO stable, all poles must lie strictly in the **open left-half $s$-plane**, $\operatorname{Re}(s) < 0$).

![Figure 6.7](./assets/Figure-6.7.png)
> *Figure 6.7: Block diagram of an LTI system in the time domain ($y(t) = x(t)*h(t)$) versus the frequency domain ($Y(\omega) = H(\omega)X(\omega)$) and $s$-domain ($Y(s) = H(s)X(s)$).*

---

## 6.5 Filter Characteristics of Linear Systems

Because $Y(\omega) = H(\omega)\,X(\omega)$, an LTI system acts as a **frequency-selective filter** on the spectrum of the input signal:

$$|Y(\omega)| = |H(\omega)|\,|X(\omega)|, \qquad \angle Y(\omega) = \angle H(\omega) + \angle X(\omega)$$

And for energy signals, the **Energy Spectral Density (ESD)** at the output is:
$$|Y(\omega)|^2 = |H(\omega)|^2\,|X(\omega)|^2$$

Notice what an LTI system **can** and **cannot** do:
1. **It can** scale the amplitude of each existing frequency component by $|H(\omega)|$ and shift its phase by $\theta(\omega)$.
2. **It cannot** create new frequencies that were not already present in $X(\omega)$! *(Generating new frequencies—harmonics or intermodulation products—requires a **non-linear** or **time-varying** system.)*

### Key Filter Terminology
- **Passband:** The range of frequencies where $|H(\omega)|$ is approximately constant and close to its maximum value (signals pass through with minimal attenuation).
- **Stopband:** The range of frequencies where $|H(\omega)|$ is very small (signals are heavily attenuated/rejected).
- **Transition Band:** The intermediate frequency region between the passband and the stopband in practical (realizable) filters.
- **Cutoff Frequency ($\omega_c$ or $f_c$):** The boundary frequency separating the passband from the transition/stopband (typically defined at the $-3\text{ dB}$ point).

### Two Forms of Linear System Distortion
When a system modifies $X(\omega)$ undesirably, we classify the resulting waveform change into two categories:
1. **Amplitude Distortion:** Occurs when $|H(\omega)|$ is not constant over the signal's frequency band—some frequency components are attenuated or boosted relative to others.
2. **Phase (Delay) Distortion:** Occurs when $\theta(\omega)$ is not a linear function of $\omega$ over the signal's frequency band—different frequency components experience different time delays, causing waveform dispersion (smearing).

---


![Figure 6.14](./assets/Figure-6.14.png)
> *Figure 6.14: Ideal brick-wall versus practical realizable magnitude $|H(j\\omega)|$ and linear-phase responses for LPF, HPF, BPF, and BSF systems.*

## 6.6 Distortionless Transmission through a System

What does **distortionless transmission** mean? A system transmits a signal $x(t)$ without distortion if the output $y(t)$ is an **exact replica** of the input $x(t)$, allowing only for:
1. A uniform **amplitude scaling** $K$ (gain or attenuation, $K > 0$), and
2. A uniform **time delay** $t_d$ (propagation delay, $t_d \ge 0$).

Mathematically, distortionless transmission requires:
$$y(t) = K\,x(t - t_d)$$

### Step-by-Step Derivation of the Frequency-Domain Conditions
Take the Fourier Transform of both sides of $y(t) = K\,x(t - t_d)$ using the time-shifting property $\mathcal{F}\{x(t - t_d)\} = e^{-j\omega t_d} X(\omega)$:
$$Y(\omega) = K\,e^{-j\omega t_d}\,X(\omega)$$

Since $Y(\omega) = H(\omega)\,X(\omega)$, the required **transfer function** for distortionless transmission is:
$$H(\omega) = \frac{Y(\omega)}{X(\omega)} = K\,e^{-j\omega t_d}$$

Equating magnitude and phase on both sides yields the **two necessary and sufficient conditions** for distortionless transmission over the entire frequency band occupied by $x(t)$:

1. **Constant Magnitude Response:**
   $$|H(\omega)| = K \quad (\text{constant for all } \omega \text{ in the signal's band})$$

2. **Linear Phase Response (passing through the origin):**
   $$\theta(\omega) = \angle H(\omega) = -\omega t_d \quad (\text{linear in } \omega \text{ with slope } -t_d)$$

The corresponding impulse response is $h(t) = K\,\delta(t - t_d)$.

![Figure 6.8](./assets/Figure-6.8.png)
> *Figure 6.8: Magnitude response $|H(\omega)| = K$ and phase response $\theta(\omega) = -\omega t_d$ of an ideal distortionless transmission system, along with an example input $x(t)$ and delayed, scaled output $y(t) = K x(t - t_d)$.*

```mermaid
flowchart LR
  X["Input Signal x(t) or X(w)"] -->|"Time Domain: y(t) = x(t) * h(t)"| TD["Impulse Response h(t)"]
  X -->|"Frequency Domain: Y(w) = H(w) X(w)"| FD["Transfer Function H(w)"]
  TD --> Y["Output Signal y(t) or Y(w)"]
  FD --> Y
  FD --> D{"Distortionless Conditions?"}
  D -->|"1. Constant Gain"| M["Magnitude |H(w)| = K"]
  D -->|"2. Linear Phase"| P["Phase theta(w) = -w td"]
  M --> DT["Exact Scaled and Delayed Replica: y(t) = K x(t - td)"]
  P --> DT
```

---

### Phase Delay and Group Delay

To analyze phase distortion quantitatively for general systems where $\theta(\omega)$ may not be strictly linear, we define two delay metrics:

1. **Phase Delay ($\tau_p$):** The time delay experienced by a single sinusoidal carrier at frequency $\omega$:
   $$\tau_p(\omega) \triangleq -\frac{\theta(\omega)}{\omega}$$
   *Why?* A sinusoid $\cos(\omega t)$ passing through $H(\omega)$ becomes $|H(\omega)|\cos(\omega t + \theta(\omega)) = |H(\omega)|\cos\!\big(\omega(t - \tau_p(\omega))\big)$.

2. **Group Delay ($\tau_g$):** The time delay experienced by the **envelope** (or a narrowband group of frequencies) centered around $\omega$:
   $$\tau_g(\omega) \triangleq -\frac{d\theta(\omega)}{d\omega}$$

For an ideal distortionless system where $\theta(\omega) = -\omega t_d$:
$$\tau_p(\omega) = -\frac{-\omega t_d}{\omega} = t_d \quad (\text{constant}), \qquad \tau_g(\omega) = -\frac{d(-\omega t_d)}{d\omega} = t_d \quad (\text{constant})$$

> [!important] Key Fact
> Notice what happens if $\theta(\omega) = \theta_0 - \omega t_d$ with a non-zero intercept $\theta_0 \neq 0, \pm n\pi$:
> - Group delay is still constant ($\tau_g = t_d$), so the **envelope** of a modulated bandpass signal is undistorted.
> - However, phase delay $\tau_p(\omega) = t_d - \theta_0/\omega$ varies with $\omega$, so a **baseband** signal's shape is distorted (e.g., $\theta_0 = -\pi/2$ turns $\cos\omega t$ into $\sin\omega t$, which is a Hilbert transform!).
> - Thus, baseband distortionless transmission requires $\tau_p(\omega) = \tau_g(\omega) = t_d$ (constant), whereas bandpass envelope transmission only requires constant $\tau_g(\omega)$ across the passband.

---

## 6.7 Signal Bandwidth

The **bandwidth** of a signal $x(t)$ is a measure of the width of the frequency range over which the signal's energy (or power) is significantly concentrated.

> **Key Fact (Time–Frequency Uncertainty):** A signal that is **strictly time-limited** (non-zero only on a finite interval) **cannot be strictly bandlimited**, and vice versa. Because all real-world signals are time-limited, their Fourier spectra technically extend to $\omega \to \pm\infty$. Consequently, we need practical definitions of "effective" bandwidth.

By convention, **bandwidth $B$ (in Hz) or $W$ (in rad/s)** is measured over **positive frequencies only** ($f \ge 0$ or $\omega \ge 0$), since real signals have symmetric magnitude spectra $|X(-\omega)| = |X(\omega)|$.

### Common Definitions of Signal Bandwidth

1. **Absolute (Strict) Bandwidth:**
   The positive frequency range $[f_1, f_2]$ outside which $X(f) = 0$ identically: $B = f_2 - f_1$ (for baseband signals with $f_1 = 0$, $B = f_2$). Applies only to idealized bandlimited signals such as $\operatorname{sinc}(2Wt)$.

2. **$3\text{ dB}$ (Half-Power) Bandwidth:**
   The frequency range over which $|X(f)|$ stays above $\frac{1}{\sqrt{2}} \approx 0.7071$ of its peak value $|X(f)|_{\max}$ (equivalently, where the energy spectral density $|X(f)|^2$ stays above $\frac{1}{2}$ of its peak, a drop of $10\log_{10}(2) \approx 3.01\text{ dB}$).
   - **Example:** For $x(t) = e^{-at}u(t)$ ($a > 0$), $X(\omega) = \frac{1}{a + j\omega}$, so $|X(\omega)| = \frac{1}{\sqrt{a^2 + \omega^2}}$ with peak $1/a$ at $\omega = 0$. Setting $\frac{1}{\sqrt{a^2 + \omega_{3\text{dB}}^2}} = \frac{1}{\sqrt{2}a}$ gives $\omega_{3\text{dB}} = a\text{ rad/s}$, or $B_{3\text{dB}} = \frac{a}{2\pi}\text{ Hz}$.

3. **First-Null (Null-to-Null) Bandwidth:**
   Used for pulse-like signals whose spectrum has a main lobe and decaying sidelobes. For a rectangular pulse $x(t) = A\,\operatorname{rect}(t/\tau)$:
   $$X(f) = A\tau\,\operatorname{sinc}(f\tau) = A\tau\,\frac{\sin(\pi f \tau)}{\pi f \tau}$$
   The first zero crossing occurs at $f\tau = 1 \implies f = \frac{1}{\tau}$. Thus the baseband first-null bandwidth is $B_{\text{null}} = \frac{1}{\tau}\text{ Hz}$.

4. **Essential (99% or 95% Energy) Bandwidth:**
   The frequency $B$ containing a specified fraction (e.g., $95\%$ or $99\%$) of the total signal energy $E_x$:
   $$\int_{-B}^{B} |X(f)|^2\,df = 0.99\,E_x = 0.99 \int_{-\infty}^{\infty} |X(f)|^2\,df$$

![Figure 6.9](./assets/Figure-6.9.png)
> *Figure 6.9: Comparison of signal bandwidth definitions on a typical baseband magnitude spectrum $|X(f)|$: $3\text{ dB}$ bandwidth, first-null bandwidth, and 99% energy bandwidth.*

---

## 6.8 System Bandwidth

Just as a signal has a bandwidth describing its spectral spread, an LTI system has a **system bandwidth** describing the range of frequencies it can pass without significant attenuation.

### Definition: $3\text{ dB}$ System Bandwidth
For a **low-pass** LTI system with peak magnitude at $\omega = 0$ (DC), the **$3\text{ dB}$ (half-power) cutoff frequency** $\omega_{3\text{dB}}$ (or $f_{3\text{dB}}$) is the frequency at which the magnitude response drops to $\frac{1}{\sqrt{2}}$ of its maximum value:
$$|H(\omega_{3\text{dB}})| = \frac{1}{\sqrt{2}}|H(\omega)|_{\max} \approx 0.7071\,|H(\omega)|_{\max}$$
In decibels:
$$20\log_{10}\left(\frac{|H(\omega_{3\text{dB}})|}{|H(\omega)|_{\max}}\right) = 20\log_{10}\left(\frac{1}{\sqrt{2}}\right) = -10\log_{10}(2) \approx -3.01\text{ dB}$$
At this frequency, the output power/energy spectral density $|Y(\omega)|^2 = |H(\omega)|^2 |X(\omega)|^2$ is **halved** relative to the passband.
- For a **low-pass** system: $B_{\text{sys}} = f_{3\text{dB}}$ (in Hz) or $W_{\text{sys}} = \omega_{3\text{dB}}$ (in rad/s).
- For a **band-pass** system: $B_{\text{sys}} = f_2 - f_1$, where $f_1$ and $f_2$ are the lower and upper $-3\text{ dB}$ frequencies around the center frequency $f_0$.

### Signal Bandwidth vs. System Bandwidth
For faithful (low-distortion) transmission of a signal through a system:
$$B_{\text{sys}} \ge B_{\text{sig}}$$
- If $B_{\text{sys}} \ll B_{\text{sig}}$, the system attenuates high-frequency components of the signal, **rounding off sharp edges** and **stretching pulses** in time.
- If $B_{\text{sys}} \gg B_{\text{sig}}$, the signal passes cleanly, but excessive out-of-band **noise** is also admitted. Optimal receiver design matches $B_{\text{sys}} \approx B_{\text{sig}}$.

![Figure 6.10](./assets/Figure-6.10.png)
> *Figure 6.10: Magnitude response $|H(\omega)|$ of a first-order RC low-pass filter showing the $-3\text{ dB}$ cutoff frequency $\omega_{3\text{dB}} = 1/(RC)$, alongside a band-pass filter showing $B_{\text{sys}} = f_2 - f_1$.*

---

## 6.9 Ideal Filter Characteristics

An **ideal filter** passes all frequency components in its passband with **distortionless** response ($|H(\omega)| = 1$, $\theta(\omega) = -\omega t_d$) and **completely eliminates** ($|H(\omega)| = 0$) all frequency components in its stopband, with **zero transition band** (brick-wall cutoff).

Below we derive the impulse response $h(t)$ for all four standard ideal filters.

---

### 1. Ideal Low-Pass Filter (LPF)
Passes frequencies $|\omega| < \omega_c$ (i.e. $|f| < f_c = \frac{\omega_c}{2\pi}$) and blocks $|\omega| > \omega_c$:
$$H_{\text{LPF}}(\omega) = \operatorname{rect}\!\left(\frac{\omega}{2\omega_c}\right) e^{-j\omega t_d} = \begin{cases} e^{-j\omega t_d}, & |\omega| < \omega_c \\ 0, & |\omega| > \omega_c \end{cases}$$

**Derivation of $h_{\text{LPF}}(t)$:**
Taking the Inverse Fourier Transform:
$$\begin{aligned}
h_{\text{LPF}}(t) &= \frac{1}{2\pi} \int_{-\infty}^{\infty} H_{\text{LPF}}(\omega)\,e^{j\omega t}\,d\omega = \frac{1}{2\pi} \int_{-\omega_c}^{\omega_c} e^{j\omega(t - t_d)}\,d\omega \\
&= \frac{1}{2\pi} \left[\frac{e^{j\omega(t - t_d)}}{j(t - t_d)}\right]_{-\omega_c}^{\omega_c} = \frac{1}{\pi(t - t_d)} \left(\frac{e^{j\omega_c(t - t_d)} - e^{-j\omega_c(t - t_d)}}{2j}\right) \\
&= \frac{\sin\big(\omega_c(t - t_d)\big)}{\pi(t - t_d)} = \frac{\omega_c}{\pi}\,\operatorname{sinc}\!\left(\frac{\omega_c(t - t_d)}{\pi}\right) = 2f_c\,\operatorname{sinc}\big(2f_c(t - t_d)\big)
\end{aligned}$$
*(where $\operatorname{sinc}(u) \triangleq \frac{\sin(\pi u)}{\pi u}$).*

---

### 2. Ideal High-Pass Filter (HPF)
Blocks frequencies $|\omega| < \omega_c$ and passes $|\omega| > \omega_c$:
$$H_{\text{HPF}}(\omega) = e^{-j\omega t_d} - H_{\text{LPF}}(\omega) = \begin{cases} 0, & |\omega| < \omega_c \\ e^{-j\omega t_d}, & |\omega| > \omega_c \end{cases}$$

**Derivation of $h_{\text{HPF}}(t)$:**
By linearity of the Inverse Fourier Transform and $\mathcal{F}^{-1}\{e^{-j\omega t_d}\} = \delta(t - t_d)$:
$$h_{\text{HPF}}(t) = \delta(t - t_d) - \frac{\sin\big(\omega_c(t - t_d)\big)}{\pi(t - t_d)} = \delta(t - t_d) - 2f_c\,\operatorname{sinc}\big(2f_c(t - t_d)\big)$$

---

### 3. Ideal Band-Pass Filter (BPF)
Passes a frequency band of width $\Delta\omega = \omega_2 - \omega_1 = 2\pi B$ centered around $\pm\omega_0$ (where $\omega_0 = \frac{\omega_1 + \omega_2}{2}$ and $B = f_2 - f_1$):
$$H_{\text{BPF}}(\omega) = \begin{cases} e^{-j\omega t_d}, & \omega_1 < |\omega| < \omega_2 \\ 0, & \text{otherwise} \end{cases}$$
Notice that $H_{\text{BPF}}(\omega)$ can be constructed by shifting a baseband ideal LPF of cutoff $\omega_B = \frac{\omega_2 - \omega_1}{2} = \pi B$ to $+\omega_0$ and $-\omega_0$, then multiplying by $e^{-j\omega t_d}$:
$$H_{\text{BPF}}(\omega) = \left[\operatorname{rect}\!\left(\frac{\omega - \omega_0}{2\omega_B}\right) + \operatorname{rect}\!\left(\frac{\omega + \omega_0}{2\omega_B}\right)\right] e^{-j\omega t_d}$$

**Derivation of $h_{\text{BPF}}(t)$:**
Using the frequency-shifting property $\mathcal{F}^{-1}\{G(\omega - \omega_0)\} = g(t)e^{j\omega_0 t}$ and time-shifting by $t_d$:
$$\begin{aligned}
h_{\text{BPF}}(t) &= \frac{\omega_B}{\pi}\,\operatorname{sinc}\!\left(\frac{\omega_B(t - t_d)}{\pi}\right)\left(e^{j\omega_0(t - t_d)} + e^{-j\omega_0(t - t_d)}\right) \\
&= 2B\,\operatorname{sinc}\big(B(t - t_d)\big)\,\cos\big(\omega_0(t - t_d)\big)
\end{aligned}$$

---

### 4. Ideal Band-Stop (Band-Reject) Filter (BSF)
Blocks $\omega_1 < |\omega| < \omega_2$ and passes all other frequencies:
$$H_{\text{BSF}}(\omega) = e^{-j\omega t_d} - H_{\text{BPF}}(\omega)$$
Taking the Inverse Fourier Transform gives:
$$h_{\text{BSF}}(t) = \delta(t - t_d) - 2B\,\operatorname{sinc}\big(B(t - t_d)\big)\,\cos\big(\omega_0(t - t_d)\big)$$

![Figure 6.11](./assets/Figure-6.11.png)
> *Figure 6.11: Magnitude responses $|H(\omega)|$ and impulse responses $h(t)$ of the four ideal filters: (a) Ideal LPF, (b) Ideal HPF, (c) Ideal BPF, and (d) Ideal BSF.*

---

### Why Ideal Filters Are Non-Causal and Physically Unrealizable

Look closely at the impulse response of the ideal LPF (and HPF, BPF, BSF):
$$h_{\text{LPF}}(t) = 2f_c\,\operatorname{sinc}\big(2f_c(t - t_d)\big)$$

1. **Infinite support for $t < 0$:** The $\operatorname{sinc}$ function oscillates and decays as $1/t$, extending over **all** $t \in (-\infty, +\infty)$. No matter how large a finite delay $t_d$ we choose, $h_{\text{LPF}}(t) \neq 0$ for $t < 0$.
2. **Anticipation (Pre-ringing):** If we apply a unit impulse $\delta(t)$ at $t = 0$, the ideal filter begins producing a non-zero output **before $t = 0$**! A physical real-time circuit cannot anticipate an input before it arrives.
3. **Failure of BIBO Stability (subtle point):** Even worse, $\int_{-\infty}^{\infty} |\operatorname{sinc}(u)|\,du = \infty$ (the integral of $|\sin x / x|$ diverges logarithmically), so an ideal brick-wall filter is not even strictly BIBO stable!

**How do we build real filters?**
In practice, we approximate ideal brick-wall characteristics with **causal, rational** transfer functions $H(s)$ whose poles lie in the open left-half $s$-plane—such as **Butterworth** (maximally flat passband), **Chebyshev** (steeper roll-off with passband/stopband ripple), and **Bessel** (maximally flat group delay / linear phase) filters.

---

## 6.10 Causality and Paley-Wiener Criterion for Physical Realization

We just saw that an ideal LPF is non-causal because its $\operatorname{sinc}$ impulse response extends to $t < 0$. This raises a fundamental question:

> *Given only a desired magnitude response $|H(\omega)|$, when does there exist **any** phase response $\theta(\omega)$ such that the resulting system $H(\omega) = |H(\omega)|e^{j\theta(\omega)}$ is **causal** ($h(t) = 0$ for $t < 0$)?*

The answer is given by the **Paley-Wiener Criterion** (1934).

### Statement of the Paley-Wiener Criterion
Suppose $h(t)$ is a square-integrable (finite-energy) impulse response, so that:
$$\int_{-\infty}^{\infty} |h(t)|^2\,dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} |H(\omega)|^2\,d\omega < \infty$$

A **necessary and sufficient condition** for $|H(\omega)|$ to be the magnitude response of a **causal** LTI system ($h(t) = 0$ for $t < 0$) is that the following integral converges:

$$\int_{-\infty}^{\infty} \frac{\big|\ln |H(\omega)|\big|}{1 + \omega^2}\,d\omega < \infty$$

*(In discrete time, the analogous condition is $\int_{-\pi}^{\pi} |\ln |H(e^{j\omega})||\,d\omega < \infty$.)*

### Physical Interpretation and Key Consequences

Let us examine what makes the Paley-Wiener integral $\int_{-\infty}^{\infty} \frac{|\ln |H(\omega)||}{1 + \omega^2}\,d\omega$ diverge or converge:

1. **$|H(\omega)|$ CANNOT be identically zero over any finite frequency band!**
   If $|H(\omega)| = 0$ on an interval $[\omega_1, \omega_2]$ (with $\omega_2 > \omega_1$), then $\ln |H(\omega)| = \ln(0) = -\infty$ on that entire interval. Integrating $\infty$ over a non-zero width makes the Paley-Wiener integral **diverge to $\infty$**.
   - **Consequence:** Ideal LPF, HPF, BPF, and BSF all have zero-valued stopbands of finite width $\implies$ they **violate** the Paley-Wiener criterion and are **physically unrealizable** in real time.

2. **$|H(\omega)|$ CAN be zero at isolated frequencies.**
   If $|H(\omega)| = 0$ only at discrete isolated points (e.g., $\omega = \pm\omega_0$, corresponding to a notch filter with $j\omega$-axis zeros), the logarithmic singularity $\ln|\omega - \omega_0|$ is **integrable**! Thus causal notch filters are physically realizable.

3. **$|H(\omega)|$ CANNOT decay too rapidly as $\omega \to \infty$ (e.g., Gaussian filter is non-causal!).**
   Notice the denominator $1 + \omega^2$. For the integral to converge as $|\omega| \to \infty$, $|\ln |H(\omega)||$ must grow slower than $|\omega|$ (i.e., $|H(\omega)|$ cannot decay faster than $e^{-\alpha|\omega|}$).
   - **Example (Gaussian Filter):** Suppose $|H(\omega)| = e^{-a\omega^2}$ ($a > 0$). Then $|\ln |H(\omega)|| = a\omega^2$, and:
     $$\int_{-\infty}^{\infty} \frac{a\omega^2}{1 + \omega^2}\,d\omega = \infty$$
     because the integrand approaches $a \neq 0$ as $|\omega| \to \infty$. Therefore, a **Gaussian filter is non-causal**! (Indeed, its impulse response $h(t) \propto e^{-t^2/(4a)}$ is non-zero for all $t < 0$.)

4. **Practical Causal Filters Satisfy the Criterion:**
   For the 1st-order RC LPF, $|H(\omega)| = \frac{1}{\sqrt{1 + (\omega RC)^2}}$. As $\omega \to \infty$, $|\ln|H(\omega)|| \sim \ln(\omega RC)$, which grows much slower than $\omega$. Since $\int_{-\infty}^{\infty} \frac{\ln(1+\omega^2R^2C^2)}{1+\omega^2}\,d\omega < \infty$, it satisfies Paley-Wiener and is physically realizable.

> [!important] Key Fact
> If $|H(\omega)|$ satisfies the Paley-Wiener criterion, we can pair it with a suitable causal phase $\theta(\omega)$ (specifically, a **minimum-phase** response where $\theta(\omega)$ is related to $\ln|H(\omega)|$ via the **Hilbert Transform**) to obtain a causal $h(t)$. However, we *cannot* independently choose $\theta(\omega) = -\omega t_d$ (exact linear phase) together with an arbitrary $|H(\omega)|$ if we also demand causality—exact linear phase is only possible for non-causal or symmetric FIR-like responses!

![Figure 6.12](./assets/Figure-6.12.png)
> *Figure 6.12: Paley-Wiener criterion comparison: (a) Ideal LPF ($|H(\omega)|=0$ on a band $\implies$ violates), (b) Gaussian filter ($|H(\omega)|=e^{-a\omega^2}$ decays too fast $\implies$ violates), and (c) Practical RC/Butterworth LPF ($|H(\omega)|$ decays algebraically $\implies$ satisfies).*

```mermaid
flowchart TD
  H["Desired Magnitude Response |H(w)|"] --> PW{"Satisfies Paley-Wiener Integral?"}
  PW -->|"No: Zero on finite band (Ideal LPF/HPF/BPF)"| NC1["Non-Causal: sinc(t) extends to t less than 0"]
  PW -->|"No: Decays too fast (Gaussian Filter)"| NC2["Non-Causal: Gaussian tail for t less than 0"]
  PW -->|"Yes: Non-zero almost everywhere and algebraic decay"| CA["Physically Realizable Causal Filter"]
  CA --> MP["Pair with Causal Phase (Butterworth, Chebyshev, Bessel)"]
  CA --> RT["Finite Bandwidth Implies Rise Time Trade-off (tr * B approx 0.35)"]
```

---

## 6.11 Relationship between Bandwidth and Rise Time

When a step input $u(t)$ is applied to a low-pass system, the output cannot jump instantaneously from $0$ to $1$ because high frequencies (which form the sharp step edge) are attenuated by the system's finite bandwidth. Instead, the output rises gradually.

### Definition of Rise Time ($t_r$)
The **rise time** $t_r$ of a low-pass system is defined as the time required for the unit step response $s(t)$ to rise from **$10\%$ to $90\%$** of its final steady-state value $s(\infty)$:
$$t_r = t_{90\%} - t_{10\%}$$

---

### Step-by-Step Derivation for a First-Order RC Low-Pass Filter

Let us derive the exact relationship between $t_r$ and the $3\text{ dB}$ bandwidth $B$ for the first-order RC LPF.

**Step 1: Transfer function and impulse response**
From Section 6.8, the transfer function is:
$$H(\omega) = \frac{1}{1 + j\omega RC} \quad \Longleftrightarrow \quad H(s) = \frac{1}{1 + sRC} = \frac{1/(RC)}{s + 1/(RC)}$$
Taking the inverse Fourier/Laplace transform gives the causal impulse response:
$$h(t) = \frac{1}{RC}\,e^{-t/(RC)}\,u(t)$$

**Step 2: Unit step response $s(t)$**
Using $s(t) = \int_{-\infty}^t h(\tau)\,d\tau$:
For $t < 0$, $s(t) = 0$. For $t \ge 0$:
$$s(t) = \int_{0}^{t} \frac{1}{RC}\,e^{-\tau/(RC)}\,d\tau = \left[-e^{-\tau/(RC)}\right]_{0}^{t} = 1 - e^{-t/(RC)}$$
Thus:
$$s(t) = \left(1 - e^{-t/(RC)}\right)u(t)$$
The final steady-state value is $s(\infty) = 1$.

**Step 3: Find the $10\%$ time $t_1 = t_{10\%}$**
Set $s(t_1) = 0.1$:
$$1 - e^{-t_1/(RC)} = 0.1 \implies e^{-t_1/(RC)} = 0.9$$
Take the natural logarithm of both sides:
$$-\frac{t_1}{RC} = \ln(0.9) = -\ln\!\left(\frac{10}{9}\right) \implies t_1 = RC\,\ln\!\left(\frac{10}{9}\right) \approx 0.10536\,RC$$

**Step 4: Find the $90\%$ time $t_2 = t_{90\%}$**
Set $s(t_2) = 0.9$:
$$1 - e^{-t_2/(RC)} = 0.9 \implies e^{-t_2/(RC)} = 0.1$$
Take the natural logarithm of both sides:
$$-\frac{t_2}{RC} = \ln(0.1) = -\ln(10) \implies t_2 = RC\,\ln(10) \approx 2.30259\,RC$$

**Step 5: Compute the rise time $t_r$**
$$t_r = t_2 - t_1 = RC\left[\ln(10) - \ln\!\left(\frac{10}{9}\right)\right] = RC\,\ln(9) \approx 2.19722\,RC \approx 2.2\,RC$$

**Step 6: Relate $RC$ to the $3\text{ dB}$ Bandwidth $B$**
From Section 6.8, the $3\text{ dB}$ bandwidth in Hertz is:
$$B = f_{3\text{dB}} = \frac{1}{2\pi RC} \implies RC = \frac{1}{2\pi B}$$

**Step 7: Multiply $t_r$ and $B$**
Substitute $RC = \frac{1}{2\pi B}$ into $t_r = RC\ln(9)$:
$$t_r = \frac{\ln(9)}{2\pi B} \approx \frac{2.19722}{6.28319\,B} \approx \frac{0.3497}{B} \approx \frac{0.35}{B}$$

Therefore, for a first-order RC low-pass filter:
$$\boxed{t_r \cdot B \approx 0.35}$$

*(Equivalently, in terms of angular bandwidth $\omega_{3\text{dB}} = 2\pi B$: $t_r \cdot \omega_{3\text{dB}} = \ln 9 \approx 2.20$.)*

![Figure 6.13](./assets/Figure-6.13.png)
> *Figure 6.13: Unit step response $s(t) = (1 - e^{-t/(RC)})u(t)$ of a first-order RC low-pass filter, marking $t_{10\%} \approx 0.105 RC$, $t_{90\%} \approx 2.303 RC$, and the rise time $t_r = t_{90\%} - t_{10\%} \approx 2.2 RC$.*

---

### Physical Meaning & Generalization
1. **Inverse Trade-off (Time–Frequency Duality):**
   - **Wider bandwidth ($B \uparrow$):** More high-frequency components pass through $\implies$ **shorter (faster) rise time ($t_r \downarrow$)**.
   - **Narrower bandwidth ($B \downarrow$):** High frequencies are heavily attenuated $\implies$ **longer (slower) rise time ($t_r \uparrow$)**.
2. **Higher-Order Systems:**
   For higher-order low-pass filters with small overshoot (e.g., Gaussian or multi-stage RC/Butterworth filters), the product $t_r \cdot B$ remains on the same order of magnitude, typically in the range **$0.35 \le t_r \cdot B \le 0.45$** (for an ideal brick-wall LPF, the $10\%\text{--}90\%$ rise time satisfies $t_r \cdot B \approx 0.44$, and the $0\%\text{--}100\%$ tangent rise time satisfies $t_r \cdot B = 0.5$).

---

[[EC-Concepts|← Syllabus]] | [[05-Fourier-Transforms|← Previous]] | [[07-Convolution-and-Correlation|Next →]] | [[CHEATSHEET|Cheat Sheet]]
