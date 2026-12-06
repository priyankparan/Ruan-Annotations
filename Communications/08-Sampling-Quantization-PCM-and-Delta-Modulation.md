---
subject: "Communications"
topic: 8
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[07-Noise-Performance-of-Analog-Modulation-Systems|← Previous]] | [[09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 8. Sampling, Quantization, PCM, Companding, DPCM, and Delta Modulation

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Sampling Quantization PCM and DM))
    Sampling and Analog Pulse Mod
      Nyquist-Shannon Theorem and Aliasing
      Flat-Top Sampling and Aperture Effect
      PAM PWM and PPM Pulse Modulation
    Uniform and Non-Uniform Quantization
      Mid-Rise vs Mid-Tread and Delta^2/12
      SQNR = 6.02n + 1.76 dB and Crest Factor
      Bennett Integral for Non-Uniform Quantizing
      mu-Law and A-Law Companding Curves
    Pulse Code Modulation PCM
      Regenerative Repeaters vs Analog Noise
      Bit Rate R_b = n f_s and Bandwidth B >= R_b/2
      Combined Quantization plus Bit-Error SNR
    DPCM Delta Modulation and ADM
      Linear Prediction and DPCM Gain
      Delta Modulation Staircase Transceiver
      Slope Overload vs Granular Noise SQNR
      Adaptive DM and ADPCM
```

---

## 8.1 Sampling and Analog Pulse Modulation (PAM, PWM, PPM)

Analog modulation (Chapters 2–7) hits a hard ceiling: noise accumulates irreversibly over long chains of repeaters, and FM only improves SNR *quadratically* ($\propto B_T^2$) with bandwidth. Turning a continuous analog waveform $m(t)$ into a stream of binary digits (**0s and 1s**) unlocks **exponential** SNR improvement with bandwidth ($\text{SQNR} \propto 2^{2n}$!) and noise-free digital regeneration. The bridge from the analog world to the digital world has three steps: **Sampling** (discretize time), **Quantization** (discretize amplitude), and **Encoding** (assign bits).

### 8.1.1 Nyquist-Shannon sampling theorem, aliasing, anti-aliasing filters, and practical flat-top aperture effect

#### 1. Ideal Impulse Sampling & The Nyquist–Shannon Theorem

Multiply a low-pass signal $m(t)$ bandlimited to $W\text{ Hz}$ ($M(f) = 0$ for $|f| > W$) by a periodic impulse train $\delta_{T_s}(t) = \sum_{k=-\infty}^{\infty} \delta(t - k T_s)$ with sampling period $T_s = 1/f_s$:

$$m_\delta(t) = m(t)\sum_{k=-\infty}^{\infty}\delta(t - kT_s) = \sum_{k=-\infty}^{\infty} m(kT_s)\,\delta(t - kT_s)$$

Because the Fourier transform of a time impulse train is a frequency impulse train $\mathcal{F}\{\delta_{T_s}(t)\} = f_s \sum_{n=-\infty}^{\infty} \delta(f - n f_s)$, multiplication in time becomes convolution in frequency:

$$M_\delta(f) = f_s \sum_{n=-\infty}^{\infty} M(f - n f_s)$$

Sampling creates an infinite periodic array of **spectral replicas** of $M(f)$ spaced every $f_s\text{ Hz}$!
* To prevent adjacent replicas from overlapping—a destructive distortion called **aliasing** where high frequencies impersonate low frequencies—the upper edge of the $n=0$ replica ($+W$) must not cross the lower edge of the $n=1$ replica ($f_s - W$):
  $$f_s - W \ge W \implies f_s \ge 2W$$
* **$f_N = 2W$** is the **Nyquist Rate** (minimum theoretical sampling rate); **$T_N = \frac{1}{2W}$** is the **Nyquist Interval**.
* Provided $f_s \ge 2W$, passing $m_\delta(t)$ through an ideal low-pass reconstruction filter (gain $T_s$, cutoff $W \le B \le f_s - W$) recovers $m(t)$ **with 100% mathematical perfection** via Whittaker–Shannon sinc interpolation:
  $$m(t) = \sum_{k=-\infty}^{\infty} m(kT_s)\,\operatorname{sinc}\!\big(f_s(t - kT_s)\big)$$

#### 2. Anti-Aliasing Filter & Guard Band

Real-world signals are never strictly bandlimited (and contain wideband noise). Therefore, every practical ADC places a sharp analog **anti-aliasing low-pass filter** *before* the sampler to strip out energy above $W$, and samples strictly **above** the Nyquist rate ($f_s > 2W$, e.g., $f_s = 8\text{ kHz}$ for $3.4\text{ kHz}$ telephone speech, $f_s = 44.1\text{ kHz}$ for $20\text{ kHz}$ CD audio) to leave a **guard band** $(f_s - 2W)$ for a physically realizable reconstruction filter!

#### 3. Natural Sampling vs. Flat-Top Sampling (Aperture Effect)

Ideal zero-width impulses cannot be built in hardware. Real sample-and-hold circuits capture $m(kT_s)$ and hold it constant across a finite rectangular pulse $p(t) = \operatorname{rect}\!\left(\frac{t - \tau/2}{\tau}\right)$ of duration $\tau < T_s$ (**Flat-Top Sampling**):

$$m_{\text{flat}}(t) = m_\delta(t) * p(t) \quad \Longleftrightarrow \quad M_{\text{flat}}(f) = P(f)\,f_s\sum_{n=-\infty}^{\infty} M(f - n f_s)$$

where $|P(f)| = \tau\big|\operatorname{sinc}(f\tau)\big|$. Look at what $P(f)$ does to the $n = 0$ baseband replica $M(f)$: it multiplies $M(f)$ by a gently drooping $\operatorname{sinc}(f\tau)$ envelope, **attenuating higher frequencies** inside $[-W, W]$! This linear amplitude distortion is called the **Aperture Effect**.
* **Fix 1:** Keep duty cycle tiny ($\tau / T_s \le 0.1$) so $\operatorname{sinc}(f\tau) \approx 1$.
* **Fix 2:** Follow the reconstruction LPF with an **aperture equalizer** $H_{\text{eq}}(f) = \dfrac{1}{\operatorname{sinc}(f\tau)} = \dfrac{\pi f \tau}{\sin(\pi f \tau)}$ for $|f| \le W$.

![Figure 8.1](./assets/Figure-8.1.png)
> *Figure 8.1: Spectral comparison of properly sampled ($f_s > 2W$), undersampled/aliased ($f_s < 2W$), and flat-top sampled signals showing the $\operatorname{sinc}(f\tau)$ aperture-effect roll-off across the baseband spectrum.*

### 8.1.2 Pulse Amplitude Modulation (PAM), Pulse Width Modulation (PWM), and Pulse Position Modulation (PPM)

Before quantizing amplitudes into bits, analog samples can directly modulate a periodic train of rectangular pulses in three **analog pulse modulation** formats:

1. **Pulse Amplitude Modulation (PAM):** Pulse *height* varies linearly with $m(kT_s)$ (flat-top sampling IS PAM!). Vulnerable to channel amplitude noise, just like AM.
2. **Pulse Width / Duration Modulation (PWM / PDM):** Constant pulse height; pulse *width* $\tau_k \propto m(kT_s)$. Because amplitude is constant, a receiver slicer can clip amplitude noise—*but* transmit power varies with message amplitude (wider pulses consume more power).
3. **Pulse Position Modulation (PPM):** Differentiating PWM pulses and triggering a narrow, constant-amplitude, constant-width pulse on the trailing edge places the message strictly in the **time shift** of identical narrow pulses! PPM has constant, minimal transmit power and the best noise immunity of the three (trading wider pulse bandwidth for SNR, analogous to FM), at the cost of requiring tight **timing synchronization** between transmitter and receiver.

---

## 8.2 Uniform and Non-Uniform Quantization

Sampling discretized *time*, yet each sample $m(kT_s)$ still takes on an *infinite* continuum of real voltages. To transmit samples as finite binary words ($n$ bits/sample), we must round every sample to the nearest of **$L = 2^n$ discrete reconstruction levels**—a nonlinear, irreversible operation called **Quantization**.

### 8.2.1 Mid-rise vs. mid-tread uniform quantizers, step size $\Delta = 2m_p/L$, and quantization error variance $\Delta^2/12$

Suppose the input message spans $[-m_p, +m_p]$ (total peak-to-peak dynamic range $2m_p$). A **uniform quantizer** slices $[-m_p, +m_p]$ into $L = 2^n$ equal-width intervals of **step size**:

$$\Delta = \frac{2m_p}{L} = \frac{2m_p}{2^n}$$

Two staircase geometries exist around the origin $m = 0$:
* **Mid-Tread Quantizer:** Has a flat horizontal "tread" centered at $m = 0$ (reconstruction level $0$ exists!). Ideal for audio/speech because tiny background silence noise stays cleanly clamped at exact zero instead of toggling between $+\Delta/2$ and $-\Delta/2$!
* **Mid-Rise Quantizer:** Has a vertical decision jump right at $m = 0$ (reconstruction levels $\pm\Delta/2, \pm 3\Delta/2, \dots$; no zero level). Convenient when $L = 2^n$ is even and symmetric positive/negative levels are desired.

![Figure 8.2](./assets/Figure-8.2.png)
> *Figure 8.2: Input–output transfer characteristics and sawtooth quantization error $q = m_q - m$ for mid-tread (zero level included) and mid-rise (decision threshold at zero) uniform quantizers with step size $\Delta$.*

#### Exact Derivation of Uniform Quantization Noise Power ($\Delta^2 / 12$)

Define the **quantization error** $q = m_q - m$. Inside the non-overload range $[-m_p, +m_p]$, every input sample sits within half a step of its nearest reconstruction level, so $|q| \le \Delta/2$.

Under **Bennett's high-resolution assumptions** (fine step size $\Delta \ll m_p$, smooth signal PDF across each cell, zero overload), $q$ is modeled as a zero-mean **Uniform random variable** on $\left[-\frac{\Delta}{2}, +\frac{\Delta}{2}\right]$ with PDF $f_Q(q) = \frac{1}{\Delta}$:

$$N_q = \sigma_q^2 = E[q^2] = \int_{-\Delta/2}^{+\Delta/2} q^2\cdot\frac{1}{\Delta}\,dq = \frac{1}{\Delta}\left[\frac{q^3}{3}\right]_{-\Delta/2}^{+\Delta/2} = \frac{1}{3\Delta}\left(\frac{\Delta^3}{8} + \frac{\Delta^3}{8}\right) = \frac{\Delta^2}{12}$$

And the **peak quantization error** is $|q|_{\max} = \dfrac{\Delta}{2} = \dfrac{m_p}{2^n}$.

### 8.2.2 Signal-to-Quantization-Noise Ratio (SQNR): exact derivation of $\text{SQNR}_{\text{dB}} = 6.02n + 1.76\text{ dB}$ (sinusoid) and $6.02n + 4.77 - 20\log_{10}(\text{crest factor})$

Let the input message have average power $P_m = E[m^2(t)] = m_{\text{rms}}^2$ and peak amplitude $m_p$. Substituting $\Delta = \dfrac{2m_p}{L} = \dfrac{2m_p}{2^n}$ into $N_q = \Delta^2/12$ gives the **exact general Uniform Quantizer SQNR**:

$$\text{SQNR} = \frac{P_m}{N_q} = \frac{P_m}{\Delta^2 / 12} = \frac{12\,P_m}{(2m_p / 2^n)^2} = 3\,L^2\left(\frac{m_{\text{rms}}}{m_p}\right)^2 = 3 \cdot 2^{2n}\left(\frac{m_{\text{rms}}}{m_p}\right)^2$$

Define the **Crest Factor** (peak-to-RMS ratio) of the waveform as $\text{CF} = \dfrac{m_p}{m_{\text{rms}}}$ (equivalently, **Peak-to-Average Power Ratio** $\text{PAPR} = \text{CF}^2 = m_p^2 / P_m$). Taking $10\log_{10}(\cdot)$ yields the universal dB formula:

$$\text{SQNR}_{\text{dB}} = 10\log_{10}(3) + 20n\log_{10}(2) - 20\log_{10}(\text{CF}) = \mathbf{6.02\,n + 4.77 - 20\log_{10}(\text{CF})\text{ dB}}$$

Evaluate the three classic benchmark waveforms (memorize all three for GATE!):
1. **Full-Scale Sinusoid** ($m(t) = m_p\cos\omega_m t \implies \text{CF} = \sqrt{2}$, $20\log_{10}\sqrt{2} = 3.01\text{ dB}$):
   $$\text{SQNR}_{\text{sinusoid}} = \frac{3}{2}L^2 = \frac{3}{2}\cdot 2^{2n} \implies \text{SQNR}_{\text{dB}} = \mathbf{6.02\,n + 1.76\text{ dB}}$$
2. **Full-Scale Uniformly Distributed Input** ($m \sim U(-m_p, m_p) \implies P_m = m_p^2/3$, $\text{CF} = \sqrt{3}$, $20\log_{10}\sqrt{3} = 4.77\text{ dB}$):
   $$\text{SQNR}_{\text{uniform}} = L^2 = 2^{2n} \implies \text{SQNR}_{\text{dB}} = \mathbf{6.02\,n\text{ dB}}$$
3. **Full-Scale Symmetric Square Wave** ($m = \pm m_p \implies \text{CF} = 1$): $\text{SQNR}_{\text{dB}} = 6.02\,n + 4.77\text{ dB}$.

> [!tip] The Legendary "6 dB per Bit" Rule
> Adding **1 extra bit per sample** ($n \to n + 1$) doubles the number of levels $L$, halves the step size $\Delta$, cuts quantization noise power by $4\times$, and boosts **SQNR by $+6.02\text{ dB}$**! For example, 16-bit CD audio achieves $6.02(16) + 1.76 = \mathbf{98.1\text{ dB}}$ dynamic range!

### 8.2.3 Motivation for non-uniform quantization (weak speech signals) and Bennett's integral

Look back at $\text{SQNR} = 3 L^2 (m_{\text{rms}} / m_p)^2$ when a *quiet* talker whispers into a telephone!
* A loud shout hits $m_{\text{rms}} \approx m_p/\sqrt{2}$, enjoying the full $6.02n + 1.76\text{ dB}$ SQNR.
* A soft whisper has $40\text{ dB}$ lower power ($m_{\text{rms}}$ drops by $100\times$), yet a **uniform quantizer** still imposes the *exact same huge step size $\Delta$*—slashing the whisper's SQNR by **$40\text{ dB}$** into unintelligible static!

Furthermore, human speech PDFs are sharply **peaked near zero** (Laplacian/Gamma-shaped): we spend most of our time at small amplitudes and only occasionally hit peaks!

**Solution — Non-Uniform Quantization:** Use **fine (tiny) step sizes $\Delta_i$ near $m = 0$** for weak signals, and **coarse (wide) step sizes** at large amplitudes (where loud speech naturally masks slightly larger quantization error), keeping **SQNR nearly constant across a huge 40–60 dB dynamic range**!

#### Bennett's Integral for Non-Uniform Quantization

Rather than building irregular threshold hardware, engineers implement non-uniform quantization via **Companding** (**COM**pressing + ex**PAND**ing):
1. Pass normalized input $x = m/m_p \in [-1, 1]$ through a smooth nonlinear **compressor** $y = c(x)$ (high slope near $0$, flat slope near $\pm 1$).
2. Quantize $y$ with an ordinary **uniform quantizer** of $L$ levels ($\Delta_y = 2/L$).
3. At the receiver, pass through the exact inverse **expander** $x = c^{-1}(y)$.

For large $L$, the local effective step size around input $x$ is $\Delta(x) \approx \dfrac{\Delta_y}{|c'(x)|}$, yielding **Bennett's Integral** for non-uniform quantization noise power:

$$N_q \approx \frac{1}{12}\int_{-1}^{1} \big[\Delta(x)\big]^2 f_X(x)\,dx = \frac{1}{3 L^2}\int_{-1}^{1} \frac{f_X(x)}{\big[c'(x)\big]^2}\,dx$$

To make $\text{SQNR} = E[x^2]/N_q$ **completely independent of the signal PDF $f_X(x)$ and power level**, notice we need $\frac{1}{[c'(x)]^2} \propto x^2 \implies c'(x) \propto \frac{1}{|x|} \implies c(x) \propto \ln|x|$! A **logarithmic compressor** achieves perfectly flat SQNR across *all* speech volumes!

### 8.2.4 Companding laws: $\mu$-law (North America/Japan) and $A$-law (Europe/ITU-T) compressor-expander curves

Because $\ln|x| \to -\infty$ at $x = 0$, two practical logarithmic approximations linearize the curve smoothly near zero:

1. **$\mu$-Law Companding** (North America & Japan; standard **$\mu = 255$** with 8-bit PCM):
   $$y = c_\mu(x) = \operatorname{sgn}(x)\,\frac{\ln(1 + \mu|x|)}{\ln(1 + \mu)}, \qquad |x| \le 1$$
   * Near $x = 0$: linear ($\approx \frac{\mu}{\ln(1+\mu)}x$). For large $|x|$: logarithmic.
   * For $\mu = 255$, $\ln(256) = 5.545$, delivering a remarkably flat $\text{SQNR} \approx 38\text{ dB}$ over a **$40\text{ dB}$ dynamic range** using only **8 bits/sample** (a uniform quantizer would need **12–13 bits** to protect weak talkers equally well!).
2. **$A$-Law Companding** (Europe, India, ITU-T G.711; standard **$A = 87.6$** with 8-bit PCM):
   $$y = c_A(x) = \operatorname{sgn}(x)\begin{cases} \dfrac{A|x|}{1 + \ln A}, & 0 \le |x| \le \dfrac{1}{A} \\[8pt] \dfrac{1 + \ln(A|x|)}{1 + \ln A}, & \dfrac{1}{A} < |x| \le 1 \end{cases}$$
   * Strictly linear for $|x| \le 1/A$ (easier piecewise-linear digital segmentation into 13 segments), logarithmic above $1/A$, giving slightly better low-level performance than $\mu$-law at slightly less extreme dynamic range.

![Figure 8.3](./assets/Figure-8.3.png)
> *Figure 8.3: $\mu$-law ($\mu = 255$) and $A$-law ($A = 87.6$) compressor transfer curves versus linear (uniform) quantization (left), and the resulting dramatic flatness of SQNR vs. input signal level across a 40 dB dynamic range (right).*

---

## 8.3 Pulse Code Modulation (PCM)

### 8.3.1 PCM transmitter, regenerative repeaters (why digital beats analog over long hops), and receiver

Putting Sampling, Quantizing (with Companding), and Binary Encoding together forms **Pulse Code Modulation (PCM)**—the bedrock of digital telephony (G.711 $64\text{ kbps}$ voice) and digital audio:

```mermaid
flowchart LR
    M["m(t)"] --> AAF["Anti-Aliasing LPF (W)"] --> SAMP["Sampler (f_s ≥ 2W)"] --> COMP["Compressor + Uniform Quantizer (L = 2^n)"] --> ENC["Binary Encoder (n bits)"] --> CH["Channel + Regenerative Repeaters"]
    CH --> DEC["Decoder"] --> EXP["Expander"] --> LPF["Reconstruction LPF"] --> OUT["m̂(t)"]
```

#### Why Regenerative Repeaters Make Digital PCM Crush Analog Over Long Distances

Suppose a transcontinental link has $K$ cascaded repeater hops:
* **Analog Repeater Chain:** Each hop adds noise power $N_1$; total noise grows linearly as $K N_1$, so overall SNR degrades by a factor of $K$ ($-10\log_{10} K\text{ dB}$)!
* **Digital Regenerative Repeater Chain:** Each repeater **equalizes**, **extracts timing**, and makes a fresh hard **0/1 bit decision**, launching a brand-new, noise-free pulse onto the next hop! Only rare bit errors accumulate: if each hop has tiny bit-error probability $p \ll 1$, after $K$ hops the end-to-end error rate is merely $P_{e,\text{total}} \approx K p$. Because $p$ decays *exponentially* with SNR ($p \approx \frac{1}{2}e^{-\text{SNR}/2}$), raising per-hop transmit power by just **$1\text{–}2\text{ dB}$** completely cancels the effect of $100$ repeaters!

### 8.3.2 Bit rate $R_b = n f_s$, minimum transmission bandwidth $B_{\text{PCM}} \ge R_b/2$, and binary/M-ary PCM

For a message bandlimited to $W$ sampled at $f_s \ge 2W$ and quantized into $L = 2^n$ levels ($n = \lceil \log_2 L \rceil$ bits/sample):

1. **Bit Rate ($R_b$):**
   $$R_b = n\,f_s \ge 2 n W \quad (\text{bits/sec})$$
   *(Standard ITU G.711 telephony: $f_s = 8\text{ kHz}$, $n = 8\text{ bits} \implies R_b = \mathbf{64\text{ kbps}}$ per voice channel!)*
2. **Minimum Baseband Bandwidth for Binary PCM:** By Nyquist's baseband pulse theorem (Chapter 9), transmitting $R_b$ binary symbols/sec with zero ISI requires:
   $$B_{\text{PCM, min}} = \frac{R_b}{2} = \frac{n f_s}{2} \ge n W$$
   *(For rectangular NRZ pulses using first-null bandwidth, $B_{\text{null}} = R_b = n f_s$.)*
3. **$M$-ary PCM:** Grouping $k = \log_2 M$ bits into one $M$-level pulse reduces the symbol rate to $R_s = R_b / \log_2 M$ and cuts minimum bandwidth to:
   $$B_{M\text{-ary, min}} = \frac{R_s}{2} = \frac{n f_s}{2\log_2 M}$$
4. **Exponential Bandwidth–SNR Exchange:** Since $n \approx B_{\text{PCM}} / W$, substituting $n$ into $\text{SQNR} = \frac{3}{2}\cdot 2^{2n}$ reveals why digital PCM revolutionized communications:
   $$\text{SQNR}_{\text{PCM}} \propto 4^{B_{\text{PCM}} / W} \quad (\text{EXPONENTIAL in } B/W\text{, vs. quadratic } (B/W)^2\text{ in FM!})$$

### 8.3.3 Channel bit-error noise in PCM and combined quantization + channel-error SNR (PCM threshold)

What happens when the channel SNR drops so low that occasional **bit errors** (probability $P_e$) flip bits inside an $n$-bit PCM codeword?
* Flipping the LSB changes the reconstructed voltage by $\pm \Delta$, whereas flipping the MSB causes a huge glitch of $\pm m_p = \pm (2^{n-1})\Delta$!
* Assuming natural binary coding, equiprobable levels, and small $P_e$ (at most 1 bit error per $n$-bit word), averaging the squared error across all $n$ bit positions yields the exact **channel-error noise power**:
  $$N_{\text{ch}} = \frac{1}{n}\sum_{k=0}^{n-1}\big(2^k\Delta\big)^2 \cdot (n P_e) = P_e\,\Delta^2\sum_{k=0}^{n-1} 4^k = P_e\,\Delta^2\,\frac{4^n - 1}{3} = \frac{L^2 - 1}{3}\Delta^2 P_e$$
* Since quantization error $q$ and channel bit-error $e_{\text{ch}}$ are independent and zero-mean, their noise powers **add directly**:
  $$N_{\text{total}} = N_q + N_{\text{ch}} = \frac{\Delta^2}{12} + \frac{L^2 - 1}{3}\Delta^2 P_e = \frac{\Delta^2}{12}\Big[1 + 4(L^2 - 1)P_e\Big] \approx \frac{\Delta^2}{12}\big(1 + 4 L^2 P_e\big)$$
* Therefore, the **combined PCM Output SNR** (for a full-scale uniform input where $P_m = L^2\Delta^2/12$, or scale by $3/2$ for a sinusoid) is:

$$\text{SNR}_{o,\text{PCM (sinusoid)}} = \frac{\frac{3}{2}L^2}{1 + 4(L^2 - 1)P_e} \approx \frac{\frac{3}{2}\cdot 2^{2n}}{1 + 4\cdot 2^{2n} P_e}$$

**Two Operating Regimes (PCM Threshold Effect!):**
* **Above Threshold ($4 L^2 P_e \ll 1$, typically $P_e < 10^{-6}$ for $n=8$):** Bit errors are invisible; $\text{SNR}_o$ saturates cleanly at the quantization floor $\frac{3}{2}2^{2n}$—independent of channel noise!
* **Below Threshold ($4 L^2 P_e \gg 1$):** Bit-error glitches overwhelm quantization noise and $\text{SNR}_o \approx \frac{3}{8P_e}$ plunges catastrophically!

#### Worked Example 8.1: PCM System Design (GATE Classic)

**Problem:** A speech signal bandlimited to $W = 4\text{ kHz}$ with crest factor $\text{CF} = 2$ ($m_p = 4\text{ V}$) is to be transmitted using binary PCM. The required minimum output SQNR is $40\text{ dB}$, and the signal is sampled at $25\%$ above the Nyquist rate.
(a) Find the minimum number of bits per sample $n$, number of levels $L$, step size $\Delta$, and actual achieved SQNR in dB.
(b) Compute the bit rate $R_b$ and minimum required baseband transmission bandwidth $B_{\text{PCM, min}}$.
(c) If the channel introduces a bit-error probability $P_e = 10^{-4}$, how much does the total output SNR degrade (in dB)?

**Solution:**
1. **Bits per sample $n$:**
   Using $\text{SQNR}_{\text{dB}} = 6.02n + 4.77 - 20\log_{10}(\text{CF})$ with $20\log_{10}(2) = 6.02\text{ dB}$:
   $$6.02n + 4.77 - 6.02 \ge 40 \implies 6.02n \ge 41.25 \implies n \ge 6.85 \implies \mathbf{n = 7\text{ bits/sample}}$$
   * Levels: $L = 2^7 = \mathbf{128}$.
   * Step size: $\Delta = \dfrac{2 m_p}{L} = \dfrac{2(4)}{128} = \mathbf{0.0625\text{ V}}$ ($62.5\text{ mV}$).
   * Actual SQNR: $6.02(7) + 4.77 - 6.02 = \mathbf{40.89\text{ dB}}$ (linear $\text{SQNR} = \frac{3}{4}(128)^2 = 12{,}288$).
2. **Bit rate and minimum bandwidth:**
   * Sampling rate: $f_s = 1.25 \times (2W) = 1.25 \times 8\text{ kHz} = \mathbf{10\text{ kHz}}$.
   * Bit rate: $R_b = n f_s = 7 \times 10\text{ kHz} = \mathbf{70\text{ kbps}}$.
   * Minimum baseband bandwidth: $B_{\text{PCM, min}} = \dfrac{R_b}{2} = \mathbf{35\text{ kHz}}$.
3. **Degradation at $P_e = 10^{-4}$:**
   * Factor $1 + 4(L^2 - 1)P_e = 1 + 4(16{,}383)(10^{-4}) = 1 + 6.553 = 7.553$.
   * Degradation $= 10\log_{10}(7.553) = \mathbf{8.78\text{ dB}}$, pulling $\text{SNR}_o$ down from $40.89\text{ dB}$ to $\mathbf{32.11\text{ dB}}$!

---

## 8.4 Differential PCM (DPCM), Delta Modulation (DM), and ADM

### 8.4.1 Exploiting sample-to-sample correlation via linear prediction: DPCM encoder/decoder and prediction gain

Standard PCM treats every sample $m[k]$ as a complete stranger—re-encoding its full $8$-bit voltage from scratch even though speech or video samples taken $125\text{ }\mu\text{s}$ apart are **highly correlated** ($m[k] \approx m[k-1]$)!

**Differential PCM (DPCM)** predicts the next sample $\hat{m}[k]$ from past *reconstructed* samples using a linear predictor $P(z)$, and quantizes **only the tiny prediction error** $e[k] = m[k] - \hat{m}[k]$!

```mermaid
flowchart LR
    IN["m[k]"] --> SUB(("Σ (+ / -)"))
    SUB -->|"e[k]"| Q["Quantizer"]
    Q -->|"e_q[k]"| ENC["Encoder → Channel"]
    Q --> ADD(("Σ (+ / +)"))
    ADD -->|"m_q[k]"| PRED["Predictor P(z)"]
    PRED -->|"m̂[k]"| SUB
    PRED --> ADD
```

> [!warning] Crucial Architecture Detail: Why Is the Quantizer INSIDE the Feedback Loop?
> Notice that the predictor feeds on the *quantized* reconstruction $m_q[k] = \hat{m}[k] + e_q[k]$—**NOT** the unquantized input $m[k]$! Why? Because the receiver *only* has access to $e_q[k]$ and $m_q[k]$! Putting the quantizer inside the transmitter's feedback loop guarantees that the transmitter and receiver predictors stay **100% synchronized**, preventing quantization errors from accumulating (drifting) indefinitely! Indeed, the exact reconstruction error is simply $m[k] - m_q[k] = e[k] - e_q[k] = -q[k]$—identical to a single step's quantization error!

**Prediction Gain ($G_p$):** Because the prediction error variance $\sigma_e^2$ is much smaller than the signal variance $\sigma_m^2$, DPCM achieves a **Processing / Prediction Gain**:

$$\text{SQNR}_{\text{DPCM}} = \frac{\sigma_m^2}{\sigma_q^2} = \underbrace{\left(\frac{\sigma_m^2}{\sigma_e^2}\right)}_{G_p \text{ (Prediction Gain)}} \cdot \underbrace{\left(\frac{\sigma_e^2}{\sigma_q^2}\right)}_{\text{Quantizer SNR}}$$

In speech coding, $G_p \approx 6\text{–}12\text{ dB}$, letting DPCM match 8-bit PCM quality using only **6 bits/sample** ($48\text{ kbps}$ instead of $64\text{ kbps}$)!

### 8.4.2 Delta Modulation (1-bit DPCM): staircase approximation, transmitter/receiver, and minimum bandwidth

Push DPCM to its ultimate hardware simplification:
1. Oversample $m(t)$ heavily ($f_s \gg 2W$) so consecutive samples barely change at all!
2. Replace the multi-bit quantizer with a **1-bit (2-level) sign comparator** emitting just $+\Delta$ (`1`) or $-\Delta$ (`0`)!
3. Replace the predictor with a single **unit-delay accumulator** ($\hat{m}[k] = m_q[k-1]$)!

The result is **Delta Modulation (DM)**—the simplest ADC in electronics! The quantized waveform $m_q(t)$ is a **staircase approximation** stepping up by $+\Delta$ whenever $m(kT_s) > m_q((k-1)T_s)$ and down by $-\Delta$ otherwise:

$$e[k] = m(kT_s) - m_q[(k-1)T_s], \qquad e_q[k] = \Delta\,\operatorname{sgn}\big(e[k]\big), \qquad m_q[k] = m_q[k-1] + e_q[k]$$

* **Receiver:** Just a simple **accumulator (integrator)** summing the incoming $\pm\Delta$ pulses followed by a **low-pass filter** of bandwidth $W$ to smooth the staircase! No frame synchronization is needed because every bit is identical in weight ($1\text{ bit/sample}$)!
* **Bit rate & minimum bandwidth:** $R_b = 1 \cdot f_s = f_s$, so $B_{\text{DM, min}} = \dfrac{f_s}{2}$.

![Figure 8.4](./assets/Figure-8.4.png)
> *Figure 8.4: Delta Modulation staircase tracking $m_q(t)$ against a continuous waveform $m(t)$, clearly contrasting Slope Overload Distortion (steep signal regions where $|\dot{m}(t)| > \Delta f_s$) and Granular Noise (flat regions where $m_q(t)$ hunts back and forth by $\pm\Delta$).*

### 8.4.3 Slope overload distortion ($\Delta f_s < \max|\dot{m}(t)|$) vs. granular noise and exact DM SQNR derivation

Choosing the step size $\Delta$ in Delta Modulation confronts an inescapable tug-of-war between two distinct noise mechanisms:

1. **Slope Overload Distortion (Step Size $\Delta$ Too SMALL):** The fastest upward or downward rate the staircase can climb is one step $\Delta$ per sampling period $T_s = 1/f_s$, i.e., maximum slope $= \Delta / T_s = \Delta f_s$. If the message changes faster than this, the staircase lags badly behind!
   **Condition for NO Slope Overload:**
   $$\Delta\,f_s \ge \max\left|\frac{dm(t)}{dt}\right|$$
   For a single-tone sinusoid $m(t) = A_m\cos(2\pi f_m t)$ ($\max|\dot{m}| = 2\pi f_m A_m$):
   $$\Delta\,f_s \ge 2\pi f_m A_m \iff A_{m,\max} = \frac{\Delta\,f_s}{2\pi f_m}$$
2. **Granular (Idling) Noise (Step Size $\Delta$ Too LARGE):** When $m(t)$ is flat or slowly varying, the staircase hunts back and forth by $\pm\Delta$ around $m(t)$. Since error lies uniformly in $[-\Delta, +\Delta]$ (width $2\Delta$—**twice** PCM's $[-\Delta/2, +\Delta/2]$!), the raw granular noise variance is:
   $$\sigma_{\text{gran}}^2 = \frac{(2\Delta)^2}{12} = \frac{\Delta^2}{3}$$
   Assuming this granular noise is roughly white across $[-f_s/2, +f_s/2]$ (PSD $= \frac{\Delta^2}{3 f_s}$), passing it through the receiver's baseband LPF of bandwidth $W$ retains only the fraction $\frac{2W}{f_s}$ of the noise power:
   $$N_q = \frac{\Delta^2}{3}\cdot\frac{2W}{f_s} = \frac{2 W \Delta^2}{3 f_s} \quad \left(\text{note: some texts model } q \in [-\Delta, \Delta] \text{ or } \sigma_q^2 = \frac{\Delta^2}{3}\text{; in Lathi/Taub-Schilling: } N_q = \frac{W\Delta^2}{3 f_s}\text{ if } q \in [-\Delta/2, \Delta/2]\right)$$
   Let us check **both** standard textbook conventions cleanly!
   * Under **Taub & Schilling / Haykin** ($q \in [-\Delta, +\Delta] \implies \sigma_q^2 = \Delta^2/3$, bandwidth $[-f_s, f_s]$ or LPF fraction $W/f_s$ gives $N_q = \frac{\Delta^2 W}{3 f_s}$):
     Substituting maximum non-overloaded sinusoidal power $S_o = \dfrac{A_{m,\max}^2}{2} = \dfrac{\Delta^2 f_s^2}{8\pi^2 f_m^2}$:
     $$\text{SQNR}_{\text{DM, max}} = \frac{\Delta^2 f_s^2 / (8\pi^2 f_m^2)}{\Delta^2 W / (3 f_s)} = \mathbf{\frac{3 f_s^3}{8\pi^2 f_m^2 W}}$$
   * *(Notice that $\Delta^2$ cancels completely at the optimal non-overload boundary! And crucially, $\text{SQNR}_{\text{DM}} \propto f_s^3$—meaning **doubling the DM sampling rate $f_s$ boosts SQNR by $8\times$ ($+9\text{ dB/octave}$)**, whereas PCM grows exponentially as $2^{2n}$!)*

> [!warning] Exam Formula Note on DM Granular Noise Factor
> Both **Haykin** and **Taub & Schilling** (the two standard GATE references!) quote the exact maximum sinusoidal DM output SNR as:
> $$\text{SQNR}_{\text{DM, max}} = \frac{3 f_s^3}{8\pi^2 f_m^2 W}$$
> Always memorize this exact formula (and check if $f_m = W$, where it simplifies to $\frac{3}{8\pi^2}(f_s/W)^3$).

### 8.4.4 Adaptive Delta Modulation (ADM) and ADPCM overview

How do we cure DM's slope-overload vs. granular-noise trade-off simultaneously? **Make the step size $\Delta[k]$ adaptive!**
* **Adaptive Delta Modulation (ADM / CVSD — Continuously Variable Slope Delta Modulation):** Watches the stream of consecutive output bits:
  - If several identical bits occur in a row (`111` or `000`), the signal is climbing/falling steeply $\implies$ **increase $\Delta[k]$** (e.g., Song/Jayant multiplier $\Delta[k] = P\Delta[k-1]$ with $P \approx 1.5$) to eliminate slope overload!
  - If bits alternate (`1010`), the signal is flat $\implies$ **shrink $\Delta[k]$** ($\Delta[k] = Q\Delta[k-1]$ with $Q \approx 0.67$, $PQ \approx 1$) to crush granular noise!
* **ADPCM (ITU-T G.726):** Combines *both* an adaptive multi-bit quantizer *and* an adaptive linear predictor, achieving toll-quality $64\text{ kbps}$ PCM speech at just **$32\text{ kbps}$** ($4\text{ bits/sample}$)!

#### Worked Example 8.2: Delta Modulation Slope-Overload & SQNR

**Problem:** A voice signal of maximum frequency $W = 3.5\text{ kHz}$ is tested with a $f_m = 1\text{ kHz}$ sinusoid of amplitude $A_m = 2\text{ V}$ in a Delta Modulator operating at $f_s = 64\text{ kHz}$.
(a) Find the minimum step size $\Delta_{\min}$ to avoid slope overload distortion.
(b) Compute the maximum achievable output SQNR in dB at this threshold.

**Solution:**
1. **Minimum step size:**
   $$\Delta_{\min} = \frac{2\pi f_m A_m}{f_s} = \frac{2\pi(1000)(2)}{64{,}000} = \frac{\pi}{16} \approx \mathbf{0.1963\text{ V}}$$
2. **Maximum output SQNR:**
   $$\text{SQNR}_{\text{DM, max}} = \frac{3 f_s^3}{8\pi^2 f_m^2 W} = \frac{3 \times (64{,}000)^3}{8\pi^2 (1000)^2 (3500)} = \frac{7.864 \times 10^{14}}{2.7635 \times 10^{11}} \approx 2845.8$$
   $$\text{SQNR}_{\text{dB}} = 10\log_{10}(2845.8) = \mathbf{34.54\text{ dB}}$$
   *(Compare with 8-bit PCM at the exact same $64\text{ kbps}$ bit rate: $6.02(8)+1.76 = 49.9\text{ dB}$—showing why PCM beats plain DM at moderate-to-high bit rates, while DM/ADM wins at ultra-low hardware cost and low bit rates!)*

---

## Chapter 8 Summary & Key Formulas

| Concept | Key Formula | Core Engineering Takeaway |
| :--- | :--- | :--- |
| **Nyquist–Shannon Sampling** | $f_s \ge 2W$; $\;M_\delta(f) = f_s\sum M(f - n f_s)$ | Flat-top pulses multiply spectrum by $\operatorname{sinc}(f\tau)$ (aperture effect). |
| **Uniform Quantizer Error** | $\Delta = \dfrac{2m_p}{2^n}$, $\;N_q = \dfrac{\Delta^2}{12}$, $\;|q|_{\max} = \dfrac{\Delta}{2}$ | High-resolution uniform error model; mid-tread clamps silence to zero. |
| **Uniform PCM SQNR** | $\text{SQNR}_{\text{dB}} = 6.02n + 4.77 - 20\log_{10}(\text{CF})$ | Sinusoid ($\text{CF}=\sqrt{2}$): **$6.02n + 1.76\text{ dB}$** ($+6\text{ dB}$ per extra bit!). |
| **Companding ($\mu$-law / $A$-law)** | $y = \operatorname{sgn}(x)\dfrac{\ln(1+\mu|x|)}{\ln(1+\mu)}$ ($\mu=255$, $A=87.6$) | Keeps speech SQNR nearly constant across a $40\text{ dB}$ dynamic range. |
| **PCM Bit Rate & Combined SNR** | $R_b = n f_s$, $\;B_{\min} = \dfrac{R_b}{2}$, $\;\text{SNR}_o = \dfrac{\frac{3}{2}L^2}{1 + 4(L^2-1)P_e}$ | Exponential SNR vs. $B/W$; sharp threshold collapse when $4L^2 P_e \gtrsim 1$. |
| **Delta Modulation (DM)** | No slope overload: $\Delta f_s \ge \max\|\dot{m}(t)\|$; $\;\text{SQNR}_{\max} = \dfrac{3f_s^3}{8\pi^2 f_m^2 W}$ | 1-bit DPCM; $+9\text{ dB/octave}$ vs. $f_s$; ADM adapts $\Delta[k]$ to beat both distortions. |

---

[[INDEX|← Syllabus]] | [[07-Noise-Performance-of-Analog-Modulation-Systems|← Previous]] | [[09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization|Next →]] | [[CHEATSHEET|Cheat Sheet]]
