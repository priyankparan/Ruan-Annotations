---
subject: "Network Theory"
topic: 13
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[12-Two-Port-Networks|← Previous]] | [[14-Filters-and-Attenuators|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 13. Fourier Analysis

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Fourier Analysis))
    Fourier Series Representations
      Dirichlet Existence Conditions
      Trigonometric Fourier Series
      Exponential Complex Fourier Series
      Amplitude and Phase Harmonic Form
    Waveform Symmetries
      Even and Odd Symmetry
      Half-Wave and Quarter-Wave Symmetry
      Hidden DC Offset Symmetry
      Standard Waveform Expansions
    Fourier Series Properties and Power
      Linearity Time-Shift Scaling
      Differentiation and Integration
      Parsevals Theorem and Harmonic Power
      Total Harmonic Distortion THD
      Gibbs Phenomenon
    Frequency Line Spectra
      Single-Sided Amplitude and Phase Spectra
      Double-Sided Exponential Spectra
    Continuous-Time Fourier Transform
      Limit from Periodic to Aperiodic
      Transform Pairs and Singularity Transforms
      Time-Frequency Properties and Parseval
      Periodic Signal Impulse Spectra
    Circuit Applications
      Harmonic Phasor Steady-State Analysis
      Non-Sinusoidal Power and Power Factor
      Fourier vs Laplace Correspondence
```

---

## 13.1 Fourier Series

Introduced by Joseph Fourier in 1822, **Fourier series analysis** decomposes any practical periodic non-sinusoidal waveform $f(t)$ of fundamental period $T$ (fundamental angular frequency $\omega_0 = 2\pi / T = 2\pi f_0$) into an infinite orthogonal sum of a DC average component and sinusoidal harmonics at integer multiples $n\omega_0$ ($n = 1, 2, 3, \dots$). By linearity and superposition, steady-state AC circuit analysis can then solve non-sinusoidal periodic excitations one harmonic frequency at a time.

### 13.1.1 Periodic functions and Dirichlet conditions

A periodic function $f(t) = f(t + T)$ possesses a convergent Fourier series representation if it satisfies the **Dirichlet conditions** over any single period $T$:
1. $f(t)$ is single-valued everywhere.
2. $f(t)$ is **absolutely integrable** over one period: $\int_{t_0}^{t_0 + T} |f(t)|\, dt < \infty$.
3. $f(t)$ has at most a **finite number of maxima and minima** within one period.
4. $f(t)$ has at most a **finite number of finite jump discontinuities** within one period. (At any jump discontinuity $t = t_d$, the Fourier series converges to the **arithmetic midpoint** $\frac{1}{2}[f(t_d^-) + f(t_d^+)]$.)

### 13.1.2 Trigonometric Fourier series

Every periodic signal satisfying Dirichlet's conditions expands into the **trigonometric Fourier series**:

$$f(t) = a_0 + \sum_{n=1}^{\infty} \Big[a_n \cos(n\omega_0 t) + b_n \sin(n\omega_0 t)\Big]$$

where $a_0$ is the DC (average) component, $n = 1$ gives the **fundamental component** at $\omega_0$, and $n = 2, 3, \dots$ give the **$n$-th harmonics** at $n\omega_0$.

### 13.1.3 Evaluation of Fourier coefficients

Using the orthogonality of sines and cosines over any full period $[t_0, t_0 + T]$ ($\int_{t_0}^{t_0+T}\cos(m\omega_0 t)\cos(n\omega_0 t)\, dt = \frac{T}{2}\delta_{mn}$, $\int_{t_0}^{t_0+T}\sin(m\omega_0 t)\sin(n\omega_0 t)\, dt = \frac{T}{2}\delta_{mn}$, and $\int_{t_0}^{t_0+T}\cos(m\omega_0 t)\sin(n\omega_0 t)\, dt = 0$ for $m,n \ge 1$):

$$a_0 = \frac{1}{T}\int_{t_0}^{t_0 + T} f(t)\, dt$$

$$a_n = \frac{2}{T}\int_{t_0}^{t_0 + T} f(t)\cos(n\omega_0 t)\, dt, \qquad b_n = \frac{2}{T}\int_{t_0}^{t_0 + T} f(t)\sin(n\omega_0 t)\, dt \qquad (n = 1, 2, 3, \dots)$$

### 13.1.4 Exponential (complex) Fourier series

Applying Euler's identities $\cos(n\omega_0 t) = \frac{e^{jn\omega_0 t} + e^{-jn\omega_0 t}}{2}$ and $\sin(n\omega_0 t) = \frac{e^{jn\omega_0 t} - e^{-jn\omega_0 t}}{2j}$ yields the compact **complex exponential Fourier series** summed over all positive and negative integers $n \in (-\infty, \infty)$:

$$f(t) = \sum_{n=-\infty}^{\infty} c_n\, e^{j n \omega_0 t}, \qquad c_n = \frac{1}{T}\int_{t_0}^{t_0 + T} f(t)\, e^{-j n \omega_0 t}\, dt$$

For any real-valued time signal $f(t) \in \mathbb{R}$, the complex Fourier coefficients exhibit **conjugate symmetry**:

$$c_{-n} = c_n^* \qquad \Longleftrightarrow \qquad |c_{-n}| = |c_n|, \quad \angle c_{-n} = -\angle c_n$$

### 13.1.5 Relation between trigonometric and exponential forms

$$c_0 = a_0, \qquad c_n = \frac{a_n - j b_n}{2}, \qquad c_{-n} = \frac{a_n + j b_n}{2} \qquad (n \ge 1)$$

$$a_n = c_n + c_{-n} = 2\operatorname{Re}\{c_n\}, \qquad b_n = j(c_n - c_{-n}) = -2\operatorname{Im}\{c_n\}$$

### 13.1.6 Amplitude and phase (harmonic) form

Combining $a_n\cos(n\omega_0 t) + b_n\sin(n\omega_0 t)$ into a single cosine with amplitude $A_n$ and phase $\theta_n$ gives the **compact trigonometric (harmonic) form**:

$$f(t) = A_0 + \sum_{n=1}^{\infty} A_n \cos(n\omega_0 t + \theta_n)$$

where:

$$A_0 = a_0 = c_0, \qquad A_n = \sqrt{a_n^2 + b_n^2} = 2|c_n|, \qquad \theta_n = \operatorname{atan2}(-b_n, a_n) = \angle c_n$$

---

## 13.2 Symmetry Properties

Recognizing waveform symmetry eliminates unnecessary integrals and reveals immediately which harmonic frequencies vanish identically.

### 13.2.1 Even symmetry

* **Condition:** $f(-t) = f(t)$ (mirror symmetric about the vertical $t = 0$ axis).
* **Fourier Simplification:** Contains **only DC and cosine terms** ($b_n = 0$ for all $n$; $c_n$ is purely real):
  $$a_0 = \frac{2}{T}\int_{0}^{T/2} f(t)\, dt, \qquad a_n = \frac{4}{T}\int_{0}^{T/2} f(t)\cos(n\omega_0 t)\, dt, \qquad b_n = 0$$

### 13.2.2 Odd symmetry

* **Condition:** $f(-t) = -f(t)$ (anti-symmetric through the origin).
* **Fourier Simplification:** Contains **only sine terms** ($a_0 = 0$ and $a_n = 0$ for all $n$; $c_n$ is purely imaginary):
  $$a_0 = 0, \qquad a_n = 0, \qquad b_n = \frac{4}{T}\int_{0}^{T/2} f(t)\sin(n\omega_0 t)\, dt$$

### 13.2.3 Half-wave symmetry

* **Condition:** $f\left(t \pm \frac{T}{2}\right) = -f(t)$ (the negative half-cycle is an inverted replica of the positive half-cycle shifted by $T/2$).
* **Fourier Simplification:** Contains **zero DC component ($a_0 = 0$) and ONLY ODD harmonics ($n = 1, 3, 5, \dots$)**; all even harmonics vanish identically ($a_n = b_n = c_n = 0$ for $n = 2, 4, 6, \dots$):
  $$a_n = \frac{4}{T}\int_{0}^{T/2} f(t)\cos(n\omega_0 t)\, dt, \qquad b_n = \frac{4}{T}\int_{0}^{T/2} f(t)\sin(n\omega_0 t)\, dt \qquad (n \text{ odd only})$$

### 13.2.4 Quarter-wave symmetry

* **Condition:** Possesses **both** half-wave symmetry ($f(t \pm T/2) = -f(t)$) **and** either even symmetry ($f(-t) = f(t)$) or odd symmetry ($f(-t) = -f(t)$).
* **Fourier Simplification:** Integration collapses to a **single quarter period $[0, T/4]$**:
  * **Even Quarter-Wave:** $a_n = \frac{8}{T}\int_{0}^{T/4} f(t)\cos(n\omega_0 t)\, dt$ ($n$ odd only), $b_n = 0$.
  * **Odd Quarter-Wave:** $b_n = \frac{8}{T}\int_{0}^{T/4} f(t)\sin(n\omega_0 t)\, dt$ ($n$ odd only), $a_n = 0$.

### 13.2.5 Hidden symmetry

If a waveform does not appear symmetric solely because it rides on a nonzero DC offset $A_{\text{DC}}$, subtracting its average value $g(t) = f(t) - A_{\text{DC}}$ often exposes pure even, odd, or half-wave symmetry in $g(t)$ (for example, a unipolar $0\text{-to-}V_m$ square wave equals $\frac{V_m}{2}$ plus a bipolar $\pm\frac{V_m}{2}$ odd half-wave symmetric square wave).

![Figure 13.1](./assets/Figure-13.1.png)
> *Figure 13.1: Canonical periodic waveform symmetries illustrating (a) even symmetry ($b_n = 0$), (b) odd symmetry ($a_0 = a_n = 0$), (c) half-wave symmetry (odd harmonics only), and (d) odd quarter-wave symmetry.*

### 13.2.6 Fourier series of common waveforms

| Waveform (Peak $V_m$, Period $T = 2\pi/\omega_0$) | Symmetry | Trigonometric Fourier Series Expansion | Roll-Off Rate |
| :--- | :--- | :--- | :--- |
| **Bipolar Square Wave** ($\pm V_m$, odd) | Odd Quarter-Wave | $\dfrac{4 V_m}{\pi}\left[\sin(\omega_0 t) + \dfrac{1}{3}\sin(3\omega_0 t) + \dfrac{1}{5}\sin(5\omega_0 t) + \dots\right]$ | $1/n$ ($-20\text{ dB/dec}$) |
| **Bipolar Triangular Wave** ($\pm V_m$, even) | Even Quarter-Wave | $\dfrac{8 V_m}{\pi^2}\left[\cos(\omega_0 t) + \dfrac{1}{9}\cos(3\omega_0 t) + \dfrac{1}{25}\cos(5\omega_0 t) + \dots\right]$ | $1/n^2$ ($-40\text{ dB/dec}$) |
| **Sawtooth Wave** ($0\text{ to }V_m$, ramp) | Hidden Odd | $\dfrac{V_m}{2} - \dfrac{V_m}{\pi}\left[\sin(\omega_0 t) + \dfrac{1}{2}\sin(2\omega_0 t) + \dfrac{1}{3}\sin(3\omega_0 t) + \dots\right]$ | $1/n$ ($-20\text{ dB/dec}$) |
| **Half-Wave Rectified Sine** ($V_m\sin\omega_0 t$, $0 \le t \le T/2$) | None | $\dfrac{V_m}{\pi} + \dfrac{V_m}{2}\sin(\omega_0 t) - \dfrac{2V_m}{\pi}\left[\dfrac{\cos(2\omega_0 t)}{3} + \dfrac{\cos(4\omega_0 t)}{15} + \dfrac{\cos(6\omega_0 t)}{35} + \dots\right]$ | $1/n^2$ ($-40\text{ dB/dec}$) |
| **Full-Wave Rectified Sine** ($V_m|\sin\omega_0 t|$) | Even | $\dfrac{2 V_m}{\pi} - \dfrac{4 V_m}{\pi}\left[\dfrac{\cos(2\omega_0 t)}{3} + \dfrac{\cos(4\omega_0 t)}{15} + \dfrac{\cos(6\omega_0 t)}{35} + \dots\right]$ | $1/n^2$ ($-40\text{ dB/dec}$) |
| **Periodic Rectangular Pulse Train** (width $\tau$, period $T$) | Even | $c_n = \dfrac{V_m \tau}{T}\,\operatorname{sinc}\left(\dfrac{n\tau}{T}\right) = \dfrac{V_m \tau}{T}\dfrac{\sin(n\pi\tau/T)}{n\pi\tau/T}$ | $\operatorname{sinc}$ envelope |

---

## 13.3 Properties of Fourier Series

### 13.3.1 Linearity, time shifting, time scaling

If $f(t) \leftrightarrow c_n$ (period $T$, fundamental $\omega_0 = 2\pi/T$):
1. **Linearity:** $\alpha f_1(t) + \beta f_2(t) \leftrightarrow \alpha c_{1,n} + \beta c_{2,n}$.
2. **Time Shifting ($t \to t - t_0$):** Preserves harmonic magnitudes $|c_n|$ while adding a linear phase shift $-n\omega_0 t_0$:
   $$f(t - t_0) \quad \Longleftrightarrow \quad c_n\, e^{-j n \omega_0 t_0}$$
3. **Time Reversal ($t \to -t$):** $f(-t) \leftrightarrow c_{-n}$ (which equals $c_n^*$ for real signals).

### 13.3.2 Differentiation and integration

* **Time Differentiation:** Multiplying each exponential term $e^{jn\omega_0 t}$ by $jn\omega_0$ boosts higher harmonics proportionally to $n$:
  $$\frac{df(t)}{dt} \quad \Longleftrightarrow \quad (j n \omega_0)\, c_n$$
  *(Consequently, a waveform whose $k$-th derivative contains jump discontinuities has Fourier coefficients decaying as $1/n^{k+1}$!)*
* **Time Integration (valid when $c_0 = 0$):** Divides each harmonic by $jn\omega_0$, smoothing the waveform and accelerating high-frequency roll-off:
  $$\int_{-\infty}^{t} f(\tau)\, d\tau \quad \Longleftrightarrow \quad \frac{c_n}{j n \omega_0} \quad (n \ne 0,\ c_0 = 0)$$

### 13.3.3 Parseval's theorem

**Parseval's Identity** states that the total average power (mean-square value) of a periodic signal $f(t)$ computed in the time domain equals the sum of the average powers of all individual orthogonal Fourier harmonics in the frequency domain:

$$P_{\text{norm}} = \frac{1}{T}\int_{t_0}^{t_0 + T} |f(t)|^2\, dt = \sum_{n=-\infty}^{\infty} |c_n|^2 = a_0^2 + \frac{1}{2}\sum_{n=1}^{\infty} (a_n^2 + b_n^2) = A_0^2 + \frac{1}{2}\sum_{n=1}^{\infty} A_n^2$$

### 13.3.4 RMS value and average power from harmonics

Taking the square root of Parseval's relation yields the exact **RMS value** $F_{\text{rms}}$ of any periodic waveform in terms of its DC component $A_0$ and harmonic RMS values $F_{n,\text{rms}} = A_n / \sqrt{2}$:

$$F_{\text{rms}} = \sqrt{A_0^2 + \sum_{n=1}^{\infty} \left(\frac{A_n}{\sqrt{2}}\right)^2} = \sqrt{F_0^2 + F_{1,\text{rms}}^2 + F_{2,\text{rms}}^2 + F_{3,\text{rms}}^2 + \dots}$$

### 13.3.5 Total harmonic distortion

**Total Harmonic Distortion ($\text{THD}$)** quantifies how closely a periodic waveform approaches a pure sinusoid—defined as the ratio of the RMS value of all higher harmonics ($n \ge 2$) to the RMS value of the fundamental ($n = 1$):

$$\text{THD} = \frac{\sqrt{\sum_{n=2}^{\infty} F_{n,\text{rms}}^2}}{F_{1,\text{rms}}} = \frac{\sqrt{A_2^2 + A_3^2 + A_4^2 + \dots}}{A_1} = \sqrt{\left(\frac{F_{\text{rms}}}{F_{1,\text{rms}}}\right)^2 - 1} \quad (\text{when } A_0 = 0)$$

*(For a pure sine wave, $\text{THD} = 0\%$; for a symmetric square wave, $\text{THD} = \sqrt{\frac{\pi^2}{8} - 1} \approx 48.3\%$.)*


![Figure 13.6](./assets/Figure-13.6.png)
> *Figure 13.6: Total harmonic distortion (THD) waveform synthesis comparing a pure fundamental sinusoid against a distorted waveform containing 3rd and 5th harmonics.*

### 13.3.6 Gibbs phenomenon

When a truncated $N$-term Fourier series $\sum_{n=-N}^{N} c_n e^{jn\omega_0 t}$ approximates a waveform containing an abrupt **jump discontinuity** $\Delta f$ (such as a square wave), the partial sums exhibit localized oscillatory ringing near the jump whose peak overshoot converges to $\approx 8.95\%$ ($\approx 9\%$) of the jump height $\Delta f$ on each side—**never vanishing even as $N \to \infty$**, though the width of the overshoot spike narrows to zero as $1/N$.

---


![Figure 13.4](./assets/Figure-13.4.png)
> *Figure 13.4: Fourier series partial-sum approximation of a square wave illustrating the Gibbs phenomenon (~9% overshoot near jump discontinuities as harmonic count $N$ increases).*

## 13.4 Frequency Spectrum

### 13.4.1 Amplitude spectrum

* **Single-Sided Amplitude Spectrum:** Plots $A_n$ (or RMS $A_n/\sqrt{2}$) at non-negative integer frequencies $n\omega_0$ ($n = 0, 1, 2, \dots$).
* **Double-Sided Amplitude Spectrum:** Plots $|c_n|$ across both negative and positive frequencies $n\omega_0$ ($n = 0, \pm 1, \pm 2, \dots$), exhibiting even symmetry ($|c_{-n}| = |c_n|$).

### 13.4.2 Phase spectrum

Plots $\theta_n = \angle c_n$ versus harmonic frequency $n\omega_0$ (odd symmetric: $\theta_{-n} = -\theta_n$ for real signals).

### 13.4.3 Line spectra of periodic signals

Because a periodic signal contains energy exclusively at discrete integer multiples of $\omega_0$, its amplitude and phase spectra consist of discrete vertical spikes (**line spectra**) spaced by $\Delta\omega = \omega_0 = 2\pi / T$. Increasing the period $T$ packs the spectral lines closer together ($\Delta\omega \to 0$).

![Figure 13.2](./assets/Figure-13.2.png)
> *Figure 13.2: (a) Periodic rectangular pulse train of width $\tau$ and period $T$, and (b) its double-sided discrete amplitude line spectrum $|c_n| = \frac{V_m\tau}{T}|\operatorname{sinc}(n\tau/T)|$ showing spectral line spacing $\omega_0 = 2\pi/T$ and first envelope null at $\omega = 2\pi/\tau$.*

---

## 13.5 Fourier Transform

### 13.5.1 From Fourier series to Fourier transform

Taking the limit of the exponential Fourier series as the period $T \to \infty$ turns an aperiodic signal $f(t)$ into a single non-repeating waveform: line spacing $\Delta\omega = \omega_0 = 2\pi / T \to d\omega$ becomes infinitesimal, $n\omega_0 \to \omega$ becomes a continuous frequency variable, and the discrete Fourier series summation becomes a continuous **Fourier integral**.


![Figure 13.9](./assets/Figure-13.9.png)
> *Figure 13.9: Transition from discrete Fourier series line spectra ($\\Delta\\omega = 2\\pi/T$) to a continuous Fourier transform spectral envelope as period $T \\to \\infty$.*

### 13.5.2 Definition and existence

For an aperiodic signal $f(t)$, the **Continuous-Time Fourier Transform (CTFT)** $F(j\omega) = \mathcal{F}\{f(t)\}$ and its **Inverse Fourier Transform** are defined as:

$$F(j\omega) = \int_{-\infty}^{\infty} f(t)\, e^{-j\omega t}\, dt \qquad \Longleftrightarrow \qquad f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} F(j\omega)\, e^{j\omega t}\, d\omega$$

A sufficient condition for classical convergence is that $f(t)$ satisfies Dirichlet's conditions on every finite interval and is **absolutely integrable** over $(-\infty, \infty)$: $\int_{-\infty}^{\infty} |f(t)|\, dt < \infty$ (extended to power and periodic signals via Dirac delta impulses in the frequency domain).

### 13.5.3 Fourier transforms of common signals

| Time-Domain Signal $f(t)$ | Fourier Transform $F(j\omega) = \mathcal{F}\{f(t)\}$ |
| :--- | :--- |
| **Unit Impulse** $\delta(t)$ | $1$ |
| **Shifted Impulse** $\delta(t - t_0)$ | $e^{-j\omega t_0}$ |
| **Constant DC** $1$ | $2\pi\,\delta(\omega)$ |
| **Signum Function** $\operatorname{sgn}(t)$ | $\dfrac{2}{j\omega}$ |
| **Unit Step** $u(t)$ | $\pi\,\delta(\omega) + \dfrac{1}{j\omega}$ |
| **Causal Decaying Exponential** $e^{-at} u(t)$ ($a > 0$) | $\dfrac{1}{a + j\omega}$ |
| **Two-Sided Exponential** $e^{-a|t|}$ ($a > 0$) | $\dfrac{2a}{a^2 + \omega^2}$ |
| **Rectangular Pulse** $\Pi(t/\tau)$ ($1$ for $|t| < \tau/2$, $0$ else) | $\tau\,\operatorname{sinc}\left(\dfrac{\omega \tau}{2\pi}\right) = \dfrac{2\sin(\omega \tau/2)}{\omega}$ |
| **Complex Exponential** $e^{j\omega_0 t}$ | $2\pi\,\delta(\omega - \omega_0)$ |
| **Cosine** $\cos(\omega_0 t)$ / **Sine** $\sin(\omega_0 t)$ | $\pi\big[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)\big]$ / $\dfrac{\pi}{j}\big[\delta(\omega - \omega_0) - \delta(\omega + \omega_0)\big]$ |


![Figure 13.7](./assets/Figure-13.7.png)
> *Figure 13.7: Standard Fourier transform pairs: rectangular pulse $\\leftrightarrow \\text{sinc}$, decaying exponential $\\leftrightarrow$ Lorentzian, unit impulse $\\leftrightarrow$ constant, and cosine $\\leftrightarrow$ impulse pair.*

### 13.5.4 Properties of the Fourier transform

1. **Linearity:** $a_1 f_1(t) + a_2 f_2(t) \leftrightarrow a_1 F_1(j\omega) + a_2 F_2(j\omega)$.
2. **Time Shifting:** $f(t - t_0) \leftrightarrow e^{-j\omega t_0} F(j\omega)$.
3. **Frequency Shifting (Modulation):** $e^{j\omega_0 t} f(t) \leftrightarrow F\big(j(\omega - \omega_0)\big)$, $\quad f(t)\cos(\omega_0 t) \leftrightarrow \frac{1}{2}\big[F(j(\omega - \omega_0)) + F(j(\omega + \omega_0))\big]$.
4. **Time & Frequency Scaling:** $f(a t) \leftrightarrow \frac{1}{|a|} F\left(j\frac{\omega}{a}\right)$ (compressing a pulse in time spreads its bandwidth in frequency: $\Delta t \cdot \Delta\omega \ge \text{constant}$).
5. **Duality (Symmetry):** If $f(t) \leftrightarrow F(j\omega)$, then $F(t) \leftrightarrow 2\pi\, f(-\omega)$.
6. **Differentiation & Integration:**
   $$\frac{df(t)}{dt} \leftrightarrow (j\omega) F(j\omega), \qquad \int_{-\infty}^{t} f(\tau)\, d\tau \leftrightarrow \frac{F(j\omega)}{j\omega} + \pi F(0)\,\delta(\omega)$$
7. **Time Convolution & Multiplication:**
   $$f_1(t) * f_2(t) \leftrightarrow F_1(j\omega)\, F_2(j\omega), \qquad f_1(t)\, f_2(t) \leftrightarrow \frac{1}{2\pi}\big[F_1(j\omega) * F_2(j\omega)\big]$$

### 13.5.5 Fourier transform of singularity functions

By duality and generalized distributions, $\mathcal{F}\{\delta(t)\} = 1$, $\mathcal{F}\{1\} = 2\pi\delta(\omega)$, and $\mathcal{F}\{u(t)\} = \pi\delta(\omega) + \frac{1}{j\omega}$ (where the $\pi\delta(\omega)$ term accounts for the nonzero $1/2$ DC average of $u(t)$).

### 13.5.6 Fourier transform of periodic signals

Substituting the exponential Fourier series $f(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$ into $\mathcal{F}\{e^{jn\omega_0 t}\} = 2\pi\delta(\omega - n\omega_0)$ embeds periodic signals seamlessly into the continuous Fourier transform as a **train of weighted Dirac impulses**:

$$F(j\omega) = 2\pi \sum_{n=-\infty}^{\infty} c_n\, \delta(\omega - n\omega_0)$$

### 13.5.7 Parseval's relation and energy spectral density

For an aperiodic finite-energy signal $f(t)$, **Plancherel / Parseval's Energy Theorem** equates total signal energy $E$ in time and frequency:

$$E = \int_{-\infty}^{\infty} |f(t)|^2\, dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} |F(j\omega)|^2\, d\omega = \int_{-\infty}^{\infty} |F(j 2\pi f)|^2\, df$$

where $\Psi(\omega) = |F(j\omega)|^2$ ($\text{J/Hz}$) is the **Energy Spectral Density (ESD)**.

### 13.5.8 Inverse Fourier transform

Evaluated either by table lookup and partial fractions, or directly from $f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} F(j\omega) e^{j\omega t}\, d\omega$.

![Figure 13.3](./assets/Figure-13.3.png)
> *Figure 13.3: Fundamental Fourier transform pairs illustrating time-bandwidth duality: (a) rectangular time pulse $\Pi(t/\tau) \leftrightarrow \tau\,\operatorname{sinc}(\omega\tau/2\pi)$, and (b) causal exponential $e^{-at}u(t) \leftrightarrow (a + j\omega)^{-1}$.*

---

## 13.6 Application to Circuits

### 13.6.1 Steady-state response to periodic inputs

When a periodic non-sinusoidal voltage $v_s(t) = V_0 + \sum_{n=1}^{\infty} V_{mn}\cos(n\omega_0 t + \theta_{vn})$ drives a stable linear time-invariant network with transfer function $H(j\omega)$:
1. Expand the periodic excitation into its Fourier series ($n = 0, 1, 2, \dots$).
2. Evaluate the network transfer function $H(j n \omega_0) = |H(jn\omega_0)| \angle \phi_n$ **separately at each harmonic frequency** $n\omega_0$ (using $X_L(n\omega_0) = n\omega_0 L$ and $X_C(n\omega_0) = \frac{1}{n\omega_0 C}$).
3. Superpose all steady-state harmonic outputs in the time domain:
   $$y_{\text{ss}}(t) = V_0 H(0) + \sum_{n=1}^{\infty} V_{mn} |H(jn\omega_0)| \cos\big(n\omega_0 t + \theta_{vn} + \phi_n\big)$$

### 13.6.2 Response using Fourier series

Because higher harmonics roll off as $1/n$ or $1/n^2$ and low-pass circuits attenuate higher harmonics even further ($|H(jn\omega_0)| \propto 1/n$), summing the DC term plus the first $3\text{–}5$ nonzero harmonics typically captures $> 98\%$ of the output waveform accuracy.


![Figure 13.5](./assets/Figure-13.5.png)
> *Figure 13.5: Linear $R\\text{-}C$ / $R\\text{-}L\\text{-}C$ circuit excited by a periodic non-sinusoidal waveform, solved harmonic-by-harmonic via phasor transfer function $H(jn\\omega_0)$.*

### 13.6.3 Network response using Fourier transform

For any aperiodic transient excitation $x(t)$ (e.g., a single rectangular pulse or double-exponential lightning surge) applied to a relaxed stable LTI network with frequency response $H(j\omega)$:

$$Y(j\omega) = H(j\omega)\, X(j\omega) \qquad \Longrightarrow \qquad y(t) = \mathcal{F}^{-1}\big\{H(j\omega)\, X(j\omega)\big\}$$

### 13.6.4 Average power with non-sinusoidal waveforms

Suppose terminal voltage $v(t) = V_0 + \sum_{n=1}^{\infty} V_{mn}\cos(n\omega_0 t + \theta_{vn})$ and terminal current $i(t) = I_0 + \sum_{n=1}^{\infty} I_{mn}\cos(n\omega_0 t + \theta_{in})$ share the same fundamental period. Because cross-frequency integrals $\int_0^T \cos(m\omega_0 t)\cos(n\omega_0 t)\, dt = 0$ for $m \ne n$, **only harmonics of the exact same order $n$ contribute to net average real power**:

$$P_{\text{avg}} = V_0 I_0 + \sum_{n=1}^{\infty} V_{n,\text{rms}}\, I_{n,\text{rms}}\cos(\theta_{vn} - \theta_{in}) = V_0 I_0 + \frac{1}{2}\sum_{n=1}^{\infty} V_{mn} I_{mn}\cos(\theta_{vn} - \theta_{in})$$

> [!warning] Common Pitfall
> If a voltage source contains a $3\text{rd}$ harmonic ($3\omega_0$) that is absent from the current waveform ($I_{3,\text{rms}} = 0$), that $3\text{rd}$-harmonic voltage contributes **zero average real power** ($P_3 = 0$), yet it **still increases $V_{\text{rms}}$ and apparent power $S$**, thereby degrading the true power factor!

### 13.6.5 Effective values and power factor with harmonics

For non-sinusoidal periodic voltages and currents:

$$V_{\text{rms}} = \sqrt{V_0^2 + \sum_{n=1}^{\infty} V_{n,\text{rms}}^2}, \qquad I_{\text{rms}} = \sqrt{I_0^2 + \sum_{n=1}^{\infty} I_{n,\text{rms}}^2}, \qquad S = V_{\text{rms}}\, I_{\text{rms}}$$

The **true (total) power factor** is $\text{PF}_{\text{true}} = \frac{P_{\text{avg}}}{V_{\text{rms}} I_{\text{rms}}}$. When supply voltage is purely sinusoidal ($V_{\text{rms}} = V_{1,\text{rms}}$) and current is distorted by harmonics (e.g., a rectifier or switch-mode power supply), true power factor splits into **displacement power factor** ($\cos\phi_1$) multiplied by **distortion factor**:

$$\text{PF}_{\text{true}} = \left(\frac{I_{1,\text{rms}}}{I_{\text{rms}}}\right)\cos\phi_1 = \frac{\cos\phi_1}{\sqrt{1 + \text{THD}_I^2}}$$


![Figure 13.8](./assets/Figure-13.8.png)
> *Figure 13.8: Harmonic power and distortion factor representation for a non-sinusoidal periodic current driving a linear AC load.*

### 13.6.6 Relation between Fourier and Laplace transforms

Evaluating the bilateral Laplace transform $F_B(s) = \int_{-\infty}^{\infty} f(t) e^{-st}\, dt$ along the imaginary axis $s = j\omega$ (provided the ROC contains the $j\omega$-axis) yields the exact Continuous-Time Fourier Transform $F(j\omega) = F_B(j\omega)$.

---

[[INDEX|← Syllabus]] | [[12-Two-Port-Networks|← Previous]] | [[14-Filters-and-Attenuators|Next →]]