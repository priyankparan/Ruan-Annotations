# Chapter 8: Sampling

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see a block like **[ INSERT FIGURE HERE ]** followed by an italic caption. Insert the image at that spot.

---

## 8.1 Introduction

Most physical signals in nature—speech, music, ECG/EEG waveforms, radio waves, temperature, and pressure—are **continuous-time (analog)** signals: they are defined at every instant of time $t \in \mathbb{R}$ and take values over a continuum of amplitudes. Modern signal processing, communication, and control hardware (microprocessors, DSPs, FPGAs, and computers), however, operates on **discrete-time digital** sequences—lists of finite-precision numbers indexed by integers $n \in \mathbb{Z}$.

Converting a continuous-time signal into a digital representation requires three steps:
1. **Sampling:** Discretising the *time* axis by recording the signal's amplitude at uniformly spaced instants $t = nT_s$.
2. **Quantisation:** Discretising the *amplitude* axis by rounding each sample to the nearest level in a finite set.
3. **Encoding:** Representing each quantised level as a binary codeword (e.g., Pulse Code Modulation, PCM).

Together, these three steps form an **Analog-to-Digital Converter (ADC)**. After digital processing, a **Digital-to-Analog Converter (DAC)** reconstructs a continuous-time signal from the processed samples.

> **[ INSERT FIGURE HERE ]**
> *Figure 8.1: End-to-end digital signal processing chain: continuous-time input $x(t)$, anti-aliasing filter, sampler, quantiser/encoder (ADC), digital signal processor (DSP), DAC / reconstruction filter, and reconstructed output $\hat{x}(t)$.*

This chapter focuses on the **sampling** and **reconstruction** stages. The central question we answer is:
> *Under what conditions can a continuous-time signal $x(t)$ be completely represented by its discrete samples $x(nT_s)$ without any loss of information, and how do we recover $x(t)$ exactly from those samples?*

---

## 8.2 Sampling

**Sampling** is the process of converting a continuous-time signal $x(t)$ into a discrete-time sequence $x[n]$ by measuring its value at regular intervals of time:

$$x[n] = x(t)\big|_{t = nT_s} = x(nT_s), \quad n \in \mathbb{Z}$$

### Fundamental Sampling Parameters

| Parameter | Symbol | Formula | Units |
|---|---|---|---|
| **Sampling period (interval)** | $T_s$ | Time between adjacent samples | seconds ($\text{s}$) |
| **Sampling frequency (rate)** | $f_s$ | $f_s = \dfrac{1}{T_s}$ | $\text{Hz}$ (or samples/s) |
| **Angular sampling frequency** | $\omega_s$ | $\omega_s = 2\pi f_s = \dfrac{2\pi}{T_s}$ | $\text{rad/s}$ |

> **[ INSERT FIGURE HERE ]**
> *Figure 8.2: Uniform sampling of a continuous-time signal $x(t)$ at intervals $T_s$ to produce the discrete-time sequence $x[n] = x(nT_s)$.*

### Remarks
- **Uniform (periodic) sampling:** $T_s$ is constant for all $n$. Unless stated otherwise, "sampling" in Signals and Systems always means uniform sampling.
- **Time-scaling view:** Notice that $x[n]$ has lost the physical time scale $T_s$; two different continuous-time signals sampled at different rates can produce the exact same numerical sequence $x[n]$. To relate $x[n]$ back to $t$, we must keep track of $T_s$ (or $f_s$).
- **Impulse-train model:** To analyse sampling using continuous-time Fourier transforms, we model the sampler as a multiplier that forms the product of $x(t)$ and a periodic unit-impulse train $\delta_{T_s}(t)$, which we derive in full in the next section.

---

## 8.3 Sampling Theorem

The **Whittaker–Kotelnikov–Shannon (WKS) Sampling Theorem** gives the exact mathematical condition under which no information is lost during uniform sampling.

### Statement of the Sampling Theorem
Let $x(t)$ be a **band-limited** continuous-time signal whose Fourier transform $X(\omega)$ satisfies:

$$X(\omega) = 0 \quad \text{for } |\omega| > \omega_m \quad \left(\text{equivalently, } X(f) = 0 \text{ for } |f| > f_m = \frac{\omega_m}{2\pi}\right)$$

Then:
1. $x(t)$ is **uniquely and completely determined** by its uniformly spaced samples $x(nT_s)$, $n \in \mathbb{Z}$, provided the sampling frequency satisfies:
   $$f_s \ge 2f_m \quad \Longleftrightarrow \quad \omega_s \ge 2\omega_m \quad \Longleftrightarrow \quad T_s \le \frac{1}{2f_m}$$
   *(If $X(\omega)$ contains Dirac impulses right at $\omega = \pm \omega_m$, strict inequality $f_s > 2f_m$ is required; see the boundary note below.)*
2. $x(t)$ can be **exactly reconstructed** from its samples using the Whittaker–Shannon interpolation formula (derived in Section 8.8.1).

---

### Complete Mathematical Derivation

#### Step 1: Time-Domain Model of the Sampled Signal
Define the periodic impulse train (**Dirac comb**) with period $T_s$:

$$\delta_{T_s}(t) = \sum_{n=-\infty}^{\infty} \delta(t - nT_s)$$

Multiplying $x(t)$ by $\delta_{T_s}(t)$ yields the **impulse-sampled signal** $x_s(t)$:

$$x_s(t) = x(t)\,\delta_{T_s}(t) = x(t) \sum_{n=-\infty}^{\infty} \delta(t - nT_s) = \sum_{n=-\infty}^{\infty} x(t)\,\delta(t - nT_s)$$

Using the sifting/sampling property of the Dirac delta, $x(t)\,\delta(t - t_0) = x(t_0)\,\delta(t - t_0)$ (assuming $x(t)$ is continuous at $t = nT_s$):

$$x_s(t) = \sum_{n=-\infty}^{\infty} x(nT_s)\,\delta(t - nT_s)$$

#### Step 2: Complex Exponential Fourier Series of $\delta_{T_s}(t)$
Because $\delta_{T_s}(t)$ is periodic with period $T_s$ and fundamental angular frequency $\omega_s = \frac{2\pi}{T_s}$, it admits a complex exponential Fourier series expansion:

$$\delta_{T_s}(t) = \sum_{n=-\infty}^{\infty} c_n\, e^{j n \omega_s t}$$

We compute the coefficients $c_n$ by integrating over one period centered at the origin, $\left[-\frac{T_s}{2}, \frac{T_s}{2}\right]$:

$$c_n = \frac{1}{T_s} \int_{-T_s/2}^{T_s/2} \delta_{T_s}(t)\, e^{-j n \omega_s t}\, dt$$

Within the interval $\left[-\frac{T_s}{2}, \frac{T_s}{2}\right]$, only the $k = 0$ impulse $\delta(t)$ is present. Therefore:

$$c_n = \frac{1}{T_s} \int_{-T_s/2}^{T_s/2} \delta(t)\, e^{-j n \omega_s t}\, dt = \frac{1}{T_s}\, e^{-j n \omega_s (0)} = \frac{1}{T_s} \quad \text{for all } n \in \mathbb{Z}$$

Substituting $c_n = \frac{1}{T_s}$ back into the series gives:

$$\delta_{T_s}(t) = \frac{1}{T_s} \sum_{n=-\infty}^{\infty} e^{j n \omega_s t}$$

#### Step 3: Spectrum of $x_s(t)$
Substitute the Fourier series of $\delta_{T_s}(t)$ into $x_s(t) = x(t)\,\delta_{T_s}(t)$:

$$x_s(t) = x(t) \left(\frac{1}{T_s} \sum_{n=-\infty}^{\infty} e^{j n \omega_s t}\right) = \frac{1}{T_s} \sum_{n=-\infty}^{\infty} x(t)\, e^{j n \omega_s t}$$

Now take the continuous-time Fourier transform $\mathcal{F}\{\cdot\}$ of both sides. Using linearity and the **frequency-shifting property** $\mathcal{F}\{x(t)\,e^{j\omega_0 t}\} = X(\omega - \omega_0)$:

$$X_s(\omega) = \mathcal{F}\{x_s(t)\} = \frac{1}{T_s} \sum_{n=-\infty}^{\infty} \mathcal{F}\left\{x(t)\, e^{j n \omega_s t}\right\} = \frac{1}{T_s} \sum_{n=-\infty}^{\infty} X(\omega - n\omega_s)$$

> **Alternative verification via Frequency Convolution:**
> Taking the Fourier transform of $\delta_{T_s}(t) = \frac{1}{T_s}\sum_{n=-\infty}^{\infty} e^{jn\omega_s t}$ using $\mathcal{F}\{e^{jn\omega_s t}\} = 2\pi\delta(\omega - n\omega_s)$ gives:
> $$\Delta_{T_s}(\omega) = \frac{2\pi}{T_s} \sum_{n=-\infty}^{\infty} \delta(\omega - n\omega_s) = \omega_s \sum_{n=-\infty}^{\infty} \delta(\omega - n\omega_s)$$
> By the multiplication-to-convolution property, $X_s(\omega) = \frac{1}{2\pi}\big[X(\omega) * \Delta_{T_s}(\omega)\big]$:
> $$X_s(\omega) = \frac{1}{2\pi} \left[ X(\omega) * \frac{2\pi}{T_s} \sum_{n=-\infty}^{\infty} \delta(\omega - n\omega_s) \right] = \frac{1}{T_s} \sum_{n=-\infty}^{\infty} X(\omega - n\omega_s)$$

In terms of cyclic frequency $f = \frac{\omega}{2\pi}$ (with $f_s = \frac{1}{T_s}$):

$$X_s(f) = \frac{1}{T_s} \sum_{n=-\infty}^{\infty} X(f - n f_s) = f_s \sum_{n=-\infty}^{\infty} X(f - n f_s)$$

**Physical interpretation:** Sampling a signal in the time domain at rate $f_s$ causes its spectrum $X(\omega)$ to be **periodically replicated** every $\omega_s$ (or $f_s$) across the entire frequency axis, with amplitude scaled by $\frac{1}{T_s} = f_s$.

#### Step 4: Condition for Zero Spectral Overlap
Suppose $X(\omega) = 0$ for $|\omega| > \omega_m$. Then:
- The baseband ($n = 0$) replica occupies $[-\omega_m, \, \omega_m]$.
- The $n = 1$ replica occupies $[\omega_s - \omega_m, \, \omega_s + \omega_m]$.
- The $n = -1$ replica occupies $[-\omega_s - \omega_m, \, -\omega_s + \omega_m]$.

For the $n = 0$ replica not to overlap with the $n = \pm 1$ replicas, the lower edge of the $n = 1$ replica must lie at or above the upper edge of the $n = 0$ replica:

$$\omega_s - \omega_m \ge \omega_m \implies \omega_s \ge 2\omega_m$$

Dividing by $2\pi$ gives the sampling theorem condition in Hz and in sampling period:

$$f_s \ge 2f_m \qquad \text{and} \qquad T_s \le \frac{1}{2f_m}$$

When this condition holds, the $n = 0$ copy $\frac{1}{T_s}X(\omega)$ sits cleanly separated from all other copies, and passing $x_s(t)$ through an ideal low-pass filter of gain $T_s$ and cutoff $\omega_c \in (\omega_m, \omega_s - \omega_m)$ recovers $X(\omega)$—and hence $x(t)$—with zero error.

> **[ INSERT FIGURE HERE ]**
> *Figure 8.3: Spectrum $X(\omega)$ of a signal band-limited to $|\omega| \le \omega_m$, and the replicated spectrum $X_s(\omega) = \frac{1}{T_s}\sum_{n=-\infty}^{\infty} X(\omega - n\omega_s)$ when $\omega_s > 2\omega_m$, showing the ideal low-pass reconstruction filter passband.*

> **Key Fact (Boundary Case $f_s = 2f_m$):**
> If $x(t) = \sin(2\pi f_m t)$ is sampled at *exactly* $f_s = 2f_m$ ($T_s = \frac{1}{2f_m}$), then $x(nT_s) = \sin(\pi n) = 0$ for every integer $n$! Because a pure sinusoid has Dirac impulses right at $\pm f_m$, critical sampling at $f_s = 2f_m$ can lose the signal completely if the sampling phase hits the zero crossings. Therefore, for signals containing sinusoidal components at $f_m$, **strict inequality** $f_s > 2f_m$ is required.

---

## 8.4 Nyquist Rate of Sampling

### Definitions
For a real low-pass signal band-limited to a maximum frequency $f_m$ Hz ($\omega_m = 2\pi f_m$ rad/s):

1. **Nyquist Rate ($f_N$ or $\omega_N$):** The minimum sampling rate required by the sampling theorem to avoid spectral overlap:
   $$f_N = 2f_m \quad (\text{Hz or samples/s}), \qquad \omega_N = 2\omega_m \quad (\text{rad/s})$$
2. **Nyquist Interval ($T_N$):** The maximum allowable sampling period:
   $$T_N = \frac{1}{f_N} = \frac{1}{2f_m} \quad (\text{s})$$

> **Terminology Caution:** In engineering literature, the term **"Nyquist frequency"** is used in two different ways:
> - In *signal* analysis, it sometimes refers to the signal's highest frequency $f_m$.
> - In *system/ADC* analysis, $f_s / 2$ (half the sampling rate) is called the **Nyquist frequency** or **folding frequency**—the highest frequency that can be unambiguously represented at a given sampling rate $f_s$.
> Always check the context to see whether $f_m$ or $f_s/2$ is meant.

### Three Sampling Regimes

| Regime | Condition | Spectral Behaviour | Practical Consequence |
|---|---|---|---|
| **Over-sampling** | $f_s > 2f_m$ | Guard band of width $f_s - 2f_m$ separates adjacent replicas | Practical filters with finite roll-off can reconstruct $x(t)$ |
| **Critical (Nyquist) sampling** | $f_s = 2f_m$ | Adjacent replicas touch at $\pm f_m$ (zero guard band) | Requires an unrealisable brick-wall LPF; fails for sinusoids at $f_m$ sampled at zero crossings |
| **Under-sampling** | $f_s < 2f_m$ | Adjacent replicas overlap and add | **Aliasing** occurs; $x(t)$ cannot be recovered |

> **[ INSERT FIGURE HERE ]**
> *Figure 8.4: Sampled spectrum $X_s(\omega)$ in the three regimes: (a) over-sampling ($\omega_s > 2\omega_m$) with guard band, (b) critical sampling ($\omega_s = 2\omega_m$) with touching replicas, and (c) under-sampling ($\omega_s < 2\omega_m$) with overlapping replicas (aliasing).*

### Worked Examples: Finding Nyquist Rate and Nyquist Interval

**Example 8.1 (Sum of sinusoids):**
Find the Nyquist rate and Nyquist interval for $x(t) = 3\cos(100\pi t) + 5\sin(300\pi t) - \cos(500\pi t)$.
- Individual angular frequencies: $\omega_1 = 100\pi$, $\omega_2 = 300\pi$, $\omega_3 = 500\pi\text{ rad/s}$.
- Maximum frequency: $\omega_m = 500\pi\text{ rad/s} \implies f_m = \frac{500\pi}{2\pi} = 250\text{ Hz}$.
- **Nyquist rate:** $f_N = 2f_m = 500\text{ Hz}$ (or $\omega_N = 1000\pi\text{ rad/s}$).
- **Nyquist interval:** $T_N = \frac{1}{500} = 2\text{ ms}$.

**Example 8.2 (Product and squaring of band-limited signals):**
Suppose $x_1(t)$ is band-limited to $f_1 = 100\text{ Hz}$ and $x_2(t)$ is band-limited to $f_2 = 150\text{ Hz}$. Find the Nyquist rate of:
1. $y_1(t) = x_1(t) + x_2(t)$:
   $$f_m = \max(f_1, f_2) = 150\text{ Hz} \implies f_N = 2(150) = 300\text{ Hz}$$
2. $y_2(t) = x_1(t) \cdot x_2(t)$:
   Multiplication in time corresponds to convolution in frequency: $Y_2(f) = X_1(f) * X_2(f)$. The support of the convolution of $[-f_1, f_1]$ and $[-f_2, f_2]$ is $[-(f_1 + f_2), \, f_1 + f_2]$.
   $$f_m = f_1 + f_2 = 250\text{ Hz} \implies f_N = 2(250) = 500\text{ Hz}$$
3. $y_3(t) = x_1^2(t)$:
   $$f_m = 2f_1 = 200\text{ Hz} \implies f_N = 2(200) = 400\text{ Hz}$$

**Example 8.3 ($\text{sinc}$ signals):**
Find the Nyquist rate for $x(t) = \text{sinc}(200t) + \text{sinc}^2(100t)$, where $\text{sinc}(u) = \frac{\sin(\pi u)}{\pi u}$.
- $\mathcal{F}\{\text{sinc}(200t)\} = \frac{1}{200}\text{rect}\left(\frac{f}{200}\right)$, which is band-limited to $|f| \le 100\text{ Hz}$.
- $\text{sinc}^2(100t) = \text{sinc}(100t)\cdot\text{sinc}(100t)$ has spectrum given by the convolution of two $\text{rect}(f/100)$ pulses, each band-limited to $|f| \le 50\text{ Hz}$, yielding a triangular spectrum band-limited to $|f| \le 50 + 50 = 100\text{ Hz}$.
- Hence $f_m = \max(100, 100) = 100\text{ Hz}$, so $f_N = 2f_m = 200\text{ Hz}$ and $T_N = 5\text{ ms}$.

---

## 8.5 Effects of Under-Sampling: Aliasing

When a signal is **under-sampled** ($f_s < 2f_m$), the replicated spectra $X(\omega - n\omega_s)$ overlap and add together:

$$X_s(\omega) = \frac{1}{T_s} \sum_{n=-\infty}^{\infty} X(\omega - n\omega_s)$$

High-frequency components from the $n = \pm 1, \pm 2, \ldots$ replicas spill into the baseband interval $[-\omega_s/2, \, \omega_s/2]$ and impersonate lower frequencies. This phenomenon is called **aliasing** (from the word *alias*, meaning a false identity).

### Mathematical Derivation of Sinusoidal Aliasing
Consider a pure cosine of frequency $f_0 > \frac{f_s}{2}$:

$$x(t) = \cos(2\pi f_0 t)$$

Sampling at $t = nT_s = \frac{n}{f_s}$ gives:

$$x[n] = \cos\left(2\pi \frac{f_0}{f_s} n\right)$$

Because $\cos(\theta + 2\pi k n) = \cos(\theta)$ and $\cos(-\theta) = \cos(\theta)$ for any integer $k \in \mathbb{Z}$:

$$\cos\left(2\pi \frac{f_0}{f_s} n\right) = \cos\left(2\pi \frac{f_0 - k f_s}{f_s} n\right) = \cos\left(2\pi \frac{|f_0 - k f_s|}{f_s} n\right)$$

Choosing the integer $k$ that places $|f_0 - k f_s|$ inside the principal interval $\left[0, \frac{f_s}{2}\right]$ gives the **aliased (apparent) frequency**:

$$f_a = \min_{k \in \mathbb{Z}} |f_0 - k f_s|, \qquad 0 \le f_a \le \frac{f_s}{2}$$

If an ideal low-pass filter with cutoff $f_s/2$ is applied to the samples of $\cos(2\pi f_0 t)$, the reconstructed continuous-time output will be $\cos(2\pi f_a t)$—a completely different frequency!

*(For a sine wave $x(t) = \sin(2\pi f_0 t)$, if $f_0 = k f_s - f_a$ with $0 < f_a < f_s/2$, then $\sin(2\pi(kf_s - f_a)nT_s) = \sin(-2\pi f_a n T_s) = -\sin(2\pi f_a n T_s)$, so the aliased signal also undergoes a $180^\circ$ **phase inversion**.)*

### Frequency Folding Diagram
The mapping from any true input frequency $f_0 \ge 0$ to its apparent frequency $f_a \in [0, f_s/2]$ is a periodic triangular ("zig-zag" or "accordion") function:
- For $0 \le f_0 \le \frac{f_s}{2}$: $f_a = f_0$ (no aliasing).
- For $\frac{f_s}{2} \le f_0 \le f_s$: $f_a = f_s - f_0$ (folded once around the **folding frequency** $f_s/2$).
- For $f_s \le f_0 \le \frac{3f_s}{2}$: $f_a = f_0 - f_s$.
- For $\frac{3f_s}{2} \le f_0 \le 2f_s$: $f_a = 2f_s - f_0$, and so on.

> **[ INSERT FIGURE HERE ]**
> *Figure 8.5: (a) Frequency folding diagram plotting apparent (aliased) frequency $f_a \in [0, f_s/2]$ versus input frequency $f_0$, showing folding at odd multiples of $f_s/2$. (b) Spectral overlap in $X_s(\omega)$ when $\omega_s < 2\omega_m$, showing high-frequency tails folding into $[-\omega_s/2, \omega_s/2]$.*

### Worked Example: Aliasing Calculation
Suppose $x(t) = \cos(2\pi \cdot 300 t) + \cos(2\pi \cdot 700 t) + \cos(2\pi \cdot 1200 t)$ is sampled at $f_s = 1000\text{ Hz}$ (folding frequency $f_s/2 = 500\text{ Hz}$), and then passed through an ideal LPF with cutoff $500\text{ Hz}$.
- $f_1 = 300\text{ Hz} < 500\text{ Hz} \implies f_{a1} = 300\text{ Hz}$ (unaliased).
- $f_2 = 700\text{ Hz} \implies |700 - 1(1000)| = 300\text{ Hz} \implies f_{a2} = 300\text{ Hz}$ (aliases onto $f_1$!).
- $f_3 = 1200\text{ Hz} \implies |1200 - 1(1000)| = 200\text{ Hz} \implies f_{a3} = 200\text{ Hz}$.
- Reconstructed output: $\hat{x}(t) = 2\cos(2\pi \cdot 300 t) + \cos(2\pi \cdot 200 t)$.

> **Key Facts about Aliasing:**
> - **Aliasing is irreversible:** Once high frequencies fold into $[0, f_s/2]$ during sampling, they become mathematically indistinguishable from true baseband frequencies. No post-sampling digital filter can undo aliasing.
> - **Real-world examples:** The "wagon-wheel effect" in film/video (where rapidly spinning spokes appear stationary or rotating backwards due to the camera's frame rate $f_s$) and Moiré patterns in digital photography.

---

## 8.6 Anti-Aliasing Filter

Real-world signals are almost never strictly band-limited—either the signal itself has high-frequency content, or it is corrupted by wideband thermal/electronic noise extending well beyond $f_s/2$. Sampling such a signal directly would fold all out-of-band energy into the baseband.

An **anti-aliasing filter (AAF)** is an **analog (continuous-time) low-pass filter** placed **immediately before the sampler** to attenuate all frequency components above $f_s/2$ before sampling takes place.

### Why Must the Anti-Aliasing Filter Be Analog?
Because aliasing occurs *at the instant of sampling*. A digital filter placed *after* the ADC operates on already-aliased samples and cannot separate folded components from true baseband components. Therefore, band-limiting must happen in the continuous-time domain *prior* to sampling.

### Practical Design Trade-Offs (Transition Band & Oversampling)
An ideal brick-wall LPF with cutoff $f_s/2$ is physically unrealisable (non-causal, infinite order). A practical analog LPF has:
- **Passband:** $0 \le f \le f_p$ (useful signal bandwidth, minimal attenuation/ripple).
- **Transition band:** $f_p < f < f_{\text{stop}}$ (finite roll-off).
- **Stopband:** $f \ge f_{\text{stop}}$ (attenuation exceeds the required dynamic range, e.g., $> 60\text{ dB}$).

> **[ INSERT FIGURE HERE ]**
> *Figure 8.6: Practical anti-aliasing filter magnitude response $|H_{aa}(f)|$ showing passband $f_p$, transition band $[f_p, f_{\text{stop}}]$, and stopband $f \ge f_{\text{stop}}$, along with the condition $f_s - f_{\text{stop}} \ge f_p$ that keeps aliased stopband energy out of the useful passband $[0, f_p]$.*

Although components in the transition band $[f_p, f_{\text{stop}}]$ may still exceed $f_s/2$, we only need to ensure that they do **not** fold back into the useful passband $[0, f_p]$ (any aliasing into $[f_p, f_s/2]$ can later be removed by a sharp digital LPF). The lowest frequency in the stopband is $f_{\text{stop}}$, which folds to $f_s - f_{\text{stop}}$. Requiring $f_s - f_{\text{stop}} \ge f_p$ gives:

$$f_s \ge f_p + f_{\text{stop}}$$

**Engineering takeaway:**
- **CD Audio:** Human hearing extends to $f_p = 20\text{ kHz}$, and the sampling rate is $f_s = 44.1\text{ kHz}$. This provides a $4.1\text{ kHz}$ transition band ($f_{\text{stop}} = 24.1\text{ kHz}$), requiring a steep high-order analog filter.
- **Oversampled ADCs (e.g., $\Sigma\Delta$ ADCs):** Sampling at $64 f_N$ or $128 f_N$ pushes $f_{\text{stop}}$ far above $f_p$, allowing a cheap, low-order (1st or 2nd order) RC anti-aliasing filter, followed by digital decimation filtering.

---

## 8.7 Sampling Techniques

In practice, switches and Sample-and-Hold (S/H) circuits do not generate zero-width Dirac impulses. Depending on how the sampling pulse is formed, we distinguish three classical sampling models: **Ideal (Impulse)**, **Natural**, and **Flat-Top** sampling.

### 8.7.1 Ideal or Impulse Sampling

In **ideal sampling**, the continuous-time signal $x(t)$ is multiplied by a periodic Dirac impulse train $\delta_{T_s}(t)$:

$$x_s(t) = x(t)\,\delta_{T_s}(t) = \sum_{n=-\infty}^{\infty} x(nT_s)\,\delta(t - nT_s)$$

As derived in Section 8.3, its Fourier transform is:

$$X_s(\omega) = \frac{1}{T_s} \sum_{n=-\infty}^{\infty} X(\omega - n\omega_s)$$

- **Key property:** Every spectral replica $X(\omega - n\omega_s)$ has the **exact same constant scaling factor** $\frac{1}{T_s}$ and zero frequency distortion.
- **Limitation:** Physically unrealisable because ideal impulses have zero duration ($\tau \to 0$) and infinite amplitude. It serves as the theoretical benchmark for all other sampling schemes.

> **[ INSERT FIGURE HERE ]**
> *Figure 8.7: Ideal (impulse) sampling: (a) continuous-time signal $x(t)$, (b) impulse train $\delta_{T_s}(t)$, (c) sampled signal $x_s(t)$, and (d) spectrum $X_s(\omega)$ with uniform replica heights $\frac{1}{T_s}$.*

---

### 8.7.2 Natural Sampling

In **natural sampling** (also called **chopper sampling** or natural-top Pulse Amplitude Modulation), $x(t)$ is gated by a periodic train of rectangular pulses $p(t)$ of period $T_s$, pulse width $\tau$ ($\tau \ll T_s$), and amplitude $A$ (typically $A = 1$):

$$p(t) = \sum_{n=-\infty}^{\infty} A\,\text{rect}\left(\frac{t - nT_s}{\tau}\right), \qquad \text{where } \text{rect}(u) = \begin{cases} 1, & |u| \le \tfrac{1}{2} \\ 0, & |u| > \tfrac{1}{2} \end{cases}$$

The naturally sampled signal is the product:

$$x_{\text{nat}}(t) = x(t)\,p(t) = \sum_{n=-\infty}^{\infty} A\,x(t)\,\text{rect}\left(\frac{t - nT_s}{\tau}\right)$$

Notice that during each ON interval $\left[nT_s - \frac{\tau}{2}, \, nT_s + \frac{\tau}{2}\right]$, the top of the pulse **follows the exact shape of $x(t)$**—hence the name *natural* sampling.

#### Spectrum Derivation
Since $p(t)$ is periodic with period $T_s$ and fundamental frequency $\omega_s = \frac{2\pi}{T_s}$, expand $p(t)$ in a complex exponential Fourier series:

$$p(t) = \sum_{n=-\infty}^{\infty} c_n\, e^{j n \omega_s t}$$

Compute $c_n$ over $\left[-\frac{T_s}{2}, \frac{T_s}{2}\right]$:

$$\begin{aligned}
c_n &= \frac{1}{T_s} \int_{-T_s/2}^{T_s/2} p(t)\, e^{-j n \omega_s t}\, dt = \frac{1}{T_s} \int_{-\tau/2}^{\tau/2} A\, e^{-j n \omega_s t}\, dt \\
&= \frac{A}{T_s} \left[ \frac{e^{-j n \omega_s t}}{-j n \omega_s} \right]_{-\tau/2}^{\tau/2} = \frac{A}{T_s} \cdot \frac{e^{j n \omega_s \tau / 2} - e^{-j n \omega_s \tau / 2}}{j n \omega_s} \\
&= \frac{A}{T_s} \cdot \frac{2 \sin(n \omega_s \tau / 2)}{n \omega_s} = \frac{A\tau}{T_s} \cdot \frac{\sin(n \omega_s \tau / 2)}{n \omega_s \tau / 2}
\end{aligned}$$

Using the normalised sinc function $\text{sinc}(u) \triangleq \frac{\sin(\pi u)}{\pi u}$ and substituting $\omega_s = 2\pi f_s = \frac{2\pi}{T_s}$:

$$c_n = \frac{A\tau}{T_s}\,\text{sinc}\left(\frac{n\tau}{T_s}\right) = A f_s \tau\,\text{sinc}(n f_s \tau)$$

Now multiply by $x(t)$ and take the Fourier transform term-by-term:

$$x_{\text{nat}}(t) = \sum_{n=-\infty}^{\infty} c_n\, x(t)\, e^{j n \omega_s t}$$

$$X_{\text{nat}}(\omega) = \sum_{n=-\infty}^{\infty} c_n\, X(\omega - n\omega_s) = \frac{A\tau}{T_s} \sum_{n=-\infty}^{\infty} \text{sinc}\left(\frac{n\tau}{T_s}\right) X(\omega - n\omega_s)$$

> **Key Observation:**
> Each $n$-th spectral replica $X(\omega - n\omega_s)$ is scaled by a **constant** weight $c_n = \frac{A\tau}{T_s}\text{sinc}\left(\frac{n\tau}{T_s}\right)$. For the $n = 0$ baseband replica, $\text{sinc}(0) = 1$, so the baseband term is simply $\frac{A\tau}{T_s} X(\omega)$. Thus, **natural sampling introduces zero amplitude distortion** in the baseband, and $x(t)$ can be recovered exactly by an ideal LPF of gain $\frac{T_s}{A\tau}$.

> **[ INSERT FIGURE HERE ]**
> *Figure 8.8: Natural sampling: (a) $x(t)$ and rectangular pulse train $p(t)$, (b) naturally sampled signal $x_{\text{nat}}(t)$ whose pulse tops follow $x(t)$, and (c) spectrum $X_{\text{nat}}(\omega)$ showing replicas weighted by the discrete $\text{sinc}(n\tau/T_s)$ envelope.*

---

### 8.7.3 Flat-Top Sampling

In practical **Sample-and-Hold (S/H)** circuits, the instantaneous sample $x(nT_s)$ is captured and **held constant** for a duration $\tau$ ($\tau \le T_s$), producing flat-topped rectangular pulses.

Let the basic rectangular pulse of width $\tau$ and amplitude $A$ be:

$$h_{\text{pulse}}(t) = A\,\text{rect}\left(\frac{t}{\tau}\right) \quad \text{(centered)} \qquad \text{or} \qquad h_{\text{pulse}}(t) = A\,\text{rect}\left(\frac{t - \tau/2}{\tau}\right) \quad \text{(causal)}$$

Using the centered pulse for simplicity (the causal version merely adds a linear phase shift $e^{-j\omega\tau/2}$), the flat-top sampled signal is:

$$x_{\text{flat}}(t) = \sum_{n=-\infty}^{\infty} x(nT_s)\, h_{\text{pulse}}(t - nT_s)$$

Recognising that $h_{\text{pulse}}(t - nT_s) = \delta(t - nT_s) * h_{\text{pulse}}(t)$, we can write $x_{\text{flat}}(t)$ as the **convolution** of the ideal impulse-sampled signal $x_s(t)$ with $h_{\text{pulse}}(t)$:

$$x_{\text{flat}}(t) = \left[\sum_{n=-\infty}^{\infty} x(nT_s)\,\delta(t - nT_s)\right] * h_{\text{pulse}}(t) = x_s(t) * h_{\text{pulse}}(t)$$

#### Spectrum Derivation
Taking the Fourier transform and applying the convolution theorem:

$$X_{\text{flat}}(\omega) = X_s(\omega)\, H_{\text{pulse}}(\omega)$$

First compute $H_{\text{pulse}}(\omega)$:

$$H_{\text{pulse}}(\omega) = \int_{-\tau/2}^{\tau/2} A\, e^{-j\omega t}\, dt = A\tau\,\frac{\sin(\omega\tau/2)}{\omega\tau/2} = A\tau\,\text{sinc}\left(\frac{\omega\tau}{2\pi}\right) = A\tau\,\text{sinc}(f\tau)$$

*(For the causal pulse $A\,\text{rect}\!\left(\frac{t - \tau/2}{\tau}\right)$, $H_{\text{pulse}}(\omega) = A\tau\,\text{sinc}(f\tau)\,e^{-j\omega\tau/2}$.)*

Substituting $X_s(\omega) = \frac{1}{T_s}\sum_{n=-\infty}^{\infty} X(\omega - n\omega_s)$ yields:

$$X_{\text{flat}}(\omega) = \frac{A\tau}{T_s}\,\text{sinc}\left(\frac{\omega\tau}{2\pi}\right) \sum_{n=-\infty}^{\infty} X(\omega - n\omega_s) = \frac{A\tau}{T_s}\,\text{sinc}(f\tau) \sum_{n=-\infty}^{\infty} X(f - n f_s)$$

#### Aperture Effect and Equalisation
Compare $X_{\text{flat}}(f)$ with $X_{\text{nat}}(f)$:
- In **natural sampling**, $\text{sinc}(nf_s\tau)$ is evaluated at discrete integers $n$, so the $n = 0$ baseband copy is multiplied by $\text{sinc}(0) = 1$ (no distortion).
- In **flat-top sampling**, the **continuous** function $\text{sinc}(f\tau)$ multiplies the *entire* spectrum, including the $n = 0$ baseband copy:
  $$X_{\text{flat},0}(f) = \frac{A\tau}{T_s}\,\text{sinc}(f\tau)\, X(f), \quad |f| \le f_m$$
  Because $\text{sinc}(f\tau)$ decreases as $|f|$ increases from $0$ to $f_m$, higher frequencies within the signal passband are attenuated relative to DC. This high-frequency roll-off is called the **aperture effect**.

To restore $X(f)$ without distortion, an **equaliser filter** is cascaded after the reconstruction LPF with frequency response:

$$H_{\text{eq}}(f) = \frac{1}{\text{sinc}(f\tau)} = \frac{\pi f \tau}{\sin(\pi f \tau)}, \quad |f| \le f_m$$

*(If the pulse width is very small, $\tau \ll T_s$, then $f_m \tau \ll 1$ and $\text{sinc}(f\tau) \approx 1$, making the aperture effect negligible.)*

> **[ INSERT FIGURE HERE ]**
> *Figure 8.9: Flat-top sampling: (a) flat-top sampled waveform $x_{\text{flat}}(t)$ with pulse width $\tau$, (b) spectrum $X_{\text{flat}}(f)$ multiplied by the continuous $\text{sinc}(f\tau)$ envelope showing passband droop (aperture effect), and (c) equaliser magnitude response $H_{\text{eq}}(f) = 1/\text{sinc}(f\tau)$ over $|f| \le f_m$.*

### Comparison of Sampling Techniques

| Feature | Ideal Sampling | Natural Sampling | Flat-Top Sampling |
|---|---|---|---|
| **Time-domain operation** | $x(t)\,\delta_{T_s}(t)$ | $x(t)\,p(t)$ | $x_s(t) * h_{\text{pulse}}(t)$ |
| **Pulse top shape** | Impulse (zero width) | Follows $x(t)$ | Flat (constant during $\tau$) |
| **Spectrum** | $\frac{1}{T_s}\sum_n X(\omega - n\omega_s)$ | $\frac{A\tau}{T_s}\sum_n \text{sinc}(nf_s\tau) X(\omega - n\omega_s)$ | $\frac{A\tau}{T_s}\text{sinc}(f\tau)\sum_n X(\omega - n\omega_s)$ |
| **Baseband distortion** | None | None | Yes (**aperture effect** $\text{sinc}(f\tau)$) |
| **Equaliser needed?** | No | No | Yes ($H_{\text{eq}}(f) = 1/\text{sinc}(f\tau)$) |
| **Physical realisability** | Unrealisable | Practical (analog switch) | Most practical (Sample-and-Hold) |

---

## 8.8 Data Reconstruction

**Data reconstruction** (interpolation) is the inverse of sampling: recovering a continuous-time signal $\hat{x}(t)$ from its discrete-time samples $x[n] = x(nT_s)$.

### 8.8.1 Ideal Reconstruction Filter

Assume $x(t)$ is band-limited to $\omega_m$ and sampled at $\omega_s \ge 2\omega_m$ so that no aliasing occurs. From Section 8.3:

$$X_s(\omega) = \frac{1}{T_s} \sum_{n=-\infty}^{\infty} X(\omega - n\omega_s)$$

To isolate the $n = 0$ baseband component $\frac{1}{T_s}X(\omega)$ and cancel the $\frac{1}{T_s}$ scaling factor, we pass $x_s(t)$ through an **ideal low-pass reconstruction filter** $H_r(\omega)$ with passband gain $T_s$ and cutoff frequency $\omega_c$ satisfying $\omega_m \le \omega_c \le \omega_s - \omega_m$ (standard choice: $\omega_c = \frac{\omega_s}{2} = \frac{\pi}{T_s}$):

$$H_r(\omega) = \begin{cases} T_s, & |\omega| \le \omega_c \\ 0, & |\omega| > \omega_c \end{cases} = T_s\,\text{rect}\left(\frac{\omega}{2\omega_c}\right)$$

Then $Y(\omega) = X_s(\omega) H_r(\omega) = \frac{1}{T_s} X(\omega) \cdot T_s = X(\omega)$, so $y(t) = x(t)$ exactly.

#### Derivation of Impulse Response $h_r(t)$ and Interpolation Formula
Taking the inverse Fourier transform of $H_r(\omega)$:

$$\begin{aligned}
h_r(t) &= \frac{1}{2\pi} \int_{-\infty}^{\infty} H_r(\omega)\, e^{j\omega t}\, d\omega = \frac{T_s}{2\pi} \int_{-\omega_c}^{\omega_c} e^{j\omega t}\, d\omega \\
&= \frac{T_s}{2\pi} \left[ \frac{e^{j\omega t}}{j t} \right]_{-\omega_c}^{\omega_c} = \frac{T_s}{2\pi} \cdot \frac{e^{j\omega_c t} - e^{-j\omega_c t}}{j t} = \frac{T_s}{\pi t} \sin(\omega_c t) \\
&= \frac{\omega_c T_s}{\pi} \cdot \frac{\sin(\omega_c t)}{\omega_c t}
\end{aligned}$$

Setting the cutoff at the Nyquist boundary $\omega_c = \frac{\omega_s}{2} = \frac{\pi}{T_s}$ gives $\omega_c T_s = \pi$, so:

$$h_r(t) = \frac{\sin(\pi t / T_s)}{\pi t / T_s} = \text{sinc}\left(\frac{t}{T_s}\right)$$

Convolving the impulse-sampled signal $x_s(t) = \sum_{n=-\infty}^{\infty} x(nT_s)\,\delta(t - nT_s)$ with $h_r(t)$ gives the **Whittaker–Shannon interpolation formula**:

$$x(t) = x_s(t) * h_r(t) = \sum_{n=-\infty}^{\infty} x(nT_s)\, h_r(t - nT_s) = \sum_{n=-\infty}^{\infty} x(nT_s)\,\text{sinc}\left(\frac{t - nT_s}{T_s}\right)$$

#### Key Properties of Ideal $\text{sinc}$ Interpolation
- **Zero inter-sample interference at $t = kT_s$:** Since $\text{sinc}(k - n) = 1$ for $k = n$ and $0$ for all $k \ne n$, at every sampling instant $t = kT_s$ only the $n = k$ term is non-zero, yielding $x(kT_s)$ exactly. Between samples, all $\text{sinc}$ tails add constructively to form the smooth continuous-time waveform $x(t)$.
- **Non-causality and unrealisability:** Because $h_r(t) = \text{sinc}(t/T_s)$ is non-zero for $t < 0$ and extends over $(-\infty, \infty)$, computing $x(t)$ at any instant requires infinitely many past *and future* samples. Hence, ideal reconstruction is physically unrealisable in real time.

> **[ INSERT FIGURE HERE ]**
> *Figure 8.10: Ideal reconstruction: (a) ideal LPF frequency response $H_r(\omega)$, (b) its non-causal impulse response $h_r(t) = \text{sinc}(t/T_s)$, and (c) Whittaker–Shannon interpolation showing individual weighted $\text{sinc}$ pulses summing to reconstruct $x(t)$.*

---

### 8.8.2 Zero Order Hold

Because ideal $\text{sinc}$ interpolation is non-causal, practical DACs use causal, finite-support hold circuits. The simplest and most widespread is the **Zero-Order Hold (ZOH)**.

A ZOH takes each sample $x(nT_s)$ and **holds its value constant** over the entire sampling interval $[nT_s, \, (n+1)T_s)$ until the next sample arrives, producing a **staircase approximation** $\hat{x}_{\text{ZOH}}(t)$:

$$\hat{x}_{\text{ZOH}}(t) = \sum_{n=-\infty}^{\infty} x(nT_s)\,\big[u(t - nT_s) - u(t - (n+1)T_s)\big]$$

Viewing the ZOH as an LTI filter driven by the impulse-sampled signal $x_s(t)$, its **impulse response** is a causal rectangular pulse of duration $T_s$ and unit amplitude:

$$h_{\text{ZOH}}(t) = u(t) - u(t - T_s) = \text{rect}\left(\frac{t - T_s/2}{T_s}\right) = \begin{cases} 1, & 0 \le t < T_s \\ 0, & \text{otherwise} \end{cases}$$

Indeed, $x_s(t) * h_{\text{ZOH}}(t) = \sum_{n=-\infty}^{\infty} x(nT_s)\, h_{\text{ZOH}}(t - nT_s) = \hat{x}_{\text{ZOH}}(t)$. Because $h_{\text{ZOH}}(t) = 0$ for $t < 0$, the ZOH is **causal and physically realisable**.

> **[ INSERT FIGURE HERE ]**
> *Figure 8.11: Zero-Order Hold: (a) causal impulse response $h_{\text{ZOH}}(t) = u(t) - u(t - T_s)$, and (b) staircase output $\hat{x}_{\text{ZOH}}(t)$ superimposed on the original continuous-time signal $x(t)$.*

---

### 8.8.3 Transfer Function of a Zero Order Hold

To evaluate how well the ZOH suppresses the unwanted spectral replicas at $n\omega_s$ ($n \ne 0$), we derive its frequency response $H_{\text{ZOH}}(\omega)$ (and $s$-domain transfer function $H_{\text{ZOH}}(s)$).

#### Step-by-Step Derivation
Taking the Fourier transform of $h_{\text{ZOH}}(t) = u(t) - u(t - T_s)$:

$$\begin{aligned}
H_{\text{ZOH}}(\omega) &= \int_{-\infty}^{\infty} h_{\text{ZOH}}(t)\, e^{-j\omega t}\, dt = \int_{0}^{T_s} 1 \cdot e^{-j\omega t}\, dt \\
&= \left[ \frac{e^{-j\omega t}}{-j\omega} \right]_{0}^{T_s} = \frac{1 - e^{-j\omega T_s}}{j\omega}
\end{aligned}$$

*(In the Laplace domain, replacing $j\omega$ with $s$ gives $H_{\text{ZOH}}(s) = \frac{1 - e^{-sT_s}}{s}$.)*

To separate magnitude and phase, factor out $e^{-j\omega T_s / 2}$:

$$\begin{aligned}
H_{\text{ZOH}}(\omega) &= e^{-j\omega T_s / 2} \left( \frac{e^{j\omega T_s / 2} - e^{-j\omega T_s / 2}}{j\omega} \right) \\
&= e^{-j\omega T_s / 2} \cdot \frac{2j \sin(\omega T_s / 2)}{j\omega} \\
&= T_s \cdot \frac{\sin(\omega T_s / 2)}{\omega T_s / 2}\, e^{-j\omega T_s / 2}
\end{aligned}$$

Using $\text{sinc}(u) = \frac{\sin(\pi u)}{\pi u}$, we obtain the standard form:

$$H_{\text{ZOH}}(\omega) = T_s\,\text{sinc}\left(\frac{\omega T_s}{2\pi}\right) e^{-j\omega T_s / 2} = T_s\,\text{sinc}(f T_s)\, e^{-j\pi f T_s}$$

#### Magnitude and Phase Analysis
1. **Magnitude response:**
   $$|H_{\text{ZOH}}(\omega)| = T_s \left|\text{sinc}\left(\frac{\omega T_s}{2\pi}\right)\right|$$
   - **DC gain:** $|H_{\text{ZOH}}(0)| = T_s$, matching the ideal reconstruction filter gain $T_s$.
   - **Spectral zeros:** $|H_{\text{ZOH}}(\omega)| = 0$ at $\omega = k\omega_s = \frac{2\pi k}{T_s}$ for all non-zero integers $k = \pm 1, \pm 2, \ldots$.
   - **Passband droop (aperture effect):** At the Nyquist boundary $\omega = \frac{\omega_s}{2} = \frac{\pi}{T_s}$,
     $$\left|H_{\text{ZOH}}\left(\frac{\omega_s}{2}\right)\right| = T_s \frac{\sin(\pi/2)}{\pi/2} = \frac{2}{\pi} T_s \approx 0.6366\, T_s \quad (\approx -3.92\text{ dB})$$
     High frequencies near $f_s/2$ are attenuated by nearly $4\text{ dB}$.
   - **Incomplete image rejection:** Unlike the ideal LPF, $|H_{\text{ZOH}}(\omega)|$ has significant sidelobes beyond $\omega_s/2$ (the first sidelobe peaks at $\approx -13.3\text{ dB}$). Consequently, the staircase output $\hat{x}_{\text{ZOH}}(t)$ still contains residual high-frequency spectral images.

2. **Phase response:**
   $$\angle H_{\text{ZOH}}(\omega) = -\frac{\omega T_s}{2} \quad \text{(for } |\omega| < \omega_s\text{)}$$
   This is a **linear phase** corresponding to a constant time delay of:
   $$\tau_d = -\frac{d}{d\omega}\left(-\frac{\omega T_s}{2}\right) = \frac{T_s}{2}$$
   Physically, holding each sample for duration $T_s$ shifts the center of each step to $t = nT_s + \frac{T_s}{2}$, delaying the reconstructed signal by **half a sampling period**.

> **Practical DAC Architecture:** Because a ZOH leaves $-13.3\text{ dB}$ sidelobe images and introduces a $\text{sinc}(fT_s)$ droop, a practical DAC is followed by an **analog smoothing (reconstruction) LPF** to remove the staircase corners (high-frequency images), and—when flat passband response is critical—a digital $\text{sinc}^{-1}$ pre-equaliser before the DAC.

> **[ INSERT FIGURE HERE ]**
> *Figure 8.12: Frequency response of the Zero-Order Hold: (a) magnitude $|H_{\text{ZOH}}(\omega)|$ compared with the ideal reconstruction filter $|H_r(\omega)|$, showing zeros at $n\omega_s$, $-3.92\text{ dB}$ droop at $\omega_s/2$, and sidelobes; (b) linear phase $\angle H_{\text{ZOH}}(\omega)$ with slope $-T_s/2$ (plus $\pm\pi$ phase jumps at spectral zeros).*

---

## 8.9 Sampling of Band Pass Signals

### Motivation
Consider a real **bandpass signal** $x(t)$ whose spectrum $X(f)$ is non-zero only within two symmetric frequency bands:

$$f_L \le |f| \le f_H, \qquad \text{with bandwidth } B = f_H - f_L$$

where $f_L > 0$ is the lower cutoff frequency and $f_H$ is the upper cutoff frequency.

If we blindly apply the low-pass Nyquist theorem, we would sample at $f_s \ge 2f_H$. However, when $f_H \gg B$ (for example, an intermediate-frequency radio signal with $f_L = 99.9\text{ MHz}$, $f_H = 100.1\text{ MHz}$, $B = 200\text{ kHz}$), sampling at $2f_H = 200.2\text{ MHz}$ is enormously wasteful because almost the entire spectrum between $0$ and $f_L$ is empty!

The **Bandpass Sampling Theorem** (also called **undersampling** or **sub-Nyquist sampling**) exploits these empty spectral gaps so that we only need to sample at a rate proportional to the **bandwidth $B$**, not $f_H$.

---

### Bandpass Sampling Theorem & Derivation

When $x(t)$ is impulse-sampled at rate $f_s$, its spectrum is:

$$X_s(f) = f_s \sum_{n=-\infty}^{\infty} X(f - n f_s)$$

The original spectrum consists of:
- A **positive-frequency band** $P = [f_L, \, f_H]$ of width $B$.
- A **negative-frequency band** $N = [-f_H, \, -f_L]$ of width $B$.

As $n$ increases, the shifted copies of the negative-frequency band $N + n f_s = [-f_H + n f_s, \, -f_L + n f_s]$ march rightward across the frequency axis. To avoid aliasing, **no shifted copy of $N$ may overlap with $P = [f_L, f_H]$** (and by symmetry, no shifted copy of $P$ will overlap with $N$ or any other copy).

Let $k \ge 1$ be the integer index such that the $(k-1)$-th copy of $N$ lies completely to the **left** of $P$, and the $k$-th copy of $N$ lies completely to the **right** of $P$:
1. Upper edge of $(k-1)$-th copy $\le$ lower edge of $P$:
   $$-f_L + (k - 1)f_s \le f_L \implies (k - 1)f_s \le 2f_L$$
2. Lower edge of $k$-th copy $\ge$ upper edge of $P$:
   $$-f_H + k f_s \ge f_H \implies k f_s \ge 2f_H$$

Combining both inequalities gives the **exact allowable range of sampling frequencies** for a chosen integer $k$:

$$\frac{2f_H}{k} \le f_s \le \frac{2f_L}{k - 1} \qquad (\text{for } k = 1, \text{ only } f_s \ge 2f_H \text{ is required})$$

For this interval to be non-empty, we need $\frac{2f_H}{k} \le \frac{2f_L}{k - 1}$:

$$(k - 1)f_H \le k f_L \implies k(f_H - f_L) \le f_H \implies k B \le f_H \implies k \le \frac{f_H}{B}$$

Therefore, the **maximum valid integer** $k$ is:

$$k_{\max} = \left\lfloor \frac{f_H}{B} \right\rfloor$$

where $\lfloor \cdot \rfloor$ denotes the floor function (largest integer $\le f_H / B$).

#### Minimum Bandpass Sampling Rate
Choosing $k = k_{\max} = \lfloor f_H / B \rfloor$ yields the **minimum possible sampling rate**:

$$f_{s,\min} = \frac{2f_H}{k} = \frac{2f_H}{\lfloor f_H / B \rfloor}$$

### Key Insights & Special Cases
1. **Bounds on $f_{s,\min}$:** Since $k \le \frac{f_H}{B} < k + 1$, it follows that:
   $$2B \le f_{s,\min} < 4B$$
   - The theoretical lower limit $f_{s,\min} = 2B$ is achieved **if and only if** $f_H$ is an exact integer multiple of the bandwidth $B$ ($f_H = k B$, i.e., **integer-band positioning**).
   - For $f_H \gg B$, $f_H / B$ is large, so $\frac{f_H}{\lfloor f_H/B \rfloor} \approx 1$ and $f_{s,\min} \approx 2B$.
2. **Valid range vs. gaps:** Not every $f_s > f_{s,\min}$ works! Only values of $f_s$ inside the union of intervals $\bigcup_{k=1}^{\lfloor f_H/B \rfloor} \left[\frac{2f_H}{k}, \, \frac{2f_L}{k-1}\right]$ avoid aliasing; frequencies falling in the gaps between these intervals *will* cause aliasing.
3. **Spectral orientation:**
   - When $k$ is **even**, the replica falling in $[0, f_s/2]$ comes from a positive-frequency shift (normal orientation).
   - When $k$ is **odd**, the replica falling in $[0, f_s/2]$ comes from a negative-frequency shift (**spectrally inverted**, which is easily un-flipped in DSP if needed).
4. **Reconstruction:** Unlike low-pass signals (which are reconstructed with an LPF), a bandpass signal is reconstructed from its samples using an **ideal bandpass filter** centered on $[f_L, f_H]$ with passband gain $T_s$.

> **[ INSERT FIGURE HERE ]**
> *Figure 8.13: Bandpass sampling: (a) bandpass spectrum on $[-f_H, -f_L] \cup [f_L, f_H]$, (b) interleaved spectral replicas for $f_s = 2f_H/k$ showing the $(k-1)$-th and $k$-th negative-frequency replicas straddling $[f_L, f_H]$ without overlap, and (c) normalised allowable sampling rate $f_s/B$ versus $f_H/B$ (the classic bandpass sampling wedge diagram).*

### Worked Examples: Bandpass Sampling

**Example 8.4 (Non-integer $f_H/B$):**
A bandpass signal occupies $f_L = 20\text{ kHz}$ to $f_H = 35\text{ kHz}$. Find the minimum sampling rate and all valid sampling rate intervals.
- Bandwidth: $B = f_H - f_L = 35 - 20 = 15\text{ kHz}$.
- Ratio: $\frac{f_H}{B} = \frac{35}{15} = 2.333 \implies k_{\max} = \lfloor 2.333 \rfloor = 2$.
- **Minimum sampling rate** (at $k = 2$):
  $$f_{s,\min} = \frac{2f_H}{k_{\max}} = \frac{2(35)}{2} = 35\text{ kHz}$$
  *(Notice that $2B = 30\text{ kHz}$ would cause aliasing here, because $f_H = 35\text{ kHz}$ is not an integer multiple of $B = 15\text{ kHz}$!)*
- **All valid intervals:**
  - $k = 1$: $f_s \ge 2(35) = 70\text{ kHz}$ (low-pass Nyquist range).
  - $k = 2$: $\frac{2(35)}{2} \le f_s \le \frac{2(20)}{2 - 1} \implies 35\text{ kHz} \le f_s \le 40\text{ kHz}$.
- Notice the forbidden gap $(40\text{ kHz}, 70\text{ kHz})$: for instance, $f_s = 50\text{ kHz}$ is *higher* than $35\text{ kHz}$, yet it causes aliasing!

**Example 8.5 (Integer-band positioning):**
A bandpass signal occupies $f_L = 10\text{ MHz}$ to $f_H = 12\text{ MHz}$.
- Bandwidth: $B = 12 - 10 = 2\text{ MHz}$.
- Ratio: $\frac{f_H}{B} = \frac{12}{2} = 6$ (exact integer) $\implies k_{\max} = 6$.
- **Minimum sampling rate:**
  $$f_{s,\min} = \frac{2(12)}{6} = 4\text{ MHz} = 2B$$
- Valid interval for $k = 6$: $\frac{24}{6} \le f_s \le \frac{20}{5} \implies 4\text{ MHz} \le f_s \le 4\text{ MHz}$ (single point $f_s = 4\text{ MHz}$). In practice, one adds a small guard band around $B$ before applying bandpass sampling so $f_s$ sits comfortably inside a non-zero-width interval.
