---
subject: "Communications"
topic: 6
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[05-Probability-Theory-and-Random-Variables-for-Communications|← Previous]] | [[07-Noise-Performance-of-Analog-Modulation-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 6. Random Processes, Autocorrelation, Power Spectral Density, and AWGN

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Random Processes PSD and AWGN))
    Stochastic Processes
      Ensemble vs Time Averages
      Strict-Sense vs Wide-Sense Stationary
      Ergodicity Mean and Autocorrelation
      Properties of R_X tau and R_XY tau
    PSD and LTI Filtering
      Wiener-Khinchin-Einstein Theorem
      PSD Properties and Average Power
      LTI Output PSD S_Y = H^2 S_X
      Cross-Correlation and Cross-PSD
    Physical Noise and Receiver Figures
      Thermal Shot Flicker Noise kTB
      AWGN S_W = N_0/2 and Impulse R_W
      Noise Figure T_e and Friis Cascade Formula
      Equivalent Noise Bandwidth B_N
    Narrowband Bandpass Noise
      Rice I Q Decomposition
      Exact PSDs and Orthogonality of n_I and n_Q
      Rayleigh Noise Envelope and Rician Signal plus Noise
```

---

## 6.1 Fundamentals of Random (Stochastic) Processes

In Chapter 5, a random variable $X(\omega)$ mapped each experimental outcome $\omega$ to a single number. Thermal noise across a resistor, however, is not a single number—it is a **time-varying random waveform** $X(t, \omega)$ that fluctuates unpredictably at *every* instant $t$! A **random (stochastic) process** extends probability from single numbers to entire families of time waveforms.

### 6.1.1 Ensemble of sample functions, time averages vs. ensemble averages, and first/second-order statistics

Picture manufacturing 10,000 identical $10\text{ k}\Omega$ resistors at room temperature and wiring each to its own oscilloscope simultaneously. Every resistor generates a different squiggly voltage trace $x_1(t), x_2(t), \dots, x_{10000}(t)$.
* Each individual recorded trace $x_i(t) = X(t, \omega_i)$ is a **sample function** (or **realization**).
* The collection of *all* possible sample functions is the **ensemble** $\{X(t, \omega)\}$.
* Freezing time at a fixed instant $t = t_1$ slices vertically across the ensemble, producing an ordinary **random variable** $X(t_1)$ with PDF $f_{X(t_1)}(x_1)$.

![Figure 6.1](./assets/Figure-6.1.png)
> *Figure 6.1: Ensemble of sample functions $x_1(t), x_2(t), \dots, x_k(t)$ of a random process $X(t)$, contrasting a vertical ensemble slice at $t = t_1$ (statistical ensemble average) against a horizontal average along a single realization (time average).*

This dual view yields two fundamentally different averages:
1. **Ensemble (Statistical) Averages** (vertical slice across all realizations at fixed times $t_1, t_2$):
   * **Mean function:** $\mu_X(t) = E[X(t)] = \int_{-\infty}^{\infty} x\,f_{X(t)}(x)\,dx$
   * **Autocorrelation function:** $R_X(t_1, t_2) = E\big[X(t_1)\,X^*(t_2)\big]$ (for real processes, $E[X(t_1)X(t_2)]$)
   * **Autocovariance function:** $C_X(t_1, t_2) = E\big[(X(t_1) - \mu_X(t_1))(X(t_2) - \mu_X(t_2))^*\big] = R_X(t_1, t_2) - \mu_X(t_1)\mu_X^*(t_2)$
2. **Time Averages** (horizontal slice along one single realization $x_i(t)$):
   * **Time mean:** $\langle x_i(t) \rangle = \lim_{T \to \infty} \dfrac{1}{2T}\int_{-T}^{T} x_i(t)\,dt$
   * **Time autocorrelation:** $\mathcal{R}_{x_i}(\tau) = \lim_{T \to \infty} \dfrac{1}{2T}\int_{-T}^{T} x_i(t + \tau)\,x_i^*(t)\,dt$

### 6.1.2 Strict-Sense Stationary (SSS) vs. Wide-Sense Stationary (WSS) processes

A process is **stationary** if its underlying statistical laws do not change as the clock ticks forward (thermal noise at $300\text{ K}$ looks statistically identical today and tomorrow).

1. **Strict-Sense Stationary (SSS):** *All* joint PDFs of *every* order $k = 1, 2, 3, \dots$ are invariant to an arbitrary time shift $\Delta$:
   $$f_{X(t_1 + \Delta), \dots, X(t_k + \Delta)}(x_1, \dots, x_k) = f_{X(t_1), \dots, X(t_k)}(x_1, \dots, x_k) \qquad \forall k, \forall \Delta$$
   Checking SSS in practice is nearly impossible because it requires knowing infinitely many joint PDFs.
2. **Wide-Sense Stationary (WSS):** Requires only the first two moments (mean and autocorrelation) to be shift-invariant:
   * **Condition 1 (Constant Mean):** $E[X(t)] = \mu_X = \text{constant}$ (independent of $t$).
   * **Condition 2 (Lag-Only Autocorrelation):** $R_X(t_1, t_2) = E\big[X(t_1)X^*(t_2)\big] = R_X(t_1 - t_2) = R_X(\tau)$ depends **only** on the time difference $\tau = t_1 - t_2$!
   * *(Implicit regularity: finite average power $R_X(0) = E[|X(t)|^2] < \infty$.)*

**Hierarchy (Exam Classic!):**
* **SSS $\implies$ WSS** (provided finite second moment exists).
* **WSS $\not\implies$ SSS** in general.
* **Golden Gaussian Exception:** Because a **Gaussian random process** is completely determined by its mean and autocorrelation alone, for a Gaussian process **WSS $\iff$ SSS**!

#### Classic Proof: Random-Phase Sinusoid Is WSS

Let $X(t) = A\cos(2\pi f_c t + \Theta)$ where $A, f_c$ are constants and $\Theta \sim \operatorname{Uniform}(0, 2\pi)$:
1. **Mean:** $E[X(t)] = \dfrac{1}{2\pi}\int_0^{2\pi} A\cos(2\pi f_c t + \theta)\,d\theta = 0$ (constant!).
2. **Autocorrelation:**
   $$R_X(t + \tau, t) = E\big[A^2\cos(2\pi f_c(t+\tau) + \Theta)\cos(2\pi f_c t + \Theta)\big]$$
   Using $\cos\alpha\cos\beta = \frac{1}{2}[\cos(\alpha - \beta) + \cos(\alpha + \beta)]$:
   $$R_X(t+\tau, t) = \frac{A^2}{2}\cos(2\pi f_c \tau) + \frac{A^2}{2}\underbrace{E\big[\cos(4\pi f_c t + 2\pi f_c\tau + 2\Theta)\big]}_{= 0} = \frac{A^2}{2}\cos(2\pi f_c \tau)$$
   It depends **strictly on $\tau$**! Hence $X(t)$ is WSS with average power $R_X(0) = A^2/2$! *(Note: if $\Theta$ were only uniform on $[0, \pi]$, the mean $E[\cos(2\pi f_c t + \Theta)]$ would depend on $t$, so it would NOT be WSS!)*

### 6.1.3 Ergodicity (mean-ergodic and autocorrelation-ergodic) and why single-realization measurement works

In a real laboratory, you only have **one** antenna and **one** spectrum analyzer—you cannot average across 10,000 parallel universes! A WSS process is called **ergodic** if time averages computed along a *single* infinitely long realization equal the true ensemble statistical averages with probability $1$:

* **Mean-ergodic:** $\langle x_i(t) \rangle = \mu_X = E[X(t)]$
* **Autocorrelation-ergodic:** $\mathcal{R}_{x_i}(\tau) = R_X(\tau) = E[X(t+\tau)X^*(t)]$

**Hierarchy:** **Ergodic $\implies$ Stationary**, whereas **Stationary $\not\implies$ Ergodic**! *(Counterexample: let $X(t) = A$ for all $t$, where $A$ is a random constant $\pm 1$ chosen once at $t = 0$. It is SSS/WSS with ensemble mean $0$, yet any single trace stays permanently stuck at $+1$ or $-1$ so its time mean is $\pm 1 \ne 0$—stationary, but NOT ergodic!)*

### 6.1.4 Properties of the autocorrelation function $R_X(\tau)$ and cross-correlation $R_{XY}(\tau)$

For a **real WSS process** $X(t)$ with $R_X(\tau) = E[X(t+\tau)X(t)]$, memorize these six fundamental properties (heavily tested in GATE!):

1. **Total Average Power at the Origin ($\tau = 0$):**
   $$R_X(0) = E\big[X^2(t)\big] = P_{\text{total}} \ge 0$$
2. **Even Symmetry:** $R_X(-\tau) = R_X(\tau)$ (for complex processes, Hermitian symmetry $R_X(-\tau) = R_X^*(\tau)$).
3. **Peak Bound at $\tau = 0$:** $|R_X(\tau)| \le R_X(0)$ for all $\tau$ (proof: $E[(X(t+\tau) \pm X(t))^2] \ge 0 \implies 2R_X(0) \pm 2R_X(\tau) \ge 0$).
4. **DC Power as $\tau \to \infty$:** If $X(t)$ contains no periodic components, samples infinitely far apart become uncorrelated, so:
   $$\lim_{|\tau| \to \infty} R_X(\tau) = \mu_X^2 = P_{\text{DC}}$$
   Thus **AC Variance Power** $= R_X(0) - R_X(\infty) = \sigma_X^2$!
5. **Periodicity Preservation:** If $X(t)$ has a periodic component of period $T_0$, then $R_X(\tau)$ also has a periodic component of period $T_0$ (as we just saw with $\frac{A^2}{2}\cos(2\pi f_c \tau)$).
6. **Non-Negative Definite:** Its Fourier transform $S_X(f)$ is real and non-negative everywhere ($S_X(f) \ge 0$).

#### Cross-Correlation Properties of Jointly WSS Processes $X(t), Y(t)$

Define $R_{XY}(\tau) = E\big[X(t+\tau)Y(t)\big]$ (real processes). Beware—unlike $R_X(\tau)$, **$R_{XY}(\tau)$ is NOT necessarily even and does NOT necessarily peak at $\tau = 0$**! Instead:
* **Flip Symmetry:** $R_{XY}(-\tau) = R_{YX}(\tau)$.
* **Cauchy–Schwarz Bounds:**
  $$|R_{XY}(\tau)| \le \sqrt{R_X(0)\,R_Y(0)} \le \frac{1}{2}\big[R_X(0) + R_Y(0)\big]$$
* **Uncorrelated Processes:** $R_{XY}(\tau) = \mu_X \mu_Y$; **Orthogonal Processes:** $R_{XY}(\tau) = 0$.

---

## 6.2 Power Spectral Density (PSD) and LTI Filtering

A random noise waveform has infinite energy ($E = \infty$) and does not possess an ordinary Fourier transform. Yet we desperately need to know **how its average power is distributed across frequency**—so we know how much noise passes through our receiver's bandpass filter!

### 6.2.1 Wiener–Khinchin–Einstein theorem: Fourier transform pair $R_X(\tau) \leftrightarrow S_X(f)$

Truncating a sample function to $[-T/2, T/2]$ and averaging the periodogram $|X_T(f)|^2/T$ across the ensemble defines the **Power Spectral Density (PSD)** of a WSS process:

$$S_X(f) = \lim_{T \to \infty} \frac{E\big[|X_T(f)|^2\big]}{T}$$

The celebrated **Wiener–Khinchin–Einstein (WKE) Theorem** proves that the PSD $S_X(f)$ and the autocorrelation function $R_X(\tau)$ of any WSS process form an **exact Continuous-Time Fourier Transform pair**:

$$S_X(f) = \int_{-\infty}^{\infty} R_X(\tau)\,e^{-j2\pi f \tau}\,d\tau \quad \Longleftrightarrow \quad R_X(\tau) = \int_{-\infty}^{\infty} S_X(f)\,e^{j2\pi f \tau}\,df$$

**Physical Intuition:** If $X(t)$ fluctuates *very rapidly* in time (uncorrelated even over tiny lags $\tau$), $R_X(\tau)$ is a razor-thin spike around $\tau = 0$, so its Fourier transform $S_X(f)$ is **very wide** (high-frequency content!). Conversely, if $X(t)$ varies *slowly* (highly correlated over long lags $\tau$), $R_X(\tau)$ is wide and $S_X(f)$ is **narrowband** near $f = 0$.

### 6.2.2 Properties of $S_X(f)$ and total average power $E[X^2(t)] = R_X(0) = \int S_X(f)\,df$

1. **Real and Non-Negative:** $S_X(f) \ge 0$ for all $f \in (-\infty, \infty)$ (power per Hz can never be negative!).
2. **Even Symmetry (for real processes):** $S_X(-f) = S_X(f)$ (because $R_X(\tau)$ is real and even).
3. **Total Average Power (set $\tau = 0$ in the inverse WKE integral!):**
   $$P_X = E\big[X^2(t)\big] = R_X(0) = \int_{-\infty}^{\infty} S_X(f)\,df$$
4. **Power in Any Frequency Band $[f_1, f_2]$ (Two-Sided PSD):** Remember that $S_X(f)$ is **two-sided** (defined for both $-f$ and $+f$), so the power in positive frequency band $f_1 \le |f| \le f_2$ includes *both* the positive and negative strips:
   $$P_{[f_1, f_2]} = 2\int_{f_1}^{f_2} S_X(f)\,df$$
5. **Derivative Process PSD:** If $Y(t) = \frac{dX(t)}{dt}$, then $S_Y(f) = (2\pi f)^2 S_X(f) = 4\pi^2 f^2 S_X(f)$! *(Foreshadowing Chapter 7: differentiating flat noise inside an FM discriminator creates parabolic $f^2$ noise!)*

### 6.2.3 Transmission of a WSS process through an LTI system: $S_Y(f) = |H(f)|^2 S_X(f)$ and output autocorrelation

```mermaid
flowchart LR
    X["WSS Input X(t) (μ_X, R_X, S_X)"] --> LTI["Stable LTI Filter h(t) ↔ H(f)"]
    LTI --> Y["WSS Output Y(t) (μ_Y, R_Y, S_Y)"]
```

Let a WSS process $X(t)$ pass through a stable LTI filter with real impulse response $h(t)$ and frequency response $H(f)$, yielding $Y(t) = \int_{-\infty}^{\infty} h(\alpha)X(t - \alpha)\,d\alpha$. Then **$Y(t)$ is also WSS** (and jointly WSS with $X(t)$!), with:

1. **Output Mean (DC gain times input mean):**
   $$\mu_Y = E[Y(t)] = \mu_X \int_{-\infty}^{\infty} h(\alpha)\,d\alpha = \mu_X\,H(0)$$
2. **Output Autocorrelation (double convolution):**
   $$R_Y(\tau) = R_X(\tau) * h(\tau) * h(-\tau)$$
3. **Output Power Spectral Density (taking the Fourier transform of step 2):**
   $$S_Y(f) = |H(f)|^2\,S_X(f)$$
4. **Total Output Average Power:**
   $$E\big[Y^2(t)\big] = R_Y(0) = \int_{-\infty}^{\infty} |H(f)|^2\,S_X(f)\,df$$
5. **Gaussian Preservation:** If $X(t)$ is a **Gaussian** random process, then because an LTI filter is a linear operator (continuous sum of scaled Gaussian RVs), the output **$Y(t)$ is ALWAYS Gaussian**!

### 6.2.4 Input-output cross-correlation and cross-spectral density

Computing $R_{YX}(\tau) = E[Y(t+\tau)X(t)]$ and $R_{XY}(\tau) = E[X(t+\tau)Y(t)]$ yields two elegant LTI identification formulas:

$$R_{YX}(\tau) = h(\tau) * R_X(\tau) \quad \Longleftrightarrow \quad S_{YX}(f) = H(f)\,S_X(f)$$

$$R_{XY}(\tau) = h(-\tau) * R_X(\tau) \quad \Longleftrightarrow \quad S_{XY}(f) = H^*(f)\,S_X(f)$$

**System Identification Superpower:** Feed white noise ($S_X(f) = N_0/2$, $R_X(\tau) = \frac{N_0}{2}\delta(\tau)$) into an unknown black-box LTI channel $h(t)$ and cross-correlate output with input:
$$R_{YX}(\tau) = \frac{N_0}{2}\,h(\tau)$$
You measure the channel's exact impulse response $h(\tau)$ directly—even while the system is running!

---

## 6.3 Physical Noise Sources, White Noise, and Equivalent Noise Bandwidth

### 6.3.1 Thermal (Johnson-Nyquist) noise, shot noise, flicker ($1/f$) noise, and available noise power $kTB$

Three fundamental physical mechanisms create internal noise inside every electronic receiver:

1. **Thermal (Johnson–Nyquist) Noise:** Random Brownian agitation of charge carriers inside any resistive conductor at absolute temperature $T$ (Kelvin). By quantum statistical mechanics (valid up to $\sim 10^{12}\text{ Hz}$ at room temperature!), a resistor $R$ acts as a noise voltage source in series with noiseless $R$ having two-sided voltage PSD:
   $$S_{V_n}(f) = 2kTR \quad (\text{V}^2/\text{Hz}) \implies \overline{v_n^2} = 4kTRB \quad (\text{in bandwidth } B\text{ Hz})$$
   where **$k = 1.38 \times 10^{-23}\text{ J/K}$** is Boltzmann's constant.
   When connected to a **conjugate-matched load** ($R_L = R$), maximum power transfer delivers exactly $\frac{1}{4}\overline{v_n^2}/R$—giving the famous **Available Thermal Noise Power** (completely independent of resistance $R$!):
   $$N_{\text{avail}} = k T B \quad (\text{watts})$$
   At standard room temperature $T_0 = 290\text{ K}$, the thermal noise floor is:
   $$k T_0 = 4.00 \times 10^{-21}\text{ W/Hz} = \mathbf{-174\text{ dBm/Hz}}$$
   *(Memorize $-174\text{ dBm/Hz}$! Every RF and satellite link budget in Chapters 12 and 20 starts from this single number!)*
2. **Shot Noise:** Caused by discrete electrons or photons arriving independently across a potential barrier (p-n junction diode, BJT collector, optical photodiode) as a Poisson stream. For DC current $I_{\text{DC}}$ and electron charge $q = 1.6 \times 10^{-19}\text{ C}$, the mean-square shot noise current in bandwidth $B$ is:
   $$\overline{i_{\text{shot}}^2} = 2q I_{\text{DC}} B$$
   Like thermal noise, shot noise has a **flat (white) spectrum** across radio and optical receiver bandwidths.
3. **Flicker ($1/f$ or Pink) Noise:** Dominant at low frequencies (DC to a few kHz) in MOSFETs and carbon resistors, with PSD $S(f) \propto 1/f^\alpha$ ($\alpha \approx 1$). Avoided in RF receivers by operating at high carrier/IF frequencies (except in direct-conversion / zero-IF receivers!).

### 6.3.2 Ideal Additive White Gaussian Noise (AWGN): $S_W(f) = N_0/2$ and $R_W(\tau) = \frac{N_0}{2}\delta(\tau)$

Because thermal and shot noise spectra are flat far beyond any radio bandwidth (up to several terahertz), we abstract them into the universal mathematical model of **Additive White Gaussian Noise (AWGN)**, $w(t)$:
* **Additive:** Simply adds to the transmitted signal: $r(t) = s(t) + w(t)$.
* **White:** Constant two-sided PSD across *all* frequencies (analogous to white light containing all colors equally):
  $$S_W(f) = \frac{N_0}{2} \quad \text{W/Hz} \qquad (-\infty < f < \infty)$$
  where $N_0 = k T_e$ (W/Hz) is the **one-sided** noise PSD.
* **Gaussian:** At any time $t$, $w(t)$ is zero-mean Gaussian; any set of filtered samples is jointly Gaussian.

Taking the inverse Fourier transform of $S_W(f) = N_0/2$ yields the **autocorrelation function of white noise**:

$$R_W(\tau) = \mathcal{F}^{-1}\!\left\{\frac{N_0}{2}\right\} = \frac{N_0}{2}\,\delta(\tau)$$

**Key Insights:**
* Because $R_W(\tau) = 0$ for every $\tau \neq 0$, **any two samples of ideal white noise separated by even an infinitesimal time interval are strictly uncorrelated—and since it is Gaussian, statistically independent!**
* Ideal white noise has infinite total power ($R_W(0) = \infty$), so it is a mathematical abstraction that only gains finite variance once passed through a physical receiver filter:
  - Through an ideal **low-pass filter** of bandwidth $W$ (gain $1$): $N_{\text{LPF}} = \int_{-W}^{W} \frac{N_0}{2}\,df = \mathbf{N_0 W}$.
  - Through an ideal **bandpass filter** of passband width $B_T$ (centered at $\pm f_c$, gain $1$):
    $$N_{\text{BPF}} = 2 \int_{f_c - B_T/2}^{f_c + B_T/2} \frac{N_0}{2}\,df = \mathbf{N_0 B_T}$$

![Figure 6.2](./assets/Figure-6.2.png)
> *Figure 6.2: Two-sided Power Spectral Density $S_W(f) = N_0/2$ and Dirac-delta autocorrelation $R_W(\tau) = \frac{N_0}{2}\delta(\tau)$ of ideal AWGN, contrasted with bandlimited white noise whose autocorrelation is $N_0 W \operatorname{sinc}(2W\tau)$.*

### 6.3.3 Noise Figure ($F$), equivalent noise temperature ($T_e$), and Friis's formula for cascaded stages

Real amplifiers do not merely boost incoming signal and antenna noise by power gain $G$; their own transistors add *extra* internal noise $N_{\text{int}}$, degrading the Signal-to-Noise Ratio!

1. **Noise Factor ($F$) and Noise Figure ($\text{NF}_{\text{dB}}$):** Defined as the ratio of input SNR to output SNR when the input source is at standard reference temperature $T_0 = 290\text{ K}$:
   $$F = \frac{\text{SNR}_{\text{in}}}{\text{SNR}_{\text{out}}} = \frac{S_i / (k T_0 B)}{G S_i / (G k T_0 B + N_{\text{int}})} = 1 + \frac{N_{\text{int}}}{G k T_0 B} \ge 1$$
   $$\text{NF}_{\text{dB}} = 10\log_{10}(F) \ge 0\text{ dB}$$
   An ideal noiseless amplifier has $F = 1$ ($\text{NF} = 0\text{ dB}$). For a **passive lossy attenuator / cable** with power loss $L > 1$ (gain $G = 1/L$) at physical temperature $T_0$, its noise factor equals its loss: **$F = L$**!
2. **Effective (Equivalent) Input Noise Temperature ($T_e$):** Instead of tracking $N_{\text{int}}$ at the output, pretend the amplifier is **noiseless** and place a fictitious resistor at temperature $T_e$ at its *input* such that $N_{\text{int}} = G k T_e B$. Substituting into $F$ gives the universal conversion:
   $$F = 1 + \frac{T_e}{T_0} \quad \Longleftrightarrow \quad T_e = (F - 1)\,T_0 \qquad (T_0 = 290\text{ K})$$
   *(Low-noise satellite LNAs use $T_e$ directly—e.g., $T_e = 50\text{ K}$ corresponds to $F = 1 + 50/290 = 1.172$, $\text{NF} = 0.69\text{ dB}$!)*
3. **Friis's Formula for Cascaded Stages:** Consider $M$ stages in series with available power gains $G_1, G_2, \dots, G_M$ and noise factors $F_1, F_2, \dots, F_M$ (or noise temperatures $T_{e1}, \dots, T_{eM}$):

```mermaid
flowchart LR
    IN["Antenna (T_A)"] --> S1["Stage 1: LNA (G_1, F_1, T_e1)"]
    S1 --> S2["Stage 2: Mixer (G_2, F_2, T_e2)"]
    S2 --> S3["Stage 3: IF Amp (G_3, F_3, T_e3)"]
    S3 --> OUT["To Detector"]
```

Tracking total output noise referred back to the input proves **Friis's Cascade Formula**:

$$F_{\text{total}} = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3 - 1}{G_1 G_2} + \cdots + \frac{F_M - 1}{G_1 G_2 \cdots G_{M-1}}$$

$$T_{e,\text{total}} = T_{e1} + \frac{T_{e2}}{G_1} + \frac{T_{e3}}{G_1 G_2} + \cdots + \frac{T_{eM}}{G_1 G_2 \cdots G_{M-1}}$$

> [!tip] Golden Rule of RF Receiver Architecture
> Look at the denominators in Friis's formula! The noise of Stage 2 is divided by $G_1$; the noise of Stage 3 is divided by $G_1 G_2$. Therefore, **Stage 1 dominates the entire receiver's noise performance!** That is why every satellite dish and cellular base station mounts a **Low-Noise Amplifier (LNA)** (very low $F_1$, high gain $G_1 \approx 20\text{–}30\text{ dB}$) **right at the antenna feed**—*before* any lossy coaxial cable!

### 6.3.4 Equivalent noise bandwidth ($B_N$) of practical filters

An ideal brick-wall filter of bandwidth $B$ passes white noise power $N_0 B$. How much white noise passes through a *practical* smooth filter $H(f)$ (like a first-order RC low-pass filter whose skirt decays gently as $1/f$)?

Define the **Equivalent Noise Bandwidth ($B_N$)** as the width of an *ideal rectangular filter* having the same peak passband gain $H_{\max} = |H(f_0)|$ that passes the **exact same total white noise power** as the practical filter $H(f)$:

$$\underbrace{N_0\,|H_{\max}|^2\,B_N}_{\text{Ideal brick-wall power}} = \underbrace{\int_{-\infty}^{\infty} \frac{N_0}{2}|H(f)|^2\,df}_{\text{Actual filter power}} \implies B_N = \frac{\displaystyle\int_0^{\infty} |H(f)|^2\,df}{|H_{\max}|^2}$$

*(For a low-pass filter with peak at $f = 0$, $H_{\max} = |H(0)|$; for a bandpass filter centered at $f_c$, $H_{\max} = |H(f_c)|$.)*

#### Classic Derivation: First-Order RC Low-Pass Filter

For an RC LPF with $H(f) = \dfrac{1}{1 + j(f/f_{3\text{dB}})}$ where $f_{3\text{dB}} = \dfrac{1}{2\pi RC}$ and $|H(0)| = 1$:

$$B_N = \int_{0}^{\infty} \frac{1}{1 + (f/f_{3\text{dB}})^2}\,df = f_{3\text{dB}}\Big[\arctan(u)\Big]_{0}^{\infty} = \frac{\pi}{2}\,f_{3\text{dB}} \approx 1.571\,f_{3\text{dB}} = \frac{1}{4RC}$$

Notice that a 1-pole RC filter admits **$57\%$ more noise** than its $3\text{ dB}$ bandwidth suggests! For an $n$-th order Butterworth filter, $B_N = \frac{\pi/(2n)}{\sin(\pi/(2n))}f_{3\text{dB}}$ (for $n=2$: $1.11\,f_{3\text{dB}}$; for $n=4$: $1.026\,f_{3\text{dB}}$; as $n \to \infty$: $B_N \to f_{3\text{dB}}$).

![Figure 6.3](./assets/Figure-6.3.png)
> *Figure 6.3: Geometric definition of Equivalent Noise Bandwidth $B_N$ for a 1st-order RC low-pass filter—the rectangular area $|H(0)|^2 B_N$ equals the exact area under the squared magnitude curve $|H(f)|^2$, yielding $B_N = \frac{\pi}{2}f_{3\text{dB}}$.*

#### Worked Example 6.1: Friis Cascade Noise Figure & RC Filter Noise Output

**Problem:** (a) A satellite receiver front-end consists of an LNA (gain $20\text{ dB}$, $\text{NF}_1 = 1.5\text{ dB}$), followed by a coaxial cable (loss $3\text{ dB}$ at $290\text{ K}$), followed by a mixer/IF stage (gain $30\text{ dB}$, $\text{NF}_3 = 10\text{ dB}$). Calculate the overall noise figure in dB and effective noise temperature $T_{e,\text{total}}$. What happens to $\text{NF}_{\text{total}}$ if the $3\text{ dB}$ cable is accidentally placed *before* the LNA?
(b) White noise of two-sided PSD $N_0/2 = 10^{-8}\text{ W/Hz}$ enters a first-order RC low-pass filter with $R = 1\text{ k}\Omega$ and $C = 1\text{ }\mu\text{F}$. Find the total output noise power.

**Solution:**
1. **Part (a) — LNA first (convert all dB to linear ratios!):**
   * Stage 1 (LNA): $G_1 = 10^{20/10} = 100$, $F_1 = 10^{1.5/10} = 1.4125$.
   * Stage 2 (3 dB cable): $G_2 = 10^{-3/10} = 0.5012 \approx 0.5$, $F_2 = L_2 = 2.0$.
   * Stage 3 (Mixer/IF): $F_3 = 10^{10/10} = 10$.
   * By Friis's formula:
     $$F_{\text{total}} = 1.4125 + \frac{2.0 - 1}{100} + \frac{10 - 1}{100 \times 0.5} = 1.4125 + 0.01 + 0.18 = 1.6025$$
     $$\text{NF}_{\text{total}} = 10\log_{10}(1.6025) = \mathbf{2.05\text{ dB}}, \qquad T_{e,\text{total}} = (1.6025 - 1)(290) = \mathbf{174.7\text{ K}}$$
   * **If the 3 dB cable is placed BEFORE the LNA:**
     $$F_{\text{bad}} = 2.0 + \frac{1.4125 - 1}{0.5} + \frac{10 - 1}{0.5 \times 100} = 2.0 + 0.825 + 0.18 = 3.005 \implies \text{NF}_{\text{bad}} = \mathbf{4.78\text{ dB}}$$
     Putting just $3\text{ dB}$ of cable ahead of the LNA nearly *tripled* the noise temperature ($T_e$ jumped from $175\text{ K}$ to $581\text{ K}$)!
2. **Part (b) — RC LPF output noise power:**
   * $B_N = \dfrac{1}{4RC} = \dfrac{1}{4(10^3)(10^{-6})} = 250\text{ Hz}$.
   * Since $N_0/2 = 10^{-8}\text{ W/Hz} \implies N_0 = 2 \times 10^{-8}\text{ W/Hz}$:
     $$N_{\text{out}} = N_0 B_N = (2 \times 10^{-8})(250) = \mathbf{5 \times 10^{-6}\text{ W}} = 5\text{ }\mu\text{W}$$

---

## 6.4 Narrowband (Bandpass) Noise Representation

In every superheterodyne radio receiver (Chapter 4), wideband AWGN passes through the **IF bandpass filter** (bandwidth $B_T \ll f_c$) before hitting the demodulator! The noise emerging from that IF filter is no longer white—it is a **narrowband (bandpass) Gaussian random process** $n(t)$ whose spectrum $S_N(f)$ is confined strictly near $\pm f_c$. How do we analyze its effect on AM, FM, and digital detectors? Using **S.O. Rice's quadrature decomposition**!

### 6.4.1 Rice's in-phase and quadrature decomposition $n(t) = n_I(t)\cos(2\pi f_c t) - n_Q(t)\sin(2\pi f_c t)$

Directly applying the complex-envelope theorem from Chapter 1 (§1.3.4) to the bandpass noise process $n(t)$, we express $n(t)$ identically in terms of two slowly varying **low-pass** random processes—the **in-phase noise component** $n_I(t)$ and the **quadrature noise component** $n_Q(t)$:

$$n(t) = n_I(t)\cos(2\pi f_c t) - n_Q(t)\sin(2\pi f_c t)$$

Just as in §1.3.4, $n_I(t)$ and $n_Q(t)$ can be physically extracted by multiplying $n(t)$ by $2\cos(2\pi f_c t)$ and $-2\sin(2\pi f_c t)$ respectively and passing through low-pass filters!

### 6.4.2 Exact PSDs and statistical properties of $n_I(t)$ and $n_Q(t)$ (zero mean, equal variance, uncorrelated at same $t$)

Let $n(t)$ be a zero-mean WSS Gaussian narrowband process with two-sided PSD $S_N(f)$ centered around $\pm f_c$. Applying Wiener–Khinchin analysis to the I/Q extraction yields **six rock-solid properties** (used directly in EVERY noise proof in Chapter 7!):

1. **Zero Mean & Jointly Gaussian:** Both $n_I(t)$ and $n_Q(t)$ are zero-mean, jointly WSS, jointly Gaussian low-pass processes:
   $$E[n_I(t)] = E[n_Q(t)] = 0$$
2. **Exact Baseband PSDs:** Shifting the positive-frequency portion of $S_N(f)$ down to $f = 0$ and folding symmetrically gives:
   $$S_{n_I}(f) = S_{n_Q}(f) = \begin{cases} S_N(f - f_c) + S_N(f + f_c), & |f| \le B_T \\ 0, & \text{elsewhere} \end{cases}$$
   In particular, for **flat bandpass white noise** ($S_N(f) = N_0/2$ over $f_c - B_T/2 \le |f| \le f_c + B_T/2$):
   $$S_{n_I}(f) = S_{n_Q}(f) = \begin{cases} N_0, & |f| \le B_T/2 \\ 0, & \text{elsewhere} \end{cases}$$
   *(Notice the factor of $2$! Because the negative-frequency noise at $-f_c$ and positive-frequency noise at $+f_c$ fold together into baseband, the height doubles from $N_0/2$ to **$N_0$**, while the width stays $[-B_T/2, +B_T/2]$!)*
3. **Identical Variance (Equal Power to Total Bandpass Noise!):**
   $$\sigma_{n_I}^2 = \sigma_{n_Q}^2 = \sigma_n^2 = E\big[n^2(t)\big] = \int_{-\infty}^{\infty} S_N(f)\,df = N_0 B_T$$
   Wait—how can $n_I(t)$ and $n_Q(t)$ *each* have the same power as $n(t)$ without doubling total power? Because $\langle \cos^2\omega_c t \rangle = \frac{1}{2}$ and $\langle \sin^2\omega_c t \rangle = \frac{1}{2}$:
   $$E[n^2(t)] = \frac{1}{2}E[n_I^2] + \frac{1}{2}E[n_Q^2] = \frac{1}{2}\sigma_n^2 + \frac{1}{2}\sigma_n^2 = \sigma_n^2 \quad \checkmark$$
4. **Cross-PSD Between $n_I(t)$ and $n_Q(t)$:**
   $$S_{n_I n_Q}(f) = -S_{n_Q n_I}(f) = j\Big[S_N(f + f_c) - S_N(f - f_c)\Big] \quad \text{for } |f| \le B_T$$
5. **Always Uncorrelated (and Independent!) at the SAME Instant ($\tau = 0$):** Because $S_{n_I n_Q}(f)$ is purely odd in $f$, its integral over all $f$ is **always zero**:
   $$R_{n_I n_Q}(0) = E\big[n_I(t)\,n_Q(t)\big] = \int_{-\infty}^{\infty} S_{n_I n_Q}(f)\,df = 0$$
   And since $n_I(t)$ and $n_Q(t)$ are jointly Gaussian, **$n_I(t)$ and $n_Q(t)$ are statistically independent at any common instant $t$!**
6. **Symmetric-Passband Special Case:** If $S_N(f)$ is **locally symmetric about $f_c$** (true for AM, DSB-SC, and FM IF filters, *not* for asymmetric SSB filters!), then $S_N(f + f_c) = S_N(f - f_c)$, so $S_{n_I n_Q}(f) = 0$ identically—meaning $n_I(t)$ and $n_Q(t)$ are completely **independent at ALL time shifts $\tau$**!

![Figure 6.4](./assets/Figure-6.4.png)
> *Figure 6.4: Spectral mapping from bandpass white noise $S_N(f) = N_0/2$ over $[f_c - B_T/2, f_c + B_T/2]$ (and its mirror at $-f_c$) to the baseband in-phase and quadrature noise PSDs $S_{n_I}(f) = S_{n_Q}(f) = N_0$ over $[-B_T/2, +B_T/2]$.*

### 6.4.3 Envelope and phase representation of narrowband noise (Rayleigh envelope, uniform phase) and signal-plus-noise Rician envelope

Rewriting $n(t) = n_I(t)\cos(2\pi f_c t) - n_Q(t)\sin(2\pi f_c t)$ in polar form gives:

$$n(t) = r(t)\cos\!\big(2\pi f_c t + \psi(t)\big)$$

where $r(t) = \sqrt{n_I^2(t) + n_Q^2(t)}$ and $\psi(t) = \operatorname{atan2}\big(n_Q(t), n_I(t)\big)$.

1. **Pure Narrowband Noise (No Carrier):** At any instant $t$, $n_I(t)$ and $n_Q(t)$ are independent $\mathcal{N}(0, \sigma_n^2)$ RVs (with $\sigma_n^2 = N_0 B_T$). Directly from §5.3.3:
   * The **envelope $r(t)$** follows a **Rayleigh PDF**: $f_R(r) = \dfrac{r}{\sigma_n^2}\exp\!\left(-\dfrac{r^2}{2\sigma_n^2}\right)u(r)$.
   * The **phase $\psi(t)$** is independent and **Uniform on $[0, 2\pi)$**: $f_\Psi(\psi) = \dfrac{1}{2\pi}$.
2. **Sinusoidal Carrier + Narrowband Noise:** Suppose a carrier $A_c\cos(2\pi f_c t)$ is added to $n(t)$:
   $$x(t) = A_c\cos(2\pi f_c t) + n(t) = \big[A_c + n_I(t)\big]\cos(2\pi f_c t) - n_Q(t)\sin(2\pi f_c t) = R(t)\cos\!\big(2\pi f_c t + \Theta(t)\big)$$
   Now the in-phase coordinate has mean $A_c$ while quadrature has mean $0$, so the composite envelope $R(t) = \sqrt{(A_c + n_I)^2 + n_Q^2}$ follows the **Rician PDF** (§5.3.3):
   $$f_R(r) = \frac{r}{\sigma_n^2}\exp\!\left(-\frac{r^2 + A_c^2}{2\sigma_n^2}\right) I_0\!\left(\frac{r A_c}{\sigma_n^2}\right)u(r)$$
   * **At high CNR ($A_c \gg \sigma_n$):** $R(t) \approx A_c + n_I(t)$ (only in-phase noise disturbs amplitude!) and $\Theta(t) \approx \dfrac{n_Q(t)}{A_c}$ (only quadrature noise disturbs phase!). That two-line geometric approximation is the exact key that unlocks ALL of Chapter 7!

![Figure 6.5](./assets/Figure-6.5.png)
> *Figure 6.5: Phasor diagram of a strong carrier $A_c$ plus narrowband noise components $n_I(t)$ and $n_Q(t)$, illustrating why at high CNR amplitude jitter is governed solely by $n_I(t)$ and phase jitter $\Theta(t) \approx n_Q(t)/A_c$ is governed solely by $n_Q(t)$.*

---

## Chapter 6 Summary & Key Formulas

| Concept | Key Formula | Core Engineering Takeaway |
| :--- | :--- | :--- |
| **WSS Conditions** | $E[X(t)] = \mu_X$ (const), $\;R_X(t+\tau, t) = R_X(\tau)$ | Only first two moments shift-invariant; for Gaussian processes WSS $\iff$ SSS. |
| **Autocorrelation Power** | $R_X(0) = E[X^2(t)] = P_{\text{tot}}$, $\;R_X(\infty) = \mu_X^2 = P_{\text{DC}}$ | AC variance power $= R_X(0) - R_X(\infty)$; always even and peaks at $\tau = 0$. |
| **Wiener–Khinchin Theorem** | $S_X(f) = \mathcal{F}\{R_X(\tau)\}$, $\;P_X = \int_{-\infty}^{\infty} S_X(f)\,df$ | Connects time correlation to frequency power distribution. |
| **LTI Filtering of WSS** | $\mu_Y = \mu_X H(0)$, $\;S_Y(f) = |H(f)|^2 S_X(f)$ | Output stays WSS (and Gaussian if input is Gaussian); $S_{YX}(f) = H(f)S_X(f)$. |
| **Thermal Noise & AWGN** | $N_{\text{avail}} = kTB$ ($kT_0 = -174\text{ dBm/Hz}$); $S_W(f) = \dfrac{N_0}{2}$ | $R_W(\tau) = \frac{N_0}{2}\delta(\tau)$; ideal BPF output noise power $= N_0 B_T$. |
| **Noise Figure & Friis** | $F = 1 + \dfrac{T_e}{290}$; $\;F_{\text{tot}} = F_1 + \dfrac{F_2-1}{G_1} + \dfrac{F_3-1}{G_1 G_2} + \cdots$ | Place LNA (low $F_1$, high $G_1$) right at antenna before lossy cables. |
| **Equiv. Noise Bandwidth** | $B_N = \dfrac{\int_0^\infty |H(f)|^2\,df}{|H_{\max}|^2}$; RC LPF: $B_N = \dfrac{\pi}{2}f_{3\text{dB}} = \dfrac{1}{4RC}$ | Exact brick-wall width passing the same white noise power as $H(f)$. |
| **Rice Bandpass Noise** | $n(t) = n_I\cos\omega_c t - n_Q\sin\omega_c t$; $\;S_{n_I}(f) = S_{n_Q}(f) = N_0$ | $\sigma_{n_I}^2 = \sigma_{n_Q}^2 = \sigma_n^2 = N_0 B_T$; $n_I \perp n_Q$ at same $t$; high-CNR phase $\approx n_Q/A_c$. |

---

[[INDEX|← Syllabus]] | [[05-Probability-Theory-and-Random-Variables-for-Communications|← Previous]] | [[07-Noise-Performance-of-Analog-Modulation-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]
