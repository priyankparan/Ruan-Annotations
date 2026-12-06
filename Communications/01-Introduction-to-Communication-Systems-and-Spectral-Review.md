---
subject: "Communications"
topic: 1
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Amplitude-Modulation-DSB-AM-SSB-VSB|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 1. Introduction to Communication Systems and Spectral Review

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Introduction to Communication Systems))
    Elements of a System
      Source Transducer Tx Channel Rx Destination
      Analog vs Digital Architectures
      Primary Resources Power and Bandwidth
      EM Spectrum and Why We Modulate
      Attenuation Distortion Interference Noise
    Spectral and System Tools
      Fourier Transform Properties and Parseval
      ESD and PSD through LTI Channels
      Distortionless Transmission Criteria
      Phase Delay vs Group Delay
    Hilbert and Bandpass Analysis
      Hilbert Transform minus 90 deg Shifter
      Hilbert Pairs and Bedrosian Theorem
      Analytic Signal Pre-Envelope
      Complex Envelope and I Q Components
      Equivalent Low-Pass Bandpass Filtering
```

---

## 1.1 Elements of a Communication System

Every time you speak on a smartphone, stream a video over Wi-Fi, or receive telemetry from a deep-space probe millions of kilometers away, nature imposes the same fundamental challenge: **how do we faithfully reproduce a message generated at one point in space and time at another distant point, using a noisy, bandlimited physical medium?** Communication engineering answers this question by blending physics (electromagnetism and thermal noise), signal analysis (Fourier and Hilbert theory), and statistics (probability and information theory).

### 1.1.1 Information source, input transducer, transmitter, channel, receiver, and destination

Claude Shannon's canonical block diagram decomposes *every* communication link—whether a 1920s AM radio or a 5G millimeter-wave handset—into six functional stages:

```mermaid
flowchart LR
    S["Information Source"] --> IT["Input Transducer"]
    IT -->|"Message m(t)"| TX["Transmitter (Modulator / Encoder)"]
    TX -->|"Transmitted s(t)"| CH["Channel"]
    N["Noise & Interference n(t)"] --> CH
    CH -->|"Received r(t)"| RX["Receiver (Demodulator / Decoder)"]
    RX -->|"Estimate m̂(t)"| OT["Output Transducer"]
    OT --> D["Destination"]
```

![Figure 1.1](./assets/Figure-1.1.png)
> *Figure 1.1: General block diagram of a point-to-point communication system illustrating signal conversion from message $m(t)$ through transmitted signal $s(t)$, noisy channel corruption $r(t)$, and estimated message $\hat{m}(t)$.*

1. **Information Source:** Produces the raw message—human voice, music, video frames, sensor readings, or a stream of computer bytes. Sources are classified as **analog** (continuous in amplitude and time, e.g., acoustic speech pressure) or **discrete/digital** (symbols drawn from a finite alphabet, e.g., ASCII characters or bits $\{0,1\}$).
2. **Input Transducer:** Converts the physical message into an electrical waveform called the **baseband message signal** $m(t)$. Examples include a microphone (acoustic pressure $\to$ voltage), a CMOS image sensor (photons $\to$ pixel voltages), or a keyboard encoder.
3. **Transmitter:** Conditions the message signal for efficient, reliable travel through the specific physical channel. In analog systems, this primarily means **modulation** (impressing $m(t)$ onto a high-frequency sinusoidal carrier), filtering, and power amplification. In digital systems, it adds **source coding** (compression), **channel coding** (error-correcting redundancy), and **digital modulation**.
4. **Channel:** The physical medium bridging transmitter and receiver. Channels divide broadly into:
   - **Guided (wireline) channels:** Twisted-pair copper, coaxial cables, waveguides, and optical fibers (confined EM energy, controlled interference, predictable attenuation).
   - **Unguided (wireless) channels:** Terrestrial radio propagation, ionospheric reflection, satellite links, and underwater acoustics (broadcast mobility, severe path loss, multipath fading, shared interference).
5. **Receiver:** Extracts the original message estimate $\hat{m}(t)$ from the weak, distorted, and noise-corrupted received waveform $r(t)$. It performs low-noise amplification, channel filtering, **demodulation**, synchronization, equalization, and decoding. Because noise enters the channel irreversibly, receiver design is fundamentally a problem of **statistical estimation and detection**.
6. **Output Transducer & Destination:** Converts the electrical estimate $\hat{m}(t)$ back into the physical form usable by the end user (loudspeaker, OLED display, file storage).

### 1.1.2 Analog vs. digital communication architectures and primary resources (bandwidth and transmit power)

In an **analog communication system**, the transmitted waveform varies continuously with the message amplitude, phase, or frequency. Noise added anywhere along the channel combines directly with the waveform and can never be cleanly separated; if repeaters are placed along a long link, every analog repeater amplifies both the signal *and* all previously accumulated noise.

In a **digital communication system**, the source is first converted into a finite sequence of bits (or symbols). The channel still adds continuous analog noise, so the received waveform looks ragged—yet because the receiver knows the transmitted pulse came from a small discrete alphabet (say $+A$ or $-A$), a **regenerative repeater** can decide which symbol was sent and transmit a brand-new, noise-free pulse onto the next hop.

```mermaid
flowchart LR
    A["Source m(t)"] --> SC["Source Encoder (Compress)"]
    SC --> CC["Channel Encoder (Add Redundancy)"]
    CC --> DM["Digital Modulator"]
    DM --> CH["Noisy Channel"]
    CH --> DD["Digital Demodulator"]
    DD --> CD["Channel Decoder (Correct Errors)"]
    CD --> SD["Source Decoder (Decompress)"]
    SD --> OUT["Destination m̂(t)"]
```

| Feature | Analog Communication | Digital Communication |
| :--- | :--- | :--- |
| **Signal representation** | Continuous amplitude / phase / frequency | Discrete symbols from a finite alphabet |
| **Noise immunity over hops** | Noise accumulates irreversibly across repeaters | Regenerative repeaters eliminate accumulated noise (up to bit-error probability) |
| **Bandwidth efficiency** | Generally narrow (e.g., $W$ for SSB, $2W$ for AM) | Typically wider raw bandwidth, mitigated by compression & $M$-ary QAM |
| **Error correction & security** | Not possible structurally; weak scrambling | Powerful FEC codes (LDPC, Polar) and modern cryptography (AES) |
| **Synchronization & complexity** | Simple receivers (e.g., diode envelope detector) | Requires symbol, frame, and carrier synchronization plus DSP |
| **Degradation behavior** | Graceful degradation as SNR drops | **Cliff effect:** near-perfect quality above threshold, abrupt failure below |

#### The Two Primary Communication Resources

Every design decision in this entire 20-chapter course is a trade-off between two scarce physical resources:

1. **Transmitted Power ($S_T$ or $P_t$, in watts or dBm):** Sets the Signal-to-Noise Ratio ($\text{SNR}$) at the receiver. Power is constrained by battery life, semiconductor amplifier linearity, thermal dissipation, and regulatory emission limits.
2. **Channel Bandwidth ($B$, in Hz):** The range of frequencies allocated to the link. Radio spectrum is a finite natural resource strictly licensed by regulatory bodies (ITU, FCC, TRAI).

A communication system is classified as either:
* **Power-limited** (e.g., deep-space probes, satellite downlinks, IoT sensors): Bandwidth is relatively available, so we deliberately expand bandwidth (using wideband FM, low-rate error-correcting codes, or orthogonal $M$-FSK) to survive at very low SNR.
* **Bandwidth-limited** (e.g., voiceband telephone modems, terrestrial cellular networks, coaxial cable): Spectrum is expensive, so we pack many bits per second per Hertz using high-order constellations ($64\text{-QAM}$, $256\text{-QAM}$), which demands higher transmit power.

> [!tip] Unifying Theme
> Shannon's capacity law $C = B\log_2(1 + S/(N_0 B))$ (Chapter 14) proves mathematically that **power and bandwidth are mutually exchangeable**—giving up one lets you save the other.

### 1.1.3 Electromagnetic frequency bands, propagation modes, and why modulation is essential

Electromagnetic waves travel in free space at the speed of light $c \approx 3 \times 10^8\text{ m/s}$, linking carrier frequency $f$ and wavelength $\lambda$ by:

$$\lambda = \frac{c}{f}$$

| Band | Name | Frequency Range | Wavelength ($\lambda$) | Primary Propagation Mode | Typical Applications |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ELF / VLF** | Extremely / Very Low Freq. | $3\text{ Hz}\text{–}30\text{ kHz}$ | $10^5\text{–}10\text{ km}$ | Earth–ionosphere waveguide | Submarine links, navigation |
| **LF / MF** | Low / Medium Frequency | $30\text{ kHz}\text{–}3\text{ MHz}$ | $10\text{ km}\text{–}100\text{ m}$ | Ground wave (day), sky wave (night) | AM broadcast ($535\text{–}1605\text{ kHz}$), beacons |
| **HF** | High Frequency | $3\text{–}30\text{ MHz}$ | $100\text{–}10\text{ m}$ | Ionospheric sky wave (bounces) | Shortwave radio, amateur radio, aviation |
| **VHF** | Very High Frequency | $30\text{–}300\text{ MHz}$ | $10\text{–}1\text{ m}$ | Line-of-sight (space wave) | FM broadcast ($88\text{–}108\text{ MHz}$), VHF TV, ATC |
| **UHF** | Ultra High Frequency | $300\text{ MHz}\text{–}3\text{ GHz}$ | $1\text{ m}\text{–}10\text{ cm}$ | Line-of-sight | Cellular (4G/5G sub-6), GPS, Wi-Fi $2.4\text{ GHz}$ |
| **SHF** | Super High Frequency | $3\text{–}30\text{ GHz}$ | $10\text{–}1\text{ cm}$ | Line-of-sight (rain fade $>10\text{ GHz}$) | Satellite (C, X, Ku, Ka), Wi-Fi $5/6\text{ GHz}$, radar |
| **EHF** | Extremely High (mmWave) | $30\text{–}300\text{ GHz}$ | $10\text{–}1\text{ mm}$ | Line-of-sight (severe atmospheric loss) | 5G mmWave, point-to-point backhaul, automotive radar |
| **Optical** | Infrared / Visible | $180\text{–}380\text{ THz}$ | $1650\text{–}800\text{ nm}$ | Guided glass fiber / FSO | Long-haul optical fiber networks |

#### Why Modulation Is Essential (Five Physical Reasons)

A human voice occupies $300\text{ Hz}$ to $3.4\text{ kHz}$ (a **baseband** signal). Why don't we simply amplify that audio voltage and feed it straight into an antenna?

1. **Practical Antenna Size:** Efficient electromagnetic radiation requires an antenna dimension comparable to a quarter-wavelength ($\lambda/4$) or half-wavelength ($\lambda/2$). For a $3\text{ kHz}$ baseband audio wave:
   $$\frac{\lambda}{4} = \frac{c}{4f} = \frac{3 \times 10^8}{4 \times 3000} = 25{,}000\text{ m} = 25\text{ km!}$$
   Modulating the same audio onto a $100\text{ MHz}$ FM carrier shrinks $\lambda/4$ to a pocket-sized **$0.75\text{ m}$**; at $2.4\text{ GHz}$ Wi-Fi, $\lambda/4 = 3.1\text{ cm}$.
2. **Frequency-Division Multiplexing (Sharing the Medium):** If ten radio stations transmitted baseband audio simultaneously, their spectra ($0\text{–}15\text{ kHz}$) would pile on top of each other and become inseparable. Assigning each station a distinct carrier frequency $f_{c1}, f_{c2}, \dots, f_{cN}$ places them in non-overlapping spectral slots that a tuned receiver can select cleanly.
3. **Matching the Channel Passband:** Many channels physically cannot pass DC or low frequencies (e.g., radio propagation, optical fibers around $193\text{ THz}$, transformer-coupled telephone lines). Modulation translates the message into the low-loss passband of the channel.
4. **Noise and Interference Reduction:** Wideband angle modulation (FM) and spread-spectrum techniques deliberately trade extra RF bandwidth for massive improvements in output SNR and jamming immunity.
5. **Narrow Fractional Bandwidth for Hardware Design:** Designing an amplifier or antenna with flat gain from $20\text{ Hz}$ to $20\text{ kHz}$ requires a $1000:1$ frequency ratio (10 octaves). Translating that $20\text{ kHz}$ signal up to a $100\text{ MHz}$ carrier reduces the fractional bandwidth to $20\text{ kHz}/100\text{ MHz} = 0.02\%$, making sharp, high-$Q$ resonant circuits trivial to build.

### 1.1.4 Fundamental channel impairments: attenuation, distortion, interference, and noise

As $s(t)$ propagates through a real channel, four distinct mechanisms degrade it:

1. **Attenuation:** Loss of signal power with distance (inverse-square spreading $1/d^2$ in free space, exponential decay $e^{-2\alpha d}$ in copper cables and optical fibers). Attenuation alone can be compensated by amplification—*except* that amplifying a very weak signal also amplifies receiver noise.
2. **Distortion:** Deterministic alteration of the waveform's shape caused by an imperfect channel response.
   - *Linear distortion:* Non-flat magnitude response $|H(f)|$ (amplitude distortion) or non-linear phase response $\angle H(f)$ (phase/delay distortion). In principle, linear distortion is reversible via an **equalizer**.
   - *Nonlinear distortion:* Caused by saturating power amplifiers or optical Kerr effects, generating unwanted harmonics and **intermodulation products** ($2f_1 - f_2$, $f_1 \pm f_2$).
3. **Interference:** Unwanted deterministic or structured signals from *other* man-made sources—adjacent radio channels (ACI), co-channel cellular base stations (CCI), crosstalk between adjacent copper pairs, or 50/60 Hz power-line hum.
4. **Noise:** Irreducible **random** fluctuations arising from physical thermal agitation of electrons (Johnson–Nyquist thermal noise), discrete charge quantization (shot noise), atmospheric lightning, and cosmic radiation. Unlike distortion, random noise can *never* be completely removed; it sets the ultimate Shannon limit on communication speed.

---

## 1.2 Essential Spectral and System Tools for Communications

Because modulation moves signals across the frequency axis and channels filter them frequency by frequency, the Fourier transform is the native language of communication engineering. We use the ordinary frequency convention $f$ (in Hz, where $\omega = 2\pi f$) because RF allocations, bandwidths, and noise spectral densities ($N_0/2\text{ W/Hz}$) are universally expressed in Hz.

### 1.2.1 Review of Fourier transform properties: linearity, time/frequency shifting, duality, modulation, and Parseval's theorem

For a signal $x(t)$ satisfying Dirichlet conditions (or in the generalized distribution sense including impulses $\delta(t)$), the forward and inverse **Continuous-Time Fourier Transform (CTFT)** pair is:

$$X(f) = \mathcal{F}\{x(t)\} = \int_{-\infty}^{\infty} x(t)\,e^{-j2\pi f t}\,dt, \qquad x(t) = \mathcal{F}^{-1}\{X(f)\} = \int_{-\infty}^{\infty} X(f)\,e^{j2\pi f t}\,df$$

> [!note] Conjugate Symmetry for Real Signals
> All physical baseband and passband voltages are real-valued ($x(t) \in \mathbb{R}$). Consequently, their spectra satisfy **Hermitian (conjugate) symmetry**:
> $$X(-f) = X^*(f) \implies |X(-f)| = |X(f)| \text{ (even)}, \qquad \angle X(-f) = -\angle X(f) \text{ (odd)}$$
> Positive and negative frequency components of a real signal carry identical information—a fact we exploit directly in Single-Sideband (SSB) modulation and complex baseband notation.

#### Master Table of Essential Fourier Properties & Pairs

| Property / Signal | Time Domain $x(t)$ | Frequency Domain $X(f)$ | Communications Significance |
| :--- | :--- | :--- | :--- |
| **Linearity** | $a x_1(t) + b x_2(t)$ | $a X_1(f) + b X_2(f)$ | Superposition of signals + AWGN |
| **Time Scaling** | $x(at)$ | $\dfrac{1}{|a|} X\!\left(\dfrac{f}{a}\right)$ | Shorter pulses ($|a|>1$) $\implies$ wider bandwidth |
| **Time Shifting** | $x(t - t_0)$ | $X(f)\,e^{-j2\pi f t_0}$ | Propagation delay adds linear phase slope $-2\pi f t_0$ |
| **Frequency Shifting** | $x(t)\,e^{j2\pi f_c t}$ | $X(f - f_c)$ | Complex baseband-to-passband upconversion |
| **Modulation (Cosine)** | $x(t)\cos(2\pi f_c t)$ | $\dfrac{1}{2}\big[X(f - f_c) + X(f + f_c)\big]$ | **DSB-SC modulation** splits spectrum into two half-amplitude copies |
| **Modulation (Sine)** | $x(t)\sin(2\pi f_c t)$ | $\dfrac{1}{2j}\big[X(f - f_c) - X(f + f_c)\big]$ | Quadrature carrier modulation |
| **Duality** | $X(t)$ | $x(-f)$ | Rectangular pulse $\leftrightarrow$ sinc; ideal LPF $\leftrightarrow$ sinc pulse |
| **Differentiation** | $\dfrac{dx(t)}{dt}$ | $j2\pi f\,X(f)$ | FM discriminator converts frequency deviation to amplitude |
| **Time Convolution** | $x(t) * h(t)$ | $X(f)\,H(f)$ | LTI channel filtering |
| **Frequency Convolution** | $x(t)\,y(t)$ | $X(f) * Y(f)$ | Time-domain windowing / mixing smears spectra |
| **Parseval's / Rayleigh's Theorem** | $\displaystyle\int_{-\infty}^{\infty} |x(t)|^2\,dt$ | $= \displaystyle\int_{-\infty}^{\infty} |X(f)|^2\,df$ | Total energy is identical in time and frequency |
| **Rectangular Pulse** | $\operatorname{rect}\!\left(\dfrac{t}{\tau}\right)$ | $\tau\,\operatorname{sinc}(f\tau)$ where $\operatorname{sinc}(u) = \dfrac{\sin(\pi u)}{\pi u}$ | NRZ pulse spectrum (first null at $f = 1/\tau$) |
| **Sinc Pulse** | $2W\,\operatorname{sinc}(2Wt)$ | $\operatorname{rect}\!\left(\dfrac{f}{2W}\right)$ | Ideal zero-ISI Nyquist pulse (bandwidth $W$) |
| **Cosine Carrier** | $\cos(2\pi f_c t)$ | $\dfrac{1}{2}\big[\delta(f - f_c) + \delta(f + f_c)\big]$ | Unmodulated carrier lines at $\pm f_c$ |
| **Signum Function** | $\operatorname{sgn}(t)$ | $\dfrac{1}{j\pi f}$ | Backbone of the Hilbert transform (§1.3) |

### 1.2.2 Energy Spectral Density (ESD), Power Spectral Density (PSD), and transmission through LTI channels

Signals in communications fall into two mutually exclusive classes:

1. **Energy Signals** (finite duration pulses, isolated packets, transient waveforms): Have finite non-zero total energy $0 < E_x < \infty$ and zero average power ($P_x = 0$). By Rayleigh's energy theorem:
   $$E_x = \int_{-\infty}^{\infty} |x(t)|^2\,dt = \int_{-\infty}^{\infty} |X(f)|^2\,df$$
   We define the **Energy Spectral Density (ESD)** (units: $\text{J/Hz}$ or $\text{V}^2\text{s/Hz}$) as:
   $$\Psi_x(f) = |X(f)|^2$$
   The quantity $\Psi_x(f)\,df$ equals the energy contained in an infinitesimal frequency band $df$ centered at $f$. Furthermore, $\Psi_x(f)$ is the Fourier transform of the **time autocorrelation function** $R_x(\tau) = \int_{-\infty}^{\infty} x(t)\,x^*(t-\tau)\,dt$.

2. **Power Signals** (periodic carriers, infinite random bitstreams, stationary noise): Have infinite total energy ($E_x = \infty$) but finite non-zero time-averaged power $0 < P_x < \infty$:
   $$P_x = \lim_{T \to \infty} \frac{1}{T} \int_{-T/2}^{T/2} |x(t)|^2\,dt$$
   Because $x(t)$ is not absolutely integrable, we truncate it to a window $x_T(t) = x(t)\operatorname{rect}(t/T)$ with Fourier transform $X_T(f)$ and define the **Power Spectral Density (PSD)** (units: $\text{W/Hz}$):
   $$S_x(f) = \lim_{T \to \infty} \frac{|X_T(f)|^2}{T}, \qquad P_x = \int_{-\infty}^{\infty} S_x(f)\,df$$
   For a deterministic periodic signal $x(t) = \sum_{n=-\infty}^{\infty} c_n e^{j2\pi n f_0 t}$, the PSD is a discrete line spectrum:
   $$S_x(f) = \sum_{n=-\infty}^{\infty} |c_n|^2\,\delta(f - n f_0), \qquad P_x = \sum_{n=-\infty}^{\infty} |c_n|^2$$

#### Transmission Through an LTI Channel

When a signal $x(t)$ passes through a linear time-invariant (LTI) channel with impulse response $h(t)$ and frequency response $H(f) = \mathcal{F}\{h(t)\}$, the output spectrum is $Y(f) = H(f)X(f)$. Taking squared magnitudes yields the fundamental input–output spectral laws:

$$\Psi_y(f) = |H(f)|^2 \Psi_x(f) \quad \text{(Energy signals)}, \qquad S_y(f) = |H(f)|^2 S_x(f) \quad \text{(Power signals)}$$

Notice a crucial physical fact: **the output ESD and PSD depend *only* on the squared magnitude $|H(f)|^2$ of the channel—not on the channel's phase response $\angle H(f)$!** Phase distortion alters the time-domain waveshape dramatically (for instance, turning a sharp square wave into ringing ripples) while leaving its power spectral density completely untouched.

### 1.2.3 Conditions for distortionless transmission and group delay vs. phase delay

What is the mildest possible transformation a channel can apply to $x(t)$ without changing its shape? It may scale the entire waveform by a constant gain $K$ and delay the entire waveform uniformly by a constant propagation time $t_d$:

$$y(t) = K\,x(t - t_d)$$

Taking the Fourier transform of both sides immediately reveals the **exact frequency-domain condition for distortionless transmission**:

$$Y(f) = K\,X(f)\,e^{-j2\pi f t_d} \implies H(f) = \frac{Y(f)}{X(f)} = K\,e^{-j2\pi f t_d}$$

Splitting $H(f) = |H(f)|e^{j\theta(f)}$ into magnitude and phase gives two mandatory conditions across the signal's entire occupied bandwidth $B$:

1. **Constant Amplitude Response:** $|H(f)| = K$ (constant for all $f$ in the signal band). Violation causes **amplitude distortion**.
2. **Linear Phase Response:** $\theta(f) = -2\pi f t_d$ (passing through the origin, or an integer multiple of $\pi$ radians, with constant negative slope). Violation causes **phase (delay) distortion**.

![Figure 1.2](./assets/Figure-1.2.png)
> *Figure 1.2: Distortionless transmission criteria over the signal passband—flat magnitude response $|H(f)| = K$ and strictly linear phase response $\theta(f) = -2\pi f t_d$—contrasted with a dispersive channel exhibiting non-constant group delay.*

#### Phase Delay vs. Group Delay

When a channel's phase $\theta(f)$ is nonlinear, different frequency components travel through the channel at different speeds. To quantify this, we distinguish two delays:

1. **Phase Delay ($t_p$):** The time delay suffered by a *single pure sinusoid* (carrier wave) at frequency $f$:
   $$t_p(f) = -\frac{\theta(f)}{2\pi f} = -\frac{\theta(\omega)}{\omega}$$
2. **Group Delay ($t_g$ or $\tau_g$):** The time delay suffered by the *slowly varying modulation envelope* of a narrowband wave packet centered at frequency $f$:
   $$t_g(f) = -\frac{1}{2\pi}\frac{d\theta(f)}{df} = -\frac{d\theta(\omega)}{d\omega}$$

**Intuition & Derivation of Group Delay:** Consider a narrowband modulated signal $x(t) = m(t)\cos(2\pi f_c t)$ passing through a channel with constant gain $|H(f)| = K$ and smooth phase $\theta(f)$ around $f_c$. Expanding $\theta(f)$ in a first-order Taylor series about $f_c$:

$$\theta(f) \approx \theta(f_c) + (f - f_c)\theta'(f_c) = \theta(f_c) - 2\pi(f - f_c)t_g(f_c)$$

Substituting this into the inverse Fourier transform of $Y(f) = H(f)X(f)$ yields:

$$y(t) \approx K\,m\!\big(t - t_g(f_c)\big)\cos\!\big(2\pi f_c (t - t_p(f_c))\big)$$

Look closely at that equation: the **carrier** is delayed by $t_p(f_c)$, whereas the **information-bearing envelope** $m(t)$ is delayed by $t_g(f_c)$! For a bandpass communication channel, distortionless envelope transmission does *not* require $\theta(f)$ to pass through zero at $f = 0$; it only requires $\theta(f)$ to be **linear across the passband**—i.e., **constant group delay** $t_g(f) = \text{const}$ over the signal band.

> [!warning] Common Exam Pitfall
> For a baseband signal extending down to $f = 0$, distortionless transmission requires **both** $t_g(f) = t_p(f) = t_d$ (so $\theta(f) = -2\pi f t_d$ has zero $y$-intercept, modulo $\pi$). For a *bandpass* signal centered at $f_c$, a constant phase intercept $\theta_0$ merely shifts the carrier phase while leaving the envelope $m(t)$ undistorted as long as $t_g(f)$ is constant across $[f_c - W, f_c + W]$.

#### Worked Example 1.1: Phase Delay, Group Delay, and Envelope Shift

**Problem:** A narrowband AM signal $x(t) = \big[1 + 0.5\cos(2\pi \cdot 10^3 t)\big]\cos(2\pi \cdot 10^6 t)$ passes through a bandpass filter whose transfer function around $f_c = 1\text{ MHz}$ has constant magnitude $|H(f)| = 2$ and phase response $\theta(f) = -\frac{\pi}{6} - 4\pi \times 10^{-5}(f - 10^6)\text{ rad}$ for $f > 0$. Determine the phase delay $t_p(f_c)$, the group delay $t_g(f_c)$, and the exact output waveform $y(t)$.

**Solution:**
1. **Group delay at $f_c = 10^6\text{ Hz}$:**
   $$t_g(f_c) = -\frac{1}{2\pi}\left.\frac{d\theta(f)}{df}\right|_{f=f_c} = -\frac{1}{2\pi}\left(-4\pi \times 10^{-5}\right) = 20\text{ }\mu\text{s}$$
   Since $t_g(f)$ is constant across the signal's $2\text{ kHz}$ bandwidth ($999\text{ kHz}$ to $1001\text{ kHz}$), the envelope undergoes zero distortion.
2. **Phase delay at $f_c = 10^6\text{ Hz}$:**
   At $f = f_c$, $\theta(f_c) = -\pi/6\text{ rad}$, so:
   $$t_p(f_c) = -\frac{\theta(f_c)}{2\pi f_c} = -\frac{-\pi/6}{2\pi \times 10^6} = \frac{1}{12}\text{ }\mu\text{s} \approx 83.33\text{ ns}$$
3. **Exact output waveform:**
   Using $y(t) = K\,m(t - t_g)\cos(2\pi f_c t + \theta(f_c))$:
   $$y(t) = 2\Big[1 + 0.5\cos\!\big(2\pi \cdot 10^3(t - 20 \times 10^{-6})\big)\Big]\cos\!\left(2\pi \cdot 10^6 t - \frac{\pi}{6}\right)$$
   Notice that $t_g = 20\text{ }\mu\text{s}$ and $t_p = 83.33\text{ ns}$ differ by a factor of 240, yet the output envelope is completely undistorted!

---

## 1.3 Hilbert Transform, Analytic Signals, and Complex Baseband Equivalent

Suppose you want to transmit a real message $m(t)$ using only *half* the usual radio bandwidth (Single-Sideband modulation), or you want to simulate a $5\text{ GHz}$ OFDM system on a computer without sampling at $10\text{ billion samples/sec}$. Both problems are solved by one elegant mathematical machine: the **Hilbert transform** and the **complex baseband representation**.

### 1.3.1 Definition and frequency response of the Hilbert transform ($-90^\circ$ phase shifter)

**Intuition:** Every real signal has a two-sided spectrum symmetric around $f = 0$. To manipulate positive and negative frequencies *independently* (for example, to cancel the lower sideband while keeping the upper sideband), we need a linear filter that shifts all **positive frequencies by $-90^\circ$** ($-j$) and all **negative frequencies by $+90^\circ$** ($+j$) without changing their amplitudes. That exact filter is the **Hilbert transformer**.

Its frequency response is:

$$H_H(f) = -j\operatorname{sgn}(f) = \begin{cases} -j = e^{-j\pi/2}, & f > 0 \\ 0, & f = 0 \\ +j = e^{+j\pi/2}, & f < 0 \end{cases}$$

Observe that $|H_H(f)| = 1$ for all $f \neq 0$: it is an ideal **all-pass $-90^\circ$ phase shifter** (quadrature filter). Taking the inverse Fourier transform using the duality pair $\operatorname{sgn}(t) \leftrightarrow \frac{1}{j\pi f}$ gives its impulse response:

$$h_H(t) = \mathcal{F}^{-1}\{-j\operatorname{sgn}(f)\} = \frac{1}{\pi t}$$

Therefore, the **Hilbert transform** $\hat{x}(t) = \mathcal{H}\{x(t)\}$ of a signal $x(t)$ is the Cauchy principal value convolution:

$$\hat{x}(t) = x(t) * \frac{1}{\pi t} = \frac{1}{\pi}\,\mathcal{P}\int_{-\infty}^{\infty} \frac{x(\tau)}{t - \tau}\,d\tau \quad \Longleftrightarrow \quad \hat{X}(f) = -j\operatorname{sgn}(f)\,X(f)$$

![Figure 1.3](./assets/Figure-1.3.png)
> *Figure 1.3: Frequency response of an ideal Hilbert transformer showing unity magnitude $|H_H(f)| = 1$ ($f \ne 0$) and odd-symmetric phase shift $-\frac{\pi}{2}\operatorname{sgn}(f)$, alongside its non-causal impulse response $h_H(t) = 1/(\pi t)$.*

> [!note] Crucial Distinction: Hilbert Transform Stays in the Time Domain!
> Unlike the Fourier or Laplace transform, which map time $t$ to frequency $f$ or $s$, the Hilbert transform maps a **time-domain signal** $x(t)$ to another **time-domain signal** $\hat{x}(t)$—it is simply an LTI filtering operation. Because $h_H(t) = 1/(\pi t) \neq 0$ for $t < 0$, an ideal Hilbert transformer is **non-causal**, though wideband digital FIR/all-pass approximations work accurately over finite passbands.

### 1.3.2 Key Hilbert transform pairs and Bedrosian's product theorem

Five fundamental properties follow immediately from $\hat{X}(f) = -j\operatorname{sgn}(f)\,X(f)$:

1. **Same Energy / Power & Spectrum:** $|\hat{X}(f)|^2 = |-j\operatorname{sgn}(f)|^2 |X(f)|^2 = |X(f)|^2$ ($f \ne 0$). Thus $x(t)$ and $\hat{x}(t)$ have identical ESD/PSD (except any DC component is zeroed out) and equal AC energy/power: $\int \hat{x}^2(t)\,dt = \int x^2(t)\,dt$.
2. **Double Hilbert Transform (Inversion):** Applying the Hilbert transform twice shifts positive frequencies by $-180^\circ$ and negative frequencies by $+180^\circ$, multiplying the signal by $-1$:
   $$\mathcal{H}\{\hat{x}(t)\} = \mathcal{H}\{\mathcal{H}\{x(t)\}\} = -x(t) \quad (\text{for zero-DC } x(t))$$
3. **Orthogonality:** Every finite-energy real signal is **orthogonal** to its Hilbert transform:
   $$\int_{-\infty}^{\infty} x(t)\,\hat{x}(t)\,dt = \int_{-\infty}^{\infty} X(f)\,\hat{X}^*(f)\,df = \int_{-\infty}^{\infty} |X(f)|^2\big(+j\operatorname{sgn}(f)\big)\,df = 0$$
   because $|X(f)|^2$ is even and $\operatorname{sgn}(f)$ is odd!
4. **Symmetry Reversal:** If $x(t)$ is even, $\hat{x}(t)$ is odd; if $x(t)$ is odd, $\hat{x}(t)$ is even.
5. **Basic Pairs (memorize these for SSB and GATE!):**
   - $\mathcal{H}\{\cos(2\pi f_0 t + \phi)\} = \sin(2\pi f_0 t + \phi)$ (for $f_0 > 0$: shifting cosine by $-90^\circ$ gives sine!)
   - $\mathcal{H}\{\sin(2\pi f_0 t + \phi)\} = -\cos(2\pi f_0 t + \phi)$ (for $f_0 > 0$)
   - $\mathcal{H}\{c\} = 0$ for any DC constant $c$
   - $\mathcal{H}\{\delta(t)\} = \dfrac{1}{\pi t}$
   - $\mathcal{H}\!\left\{\dfrac{\sin(2\pi W t)}{2\pi W t}\right\} = \dfrac{1 - \cos(2\pi W t)}{2\pi W t}$

#### Bedrosian's Product Theorem

When we compute the Hilbert transform of a modulated wave $m(t)\cos(2\pi f_c t)$, can we simply pull the low-frequency message $m(t)$ outside the Hilbert transform operator? **Yes—provided their spectra do not overlap!**

> **Bedrosian's Theorem:** Let $x_L(t)$ be a low-pass signal whose spectrum $X_L(f) = 0$ for $|f| > W$, and let $x_H(t)$ be a high-pass signal whose spectrum $X_H(f) = 0$ for $|f| < W$. Then:
> $$\mathcal{H}\{x_L(t)\,x_H(t)\} = x_L(t)\,\mathcal{H}\{x_H(t)\}$$

**Immediate Communications Application:** If $m(t)$ is bandlimited to $W < f_c$, then:

$$\mathcal{H}\{m(t)\cos(2\pi f_c t)\} = m(t)\sin(2\pi f_c t), \qquad \mathcal{H}\{m(t)\sin(2\pi f_c t)\} = -m(t)\cos(2\pi f_c t)$$

This single identity makes complex-envelope derivations effortless.

### 1.3.3 Pre-envelope (analytic signal) $x_+(t)$ and suppression of negative frequencies

Recall Euler's identity: adding $j\sin(2\pi f_0 t)$ to $\cos(2\pi f_0 t)$ cancels the negative-frequency impulse at $-f_0$ and leaves only the single positive-frequency phasor $e^{j2\pi f_0 t}$. The **pre-envelope (analytic signal)** generalizes Euler's trick to *any* real waveform $x(t)$:

$$x_+(t) = x(t) + j\hat{x}(t)$$

Let us compute its Fourier transform $X_+(f)$ step by step:

$$X_+(f) = X(f) + j\hat{X}(f) = X(f) + j\big[-j\operatorname{sgn}(f)\,X(f)\big] = \big[1 + \operatorname{sgn}(f)\big]X(f) = 2u(f)\,X(f)$$

where $u(f)$ is the unit step function in frequency! Explicitly:

$$X_+(f) = \begin{cases} 2X(f), & f > 0 \\ X(0), & f = 0 \\ 0, & f < 0 \end{cases}$$

**Key takeaways:**
* $x_+(t)$ is a **one-sided (analytic) complex signal** whose spectrum vanishes identically for all negative frequencies ($f < 0$) and doubles for all positive frequencies ($f > 0$).
* No information is lost because the original real signal is always recovered by taking the real part:
  $$x(t) = \operatorname{Re}\{x_+(t)\}$$
* Similarly, $x_-(t) = x(t) - j\hat{x}(t) = x_+^*(t)$ suppresses all *positive* frequencies and retains $2X(f)$ for $f < 0$.

### 1.3.4 Complex envelope $\tilde{x}(t)$, in-phase $x_I(t)$ and quadrature $x_Q(t)$ components of bandpass signals

Now suppose $x(t)$ is a **real bandpass signal** whose spectrum is concentrated around a carrier frequency $\pm f_c$ within bandwidth $2W$ (with $W < f_c$). Its analytic signal $x_+(t)$ has spectrum $X_+(f)$ sitting exclusively around $+f_c$ in the interval $[f_c - W, f_c + W]$.

If we shift $X_+(f)$ down to baseband (centered at $f = 0$) by multiplying $x_+(t)$ by $e^{-j2\pi f_c t}$, we obtain the **complex envelope** (also called the **complex low-pass equivalent**):

$$\tilde{x}(t) = x_+(t)\,e^{-j2\pi f_c t} \quad \Longleftrightarrow \quad \tilde{X}(f) = X_+(f + f_c) = 2u(f + f_c)\,X(f + f_c)$$

Inverting this relation expresses the analytic signal as $x_+(t) = \tilde{x}(t)e^{j2\pi f_c t}$. Writing the low-pass complex envelope in Cartesian and polar forms:

$$\tilde{x}(t) = x_I(t) + j x_Q(t) = a(t)\,e^{j\phi(t)}$$

where $x_I(t)$ and $x_Q(t)$ are real low-pass signals bandlimited to $W$, we recover the real bandpass signal $x(t) = \operatorname{Re}\{\tilde{x}(t)e^{j2\pi f_c t}\}$ in two canonical representations:

1. **Canonical Quadrature (I/Q) Representation:**
   $$x(t) = x_I(t)\cos(2\pi f_c t) - x_Q(t)\sin(2\pi f_c t)$$
   Here $x_I(t) = \operatorname{Re}\{\tilde{x}(t)\}$ is the **in-phase component** and $x_Q(t) = \operatorname{Im}\{\tilde{x}(t)\}$ is the **quadrature component**.
2. **Envelope-and-Phase Representation:**
   $$x(t) = a(t)\cos\!\big(2\pi f_c t + \phi(t)\big)$$
   where the **instantaneous envelope** is $a(t) = |\tilde{x}(t)| = \sqrt{x_I^2(t) + x_Q^2(t)}$ and the **instantaneous phase** is $\phi(t) = \arg\{\tilde{x}(t)\} = \operatorname{atan2}\!\big(x_Q(t), x_I(t)\big)$.

![Figure 1.4](./assets/Figure-1.4.png)
> *Figure 1.4: Spectral progression from a real bandpass signal $X(f)$ (two-sided at $\pm f_c$), to its analytic pre-envelope $X_+(f)$ (one-sided at $+f_c$), and finally down-converted to its complex baseband envelope $\tilde{X}(f)$ centered at $f = 0$.*

#### Energy and Power Preservation Factor ($\frac{1}{2}$)

Because $X_+(f) = 2X(f)$ for $f > 0$ only, applying Parseval's theorem gives a relation used constantly throughout Chapters 2–18:

$$E_{\tilde{x}} = \int_{-\infty}^{\infty} |\tilde{x}(t)|^2\,dt = \int_{-\infty}^{\infty} |x_+(t)|^2\,dt = \int_{0}^{\infty} 4|X(f)|^2\,df = 2 \int_{-\infty}^{\infty} |X(f)|^2\,df = 2 E_x$$

Therefore:

$$E_x = \frac{1}{2} E_{\tilde{x}} = \frac{1}{2}\big(E_{x_I} + E_{x_Q}\big), \qquad P_x = \frac{1}{2} P_{\tilde{x}} = \frac{1}{2}\big(P_{x_I} + P_{x_Q}\big)$$

#### Unified View of All Modulation Schemes via $\tilde{x}(t)$

Every analog and digital passband scheme in this entire syllabus is simply a different choice of the complex envelope $\tilde{x}(t)$!

| Modulation Scheme | Complex Envelope $\tilde{x}(t)$ | $x_I(t)$ | $x_Q(t)$ |
| :--- | :--- | :--- | :--- |
| **DSB-SC** | $A_c\,m(t)$ | $A_c\,m(t)$ | $0$ |
| **Conventional AM** | $A_c\big[1 + k_a m(t)\big]$ | $A_c\big[1 + k_a m(t)\big]$ | $0$ |
| **SSB-SC (USB / LSB)** | $\dfrac{A_c}{2}\big[m(t) \pm j\hat{m}(t)\big]$ | $\dfrac{A_c}{2}m(t)$ | $\pm\dfrac{A_c}{2}\hat{m}(t)$ |
| **Phase Modulation (PM)** | $A_c\,e^{j k_p m(t)}$ | $A_c\cos(k_p m(t))$ | $A_c\sin(k_p m(t))$ |
| **Frequency Modulation (FM)** | $A_c\,\exp\!\left(j 2\pi k_f \int_{-\infty}^t m(\tau)\,d\tau\right)$ | $A_c\cos\phi(t)$ | $A_c\sin\phi(t)$ |
| **M-QAM / QPSK** | $\sum_k (a_k + j b_k)\,p(t - kT_s)$ | $\sum_k a_k p(t-kT_s)$ | $\sum_k b_k p(t-kT_s)$ |

### 1.3.5 Bandpass LTI filtering via equivalent low-pass impulse response $\tilde{h}(t)$

Suppose a real bandpass signal $x(t) = \operatorname{Re}\{\tilde{x}(t)e^{j2\pi f_c t}\}$ passes through a real bandpass LTI channel with impulse response $h(t)$ and transfer function $H(f)$ centered around $\pm f_c$. How do we compute the output $y(t) = x(t) * h(t)$ purely in baseband—without ever touching the high carrier frequency $f_c$?

Define the **complex low-pass equivalent impulse response** $\tilde{h}(t)$ with a factor of $\frac{1}{2}$ so that $h(t) = 2\operatorname{Re}\{\tilde{h}(t)e^{j2\pi f_c t}\}$ (equivalently, $\tilde{H}(f) = u(f + f_c)\,H(f + f_c)$):

1. In the frequency domain, for $f > 0$, the output analytic spectrum is:
   $$Y_+(f) = 2u(f)Y(f) = 2u(f)H(f)X(f) = \big[u(f)H(f)\big]\big[2u(f)X(f)\big] = \tilde{H}(f - f_c)\,X_+(f)$$
2. Shifting down by $f_c$ gives the **baseband equivalent output spectrum**:
   $$\tilde{Y}(f) = Y_+(f + f_c) = \tilde{H}(f)\,\tilde{X}(f)$$
3. Taking the inverse Fourier transform yields the **Complex Baseband Convolution Theorem**:
   $$\tilde{y}(t) = \tilde{x}(t) * \tilde{h}(t)$$
   *(Note: If instead one defines $\tilde{h}(t)$ symmetrically with $h(t) = \operatorname{Re}\{\tilde{h}_{\text{sym}}(t)e^{j2\pi f_c t}\}$, then $\tilde{H}_{\text{sym}}(f) = 2u(f+f_c)H(f+f_c)$ and $\tilde{y}(t) = \frac{1}{2}\tilde{x}(t) * \tilde{h}_{\text{sym}}(t)$. Always check which factor-of-2 convention a textbook uses—Haykin uses $\frac{1}{2}\tilde{x}*\tilde{h}$, while Proakis uses $\tilde{x}*\tilde{h}$ with $h(t) = 2\operatorname{Re}\{\tilde{h}(t)e^{j2\pi f_c t}\}$.)*

![Figure 1.5](./assets/Figure-1.5.png)
> *Figure 1.5: Equivalence between real RF bandpass filtering $y(t) = x(t) * h(t)$ and complex low-pass filtering $\tilde{y}(t) = \tilde{x}(t) * \tilde{h}(t)$, expanded into its real I/Q cross-coupled baseband filter structure.*

Expanding $\tilde{h}(t) = h_I(t) + j h_Q(t)$ shows *why* an asymmetric RF filter causes I/Q crosstalk:

$$y_I(t) = x_I(t)*h_I(t) - x_Q(t)*h_Q(t), \qquad y_Q(t) = x_I(t)*h_Q(t) + x_Q(t)*h_I(t)$$

If the RF filter $H(f)$ is **conjugate-symmetric around $f_c$** (i.e., $H(f_c - \Delta f) = H^*(f_c + \Delta f)$), then $\tilde{h}(t)$ is purely real ($h_Q(t) = 0$) and the I and Q channels never leak into each other!

#### Worked Example 1.2: Analytic Signal, Complex Envelope, and Power of an SSB Wave

**Problem:** A single-tone message $m(t) = 4\cos(2\pi f_m t)$ with $f_m = 2\text{ kHz}$ modulates a carrier $f_c = 100\text{ kHz}$ to form the Upper Sideband (USB) signal:
$$s(t) = m(t)\cos(2\pi f_c t) - \hat{m}(t)\sin(2\pi f_c t)$$
(a) Find $\hat{m}(t)$ and simplify $s(t)$. (b) Determine its analytic signal $s_+(t)$ and complex envelope $\tilde{s}(t)$ referenced to $f_c$. (c) Verify the power relation $P_s = \frac{1}{2}P_{\tilde{s}}$.

**Solution:**
1. **Hilbert transform and simplification:**
   Since $\mathcal{H}\{\cos(2\pi f_m t)\} = \sin(2\pi f_m t)$, we have $\hat{m}(t) = 4\sin(2\pi f_m t)$. Substituting into $s(t)$:
   $$s(t) = 4\cos(2\pi f_m t)\cos(2\pi f_c t) - 4\sin(2\pi f_m t)\sin(2\pi f_c t) = 4\cos\!\big(2\pi(f_c + f_m)t\big) = 4\cos\!\big(2\pi \cdot 102\text{ kHz} \cdot t\big)$$
   Indeed, only the upper sideband at $102\text{ kHz}$ survives!
2. **Analytic signal and complex envelope:**
   The Hilbert transform of $4\cos(2\pi(f_c+f_m)t)$ is $4\sin(2\pi(f_c+f_m)t)$. Thus:
   $$s_+(t) = s(t) + j\hat{s}(t) = 4e^{j2\pi(f_c + f_m)t}$$
   Multiplying by $e^{-j2\pi f_c t}$ gives the complex envelope:
   $$\tilde{s}(t) = s_+(t)e^{-j2\pi f_c t} = 4e^{j2\pi f_m t} = 4\cos(2\pi f_m t) + j\,4\sin(2\pi f_m t)$$
   Comparing with $\tilde{s}(t) = s_I(t) + j s_Q(t)$ immediately identifies $s_I(t) = m(t) = 4\cos(2\pi f_m t)$ and $s_Q(t) = \hat{m}(t) = 4\sin(2\pi f_m t)$.
3. **Power verification:**
   For the real passband sinusoid $s(t) = 4\cos(2\pi \cdot 102\text{ kHz}\cdot t)$, the average power is $P_s = \frac{4^2}{2} = 8\text{ W}$. For the complex envelope, $|\tilde{s}(t)|^2 = |4e^{j2\pi f_m t}|^2 = 16$, so $P_{\tilde{s}} = 16\text{ W}$. Indeed:
   $$P_s = \frac{1}{2}P_{\tilde{s}} = \frac{1}{2}(16) = 8\text{ W} \quad \checkmark$$

---

## Chapter 1 Summary & Key Formulas

| Concept | Key Formula / Criterion | Core Engineering Insight |
| :--- | :--- | :--- |
| **Antenna Scaling** | $L \sim \dfrac{\lambda}{4} = \dfrac{c}{4f_c}$ | Modulation shrinks km-scale baseband antennas down to centimeters. |
| **LTI Spectral Filtering** | $\Psi_y(f) = |H(f)|^2\Psi_x(f)$, $\;S_y(f) = |H(f)|^2 S_x(f)$ | Output ESD/PSD depends *only* on $|H(f)|^2$, never on phase $\angle H(f)$. |
| **Distortionless Channel** | $|H(f)| = K$, $\;\theta(f) = -2\pi f t_d$ | Flat gain + linear phase preserves exact time-domain waveshape. |
| **Phase vs. Group Delay** | $t_p(f) = -\dfrac{\theta(f)}{2\pi f}$, $\;t_g(f) = -\dfrac{1}{2\pi}\dfrac{d\theta(f)}{df}$ | Carrier travels at $t_p(f_c)$; information envelope travels at $t_g(f_c)$. |
| **Hilbert Transform** | $\hat{x}(t) = x(t) * \dfrac{1}{\pi t} \leftrightarrow -j\operatorname{sgn}(f)X(f)$ | Ideal $-90^\circ$ all-pass phase shifter; $x(t) \perp \hat{x}(t)$ and $\mathcal{H}^2\{x\} = -x$. |
| **Bedrosian's Theorem** | $\mathcal{H}\{x_L(t)x_H(t)\} = x_L(t)\mathcal{H}\{x_H(t)\}$ | Holds whenever low-pass and high-pass spectra are disjoint ($W < f_c$). |
| **Analytic Signal** | $x_+(t) = x(t) + j\hat{x}(t) \leftrightarrow 2u(f)X(f)$ | Strips all negative frequencies; $x(t) = \operatorname{Re}\{x_+(t)\}$. |
| **Complex Envelope & I/Q** | $x(t) = \operatorname{Re}\{\tilde{x}(t)e^{j2\pi f_c t}\} = x_I\cos\omega_c t - x_Q\sin\omega_c t$ | Represents any RF signal as baseband $\tilde{x}(t)$ with $P_x = \frac{1}{2}P_{\tilde{x}}$. |
| **Baseband Filtering** | $\tilde{y}(t) = \tilde{x}(t) * \tilde{h}(t)$ (with $h = 2\operatorname{Re}\{\tilde{h}e^{j2\pi f_c t}\}$) | Simulates & analyzes RF bandpass filters purely at baseband; asymmetric $H(f)$ causes I/Q crosstalk. |

---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Amplitude-Modulation-DSB-AM-SSB-VSB|Next →]] | [[CHEATSHEET|Cheat Sheet]]
