# Chapter 7: Convolution and Correlation of Signals

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see a block like **[ INSERT FIGURE HERE ]** followed by an italic caption. Insert the image at that spot.

---

## 7.1 Introduction

**Convolution** and **correlation** are two of the most fundamental integral/summation operations in Signals and Systems. Although their mathematical formulas look remarkably similar, they answer completely different physical and engineering questions:

- **Convolution** describes **system response**: given an arbitrary input signal $x(t)$ (or $x[n]$) and a Linear Time-Invariant (LTI) system completely characterized by its impulse response $h(t)$ (or $h[n]$), convolution computes the exact output signal $y(t)$ (or $y[n]$). Convolution also governs how multiplication in one domain (such as modulation, windowing, or sampling) transforms into smearing or replication in the dual domain.
- **Correlation** describes **signal comparison**: given two signals $x_1(t)$ and $x_2(t)$ (or a signal and a delayed copy of itself), correlation measures how similar the two waveforms are as a function of a relative time shift (lag) $\tau$. It is the mathematical backbone of radar/sonar ranging, communication synchronization, pattern recognition, spectral estimation, and detecting weak signals buried in noise.

| Feature | Convolution $x_1(t) * x_2(t)$ | Cross-Correlation $R_{12}(\tau)$ |
|---|---|---|
| **Primary Purpose** | Find the output of an LTI system | Measure similarity between two signals vs. lag $\tau$ |
| **Core Formula (CT, real)** | $\displaystyle\int_{-\infty}^{\infty} x_1(\lambda)\,x_2(t - \lambda)\,d\lambda$ | $\displaystyle\int_{-\infty}^{\infty} x_1(t)\,x_2(t - \tau)\,dt$ |
| **Time Reversal (Folding)?** | **Yes** — $x_2(\lambda)$ is folded to $x_2(-\lambda)$ before shifting | **No** — $x_2(t)$ is shifted directly without folding |
| **Commutativity** | Commutative: $x_1 * x_2 = x_2 * x_1$ | Not commutative: $R_{12}(\tau) = R_{21}^*(-\tau)$ |
| **Frequency Domain** | $X_1(\omega)\,X_2(\omega)$ | $X_1(\omega)\,X_2^*(\omega)$ |

---

## 7.2 Concept of Convolution

### Origin and Derivation: Continuous-Time (CT) Convolution

Consider an arbitrary continuous-time input signal $x(t)$ applied to an LTI system $\mathcal{T}\{\cdot\}$ whose impulse response is $h(t) = \mathcal{T}\{\delta(t)\}$.

1. **Decompose the input into impulses:** By the **sifting property** of the Dirac delta function $\delta(t)$, any signal $x(t)$ can be written as a continuous weighted superposition of shifted unit impulses:
   $$x(t) = \int_{-\infty}^{\infty} x(\tau)\,\delta(t - \tau)\,d\tau$$
   Here, $\tau$ is the integration variable indexing each impulse at time $t = \tau$, and $x(\tau)\,d\tau$ is the strength (weight) of that impulse.

2. **Apply the system operator $\mathcal{T}\{\cdot\}$:**
   $$y(t) = \mathcal{T}\{x(t)\} = \mathcal{T}\left\{\int_{-\infty}^{\infty} x(\tau)\,\delta(t - \tau)\,d\tau\right\}$$

3. **Invoke Linearity (Superposition):** Because $\mathcal{T}$ is linear and the integral is a limiting sum over $\tau$ (while $x(\tau)$ is a scalar weight with respect to the $t$-variable operated on by $\mathcal{T}$), the operator passes inside the integral:
   $$y(t) = \int_{-\infty}^{\infty} x(\tau)\,\mathcal{T}\{\delta(t - \tau)\}\,d\tau$$

4. **Invoke Time-Invariance:** Since $\mathcal{T}\{\delta(t)\} = h(t)$, a shifted impulse $\delta(t - \tau)$ produces the identically shifted impulse response:
   $$\mathcal{T}\{\delta(t - \tau)\} = h(t - \tau)$$

5. **The Convolution Integral:** Substituting this back yields the fundamental input–output relation for any CT LTI system:
   $$y(t) = x(t) * h(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau$$

> **Key Fact:** An LTI system is **completely characterized** by its impulse response $h(t)$ (or $h[n]$). Once $h(t)$ is known, the output for *any* input $x(t)$ is uniquely determined by convolution.

> **[ INSERT FIGURE HERE ]**
> *Figure 7.1: (a) Block diagram of a continuous-time LTI system with input x(t), impulse response h(t), and output y(t) = x(t) * h(t). (b) Physical intuition: x(t) is decomposed into weighted shifted impulses x(τ)δ(t − τ)dτ, each producing a scaled, shifted impulse response x(τ)h(t − τ)dτ whose superposition forms y(t).*

#### Special Case: Causal Signals and Causal Systems
- If the **system is causal**, $h(t) = 0$ for $t < 0$, which means $h(t - \tau) = 0$ whenever $t - \tau < 0 \implies \tau > t$. The upper limit drops from $\infty$ to $t$:
  $$y(t) = \int_{-\infty}^{t} x(\tau)\,h(t - \tau)\,d\tau$$
- If, in addition, the **input is causal** ($x(\tau) = 0$ for $\tau < 0$), the lower limit rises from $-\infty$ to $0$:
  $$y(t) = \int_{0}^{t} x(\tau)\,h(t - \tau)\,d\tau, \qquad t \ge 0$$

---

### Origin and Derivation: Discrete-Time (DT) Convolution

The discrete-time derivation follows the exact same logic, with integrals replaced by sums and $\delta(t)$ replaced by the Kronecker delta $\delta[n]$.

1. **Decompose the input sequence into unit samples:**
   $$x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k]$$

2. **Apply the DT LTI system operator $\mathcal{T}\{\cdot\}$:**
   $$y[n] = \mathcal{T}\{x[n]\} = \mathcal{T}\left\{\sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k]\right\}$$

3. **Invoke Linearity and Time-Invariance:** With $h[n] = \mathcal{T}\{\delta[n]\}$, time-invariance gives $\mathcal{T}\{\delta[n - k]\} = h[n - k]$. Therefore:
   $$y[n] = x[n] * h[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k]$$
   This is the **convolution sum**.

- For a **causal DT system** ($h[n] = 0$ for $n < 0$) and **causal input** ($x[n] = 0$ for $n < 0$):
  $$y[n] = \sum_{k=0}^{n} x[k]\,h[n - k], \qquad n \ge 0$$

---

### Worked Example 7.1 (CT Analytical Convolution)
Find $y(t) = x(t) * h(t)$ for $x(t) = e^{-at}u(t)$ and $h(t) = e^{-bt}u(t)$, where $a > 0, b > 0$.

**Solution:**
Both signals are causal, so for $t < 0$, $y(t) = 0$. For $t \ge 0$:
$$y(t) = \int_{0}^{t} e^{-a\tau}\,e^{-b(t - \tau)}\,d\tau = e^{-bt} \int_{0}^{t} e^{-(a - b)\tau}\,d\tau$$

- **Case 1 ($a \neq b$):**
  $$y(t) = e^{-bt} \left[\frac{e^{-(a-b)\tau}}{-(a-b)}\right]_{0}^{t} = \frac{e^{-bt} - e^{-at}}{a - b}\,u(t)$$
- **Case 2 ($a = b$):** The integrand becomes $e^0 = 1$:
  $$y(t) = e^{-at} \int_{0}^{t} 1\,d\tau = t\,e^{-at}\,u(t)$$

### Worked Example 7.2 (DT Convolution Sum)
Compute $y[n] = x[n] * h[n]$ for $x[n] = \{\underset{\uparrow}{1}, 2, 3\}$ and $h[n] = \{\underset{\uparrow}{2}, -1, 1\}$.

**Solution:**
Here $x[0]=1, x[1]=2, x[2]=3$ and $h[0]=2, h[1]=-1, h[2]=1$. Both start at $n = 0$ (length $3$ each), so $y[n]$ is non-zero for $0 \le n \le 4$ (length $3 + 3 - 1 = 5$):
- $y[0] = x[0]h[0] = (1)(2) = 2$
- $y[1] = x[0]h[1] + x[1]h[0] = (1)(-1) + (2)(2) = 3$
- $y[2] = x[0]h[2] + x[1]h[1] + x[2]h[0] = (1)(1) + (2)(-1) + (3)(2) = 5$
- $y[3] = x[1]h[2] + x[2]h[1] = (2)(1) + (3)(-1) = -1$
- $y[4] = x[2]h[2] = (3)(1) = 3$

Thus, $y[n] = \{\underset{\uparrow}{2}, 3, 5, -1, 3\}$.

---

## 7.3 Properties of Convolution

Convolution obeys a rich set of algebraic and geometric properties that simplify both analytical calculations and system design. Proofs are shown for CT; the DT counterparts follow identically by replacing integrals with sums.

### 1. Commutative Property
$$x_1(t) * x_2(t) = x_2(t) * x_1(t) \qquad \big(\text{DT: } x_1[n] * x_2[n] = x_2[n] * x_1[n]\big)$$

**Proof:** Start from the definition and let $\lambda = t - \tau$ (so $\tau = t - \lambda$, $d\tau = -d\lambda$; as $\tau: -\infty \to \infty$, $\lambda: \infty \to -\infty$):
$$x_1(t) * x_2(t) = \int_{-\infty}^{\infty} x_1(\tau)\,x_2(t - \tau)\,d\tau = \int_{\infty}^{-\infty} x_1(t - \lambda)\,x_2(\lambda)\,(-d\lambda) = \int_{-\infty}^{\infty} x_2(\lambda)\,x_1(t - \lambda)\,d\lambda = x_2(t) * x_1(t)$$

**System Interpretation:** The roles of the input $x(t)$ and the impulse response $h(t)$ are interchangeable: $x(t) * h(t) = h(t) * x(t)$. In graphical convolution, always fold and shift the *simpler* of the two waveforms!

### 2. Associative Property
$$\big[x_1(t) * x_2(t)\big] * x_3(t) = x_1(t) * \big[x_2(t) * x_3(t)\big]$$

**Proof:** Let $w(t) = x_1(t) * x_2(t) = \int_{-\infty}^{\infty} x_1(\lambda)\,x_2(t - \lambda)\,d\lambda$. Then:
$$[x_1(t) * x_2(t)] * x_3(t) = \int_{-\infty}^{\infty} w(\tau)\,x_3(t - \tau)\,d\tau = \int_{-\infty}^{\infty} \left[\int_{-\infty}^{\infty} x_1(\lambda)\,x_2(\tau - \lambda)\,d\lambda\right] x_3(t - \tau)\,d\tau$$
Interchanging the order of integration and substituting $u = \tau - \lambda$ ($\tau = \lambda + u$, $d\tau = du$):
$$= \int_{-\infty}^{\infty} x_1(\lambda) \left[\int_{-\infty}^{\infty} x_2(u)\,x_3(t - \lambda - u)\,du\right] d\lambda = \int_{-\infty}^{\infty} x_1(\lambda)\,[x_2 * x_3](t - \lambda)\,d\lambda = x_1(t) * [x_2(t) * x_3(t)]$$

**System Interpretation:** When two LTI systems with impulse responses $h_1(t)$ and $h_2(t)$ are connected in **cascade (series)**, they behave as a single LTI system with equivalent impulse response:
$$h_{\text{eq}}(t) = h_1(t) * h_2(t) = h_2(t) * h_1(t)$$
By commutativity + associativity, the order of cascaded LTI blocks does not affect the overall input–output mapping (though in practical hardware, noise and dynamic range may dictate ordering).

### 3. Distributive Property
$$x_1(t) * \big[x_2(t) + x_3(t)\big] = x_1(t) * x_2(t) + x_1(t) * x_3(t)$$

**Proof:** Directly from linearity of integration:
$$\int_{-\infty}^{\infty} x_1(\tau)\,[x_2(t - \tau) + x_3(t - \tau)]\,d\tau = \int_{-\infty}^{\infty} x_1(\tau)\,x_2(t - \tau)\,d\tau + \int_{-\infty}^{\infty} x_1(\tau)\,x_3(t - \tau)\,d\tau$$

**System Interpretation:** When two LTI systems $h_1(t)$ and $h_2(t)$ are connected in **parallel** (sharing the same input and summing their outputs), the equivalent impulse response is:
$$h_{\text{eq}}(t) = h_1(t) + h_2(t)$$

> **[ INSERT FIGURE HERE ]**
> *Figure 7.2: System-level meaning of convolution properties: (a) Cascade connection (associative & commutative) with h_eq(t) = h_1(t) * h_2(t); (b) Parallel connection (distributive) with h_eq(t) = h_1(t) + h_2(t).*

### 4. Time-Shift Property
If $y(t) = x_1(t) * x_2(t)$, then shifting either or both signals shifts the convolution by the sum of the shifts:
$$x_1(t - t_1) * x_2(t) = y(t - t_1)$$
$$x_1(t) * x_2(t - t_2) = y(t - t_2)$$
$$x_1(t - t_1) * x_2(t - t_2) = y(t - t_1 - t_2)$$

**Proof:** Let $z(t) = x_1(t - t_1) * x_2(t - t_2) = \int_{-\infty}^{\infty} x_1(\tau - t_1)\,x_2(t - t_2 - \tau)\,d\tau$. Substitute $u = \tau - t_1$ ($\tau = u + t_1$, $d\tau = du$):
$$z(t) = \int_{-\infty}^{\infty} x_1(u)\,x_2\big((t - t_1 - t_2) - u\big)\,du = y(t - t_1 - t_2)$$
(Similarly in DT: $x_1[n - n_1] * x_2[n - n_2] = y[n - n_1 - n_2]$.)

### 5. Convolution with an Impulse (Identity Element)
- **Unit impulse is the identity element:**
  $$x(t) * \delta(t) = \int_{-\infty}^{\infty} x(\tau)\,\delta(t - \tau)\,d\tau = x(t)$$
- **Shifted impulse shifts the signal:**
  $$x(t) * \delta(t - t_0) = x(t - t_0)$$
- **Derivative of impulse differentiates the signal:**
  $$x(t) * \delta'(t) = x'(t)$$

### 6. Width (Duration) Property
Suppose $x_1(t)$ is time-limited to $[t_{1a}, t_{1b}]$ with duration (width) $W_1 = t_{1b} - t_{1a}$, and $x_2(t)$ is time-limited to $[t_{2a}, t_{2b}]$ with duration $W_2 = t_{2b} - t_{2a}$. Then $y(t) = x_1(t) * x_2(t)$ is time-limited to:
$$[t_{1a} + t_{2a},\; t_{1b} + t_{2b}]$$
and its total width (duration) is the **sum of the individual widths**:
$$W = (t_{1b} + t_{2b}) - (t_{1a} + t_{2a}) = W_1 + W_2$$

**Proof:** In the integrand $x_1(\tau)\,x_2(t - \tau)$, $x_1(\tau)$ is non-zero only for $t_{1a} \le \tau \le t_{1b}$, and $x_2(t - \tau)$ is non-zero only for $t_{2a} \le t - \tau \le t_{2b}$. Adding these two inequalities eliminates $\tau$:
$$t_{1a} + t_{2a} \le t \le t_{1b} + t_{2b}$$
Outside this interval, the two functions cannot overlap simultaneously, so $y(t) = 0$.

- **DT Length Property:** If $x_1[n]$ has $N_1$ samples (supported on $[n_{1a}, n_{1b}]$) and $x_2[n]$ has $N_2$ samples (supported on $[n_{2a}, n_{2b}]$), then $y[n]$ is supported on $[n_{1a} + n_{2a},\; n_{1b} + n_{2b}]$ and has length:
  $$N = N_1 + N_2 - 1$$

### 7. Area Property
The total area under the convolution of two signals equals the **product of their individual areas**:
$$\int_{-\infty}^{\infty} \big[x_1(t) * x_2(t)\big]\,dt = \left(\int_{-\infty}^{\infty} x_1(t)\,dt\right)\left(\int_{-\infty}^{\infty} x_2(t)\,dt\right)$$

**Proof:** Integrate $y(t)$ over $(-\infty, \infty)$ and interchange the order of integration:
$$\int_{-\infty}^{\infty} y(t)\,dt = \int_{-\infty}^{\infty}\left[\int_{-\infty}^{\infty} x_1(\tau)\,x_2(t - \tau)\,d\tau\right]dt = \int_{-\infty}^{\infty} x_1(\tau)\left[\int_{-\infty}^{\infty} x_2(t - \tau)\,dt\right]d\tau$$
Setting $u = t - \tau$ in the inner integral gives $\int_{-\infty}^{\infty} x_2(u)\,du$, which is independent of $\tau$ and factors out:
$$\int_{-\infty}^{\infty} y(t)\,dt = \left(\int_{-\infty}^{\infty} x_1(\tau)\,d\tau\right)\left(\int_{-\infty}^{\infty} x_2(u)\,du\right)$$
(In DT: $\sum_{n=-\infty}^{\infty} y[n] = \big(\sum_{n} x_1[n]\big)\big(\sum_{n} x_2[n]\big)$. Both width and area properties are invaluable quick-check tools in exams!)

### 8. Differentiation and Integration Properties
If $y(t) = x_1(t) * x_2(t)$, then:
$$\frac{dy(t)}{dt} = \frac{dx_1(t)}{dt} * x_2(t) = x_1(t) * \frac{dx_2(t)}{dt}$$
$$\int_{-\infty}^{t} y(\lambda)\,d\lambda = \left(\int_{-\infty}^{t} x_1(\lambda)\,d\lambda\right) * x_2(t) = x_1(t) * \left(\int_{-\infty}^{t} x_2(\lambda)\,d\lambda\right)$$
*(In particular, if $x(t) = u(t)$ is the unit step, the step response $s(t) = u(t) * h(t) = \int_{-\infty}^{t} h(\lambda)\,d\lambda$, so $h(t) = \frac{ds(t)}{dt}$.)*

### Summary Table of Convolution Properties

| Property | Continuous-Time Statement | Discrete-Time Statement |
|---|---|---|
| **Commutative** | $x_1(t) * x_2(t) = x_2(t) * x_1(t)$ | $x_1[n] * x_2[n] = x_2[n] * x_1[n]$ |
| **Associative** | $(x_1 * x_2) * x_3 = x_1 * (x_2 * x_3)$ | $(x_1 * x_2) * x_3 = x_1 * (x_2 * x_3)$ |
| **Distributive** | $x_1 * (x_2 + x_3) = x_1 * x_2 + x_1 * x_3$ | $x_1 * (x_2 + x_3) = x_1 * x_2 + x_1 * x_3$ |
| **Time Shift** | $x_1(t - t_1) * x_2(t - t_2) = y(t - t_1 - t_2)$ | $x_1[n - n_1] * x_2[n - n_2] = y[n - n_1 - n_2]$ |
| **Impulse Identity** | $x(t) * \delta(t - t_0) = x(t - t_0)$ | $x[n] * \delta[n - n_0] = x[n - n_0]$ |
| **Width / Length** | $W = W_1 + W_2$ | $N = N_1 + N_2 - 1$ |
| **Area / Sum** | $\text{Area}(y) = \text{Area}(x_1)\cdot\text{Area}(x_2)$ | $\sum y[n] = \big(\sum x_1[n]\big)\big(\sum x_2[n]\big)$ |

---

## 7.4 Convolution Theorems

Using the standard Continuous-Time Fourier Transform (CTFT) pair:
$$X(\omega) = \mathcal{F}\{x(t)\} = \int_{-\infty}^{\infty} x(t)\,e^{-j\omega t}\,dt, \qquad x(t) = \mathcal{F}^{-1}\{X(\omega)\} = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(\omega)\,e^{j\omega t}\,d\omega$$
we obtain two dual theorems linking convolution and multiplication across the time and frequency domains.

### 7.4.1 Time Convolution Theorem

**Statement:** Convolution of two signals in the time domain corresponds to **multiplication** of their spectra in the frequency domain:
$$x_1(t) * x_2(t) \;\xleftrightarrow{\;\mathcal{F}\;}\; X_1(\omega)\,X_2(\omega)$$

**Proof:**
Take the Fourier Transform of $y(t) = x_1(t) * x_2(t)$:
$$Y(\omega) = \mathcal{F}\{x_1(t) * x_2(t)\} = \int_{-\infty}^{\infty} \left[\int_{-\infty}^{\infty} x_1(\tau)\,x_2(t - \tau)\,d\tau\right] e^{-j\omega t}\,dt$$
Interchange the order of integration:
$$Y(\omega) = \int_{-\infty}^{\infty} x_1(\tau) \left[\int_{-\infty}^{\infty} x_2(t - \tau)\,e^{-j\omega t}\,dt\right] d\tau$$
In the inner integral, let $u = t - \tau$, so $t = \tau + u$ and $dt = du$:
$$Y(\omega) = \int_{-\infty}^{\infty} x_1(\tau) \left[\int_{-\infty}^{\infty} x_2(u)\,e^{-j\omega(\tau + u)}\,du\right] d\tau$$
Factor $e^{-j\omega\tau}$ out of the inner integral:
$$Y(\omega) = \left[\int_{-\infty}^{\infty} x_1(\tau)\,e^{-j\omega\tau}\,d\tau\right] \left[\int_{-\infty}^{\infty} x_2(u)\,e^{-j\omega u}\,du\right] = X_1(\omega)\,X_2(\omega)$$

**Engineering Significance:**
For an LTI system, $y(t) = x(t) * h(t)$ becomes:
$$Y(\omega) = X(\omega)\,H(\omega)$$
where $H(\omega) = \mathcal{F}\{h(t)\}$ is the **frequency response** of the system. Instead of evaluating a difficult convolution integral, we simply multiply the input spectrum by the filter's frequency response and take the inverse transform.

---

### 7.4.2 Frequency Convolution Theorem

**Statement:** Multiplication of two signals in the time domain corresponds to **convolution** of their spectra in the frequency domain (scaled by $\frac{1}{2\pi}$ in the $\omega$-domain):
$$x_1(t)\,x_2(t) \;\xleftrightarrow{\;\mathcal{F}\;}\; \frac{1}{2\pi}\big[X_1(\omega) * X_2(\omega)\big] = \frac{1}{2\pi}\int_{-\infty}^{\infty} X_1(\theta)\,X_2(\omega - \theta)\,d\theta$$
*(In terms of cyclic frequency $f = \omega / 2\pi$, the $\frac{1}{2\pi}$ factor disappears: $x_1(t)\,x_2(t) \xleftrightarrow{\mathcal{F}} X_1(f) * X_2(f)$.)*

**Proof:**
Compute the Fourier Transform of the product $y(t) = x_1(t)\,x_2(t)$:
$$Y(\omega) = \int_{-\infty}^{\infty} x_1(t)\,x_2(t)\,e^{-j\omega t}\,dt$$
Substitute the inverse Fourier Transform $x_1(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X_1(\theta)\,e^{j\theta t}\,d\theta$:
$$Y(\omega) = \int_{-\infty}^{\infty} \left[\frac{1}{2\pi}\int_{-\infty}^{\infty} X_1(\theta)\,e^{j\theta t}\,d\theta\right] x_2(t)\,e^{-j\omega t}\,dt$$
Interchange the order of integration:
$$Y(\omega) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X_1(\theta) \left[\int_{-\infty}^{\infty} x_2(t)\,e^{-j(\omega - \theta)t}\,dt\right] d\theta$$
Recognize the inner integral as $X_2(\omega - \theta)$:
$$Y(\omega) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X_1(\theta)\,X_2(\omega - \theta)\,d\theta = \frac{1}{2\pi}\big[X_1(\omega) * X_2(\omega)\big]$$

**Engineering Significance:**
- **Amplitude Modulation:** Multiplying a message $m(t)$ by $\cos(\omega_c t)$ convolves $M(\omega)$ with $\pi[\delta(\omega - \omega_c) + \delta(\omega + \omega_c)]$, shifting the spectrum to $\pm\omega_c$.
- **Windowing:** Truncating a signal in time ($x_w(t) = x(t)w(t)$) convolves $X(\omega)$ with $W(\omega)$ (e.g., a $\text{sinc}$), causing spectral smearing and leakage.
- **Sampling:** Multiplying $x(t)$ by an impulse train replicates $X(\omega)$ periodically in frequency.

> **[ INSERT FIGURE HERE ]**
> *Figure 7.3: Duality of the Convolution Theorems: (a) Time Convolution Theorem — convolution in time corresponds to multiplication in frequency; (b) Frequency Convolution Theorem — multiplication in time corresponds to (1/2π)-scaled convolution in frequency.*

---

## 7.5 Graphical Procedure to Perform Convolution

When $x(t)$ and $h(t)$ are piecewise-defined or finite-duration waveforms, evaluating $y(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau$ graphically prevents limit errors and builds strong intuition.

### The Four-Step Graphical Procedure: Fold, Shift, Multiply, Integrate

1. **Re-index (Change variable $t \to \tau$):**
   Plot both $x(\tau)$ and $h(\tau)$ as functions of the dummy variable $\tau$. *(Tip: By commutativity, choose the simpler or shorter-duration signal to be the one you fold and shift.)*

2. **Fold (Time-reversal):**
   Reflect $h(\tau)$ about the vertical axis $\tau = 0$ to obtain $h(-\tau)$.

3. **Shift by $t$:**
   Shift $h(-\tau)$ by $t$ to obtain $h(t - \tau) = h\big(-(\tau - t)\big)$.
   - As $t$ increases ($t > 0$), $h(t - \tau)$ slides **to the right** along the $\tau$-axis.
   - As $t$ decreases ($t < 0$), $h(t - \tau)$ slides **to the left**.
   - Any feature originally at $\tau = a$ in $h(\tau)$ is at $\tau = -a$ in $h(-\tau)$ and moves to $\tau = t - a$ in $h(t - \tau)$.

4. **Multiply and Integrate (Region by Region):**
   Identify the critical values of $t$ where the edges of $h(t - \tau)$ enter, fully overlap, or exit the support of $x(\tau)$. For each resulting interval of $t$:
   - Sketch the product $x(\tau)\,h(t - \tau)$.
   - Integrate the product over the $\tau$-interval where **both** functions are non-zero to obtain $y(t)$ for that region.

---

### Complete Worked Example: Convolution of Two Rectangular Pulses

Let us convolve two rectangular pulses:
$$x(t) = u(t) - u(t - 2) \quad (\text{height } 1,\; \text{width } W_1 = 2 \text{ on } [0, 2])$$
$$h(t) = u(t) - u(t - 4) \quad (\text{height } 1,\; \text{width } W_2 = 4 \text{ on } [0, 4])$$

By commutativity, let us keep the wider pulse $h(\tau)$ fixed on $[0, 4]$ and fold/shift the narrower pulse $x(\tau)$ (or vice versa — here we fold and shift $x(\tau)$ so $y(t) = \int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau$, which is identical to $x(t)*h(t)$).

- **Step 1 (Re-index):** $h(\tau) = 1$ for $0 \le \tau \le 4$; $x(\tau) = 1$ for $0 \le \tau \le 2$.
- **Step 2 (Fold):** $x(-\tau) = 1$ for $-2 \le \tau \le 0$.
- **Step 3 (Shift):** $x(t - \tau) = 1$ for $t - 2 \le \tau \le t$. Notice the **leading (right) edge** is at $\tau = t$ and the **trailing (left) edge** is at $\tau = t - 2$.
- **Step 4 (Multiply & Integrate across the 5 regions of $t$):**

1. **Region 1: $t < 0$ (No overlap — before entry)**
   The right edge $\tau = t$ is to the left of $\tau = 0$. Product is $0$:
   $$y(t) = 0, \qquad t < 0$$

2. **Region 2: $0 \le t < 2$ (Partial overlap — entering)**
   Here $t - 2 < 0 \le t < 4$. The overlap interval is $[0, t]$:
   $$y(t) = \int_{0}^{t} (1)(1)\,d\tau = t, \qquad 0 \le t < 2$$

3. **Region 3: $2 \le t < 4$ (Full containment)**
   The entire pulse $x(t - \tau)$ lies inside $[0, 4]$ because $0 \le t - 2$ and $t < 4$. The overlap interval is $[t - 2, t]$:
   $$y(t) = \int_{t-2}^{t} (1)(1)\,d\tau = t - (t - 2) = 2, \qquad 2 \le t < 4$$

4. **Region 4: $4 \le t < 6$ (Partial overlap — exiting)**
   Here $0 < t - 2 < 4 \le t$. The overlap interval is $[t - 2, 4]$:
   $$y(t) = \int_{t-2}^{4} (1)(1)\,d\tau = 4 - (t - 2) = 6 - t, \qquad 4 \le t < 6$$

5. **Region 5: $t \ge 6$ (No overlap — completely exited)**
   The left edge $\tau = t - 2 \ge 4$. Product is $0$:
   $$y(t) = 0, \qquad t \ge 6$$

**Result:** $y(t)$ is a **trapezoidal pulse** rising linearly from $0$ to $2$ on $[0, 2]$, flat at $2$ on $[2, 4]$, and falling linearly from $2$ to $0$ on $[4, 6]$:
$$y(t) = \begin{cases} t, & 0 \le t < 2 \\ 2, & 2 \le t < 4 \\ 6 - t, & 4 \le t < 6 \\ 0, & \text{otherwise} \end{cases}$$

**Sanity Checks:**
- **Width Property:** $W = W_1 + W_2 = 2 + 4 = 6$ (matches support $[0, 6]$).
- **Area Property:** $\text{Area}(x) = 2$, $\text{Area}(h) = 4 \implies \text{Area}(y) = 2 \times 4 = 8$. Area of the trapezoid is $\frac{1}{2}(6 + 2)\times 2 = 8$. Exact match!
- **Special Case (Equal Widths $W_1 = W_2 = T$):** Region 3 vanishes ($T \le t < T$ is empty), so the flat top collapses to a single peak of height $T$ at $t = T$, producing a **triangular pulse** of total width $2T$.

> **[ INSERT FIGURE HERE ]**
> *Figure 7.4: Graphical convolution of two rectangular pulses x(τ) (width 2) and h(τ) (width 4): (a) fixed h(τ) and folded x(−τ); (b)–(d) shifted x(t − τ) in the entering, full-overlap, and exiting regimes; (e) resulting trapezoidal output y(t) with width 6 and area 8; (f) special case of equal-width pulses (W₁ = W₂ = T) yielding a triangle of width 2T.*

---

## 7.6 Signal Comparison: Correlation of Functions

In vector algebra, the similarity between two vectors $\mathbf{a}$ and $\mathbf{b}$ is measured by their inner product $\mathbf{a}\cdot\mathbf{b} = \|\mathbf{a}\|\|\mathbf{b}\|\cos\theta$: it is maximum when they point in the same direction ($\theta = 0$) and zero when they are orthogonal ($\theta = 90^\circ$).

Extending this to continuous-time signals $x_1(t)$ and $x_2(t)$, we also allow one signal to be **shifted in time by a lag $\tau$** so we can detect similarity even if one signal is a delayed version of the other (such as a radar echo).

### 7.6.1 Cross Correlation

#### Definitions
- **For Energy Signals** (possibly complex-valued):
  $$R_{12}(\tau) = \int_{-\infty}^{\infty} x_1(t)\,x_2^*(t - \tau)\,dt = \int_{-\infty}^{\infty} x_1(t + \tau)\,x_2^*(t)\,dt$$
  *(To see the equivalence of the two forms, substitute $u = t - \tau$ in the first integral.)*
  Similarly, the reverse cross-correlation is:
  $$R_{21}(\tau) = \int_{-\infty}^{\infty} x_2(t)\,x_1^*(t - \tau)\,dt = \int_{-\infty}^{\infty} x_2(t + \tau)\,x_1^*(t)\,dt$$

- **For Power Signals** (non-periodic or random, possibly complex):
  $$R_{12}(\tau) = \lim_{T\to\infty} \frac{1}{T}\int_{-T/2}^{T/2} x_1(t)\,x_2^*(t - \tau)\,dt$$

- **For Periodic Power Signals** with common period $T_0$:
  $$R_{12}(\tau) = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x_1(t)\,x_2^*(t - \tau)\,dt$$

- **Discrete-Time Cross-Correlation:**
  $$r_{12}[k] = \sum_{n=-\infty}^{\infty} x_1[n]\,x_2^*[n - k] \quad (\text{energy}), \qquad r_{12}[k] = \lim_{N\to\infty}\frac{1}{2N+1}\sum_{n=-N}^{N} x_1[n]\,x_2^*[n - k] \quad (\text{power})$$

#### Key Properties of Cross-Correlation
1. **Index-Swap / Time-Reversal Symmetry:**
   $$R_{12}(\tau) = R_{21}^*(-\tau)$$
   For real signals, $R_{12}(\tau) = R_{21}(-\tau)$.
   *Proof:* In $R_{21}^*(-\tau) = \left[\int_{-\infty}^{\infty} x_2(t)\,x_1^*(t + \tau)\,dt\right]^* = \int_{-\infty}^{\infty} x_2^*(t)\,x_1(t + \tau)\,dt = R_{12}(\tau)$.
   *(Note: Cross-correlation is **not** generally an even function of $\tau$, nor is $R_{12}(\tau) = R_{21}(\tau)$.)*

2. **Upper Bound (Cauchy–Schwarz Inequality):**
   $$|R_{12}(\tau)|^2 \le R_{11}(0)\,R_{22}(0)$$
   - For energy signals: $|R_{12}(\tau)| \le \sqrt{E_1 E_2}$.
   - For power signals: $|R_{12}(\tau)| \le \sqrt{P_1 P_2}$.

3. **Orthogonality / Uncorrelated Signals:**
   If $R_{12}(\tau) = 0$ for all $\tau$, the signals $x_1(t)$ and $x_2(t)$ are said to be **uncorrelated** (or orthogonal at all shifts).

> **[ INSERT FIGURE HERE ]**
> *Figure 7.5: Cross-correlation in radar/echo ranging: (a) transmitted pulse x_1(t); (b) delayed, attenuated, and noisy received signal x_2(t) = α x_1(t − t_d) + n(t); (c) cross-correlation R_12(τ) exhibiting a sharp peak at τ = −t_d (or R_21(τ) peaking at τ = +t_d), directly revealing the round-trip delay t_d.*

---

### 7.6.2 Autocorrelation

When we correlate a signal with **itself** ($x_1 = x_2 = x$), we obtain the **autocorrelation function (ACF)** $R(\tau)$ (also written $R_{xx}(\tau)$).

#### Definitions
- **Energy Signal:**
  $$R(\tau) = \int_{-\infty}^{\infty} x(t)\,x^*(t - \tau)\,dt = \int_{-\infty}^{\infty} x(t + \tau)\,x^*(t)\,dt$$
- **Power Signal:**
  $$R(\tau) = \lim_{T\to\infty} \frac{1}{T}\int_{-T/2}^{T/2} x(t)\,x^*(t - \tau)\,dt$$
- **Periodic Signal (period $T_0$):**
  $$R(\tau) = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(t)\,x^*(t - \tau)\,dt$$

#### Properties of Autocorrelation (with Proofs)

1. **Value at the Origin ($\tau = 0$) Equals Total Energy or Average Power:**
   $$R(0) = \begin{cases} \displaystyle\int_{-\infty}^{\infty} |x(t)|^2\,dt = E, & \text{for energy signals} \\[10pt] \displaystyle\lim_{T\to\infty}\frac{1}{T}\int_{-T/2}^{T/2} |x(t)|^2\,dt = P, & \text{for power signals} \end{cases}$$

2. **Conjugate Symmetry (Even Function for Real Signals):**
   $$R(\tau) = R^*(-\tau) \quad \Longrightarrow \quad R(\tau) = R(-\tau) \text{ for real } x(t)$$
   *Proof:* Set $x_1 = x_2 = x$ in $R_{12}(\tau) = R_{21}^*(-\tau)$ to get $R(\tau) = R^*(-\tau)$. If $x(t)$ is real, $R^*(-\tau) = R(-\tau)$.

3. **Maximum Value Occurs at the Origin:**
   $$|R(\tau)| \le R(0) \qquad \forall\,\tau$$
   *Proof (for real energy signals):* For any real constant $\tau$, the integral of a squared real quantity is non-negative:
   $$\int_{-\infty}^{\infty} \big[x(t) \pm x(t - \tau)\big]^2\,dt \ge 0$$
   Expanding the square:
   $$\int_{-\infty}^{\infty} x^2(t)\,dt + \int_{-\infty}^{\infty} x^2(t - \tau)\,dt \pm 2\int_{-\infty}^{\infty} x(t)\,x(t - \tau)\,dt \ge 0$$
   Since both squared integrals equal $E = R(0)$ and the cross term is $2R(\tau)$:
   $$2R(0) \pm 2R(\tau) \ge 0 \implies -R(0) \le R(\tau) \le R(0) \implies |R(\tau)| \le R(0)$$
   *(The complex and power-signal cases follow identically from Cauchy–Schwarz: $|R(\tau)|^2 \le R(0)\,R(0) = R^2(0)$.)*

4. **Periodicity Preservation:**
   If $x(t)$ is periodic with period $T_0$, then $R(\tau)$ is **also periodic with the same period $T_0$**:
   $$R(\tau + T_0) = R(\tau)$$
   *Proof:* $R(\tau + T_0) = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(t)\,x^*(t - \tau - T_0)\,dt = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(t)\,x^*(t - \tau)\,dt = R(\tau)$.

5. **Asymptotic Value (DC Component) for Non-Periodic Power Signals:**
   If $x(t)$ has a DC mean $m_x$ and no periodic AC components, then as $\tau \to \infty$, $x(t)$ and $x(t - \tau)$ become uncorrelated, so $\lim_{\tau\to\infty} R(\tau) = |m_x|^2$.

6. **Loss of Phase Information:**
   As we will prove in Section 7.9, $R(\tau)$ depends only on $|X(\omega)|^2$. Thus, infinitely many distinct waveforms having the same magnitude spectrum but different phase spectra share the exact same autocorrelation function.

#### Worked Example 7.3: Autocorrelation of (a) a Rectangular Pulse and (b) a Sinusoid
- **(a) Rectangular pulse** $x(t) = A\,\text{rect}(t/T)$ (amplitude $A$ on $[-T/2, T/2]$):
  For $0 \le \tau \le T$, the overlap of $x(t)$ and $x(t - \tau)$ has width $T - \tau$, so $R(\tau) = A^2(T - \tau)$. By even symmetry $R(\tau) = R(-\tau)$:
  $$R(\tau) = A^2 T \left(1 - \frac{|\tau|}{T}\right), \quad |\tau| \le T \qquad (\text{and } 0 \text{ for } |\tau| > T)$$
  Notice $R(0) = A^2 T = E$, $R(\tau)$ is even, and $|R(\tau)| \le R(0)$.

- **(b) Sinusoid** $x(t) = A\cos(\omega_0 t + \theta)$ (periodic with $T_0 = 2\pi/\omega_0$):
  $$R(\tau) = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} A\cos(\omega_0 t + \theta)\,A\cos(\omega_0(t - \tau) + \theta)\,dt$$
  Using $\cos\alpha\cos\beta = \frac{1}{2}[\cos(\alpha - \beta) + \cos(\alpha + \beta)]$:
  $$R(\tau) = \frac{A^2}{2T_0}\int_{-T_0/2}^{T_0/2} \big[\cos(\omega_0\tau) + \cos(2\omega_0 t - \omega_0\tau + 2\theta)\big]\,dt = \frac{A^2}{2}\cos(\omega_0\tau)$$
  Notice that $R(0) = \frac{A^2}{2} = P$, $R(\tau)$ is periodic with period $T_0$, and the phase $\theta$ is completely eliminated!

> **[ INSERT FIGURE HERE ]**
> *Figure 7.6: Autocorrelation examples: (a) Rectangular pulse x(t) = A rect(t/T) and its triangular autocorrelation R(τ) = A²T(1 − |τ|/T) peaking at R(0) = E = A²T; (b) Sinusoid x(t) = A cos(ω_0 t + θ) and its periodic autocorrelation R(τ) = (A²/2)cos(ω_0 τ) peaking at R(0) = P = A²/2.*

---

## 7.7 Energy Density Spectrum

For a finite-energy signal $x(t)$ with Fourier Transform $X(\omega)$, **Parseval's (Rayleigh's) Energy Theorem** states:
$$E = \int_{-\infty}^{\infty} |x(t)|^2\,dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} |X(\omega)|^2\,d\omega = \int_{-\infty}^{\infty} |X(f)|^2\,df$$

This motivates defining the **Energy Spectral Density (ESD)** (or **Energy Density Spectrum**), denoted $\Psi_x(\omega)$ (or $E_x(\omega)$):
$$\Psi_x(\omega) = |X(\omega)|^2 \qquad \big(\text{or } \Psi_x(f) = |X(f)|^2\big)$$

**Physical Interpretation:**
The quantity $\frac{1}{2\pi}\Psi_x(\omega)\,d\omega$ (or $\Psi_x(f)\,df$) represents the **energy of the signal $x(t)$ contained in the infinitesimal frequency band** $[\omega, \omega + d\omega]$. Integrating over all frequencies recovers the total energy $E$:
$$E = \frac{1}{2\pi}\int_{-\infty}^{\infty} \Psi_x(\omega)\,d\omega$$
And the energy inside a passband $[\omega_1, \omega_2]$ (counting both positive and negative frequencies for real signals) is:
$$E_{[\omega_1, \omega_2]} = \frac{1}{\pi}\int_{\omega_1}^{\omega_2} \Psi_x(\omega)\,d\omega$$

#### Properties of ESD
1. **Real and Non-Negative:** $\Psi_x(\omega) = |X(\omega)|^2 \ge 0$ for all $\omega$.
2. **Even Symmetry (for real $x(t)$):** Since $X(-\omega) = X^*(\omega)$, $\Psi_x(-\omega) = |X(-\omega)|^2 = |X(\omega)|^2 = \Psi_x(\omega)$.
3. **Phase-Blind:** $\Psi_x(\omega)$ depends only on $|X(\omega)|$, discarding all phase information $\angle X(\omega)$.
4. **LTI System Input–Output Relation:** Since $Y(\omega) = H(\omega)\,X(\omega)$, taking the squared magnitude gives:
   $$\Psi_y(\omega) = |H(\omega)|^2\,\Psi_x(\omega)$$

> **[ INSERT FIGURE HERE ]**
> *Figure 7.7: Energy Spectral Density (ESD): (a) Magnitude spectrum |X(ω)| and ESD Ψ_x(ω) = |X(ω)|², showing the shaded energy in a frequency band [ω_1, ω_2]; (b) Filtering through an LTI system |H(ω)|² yielding Ψ_y(ω) = |H(ω)|² Ψ_x(ω).*

---

## 7.8 Power Density Spectrum

Power signals (such as sinusoids, periodic waves, and stationary random noise) have **infinite energy** ($E = \infty$), so their classical Fourier Transform $X(\omega)$ may not converge, and the ESD $\Psi_x(\omega)$ is undefined. Instead, we characterize how **average power** $P$ is distributed across frequency.

#### Derivation via Time-Truncation
1. Truncate the power signal $x(t)$ to a finite observation window $[-T/2, T/2]$:
   $$x_T(t) = x(t)\,\text{rect}\!\left(\frac{t}{T}\right) = \begin{cases} x(t), & |t| \le T/2 \\ 0, & |t| > T/2 \end{cases}$$
2. Because $x_T(t)$ has finite duration (and finite amplitude), it is an **energy signal** with Fourier Transform $X_T(\omega) = \mathcal{F}\{x_T(t)\}$. By Parseval's theorem, its energy is:
   $$E_T = \int_{-T/2}^{T/2} |x(t)|^2\,dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} |X_T(\omega)|^2\,d\omega$$
3. Divide both sides by $T$ to obtain the average power over $[-T/2, T/2]$, and take the limit $T \to \infty$:
   $$P = \lim_{T\to\infty}\frac{1}{T}\int_{-T/2}^{T/2} |x(t)|^2\,dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} \left[\lim_{T\to\infty}\frac{|X_T(\omega)|^2}{T}\right] d\omega$$

This defines the **Power Spectral Density (PSD)** (or **Power Density Spectrum**), denoted $S_x(\omega)$ (or $P_x(\omega)$):
$$S_x(\omega) = \lim_{T\to\infty} \frac{|X_T(\omega)|^2}{T}$$

Thus, total average power is:
$$P = \frac{1}{2\pi}\int_{-\infty}^{\infty} S_x(\omega)\,d\omega = \int_{-\infty}^{\infty} S_x(f)\,df$$

#### Special Case: Periodic Power Signals
If $x(t)$ is periodic with period $T_0 = 2\pi/\omega_0$ and exponential Fourier series $x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$, its average power is $P = \sum_{n=-\infty}^{\infty} |c_n|^2$ (Parseval's power relation). Consequently, all power is concentrated at discrete harmonic frequencies $n\omega_0$, and the PSD is a **line spectrum of impulses**:
$$S_x(\omega) = 2\pi \sum_{n=-\infty}^{\infty} |c_n|^2\,\delta(\omega - n\omega_0)$$
Checking the integral: $\frac{1}{2\pi}\int_{-\infty}^{\infty} S_x(\omega)\,d\omega = \sum_{n=-\infty}^{\infty} |c_n|^2 = P$.

#### Properties of PSD
1. **Real and Non-Negative:** $S_x(\omega) \ge 0$ for all $\omega$.
2. **Even Symmetry (for real $x(t)$):** $S_x(-\omega) = S_x(\omega)$.
3. **LTI System Input–Output Relation:** Passing a power signal through an LTI system $H(\omega)$ yields:
   $$S_y(\omega) = |H(\omega)|^2\,S_x(\omega)$$
   *(This is the foundation of noise-power calculations in filters and receivers.)*

> **[ INSERT FIGURE HERE ]**
> *Figure 7.8: Power Spectral Density (PSD): (a) Continuous PSD S_x(ω) of a non-periodic/band-limited random power signal; (b) Discrete impulse (line) PSD S_x(ω) = 2π Σ |c_n|² δ(ω − nω_0) of a periodic power signal.*

---

## 7.9 Relation between Autocorrelation Function and Energy/Power Spectral Density Function

The **Wiener–Khinchin Theorem** establishes one of the deepest bridges in signal analysis: the **autocorrelation function $R(\tau)$** (a time-domain lag function) and the **spectral density** ($\Psi_x(\omega)$ for energy signals, $S_x(\omega)$ for power signals) form a **Fourier Transform pair**.

### 7.9.1 Relation between ESD and Autocorrelation Function $R(\tau)$

**Theorem (Wiener–Khinchin for Energy Signals):**
For any finite-energy signal $x(t)$, its autocorrelation function $R(\tau)$ and its Energy Spectral Density $\Psi_x(\omega) = |X(\omega)|^2$ are Fourier Transform pairs:
$$R(\tau) \;\xleftrightarrow{\;\mathcal{F}\;}\; \Psi_x(\omega) = |X(\omega)|^2$$
Explicitly:
$$\Psi_x(\omega) = \int_{-\infty}^{\infty} R(\tau)\,e^{-j\omega\tau}\,d\tau \qquad \text{and} \qquad R(\tau) = \frac{1}{2\pi}\int_{-\infty}^{\infty} \Psi_x(\omega)\,e^{j\omega\tau}\,d\omega$$

**Complete Step-by-Step Proof:**
Start with the Fourier Transform of $R(\tau) = \int_{-\infty}^{\infty} x(t)\,x^*(t - \tau)\,dt$:
$$\mathcal{F}\{R(\tau)\} = \int_{-\infty}^{\infty} \left[\int_{-\infty}^{\infty} x(t)\,x^*(t - \tau)\,dt\right] e^{-j\omega\tau}\,d\tau$$
Interchange the order of integration:
$$\mathcal{F}\{R(\tau)\} = \int_{-\infty}^{\infty} x(t) \left[\int_{-\infty}^{\infty} x^*(t - \tau)\,e^{-j\omega\tau}\,d\tau\right] dt$$
In the inner integral, substitute $u = t - \tau$, so $\tau = t - u$ and $d\tau = -du$ (as $\tau: -\infty \to \infty$, $u: \infty \to -\infty$, which reverses the limits and cancels the minus sign):
$$\mathcal{F}\{R(\tau)\} = \int_{-\infty}^{\infty} x(t) \left[\int_{-\infty}^{\infty} x^*(u)\,e^{-j\omega(t - u)}\,du\right] dt$$
Factor $e^{-j\omega t}$ out of the inner integral:
$$\mathcal{F}\{R(\tau)\} = \left[\int_{-\infty}^{\infty} x(t)\,e^{-j\omega t}\,dt\right] \left[\int_{-\infty}^{\infty} x^*(u)\,e^{j\omega u}\,du\right]$$
Note that $\int_{-\infty}^{\infty} x^*(u)\,e^{j\omega u}\,du = \left[\int_{-\infty}^{\infty} x(u)\,e^{-j\omega u}\,du\right]^* = X^*(\omega)$. Therefore:
$$\mathcal{F}\{R(\tau)\} = X(\omega)\,X^*(\omega) = |X(\omega)|^2 = \Psi_x(\omega)$$

**Immediate Consequence (Parseval's Theorem):**
Setting $\tau = 0$ in the inverse transform $R(\tau) = \frac{1}{2\pi}\int_{-\infty}^{\infty} \Psi_x(\omega)\,e^{j\omega\tau}\,d\omega$ gives:
$$R(0) = \int_{-\infty}^{\infty} |x(t)|^2\,dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} |X(\omega)|^2\,d\omega = E$$

---

### 7.9.2 Relation between Autocorrelation Function $R(\tau)$ and Power Spectral Density (PSD)

**Theorem (Wiener–Khinchin for Power Signals):**
For any power signal $x(t)$, its autocorrelation function $R(\tau)$ and its Power Spectral Density $S_x(\omega)$ form a Fourier Transform pair:
$$R(\tau) \;\xleftrightarrow{\;\mathcal{F}\;}\; S_x(\omega)$$
Explicitly:
$$S_x(\omega) = \int_{-\infty}^{\infty} R(\tau)\,e^{-j\omega\tau}\,d\tau \qquad \text{and} \qquad R(\tau) = \frac{1}{2\pi}\int_{-\infty}^{\infty} S_x(\omega)\,e^{j\omega\tau}\,d\omega$$

**Complete Step-by-Step Proof:**
Let $x_T(t) = x(t)\,\text{rect}(t/T)$ be the truncated finite-energy version of $x(t)$, with Fourier Transform $X_T(\omega)$. Define the time-averaged autocorrelation of the truncated signal:
$$R_T(\tau) = \frac{1}{T}\int_{-\infty}^{\infty} x_T(t)\,x_T^*(t - \tau)\,dt$$
Since $x_T(t)$ is an energy signal, we can apply the energy-signal result from Section 7.9.1 directly to $\int_{-\infty}^{\infty} x_T(t)\,x_T^*(t - \tau)\,dt$:
$$\mathcal{F}\{R_T(\tau)\} = \frac{1}{T}\,\mathcal{F}\!\left\{\int_{-\infty}^{\infty} x_T(t)\,x_T^*(t - \tau)\,dt\right\} = \frac{|X_T(\omega)|^2}{T}$$
Now take the limit $T \to \infty$ on both sides:
- On the left-hand side, $\lim_{T\to\infty} R_T(\tau) = \lim_{T\to\infty}\frac{1}{T}\int_{-T/2}^{T/2} x(t)\,x^*(t - \tau)\,dt = R(\tau)$.
- On the right-hand side, $\lim_{T\to\infty}\frac{|X_T(\omega)|^2}{T} = S_x(\omega)$ by definition of PSD.

Assuming the limit and Fourier integral may be interchanged:
$$\mathcal{F}\{R(\tau)\} = \int_{-\infty}^{\infty} R(\tau)\,e^{-j\omega\tau}\,d\tau = S_x(\omega)$$
and by Fourier inversion:
$$R(\tau) = \frac{1}{2\pi}\int_{-\infty}^{\infty} S_x(\omega)\,e^{j\omega\tau}\,d\omega$$

**Verification for Periodic Signals:**
For $x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$, direct integration gives $R(\tau) = \sum_{n=-\infty}^{\infty} |c_n|^2 e^{jn\omega_0 \tau}$. Taking the Fourier Transform term-by-term ($\mathcal{F}\{e^{jn\omega_0\tau}\} = 2\pi\delta(\omega - n\omega_0)$) yields $S_x(\omega) = 2\pi\sum_{n=-\infty}^{\infty} |c_n|^2 \delta(\omega - n\omega_0)$, matching Section 7.8!

> **[ INSERT FIGURE HERE ]**
> *Figure 7.9: The Wiener–Khinchin Theorem: R(τ) and the spectral density (Ψ_x(ω) for energy signals, S_x(ω) for power signals) form a Fourier Transform pair, with τ = 0 yielding total energy E or average power P.*

---

## 7.10 Relation between Convolution and Correlation

Comparing the definitions of convolution and cross-correlation reveals a direct algebraic identity:

- **Convolution:** $(x_1 * x_2)(\tau) = \displaystyle\int_{-\infty}^{\infty} x_1(t)\,x_2(\tau - t)\,dt$
- **Cross-Correlation:** $R_{12}(\tau) = \displaystyle\int_{-\infty}^{\infty} x_1(t)\,x_2^*(t - \tau)\,dt$

Notice that $t - \tau = -(\tau - t)$. Therefore, for **real signals**:
$$R_{12}(\tau) = \int_{-\infty}^{\infty} x_1(t)\,x_2\big(-(\tau - t)\big)\,dt = x_1(\tau) * x_2(-\tau)$$
and for **complex signals**:
$$R_{12}(\tau) = x_1(\tau) * x_2^*(-\tau)$$

Similarly:
- $R_{21}(\tau) = x_2(\tau) * x_1^*(-\tau)$
- **Autocorrelation:** $R_{xx}(\tau) = x(\tau) * x^*(-\tau)$ (for real signals: $R_{xx}(\tau) = x(\tau) * x(-\tau)$).

#### Frequency-Domain Consequence
Applying the Time Convolution Theorem (Section 7.4.1) and the time-reversal/conjugation property $\mathcal{F}\{x_2^*(-t)\} = X_2^*(\omega)$:
$$\mathcal{F}\{R_{12}(\tau)\} = X_1(\omega)\,X_2^*(\omega) = \Psi_{12}(\omega) \quad (\text{Cross-Energy Spectral Density})$$
When $x_1 = x_2 = x$, this reduces to $X(\omega)X^*(\omega) = |X(\omega)|^2 = \Psi_x(\omega)$, giving an immediate alternative proof of the Wiener–Khinchin theorem!

#### Operational Difference & Matched Filter Realization
- **Graphical difference:** To compute $x_1(\tau) * x_2(\tau)$, we **fold** $x_2$ to $x_2(-\tau)$, shift, multiply, and integrate. To compute $R_{12}(\tau) = x_1(\tau) * x_2(-\tau)$, the two folds cancel out, so we **shift $x_2$ without folding**, multiply, and integrate.
- **Matched Filter:** An LTI system with impulse response $h(t) = x_2^*(-t)$ (or its causal delayed version $h(t) = x_2^*(T_0 - t)$) produces an output $y(t) = x_1(t) * h(t) = R_{12}(t)$ (or $R_{12}(t - T_0)$). Thus, **a correlator can be physically implemented as an LTI filter**!

> **[ INSERT FIGURE HERE ]**
> *Figure 7.10: (a) Graphical contrast: convolution folds x_2 before shifting, whereas cross-correlation shifts x_2 without folding. (b) Realizing cross-correlation R_12(t) as an LTI matched filter with impulse response h(t) = x_2*(−t).*

---

## 7.11 Detection of Periodic Signals in the Presence of Noise by Correlation

In radar, sonar, biomedical engineering (e.g., fetal ECG), and deep-space communications, a weak periodic signal $s(t)$ (period $T_0$) is often buried in strong additive random noise $n(t)$:
$$r(t) = s(t) + n(t)$$
We assume $n(t)$ has zero mean ($\mathbb{E}[n(t)] = 0$) and is **uncorrelated** with the signal $s(t)$, so their cross-correlations vanish:
$$R_{sn}(\tau) = R_{ns}(\tau) = 0 \qquad \forall\,\tau$$

### 7.11.1 Detection by Autocorrelation

When we do **not** have a clean local copy of $s(t)$ (or do not know its exact frequency/waveform), we compute the **autocorrelation of the received signal** $r(t)$:
$$R_{rr}(\tau) = \lim_{T\to\infty}\frac{1}{T}\int_{-T/2}^{T/2} [s(t) + n(t)]\,[s(t - \tau) + n(t - \tau)]\,dt$$
Expanding the product into four terms:
$$R_{rr}(\tau) = R_{ss}(\tau) + R_{sn}(\tau) + R_{ns}(\tau) + R_{nn}(\tau)$$
Since $s(t)$ and $n(t)$ are uncorrelated ($R_{sn}(\tau) = R_{ns}(\tau) = 0$):
$$R_{rr}(\tau) = R_{ss}(\tau) + R_{nn}(\tau)$$

Now examine the behaviour of the two terms as $|\tau|$ increases:
1. **Noise autocorrelation $R_{nn}(\tau)$:** For broadband or white noise, samples separated by more than the noise correlation time $\tau_c$ are uncorrelated. Thus, $R_{nn}(\tau)$ has a large spike at $\tau = 0$ (equal to the noise power $P_n$), but **decays rapidly to $0$** for $|\tau| > \tau_c$.
2. **Signal autocorrelation $R_{ss}(\tau)$:** Because $s(t)$ is periodic with period $T_0$, $R_{ss}(\tau)$ is **strictly periodic with period $T_0$ for all $\tau \in (-\infty, \infty)$**!

**Result:** For lags $|\tau| > \tau_c$, the noise term vanishes and:
$$R_{rr}(\tau) \approx R_{ss}(\tau)$$
Even when $s(t)$ is completely invisible in $r(t)$ due to low SNR, $R_{rr}(\tau)$ clearly reveals the **presence** of the periodic signal, its **period $T_0$**, and its **power $P_s = R_{ss}(0)$** (by extrapolating the periodic peaks back to $\tau = 0$).
*(Limitation: Autocorrelation cannot recover the phase or exact waveshape of $s(t)$.)*

---

### 7.11.2 Detection by Cross Correlation

When we **do** have a clean local reference signal $s_{\text{ref}}(t)$ (e.g., a locally generated sinusoid, known PN code, or transmitted radar pulse) of the expected period/shape, we compute the **cross-correlation** between the noisy received signal $r(t)$ and $s_{\text{ref}}(t)$:
$$R_{r,s_{\text{ref}}}(\tau) = \lim_{T\to\infty}\frac{1}{T}\int_{-T/2}^{T/2} [s(t) + n(t)]\,s_{\text{ref}}^*(t - \tau)\,dt = R_{s,s_{\text{ref}}}(\tau) + R_{n,s_{\text{ref}}}(\tau)$$

Because the random noise $n(t)$ is completely uncorrelated with the deterministic local reference $s_{\text{ref}}(t)$:
$$R_{n,s_{\text{ref}}}(\tau) = 0 \qquad \text{for \textbf{all} } \tau \text{ (including } \tau = 0\text{)!}$$
Therefore:
$$R_{r,s_{\text{ref}}}(\tau) = R_{s,s_{\text{ref}}}(\tau)$$

**Advantages over Autocorrelation:**
- **Zero noise bias even at $\tau = 0$** (unlike $R_{rr}(0)$ which has the $P_n$ spike).
- **Higher output SNR** when finite integration time $T$ is used (noise variance is smaller because we correlate noise with a clean signal rather than noise with itself).
- **Phase / Delay Recovery:** The lag $\tau$ at which $R_{r,s_{\text{ref}}}(\tau)$ peaks directly measures the **arrival time delay** (or phase offset) between $s(t)$ and $s_{\text{ref}}(t)$.

> **[ INSERT FIGURE HERE ]**
> *Figure 7.11: Detecting a periodic signal in noise: (a) noisy received signal r(t) = s(t) + n(t) where s(t) is buried; (b) autocorrelation R_rr(τ) showing a large noise spike at τ = 0 that decays for |τ| > τ_c, leaving periodic R_ss(τ); (c) cross-correlation R_{r, s_ref}(τ) completely suppressing the noise across all τ, including τ = 0.*

---

## 7.12 Extraction of a Signal from Noise by Filtering

While correlation *detects* the presence, period, and delay of a signal in noise, **filtering** actually **extracts (reconstructs) the waveform $s(t)$** from $r(t) = s(t) + n(t)$ in real time.

### 1. Frequency-Domain Filtering (Spectral Separation)
Because $s(t)$ and $n(t)$ are uncorrelated, their Power Spectral Densities add:
$$S_r(\omega) = S_s(\omega) + S_n(\omega)$$
Passing $r(t)$ through an LTI filter with frequency response $H(\omega)$ produces output $y(t) = \hat{s}(t) + n_o(t)$, where:
$$P_{\text{signal, out}} = \frac{1}{2\pi}\int_{-\infty}^{\infty} |H(\omega)|^2\,S_s(\omega)\,d\omega, \qquad P_{\text{noise, out}} = \frac{1}{2\pi}\int_{-\infty}^{\infty} |H(\omega)|^2\,S_n(\omega)\,d\omega$$

- **Bandpass / Lowpass Filtering:** If $s(t)$ is band-limited to $|\omega| \le \omega_B$ while $n(t)$ is broadband, an ideal lowpass filter with cutoff $\omega_B$ passes $100\%$ of $s(t)$ while rejecting all noise power outside $[-\omega_B, \omega_B]$.
- **Comb Filtering (for Periodic Signals):** A periodic signal has power only at discrete harmonics $n\omega_0$. A **comb filter** with narrow passbands centered at $n\omega_0$ passes the periodic signal and rejects broadband noise between the harmonics. *(In the time domain, this is equivalent to **synchronous time-averaging** over $M$ periods, which improves power SNR by a factor of $M$.)*

### 2. Optimal Mean-Square Filtering (Non-Causal Wiener Filter)
When $S_s(\omega)$ and $S_n(\omega)$ overlap in frequency, we cannot separate them perfectly with an ideal brick-wall filter. Instead, we seek the LTI filter $H_{\text{opt}}(\omega)$ that minimizes the mean-square estimation error $\mathbb{E}\big[|s(t) - y(t)|^2\big]$:
$$H_{\text{opt}}(\omega) = \frac{S_s(\omega)}{S_s(\omega) + S_n(\omega)} = \frac{\text{SNR}(\omega)}{1 + \text{SNR}(\omega)}$$
where $\text{SNR}(\omega) = S_s(\omega) / S_n(\omega)$.
- Where the signal dominates ($\text{SNR}(\omega) \gg 1$), $H_{\text{opt}}(\omega) \approx 1$ (passes the frequency).
- Where noise dominates ($\text{SNR}(\omega) \ll 1$), $H_{\text{opt}}(\omega) \approx 0$ (attenuates the frequency).

### 3. Matched Filtering (Maximizing Peak SNR for Known Pulses)
When $s(t)$ is a known finite-energy pulse of energy $E_s$ in white noise of PSD $S_n(\omega) = N_0/2$, and we want to maximize the instantaneous output SNR at $t = T_0$, the optimal filter is the **matched filter**:
$$h_{\text{opt}}(t) = s^*(T_0 - t) \;\xleftrightarrow{\;\mathcal{F}\;}\; H_{\text{opt}}(\omega) = S^*(\omega)\,e^{-j\omega T_0}$$
which achieves the maximum possible output SNR of $\text{SNR}_{\max} = \dfrac{2E_s}{N_0}$.

> **[ INSERT FIGURE HERE ]**
> *Figure 7.12: Extraction of a signal from noise by filtering: (a) PSDs S_s(ω) and S_n(ω) with an overlaid extraction filter |H(ω)|² (lowpass/Wiener) passing the signal band and attenuating out-of-band noise; (b) LTI extraction block diagram producing the cleaned waveform ŝ(t) ≈ s(t).*
