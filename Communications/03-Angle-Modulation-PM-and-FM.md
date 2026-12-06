---
subject: "Communications"
topic: 3
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[02-Amplitude-Modulation-DSB-AM-SSB-VSB|← Previous]] | [[04-Radio-Transmitters-Superheterodyne-Receivers-and-Multiplexing|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 3. Angle Modulation: Phase Modulation (PM) and Frequency Modulation (FM)

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Angle Modulation PM and FM))
    Instantaneous Phase and Frequency
      Constant Envelope Intuition
      PM vs FM Integral-Derivative Duality
      Frequency Deviation Beta and Deviation Ratio
    NBFM and WBFM Spectra
      NBFM Phasor vs AM Phasor
      WBFM Bessel Expansion J_n beta
      Carrier Nulls and Constant Power A_c^2/2
      Universal Curve and Carson Rule
    FM Generation
      Direct VCO Varactor and AFC
      Indirect Armstrong Method Multipliers and Mixers
    FM Demodulation
      Hard Limiter plus Ideal Discriminator
      Balanced Slope Foster-Seeley and Ratio Detectors
      Zero-Crossing and PLL FM Demodulator
      Nonlinear Interference and AM PM FM Comparison
```

---

## 3.1 Fundamentals of Instantaneous Phase and Frequency

In Amplitude Modulation (Chapter 2), the message rides directly on the *height* (amplitude) of the carrier wave. That makes AM inherently vulnerable to two physical enemies: **additive noise spikes** (lightning, ignition sparks) that alter the amplitude directly, and **nonlinear power amplifiers** (efficient Class-C amplifiers) that clip peaks and distort the envelope. **Angle modulation** flips the strategy completely: keep the carrier amplitude strictly **constant**, and hide the message inside the *timing* (phase or frequency) of the carrier oscillations!

### 3.1.1 Constant-envelope intuition and definitions of instantaneous phase $\theta_i(t)$ and frequency $f_i(t)$

Write a general **angle-modulated** carrier as:

$$s(t) = A_c \cos\!\big(\theta_i(t)\big)$$

where $A_c$ is a strictly constant amplitude and $\theta_i(t)$ is the **instantaneous phase angle** (in radians):

$$\theta_i(t) = 2\pi f_c t + \phi(t)$$

Here $2\pi f_c t$ is the unmodulated carrier phase advancing at constant angular rate $2\pi f_c$, and $\phi(t)$ is the **phase deviation** carrying the message $m(t)$.

How fast is the wave oscillating at instant $t$? Just as instantaneous velocity is the time derivative of position, the **instantaneous angular frequency** $\omega_i(t)$ (rad/s) and **instantaneous cyclic frequency** $f_i(t)$ (Hz) are defined as the time rate of change of the total angle $\theta_i(t)$:

$$\omega_i(t) = \frac{d\theta_i(t)}{dt} = 2\pi f_c + \frac{d\phi(t)}{dt}, \qquad f_i(t) = \frac{1}{2\pi}\frac{d\theta_i(t)}{dt} = f_c + \frac{1}{2\pi}\frac{d\phi(t)}{dt}$$

**Why constant envelope is a huge engineering win:**
1. Any amplitude ripple picked up from noise or fading can be brutally chopped off at the receiver by a **hard limiter** without touching the message stored in the zero-crossings!
2. The transmitter can use ultra-efficient **Class-C nonlinear power amplifiers** ($\sim 80\%$ efficiency vs. $\sim 35\%$ for linear Class-AB AM amplifiers) because amplitude clipping does not harm a constant-envelope sinusoid.
3. Because $s(t)$ is a **nonlinear** function of $m(t)$ (trigonometric $\cos(\cdot)$), superposition does *not* hold! That nonlinearity lets angle modulation **expand bandwidth** deliberately in exchange for dramatically superior noise immunity (proved in Chapter 7).

### 3.1.2 Phase Modulation (PM) and Frequency Modulation (FM) equations and their integral-derivative duality

There are two canonical ways to make $\theta_i(t)$ depend linearly on the message $m(t)$:

1. **Phase Modulation (PM):** The phase deviation $\phi(t)$ is directly proportional to $m(t)$:
   $$\phi_{\text{PM}}(t) = k_p\,m(t) \implies s_{\text{PM}}(t) = A_c\cos\!\big(2\pi f_c t + k_p\,m(t)\big)$$
   where $k_p$ is the **phase sensitivity** ($\text{rad/V}$). The instantaneous frequency is:
   $$f_i(t) = f_c + \frac{k_p}{2\pi}\frac{dm(t)}{dt}$$
2. **Frequency Modulation (FM):** The instantaneous frequency deviation $f_i(t) - f_c$ is directly proportional to $m(t)$:
   $$f_i(t) = f_c + k_f\,m(t) \implies \theta_i(t) = 2\pi f_c t + 2\pi k_f \int_{-\infty}^{t} m(\tau)\,d\tau$$
   $$s_{\text{FM}}(t) = A_c\cos\!\left(2\pi f_c t + 2\pi k_f \int_{-\infty}^{t} m(\tau)\,d\tau\right)$$
   where $k_f$ is the **frequency sensitivity** ($\text{Hz/V}$).

![Figure 3.1](./assets/Figure-3.1.png)
> *Figure 3.1: Time-domain comparison of a baseband message $m(t)$ (square/sinusoidal) with its corresponding AM, FM (carrier compresses at positive peaks of $m(t)$), and PM (carrier compresses at positive slopes of $m(t)$) waveforms.*

#### Integral–Derivative Duality Between PM and FM

Notice the exact structural bridge between the two equations:
* **FM = PM of the integral of $m(t)$:** Integrate $m(t)$ first, then feed it into a **PM modulator** $\implies$ you get **FM**!
* **PM = FM of the derivative of $m(t)$:** Differentiate $m(t)$ first, then feed it into an **FM modulator** $\implies$ you get **PM**!

```mermaid
flowchart LR
    M1["m(t)"] --> INT["Integrator ∫ dt"] --> PM["Phase Modulator (PM)"] --> FMOUT["FM Output"]
    M2["m(t)"] --> DIFF["Differentiator d/dt"] --> FM["Frequency Modulator (FM)"] --> PMOUT["PM Output"]
```

> [!warning] Crucial Concept: Can You Tell FM from PM by Looking at an Unlabeled Waveform?
> For a single sinusoidal message $m(t) = A_m\cos(2\pi f_m t)$ whose amplitude and frequency are fixed, PM and FM waves look **identical** (merely shifted by $90^\circ$ in the modulating phase). You can distinguish them *only* when you **vary $f_m$**: in FM, the frequency deviation $\Delta f = k_f A_m$ is independent of $f_m$ (so $\beta_{\text{FM}} \propto 1/f_m$); in PM, the phase deviation $\Delta\theta = k_p A_m$ is independent of $f_m$, while peak frequency deviation $\Delta f_{\text{PM}} = \frac{k_p}{2\pi}(2\pi f_m A_m) = k_p A_m f_m$ grows linearly with $f_m$!

### 3.1.3 Single-tone FM: peak frequency deviation ($\Delta f$), modulation index ($\beta = \Delta f / f_m$), and deviation ratio ($D$)

Consider a single-tone sinusoidal message $m(t) = A_m\cos(2\pi f_m t)$ modulating an FM carrier:
1. **Instantaneous frequency:**
   $$f_i(t) = f_c + k_f A_m\cos(2\pi f_m t) = f_c + \Delta f\cos(2\pi f_m t)$$
   where **peak frequency deviation** is $\Delta f = k_f A_m$ (Hz)—the maximum excursion of $f_i(t)$ above or below $f_c$.
2. **Instantaneous phase:** Integrating $2\pi f_i(t)$ gives:
   $$\theta_i(t) = 2\pi f_c t + \frac{\Delta f}{f_m}\sin(2\pi f_m t) = 2\pi f_c t + \beta\sin(2\pi f_m t)$$
   Therefore, the **single-tone FM waveform** is:
   $$s_{\text{FM}}(t) = A_c\cos\!\big(2\pi f_c t + \beta\sin(2\pi f_m t)\big)$$
3. **FM Modulation Index ($\beta$):**
   $$\beta = \frac{\Delta f}{f_m} = \frac{k_f A_m}{f_m} \quad (\text{dimensionless, equals peak phase deviation in radians!})$$
   Notice that unlike AM (where $\mu \le 1$), in FM **$\beta$ can be arbitrarily large** (e.g., $\beta = 5$ in commercial broadcast FM)!
4. **Deviation Ratio ($D$) for Arbitrary Non-Sinusoidal Messages:** For a real voice/music message bandlimited to $W$ with peak amplitude $m_p = \max|m(t)|$, we replace $f_m$ by $W$ and define the **deviation ratio**:
   $$D = \frac{\Delta f_{\max}}{W} = \frac{k_f m_p}{W}$$
   In commercial FM radio ($88\text{–}108\text{ MHz}$), FCC/ITU standards fix $\Delta f_{\max} = 75\text{ kHz}$ and audio bandwidth $W = 15\text{ kHz}$, yielding $D = 75/15 = 5$.

---

## 3.2 Narrowband and Wideband FM Spectral Analysis

Because $s_{\text{FM}}(t)$ embeds the message *inside* a cosine, we cannot simply apply a linear Fourier shift property. Instead, we divide FM into two regimes based on $\beta$: **Narrowband FM ($\beta \ll 1$)** and **Wideband FM (arbitrary $\beta$)**.

### 3.2.1 Narrowband FM (NBFM, $\beta \ll 1$): phasor comparison with conventional AM

Expand $s_{\text{FM}}(t) = A_c\cos(2\pi f_c t + \beta\sin(2\pi f_m t))$ using $\cos(A + B) = \cos A\cos B - \sin A\sin B$:

$$s_{\text{FM}}(t) = A_c\cos(2\pi f_c t)\cos\!\big(\beta\sin(2\pi f_m t)\big) - A_c\sin(2\pi f_c t)\sin\!\big(\beta\sin(2\pi f_m t)\big)$$

When **$\beta \ll 1$** (practically $\beta \lesssim 0.3\text{ rad}$), apply the small-angle Taylor approximations $\cos\theta \approx 1$ and $\sin\theta \approx \theta$:

$$s_{\text{NBFM}}(t) \approx A_c\cos(2\pi f_c t) - \beta A_c\sin(2\pi f_m t)\sin(2\pi f_c t)$$

Using $\sin A\sin B = \frac{1}{2}[\cos(A - B) - \cos(A + B)]$, expand into carrier + two sidebands:

$$s_{\text{NBFM}}(t) \approx A_c\cos(2\pi f_c t) + \frac{\beta A_c}{2}\cos\!\big(2\pi(f_c + f_m)t\big) - \frac{\beta A_c}{2}\cos\!\big(2\pi(f_c - f_m)t\big)$$

Compare this side-by-side with single-tone conventional AM ($s_{\text{AM}}(t) = A_c\cos\omega_c t + \frac{\mu A_c}{2}\cos(\omega_c + \omega_m)t + \frac{\mu A_c}{2}\cos(\omega_c - \omega_m)t$):

* **Identical bandwidth ($2f_m$)** and **identical sideband amplitudes** (when $\beta = \mu$)!
* **One Crucial Difference—A Minus Sign on the LSB!** That $180^\circ$ inversion of the lower sideband rotates the resultant sideband phasor by **$90^\circ$ (quadrature)** relative to the carrier phasor!
  - In **AM**, the two counter-rotating sideband phasors always add **in phase** (collinear) with the carrier $\implies$ pure amplitude variation, zero phase variation.
  - In **NBFM**, the two sideband phasors add **perpendicular (in quadrature)** to the carrier $\implies$ primarily **phase variation** $\phi(t) \approx \beta\sin\omega_m t$ with only tiny residual second-order amplitude variation $\sqrt{1 + \beta^2\sin^2\omega_m t} \approx 1 + \frac{1}{2}\beta^2\sin^2\omega_m t$!

![Figure 3.2](./assets/Figure-3.2.png)
> *Figure 3.2: Phasor diagrams comparing Conventional AM (resultant sideband vector collinear with carrier, causing pure amplitude modulation) and Narrowband FM (inverted LSB rotates resultant sideband vector $90^\circ$ in quadrature to the carrier, causing phase modulation).*

### 3.2.2 Wideband FM (WBFM): Fourier-series expansion via Bessel functions of the first kind $J_n(\beta)$

When $\beta$ is *not* small, the small-angle approximation fails and higher-order sidebands emerge. Let us derive the **exact** spectrum of single-tone WBFM for *any* $\beta > 0$!

Write $s_{\text{FM}}(t)$ in complex-envelope form:

$$s_{\text{FM}}(t) = \operatorname{Re}\!\left\{A_c\,e^{j2\pi f_c t}\cdot e^{j\beta\sin(2\pi f_m t)}\right\}$$

Observe that the complex envelope $\tilde{s}(t) = A_c\,e^{j\beta\sin(2\pi f_m t)}$ is strictly **periodic** with fundamental period $T_m = 1/f_m$! Therefore, it admits an exact complex exponential Fourier series:

$$e^{j\beta\sin(2\pi f_m t)} = \sum_{n=-\infty}^{\infty} c_n\,e^{j2\pi n f_m t}$$

Compute the $n$-th Fourier coefficient $c_n$ by substituting $\theta = 2\pi f_m t$ ($dt = d\theta / (2\pi f_m)$):

$$c_n = \frac{1}{T_m}\int_{-T_m/2}^{T_m/2} e^{j\beta\sin(2\pi f_m t)}\,e^{-j2\pi n f_m t}\,dt = \frac{1}{2\pi}\int_{-\pi}^{\pi} e^{j(\beta\sin\theta - n\theta)}\,d\theta \equiv J_n(\beta)$$

That integral is the famous defining integral of the **$n$-th order Bessel function of the first kind**, $J_n(\beta)$! Substituting this exact series back into $s_{\text{FM}}(t) = \operatorname{Re}\{A_c e^{j2\pi f_c t}\sum_n J_n(\beta)e^{j2\pi n f_m t}\}$ gives the **exact WBFM spectral expansion**:

$$s_{\text{FM}}(t) = A_c \sum_{n=-\infty}^{\infty} J_n(\beta)\cos\!\big(2\pi(f_c + n f_m)t\big)$$

Taking the Fourier transform yields an **infinite** discrete set of sideband pairs spaced by $f_m$ around $f_c$:

$$S_{\text{FM}}(f) = \frac{A_c}{2}\sum_{n=-\infty}^{\infty} J_n(\beta)\Big[\delta(f - f_c - n f_m) + \delta(f + f_c + n f_m)\Big]$$

* $n = 0$: Carrier component at $f_c$ with amplitude $A_c J_0(\beta)$.
* $n = \pm 1$: First-order sideband pair at $f_c \pm f_m$ with amplitudes $A_c J_{\pm 1}(\beta)$.
* $n = \pm 2, \pm 3, \dots$: Higher-order sideband pairs at $f_c \pm n f_m$.

### 3.2.3 Properties of $J_n(\beta)$, carrier-null points, and constant total transmitted power ($A_c^2/2$)

Five Bessel identities explain every physical feature of FM spectra:

1. **Symmetry of Negative Orders:**
   $$J_{-n}(\beta) = (-1)^n J_n(\beta)$$
   - Even sidebands ($n = \pm 2, \pm 4, \dots$) have the **same sign**: $J_{-2}(\beta) = +J_2(\beta)$.
   - Odd sidebands ($n = \pm 1, \pm 3, \dots$) have **opposite signs**: $J_{-1}(\beta) = -J_1(\beta)$ (confirming our NBFM minus sign!).
2. **Small-$\beta$ Asymptotics:** For $\beta \ll 1$, $J_0(\beta) \approx 1$, $J_1(\beta) \approx \beta/2$, and $J_n(\beta) \approx \frac{(\beta/2)^n}{n!} \approx 0$ for $n \ge 2$—recovering NBFM cleanly.
3. **Parseval / Sum-of-Squares Identity (Constant Total Power!):**
   $$\sum_{n=-\infty}^{\infty} J_n^2(\beta) = J_0^2(\beta) + 2\sum_{n=1}^{\infty} J_n^2(\beta) = 1 \qquad \forall \beta$$
   Computing the total average transmitted power of WBFM by summing the powers of all carrier and sideband components:
   $$P_{\text{FM}} = \sum_{n=-\infty}^{\infty} \frac{\big[A_c J_n(\beta)\big]^2}{2} = \frac{A_c^2}{2}\sum_{n=-\infty}^{\infty} J_n^2(\beta) = \frac{A_c^2}{2} = P_c$$
   **Remarkable result:** Unlike AM (where modulation *adds* sideband power on top of carrier power), in FM the **total transmitted power is strictly constant ($A_c^2/2$) regardless of $\beta$**! Modulating an FM wave simply *borrows* power out of the carrier $J_0(\beta)$ and redistributes it into the sidebands $J_n(\beta)$.
4. **Carrier-Null Points:** Whenever $J_0(\beta) = 0$, the carrier component at $f_c$ **vanishes completely** ($100\%$ of power sits in the sidebands!). The first three carrier nulls occur at:
   $$\beta = 2.405, \quad 5.520, \quad 8.654$$
   *(Practical lab trick: RF engineers calibrate FM transmitters using the **Bessel-null method**—slowly raising modulating voltage $A_m$ while watching $f_c$ on a spectrum analyzer; the exact first null proves $\Delta f = 2.405\,f_m$!)*
5. **Rapid Decay Beyond $n > \beta$:** For large $\beta$, $J_n(\beta)$ oscillates for $n < \beta$ and decays exponentially fast once $n > \beta + 1$.

![Figure 3.3](./assets/Figure-3.3.png)
> *Figure 3.3: Plots of Bessel functions $J_0(\beta)$ through $J_4(\beta)$ versus modulation index $\beta$ highlighting the first carrier-null point at $\beta = 2.405$, alongside WBFM line spectra for $\beta = 0.5, 2.405,$ and $5.0$.*

### 3.2.4 Transmission bandwidth of FM: universal Bessel curve and Carson's rule ($B_T \approx 2(\Delta f + f_m)$)

Theoretically, an FM spectrum extends from $-\infty$ to $+\infty$, so its strict mathematical bandwidth is infinite. Practically, however, sidebands with $|J_n(\beta)| < 0.01$ carry negligible power (less than $0.01\%$ of unmodulated carrier power) and can be truncated by a bandpass filter without noticeable distortion.

1. **Exact $1\%$ Significant-Sideband Rule (Universal Bessel Curve):** Count the highest order $n_{\max}$ such that $|J_n(\beta)| \ge 0.01$ (retaining $\ge 98\%$ of total power); then:
   $$B_T = 2\,n_{\max}\,f_m$$
   Selected exact values (worth knowing for GATE):
   * $\beta = 0.1 \implies n_{\max} = 1 \implies B_T = 2f_m$
   * $\beta = 1.0 \implies n_{\max} = 3 \implies B_T = 6f_m$
   * $\beta = 2.0 \implies n_{\max} = 4 \implies B_T = 8f_m$
   * $\beta = 5.0 \implies n_{\max} = 8 \implies B_T = 16f_m$
   * $\beta = 10.0 \implies n_{\max} = 14 \implies B_T = 28f_m$
2. **Carson's Rule (Standard Engineering Approximation):** J.R. Carson proposed a simple closed-form formula that smoothly bridges the two exact asymptotes:
   - As $\beta \to 0$ (NBFM): $B_T \to 2f_m$.
   - As $\beta \to \infty$ (extreme WBFM, quasi-static frequency sweep from $f_c - \Delta f$ to $f_c + \Delta f$): $B_T \to 2\Delta f$.
   Adding the two limits yields **Carson's Rule**:
   $$B_T \approx 2(\Delta f + f_m) = 2f_m(\beta + 1)$$
   For an arbitrary baseband message of maximum frequency $W$ and deviation ratio $D = \Delta f / W$:
   $$B_T \approx 2(\Delta f + W) = 2W(D + 1)$$

> [!tip] Checking Carson's Rule Accuracy
> For commercial FM broadcast ($\Delta f = 75\text{ kHz}$, $W = 15\text{ kHz}$, $D = 5$):
> * **Carson's rule:** $B_T = 2(75 + 15) = 180\text{ kHz}$ (captures $\approx 98\%$ of power; FCC allocates $200\text{ kHz}$ per FM channel!).
> * **Exact $1\%$ Bessel rule ($D=5 \implies n_{\max}=8$):** $B_T = 2(8)(15) = 240\text{ kHz}$.
> Thus Carson's rule slightly **underestimates** the $1\%$ Bessel bandwidth for moderate $\beta \in [1, 10]$, though it is universally used in exams unless a Bessel table is explicitly given!

---

## 3.3 Generation of FM Signals

Two philosophies exist for generating WBFM: either vary an oscillator's frequency directly (**Direct FM**), or build a rock-solid crystal-controlled NBFM wave and stretch its frequency deviation via frequency multipliers (**Indirect / Armstrong FM**).

### 3.3.1 Direct FM generation using voltage-controlled oscillators (varactor diode VCO) and AFC stabilization

In **Direct FM**, the message $m(t)$ directly modulates the resonant frequency $f_i(t) = \frac{1}{2\pi\sqrt{L C(t)}}$ of an LC tank oscillator (Hartley or Colpitts) by varying a reverse-biased **varactor diode** (whose junction capacitance varies inversely with reverse bias voltage).

Let the total tank capacitance be $C(t) = C_0 - \Delta C(t)$, where $\Delta C(t) = k_c m(t) \ll C_0$. Expanding by the binomial series $(1 - x)^{-1/2} \approx 1 + \frac{1}{2}x$:

$$f_i(t) = \frac{1}{2\pi\sqrt{L C_0}}\left(1 - \frac{\Delta C(t)}{C_0}\right)^{-1/2} \approx f_c\left(1 + \frac{\Delta C(t)}{2C_0}\right) = f_c + \underbrace{\frac{f_c k_c}{2C_0}}_{k_f} m(t)$$

* **Advantage:** Easily achieves large frequency deviation $\Delta f$ with simple circuitry.
* **Fatal Weakness (Frequency Drift):** Because an LC oscillator is *not* crystal-controlled (you cannot pull a quartz crystal's frequency by $\pm 75\text{ kHz}$!), temperature and voltage changes cause the center frequency $f_c$ to drift out of its licensed channel.
* **Fix—Automatic Frequency Control (AFC):** Mix the VCO output with a stable **crystal reference oscillator**, pass through an FM discriminator to measure any DC frequency drift error, low-pass filter out the audio message, and feed the DC error voltage back to the varactor bias to lock $f_c$ onto target! (Modern synthesizers replace analog AFC with a **fractional-$N$ PLL**.)

### 3.3.2 Indirect (Armstrong) FM generation: NBFM modulator, frequency multipliers, and frequency mixers

Edwin Armstrong solved the crystal-stability problem brilliantly: start with an ultra-stable **crystal oscillator** at low frequency $f_1$, generate a tiny-deviation **NBFM** signal ($\beta_1 \le 0.2$ so linear approximation stays clean), and then **multiply** the frequency up to reach the desired WBFM deviation $\Delta f$!

```mermaid
flowchart LR
    M["m(t)"] --> INT["Integrator"] --> BM["Balanced Modulator"]
    XO["Crystal Osc f_1"] --> BM
    XO --> PS["-90° Shifter"] --> SUM(("Σ"))
    BM --> SUM
    SUM -->|"NBFM (f_1, Δf_1)"| M1["Freq Multiplier ×n_1"]
    M1 -->|"n_1 f_1, n_1 Δf_1"| MIX["Mixer + BPF"]
    LO["Crystal LO f_LO"] --> MIX
    MIX -->|"|n_1 f_1 ± f_LO|, n_1 Δf_1"| M2["Freq Multiplier ×n_2"]
    M2 -->|"WBFM (f_c, n_1 n_2 Δf_1)"| OUT["Final WBFM"]
```

![Figure 3.4](./assets/Figure-3.4.png)
> *Figure 3.4: Indirect (Armstrong) wideband FM transmitter architecture showing crystal-stabilized NBFM generation, frequency multiplication ($\times n_1, \times n_2$), and heterodyne frequency mixing to independently hit target $f_c$ and $\Delta f$.*

#### Crucial Distinction: Frequency Multiplier vs. Frequency Mixer (GATE Gold!)

Memorize how these two building blocks act on $(f_c, \Delta f, \beta)$:

1. **Frequency Multiplier ($\times n$):** Implemented by a nonlinear circuit (e.g., Class-C harmonic generator) + BPF tuned to $n f_c$, multiplying the *total instantaneous phase* $\theta_i(t)$ by $n$:
   $$f_c \longrightarrow n\,f_c, \qquad \Delta f \longrightarrow n\,\Delta f, \qquad \beta \longrightarrow n\,\beta \qquad (f_m \text{ unchanged!})$$
2. **Frequency Mixer (Converter with LO $f_{\text{LO}}$):** Translates the spectrum by $\pm f_{\text{LO}}$ without altering phase deviations:
   $$f_c \longrightarrow |f_c \pm f_{\text{LO}}|, \qquad \Delta f \longrightarrow \Delta f \text{ (unchanged!)}, \qquad \beta \longrightarrow \beta \text{ (unchanged!)}$$

Why does Armstrong's transmitter *need* a mixer between two multiplier chains ($\times n_1$ and $\times n_2$)? Because multiplying $f_1$ directly by the huge factor $n = \Delta f / \Delta f_1$ needed to reach $\Delta f = 75\text{ kHz}$ usually overshoots the desired broadcast carrier $f_c$ (e.g., $91.2\text{ MHz}$)! Inserting a mixer subtracts $f_{\text{LO}}$ to shift the carrier *down* without reducing $\Delta f$, and the second multiplier finishes scaling both to the exact target!

#### Worked Example 3.1: Designing an Armstrong Indirect FM Transmitter

**Problem:** An Armstrong FM transmitter starts with a crystal-controlled NBFM generator at $f_1 = 200\text{ kHz}$ with peak deviation $\Delta f_1 = 25\text{ Hz}$ (for audio $f_m = 50\text{ Hz}\text{–}15\text{ kHz}$, note $\beta_{1,\max} = 25/50 = 0.5$ or for $100\text{ Hz}$, $0.25$). The final broadcast output must have $f_c = 91.2\text{ MHz}$ and $\Delta f = 75\text{ kHz}$. Two multiplier chains are used: $n_1 = 64$ before a down-converting mixer (with $f_{\text{LO}}$) and $n_2 = 48$ after the mixer (with $n_1 n_2 = 3072$). Wait: verify the exact deviation and compute the required local oscillator frequency $f_{\text{LO}}$ (using difference mixing $f_2 = |n_1 f_1 - f_{\text{LO}}|$).

**Solution:**
1. **Check total frequency multiplication factor:**
   $$n_{\text{total}} = \frac{\Delta f}{\Delta f_1} = \frac{75{,}000\text{ Hz}}{25\text{ Hz}} = 3000$$
   Let us split $n_{\text{total}} = 3000 = n_1 \times n_2$ cleanly into cascades of doublers ($\times 2$), triplers ($\times 3$), and quintuplers ($\times 5$): choose $n_1 = 60$ ($2^2 \times 3 \times 5$) and $n_2 = 50$ ($2 \times 5^2$), so $n_1 n_2 = 3000$ gives **exact** $\Delta f = 3000 \times 25 = 75\text{ kHz}$!
2. **After first multiplier ($n_1 = 60$):**
   $$f_a = n_1 f_1 = 60 \times 200\text{ kHz} = 12.0\text{ MHz}, \qquad \Delta f_a = 60 \times 25\text{ Hz} = 1.5\text{ kHz}$$
3. **Required input to second multiplier ($n_2 = 50$):**
   To emerge at $f_c = 91.2\text{ MHz}$, the carrier entering $\times 50$ must be:
   $$f_b = \frac{f_c}{n_2} = \frac{91.2\text{ MHz}}{50} = 1.824\text{ MHz}$$
   Notice $\Delta f_b = \Delta f_a = 1.5\text{ kHz}$ (mixer preserves deviation!), so after $\times 50$: $\Delta f = 50 \times 1.5 = 75\text{ kHz}$ and $f_c = 50 \times 1.824 = 91.2\text{ MHz}$ $\checkmark$.
4. **Required crystal LO frequency $f_{\text{LO}}$:**
   Since $f_b = |f_a - f_{\text{LO}}|$, two valid choices exist:
   $$f_{\text{LO}} = f_a - f_b = 12.0 - 1.824 = 10.176\text{ MHz} \quad \text{or} \quad f_{\text{LO}} = f_a + f_b = 13.824\text{ MHz}$$
   Both yield exact $f_c = 91.2\text{ MHz}$ and $\Delta f = 75\text{ kHz}$ with full quartz-crystal stability!

---

## 3.4 Demodulation of FM Signals

Extracting $m(t)$ from $s_{\text{FM}}(t) = A_c\cos\big(2\pi f_c t + 2\pi k_f\int m(\tau)\,d\tau\big)$ requires a circuit whose output voltage is linearly proportional to the **instantaneous frequency deviation** $f_i(t) - f_c$.

### 3.4.1 Ideal frequency discriminator (differentiator + envelope detector) and hard limiter

What happens when we simply **differentiate** $s_{\text{FM}}(t)$ with respect to time? By the chain rule:

$$\frac{ds_{\text{FM}}(t)}{dt} = -A_c\Big[2\pi f_c + 2\pi k_f m(t)\Big]\sin\!\left(2\pi f_c t + 2\pi k_f \int_{-\infty}^t m(\tau)\,d\tau\right)$$

Look closely at the amplitude multiplying the sine wave:

$$E_{\text{diff}}(t) = 2\pi f_c A_c\left[1 + \frac{k_f}{f_c}m(t)\right]$$

**Magic!** Differentiation converts an FM wave directly into an **AM + FM hybrid wave** whose envelope is a perfectly linear replica of $m(t)$ (and since $\Delta f = k_f |m(t)|_{\max} \ll f_c$, the equivalent AM modulation index $\Delta f / f_c \ll 1$, guaranteeing zero overmodulation!). Feeding this differentiated signal into an ordinary **envelope detector** + DC blocker immediately recovers $2\pi A_c k_f m(t)$!

```mermaid
flowchart LR
    IN["Noisy r(t)"] --> BPF["Bandpass Filter (BW = B_T)"]
    BPF --> LIM["Hard Limiter + BPF (Removes AM Noise)"]
    LIM --> DIFF["Frequency-to-Amplitude Differentiator d/dt"]
    DIFF --> ED["Envelope Detector + DC Blocker"]
    ED --> OUT["Recovered k·m(t)"]
```

**Why the Bandpass Hard Limiter Precedes the Discriminator:**
If channel noise or fading introduced amplitude variations $A(t)$ onto $s_{\text{FM}}(t)$, the differentiator's envelope would become $2\pi A(t)[f_c + k_f m(t)]$, passing amplitude noise straight through to the audio output! Placing a **hard limiter** (clipping amplifier generating a constant-amplitude square wave preserving the exact zero-crossings) followed by a BPF tuned to $f_c$ strips away *all* amplitude fluctuations so $A(t) \to \text{const}$ before differentiation.

### 3.4.2 Practical slope detectors: balanced slope detector, Foster-Seeley discriminator, and ratio detector

An ideal differentiator has transfer function $|H(f)| = 2\pi f$ (linear slope across the FM band). In practical analog RF hardware, circuits approximate this linear **frequency-to-amplitude conversion slope** using tuned RLC resonators:

1. **Simple Slope Detector:** Tunes a single parallel RLC tank slightly *off* carrier center ($f_0 > f_c$) so $f_c$ sits halfway up the rising skirt of the resonance curve, followed by an envelope detector. Simple, *but* the resonance skirt is curved—causing nonlinear harmonic distortion for large $\Delta f$—and it has zero AM rejection without a limiter.
2. **Balanced Slope Detector (Travis Discriminator):** Uses **two** staggered resonant circuits tuned symmetrically above ($f_c + \delta f$) and below ($f_c - \delta f$) the carrier, feeding two opposing envelope detectors whose outputs are subtracted. Subtracting the two symmetric curves creates a wide, odd-symmetric **S-curve** that is remarkably linear across $[f_c - \Delta f, f_c + \Delta f]$ and produces **zero DC output** right at $f = f_c$! Still requires an external limiter.
3. **Foster–Seeley Discriminator:** Uses a single double-tuned transformer where both primary and secondary are tuned to the *exact same* IF frequency $f_c$ (easier to align than Travis!). At $f = f_c$, secondary voltage is in $90^\circ$ quadrature with primary voltage; as $f_i(t)$ shifts above or below $f_c$, the secondary phase shifts away from $90^\circ$, making the vector sums driving the two diodes unequal and yielding a linear S-curve output. Still sensitive to AM, so it **requires a preceding hard limiter**.
4. **Ratio Detector:** Modifies the Foster–Seeley circuit by reversing one diode and placing a **large stabilizing electrolytic capacitor** across the combined diode loads so the *sum* of the two detector voltages stays clamped constant over short noise bursts while the output taps their *ratio*. Result: **built-in AM noise rejection without needing a separate limiter stage**—making it the workhorse of classic FM radios!

![Figure 3.5](./assets/Figure-3.5.png)
> *Figure 3.5: FM discriminator S-curve ($v_o$ vs. instantaneous frequency $f_i$ centered at $f_c$) showing the linear operating region across $\pm \Delta f$ formed by subtracting two staggered resonant slopes in a balanced slope detector.*

### 3.4.3 Zero-crossing detector and Phase-Locked Loop (PLL) FM demodulator (linearized model)

#### 1. Zero-Crossing Detector (Pulse-Averaging Discriminator)

Every half-cycle of $s_{\text{FM}}(t)$ produces a zero crossing; the number of zero crossings per second is $2f_i(t) = 2f_c + 2k_f m(t)$. Pass the hard-limited FM square wave into a monostable multivibrator that fires a fixed-width, fixed-height pulse at every upward zero crossing. The short-term **average voltage** (extracted by a simple LPF) is strictly proportional to the pulse rate $f_i(t)$—yielding ultra-linear, inductor-free FM demodulation!

#### 2. Phase-Locked Loop (PLL) FM Demodulator

A **Phase-Locked Loop** is a closed-loop feedback system (applying control-systems principles directly to communications!) consisting of a **Phase Detector (multiplier)**, a **Loop Filter $H(s)$**, and a **Voltage-Controlled Oscillator (VCO)** whose output frequency is $f_{\text{VCO}}(t) = f_c + k_v v_o(t)$.

```mermaid
flowchart LR
    IN["s_FM(t) = A_c sin(ω_c t + φ_1(t))"] --> PD["Phase Detector (×)"]
    PD -->|"e(t)"| LF["Loop Filter H(s)"]
    LF -->|"v_o(t) ≈ (k_f/k_v) m(t)"| OUT["Demodulated Output"]
    LF --> VCO["VCO (k_v / s)"]
    VCO -->|"r(t) = A_v cos(ω_c t + φ_2(t))"| PD
```

![Figure 3.6](./assets/Figure-3.6.png)
> *Figure 3.6: Linearized baseband phase-domain feedback model of a Phase-Locked Loop (PLL) FM demodulator showing input phase $\phi_1(t)$, phase error $\phi_e(t)$, loop filter $H(s)$, and VCO integration $2\pi k_v / s$.*

**Intuitive Proof of FM Demodulation:** Suppose the PLL is locked so the VCO's instantaneous frequency closely tracks the incoming FM signal's instantaneous frequency:

$$f_{\text{VCO}}(t) \approx f_i(t) \implies f_c + k_v v_o(t) \approx f_c + k_f m(t) \implies v_o(t) \approx \frac{k_f}{k_v}m(t)$$

That's it! **The VCO control voltage $v_o(t)$ IS the demodulated message!**

**Exact Linearized Laplace-Domain Proof:**
1. Multiply $s_{\text{FM}}(t) = A_c\sin(\omega_c t + \phi_1(t))$ by the quadrature VCO output $A_v\cos(\omega_c t + \phi_2(t))$ and reject the $2\omega_c$ term:
   $$e(t) = K_d \sin\!\big(\phi_1(t) - \phi_2(t)\big) \approx K_d\,\phi_e(t) \quad (\text{small phase error } |\phi_e| \ll 1)$$
   where $K_d = \frac{1}{2}A_c A_v$ is the phase-detector gain ($\text{V/rad}$).
2. The VCO integrates control voltage $v_o(t)$ into phase: $\frac{d\phi_2}{dt} = 2\pi k_v v_o(t) \implies \Phi_2(s) = \frac{K_v}{s}V_o(s)$ (with $K_v = 2\pi k_v\text{ rad/(s}\cdot\text{V)}$).
3. Solving the closed-loop transfer function from input phase $\Phi_1(s)$ to control voltage $V_o(s)$:
   $$V_o(s) = H(s)K_d\big[\Phi_1(s) - \Phi_2(s)\big] = \frac{K_d H(s)}{1 + \dfrac{K_d K_v H(s)}{s}}\Phi_1(s) = \frac{s}{K_v}\cdot\frac{K_d K_v H(s)}{s + K_d K_v H(s)}\Phi_1(s)$$
4. Designing the loop bandwidth wide enough that $|K_d K_v H(j\omega)| \gg \omega$ across the message band ($|\omega| \le 2\pi W$) makes the second fraction equal $1$, leaving:
   $$V_o(s) \approx \frac{1}{K_v}\big[s\,\Phi_1(s)\big] \iff v_o(t) \approx \frac{1}{2\pi k_v}\frac{d\phi_1(t)}{dt} = \frac{k_f}{k_v}\,m(t)$$

**Why PLL beats classic discriminators:** Not only does it eliminate bulky tuned inductors (ideal for monolithic ICs), its narrow tracking loop also lowers the **FM noise threshold** by $3\text{–}6\text{ dB}$—critical for satellite and deep-space receivers!

### 3.4.4 Nonlinear interference effects in FM and side-by-side comparison of AM, PM, and FM

#### Co-Channel Interference and the FM Capture Effect

Suppose an unmodulated desired FM carrier $A_c\cos(\omega_c t)$ arrives alongside a weaker interfering sinusoid $I\cos\big((\omega_c + \omega_d)t\big)$ with $I < A_c$. Adding the two phasors shows the resultant instantaneous phase is:

$$\theta_e(t) = \arctan\!\left(\frac{(I/A_c)\sin\omega_d t}{1 + (I/A_c)\cos\omega_d t}\right) \approx \frac{I}{A_c}\sin(\omega_d t) \quad \text{for } I \ll A_c$$

Differentiating to find the demodulated discriminator interference output:

$$v_{\text{int}}(t) \propto \frac{d\theta_e}{dt} \approx \frac{I}{A_c}\,\omega_d\cos(\omega_d t)$$

Notice two profound consequences:
1. **Triangular Interference Spectrum ($\propto \omega_d$):** Interference close to the carrier ($\omega_d \approx 0$) produces almost *zero* output, whereas interference far from the carrier ($\omega_d$ near $W$) is strongly amplified! (This exact linear $\omega_d$ scaling leads directly to the **parabolic FM noise PSD** $S_{n_o}(f) \propto f^2$ and **pre-emphasis/de-emphasis** in Chapter 7!)
2. **The FM Capture Effect:** When two FM stations share the *same* frequency, if one signal is even slightly stronger (by just $2\text{–}3\text{ dB}$), the FM discriminator locks cleanly onto the stronger signal and completely **suppresses** the weaker one! Contrast this with AM, where two co-channel stations are both heard simultaneously as an unintelligible garble.

#### Worked Example 3.2: WBFM Bandwidth, Bessel Power Fraction, and Scaling $f_m$ vs. $A_m$

**Problem:** A sinusoidal message $m(t) = 5\cos(2\pi \cdot 4000 t)$ frequency-modulates a $100\text{ MHz}$ carrier of amplitude $A_c = 10\text{ V}$ with $k_f = 4\text{ kHz/V}$.
(a) Find $\Delta f$, $\beta$, total transmitted power (into $1\,\Omega$), and Carson's bandwidth $B_T$.
(b) Given $J_0(5) = -0.178$, $J_1(5) = -0.328$, $J_2(5) = 0.047$, $J_3(5) = 0.365$, find the power remaining in the carrier and the percentage of total power contained within $f_c \pm 3f_m$.
(c) How do $\Delta f$, $\beta$, and Carson's $B_T$ change if (i) $A_m$ is doubled, or (ii) $f_m$ is doubled?

**Solution:**
1. **Baseline parameters:**
   * $\Delta f = k_f A_m = 4\text{ kHz/V} \times 5\text{ V} = 20\text{ kHz}$
   * $\beta = \dfrac{\Delta f}{f_m} = \dfrac{20\text{ kHz}}{4\text{ kHz}} = 5$
   * Total transmitted power: $P_T = \dfrac{A_c^2}{2} = \dfrac{10^2}{2} = 50\text{ W}$
   * Carson's bandwidth: $B_T = 2(\Delta f + f_m) = 2(20 + 4) = 48\text{ kHz}$
2. **Carrier power and fraction within $f_c \pm 3f_m$:**
   * Carrier power: $P_{\text{carrier}} = \dfrac{A_c^2}{2}J_0^2(5) = 50 \times (-0.178)^2 = 50 \times 0.0317 = 1.584\text{ W}$ (only $3.17\%$ of total power!).
   * Power fraction inside $n \in \{-3, \dots, +3\}$:
     $$\frac{P_{|n|\le 3}}{P_T} = J_0^2(5) + 2\big[J_1^2(5) + J_2^2(5) + J_3^2(5)\big]$$
     $$= (-0.178)^2 + 2\big[(-0.328)^2 + (0.047)^2 + (0.365)^2\big] = 0.0317 + 2(0.1076 + 0.0022 + 0.1332) = 0.5177 \approx 51.8\%$$
     *(Why so low? Because for $\beta = 5$, $J_4(5) = 0.391$ and $J_5(5) = 0.261$ carry most of the remaining $48\%$ power!)*
3. **Sensitivity to $A_m$ and $f_m$:**
   * **(i) $A_m$ doubled ($10\text{ V}$):** $\Delta f = 40\text{ kHz}$ (doubles), $\beta = 40/4 = 10$ (doubles), $B_T = 2(40 + 4) = 88\text{ kHz}$.
   * **(ii) $f_m$ doubled ($8\text{ kHz}$):** $\Delta f = 20\text{ kHz}$ (**unchanged!**), $\beta = 20/8 = 2.5$ (halves!), $B_T = 2(20 + 8) = 56\text{ kHz}$. (Notice that in **PM**, doubling $f_m$ would keep $\beta$ unchanged and double $\Delta f$!)

#### Side-by-Side Comparison of AM, PM, and FM

| Property | Conventional AM | Phase Modulation (PM) | Frequency Modulation (FM) |
| :--- | :--- | :--- | :--- |
| **Modulated parameter** | Carrier amplitude | Carrier phase $\phi(t) = k_p m(t)$ | Carrier frequency $f_i(t) = f_c + k_f m(t)$ |
| **Linearity** | Linear (superposition holds) | Nonlinear | Nonlinear |
| **Envelope** | Varies with $m(t)$ | Strictly constant ($A_c$) | Strictly constant ($A_c$) |
| **Total power** | $P_c(1 + \mu^2/2)$ (depends on $\mu$) | Constant $A_c^2/2$ | Constant $A_c^2/2$ |
| **Modulation index (tone)** | $\mu = k_a A_m \le 1$ | $\beta_p = k_p A_m$ (indep. of $f_m$) | $\beta = \Delta f / f_m$ (inversely prop. to $f_m$) |
| **Peak freq. deviation $\Delta f$** | $0$ | $k_p A_m f_m$ (grows with $f_m$) | $k_f A_m$ (indep. of $f_m$) |
| **Transmission bandwidth** | $2W$ (fixed, narrow) | $\approx 2(\Delta f_{\text{PM}} + W)$ | $\approx 2(\Delta f + W) = 2W(D + 1)$ |
| **Noise immunity** | Poor (cannot trade BW for SNR) | Good (flat noise PSD) | Excellent for WBFM ($\text{SNR}_o \propto \beta^2$) |
| **Power amplifier class** | Linear (Class A / AB) | Efficient nonlinear (Class C) | Efficient nonlinear (Class C) |
| **Co-channel interference** | Both signals audible | Capture effect | Strong **capture effect** |

---

## Chapter 3 Summary & Key Formulas

| Concept | Key Formula | Core Engineering Insight |
| :--- | :--- | :--- |
| **Instantaneous Frequency** | $f_i(t) = \dfrac{1}{2\pi}\dfrac{d\theta_i(t)}{dt} = f_c + \dfrac{1}{2\pi}\dfrac{d\phi(t)}{dt}$ | Rate of change of phase; FM sets $f_i - f_c = k_f m(t)$, PM sets $\phi = k_p m(t)$. |
| **FM Modulation Index** | $\beta = \dfrac{\Delta f}{f_m} = \dfrac{k_f A_m}{f_m}$, $\;D = \dfrac{\Delta f_{\max}}{W}$ | Equals peak phase deviation in radians; $\beta \ll 1$ (NBFM) vs. $\beta \gtrsim 1$ (WBFM). |
| **NBFM Approximation** | $A_c\cos\omega_c t + \frac{\beta A_c}{2}\cos(\omega_c+\omega_m)t - \frac{\beta A_c}{2}\cos(\omega_c-\omega_m)t$ | Inverted LSB puts resultant sidebands $90^\circ$ in quadrature to carrier. |
| **WBFM Bessel Expansion** | $s_{\text{FM}}(t) = A_c\sum_{n=-\infty}^{\infty} J_n(\beta)\cos\!\big(2\pi(f_c + n f_m)t\big)$ | Infinite sidebands; $J_{-n} = (-1)^n J_n$; carrier nulls at $\beta = 2.405, 5.520, \dots$ |
| **Constant FM Power** | $P_{\text{FM}} = \dfrac{A_c^2}{2}\sum_{n=-\infty}^{\infty} J_n^2(\beta) = \dfrac{A_c^2}{2}$ | Modulation redistributes carrier power into sidebands; total power never changes. |
| **Carson's Bandwidth Rule** | $B_T \approx 2(\Delta f + W) = 2W(D + 1)$ | Captures $\ge 98\%$ power; bridges $2W$ (NBFM) and $2\Delta f$ (extreme WBFM). |
| **Armstrong Multiplier vs. Mixer** | Multiplier $\times n$: $(n f_c, n\Delta f)$; Mixer: $(\|f_c \pm f_{\text{LO}}\|, \Delta f)$ | Multipliers scale both $f_c$ and $\Delta f$; mixers shift $f_c$ alone without touching $\Delta f$. |
| **PLL FM Demodulation** | $v_o(t) \approx \dfrac{k_f}{k_v}m(t)$ inside loop bandwidth | Closed-loop VCO tracks $f_i(t)$; inductor-free and lowers FM noise threshold. |

---

[[INDEX|← Syllabus]] | [[02-Amplitude-Modulation-DSB-AM-SSB-VSB|← Previous]] | [[04-Radio-Transmitters-Superheterodyne-Receivers-and-Multiplexing|Next →]] | [[CHEATSHEET|Cheat Sheet]]
