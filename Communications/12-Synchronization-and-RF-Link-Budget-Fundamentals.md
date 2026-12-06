---
subject: "Communications"
topic: 12
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[11-Digital-Passband-Modulation-Coherent-and-Non-Coherent|← Previous]] | [[13-Information-Theory-Entropy-and-Source-Coding|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 12. Carrier Recovery, Symbol Timing Synchronization, and RF Link Budgets

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Synchronization and RF Link Budgets))
    Carrier Synchronization
      Phase Error Loss cos^2 phi and QPSK Crosstalk
      Squaring Loop and M-th Power Loop
      Costas Loop and 180 deg Ambiguity
      Decision-Directed Tracking and Loop BW
    Symbol Timing and Frame Sync
      Timing Offset ISI and SNR Degradation
      Early-Late Gate Gardner and Mueller-Muller
      Frame Sync and Barker Sequences
    RF Link Budget Fundamentals
      dB dBm dBW dBi and EIRP
      Friis Free-Space Formula and FSPL
      T_sys G/T and C/N_0 to E_b/N_0 Conversion
      End-to-End Link Margin Design
```

---

## 12.1 Carrier Phase and Frequency Synchronization

In Chapter 11 we assumed the coherent receiver magically knew the *exact* carrier frequency $f_c$, the *exact* carrier phase $\theta$, the *exact* symbol boundary $t = kT_s$, and the *exact* start of each data packet! In real wireless and satellite receivers, local crystal oscillators drift (by parts-per-million), mobile motion adds Doppler shifts, and propagation delay introduces an unknown carrier phase and symbol offset. **Synchronization** recovers all three clocks directly from the noisy received waveform—and **RF Link Budgets** calculate whether enough signal power survives the journey to close the link reliably!

### 12.1.1 Impact of carrier phase error $\phi$ ($\cos^2\phi$ SNR loss in BPSK; I/Q crosstalk in QPSK)

Suppose a coherent receiver's local oscillator has a static phase error $\phi$ relative to the received carrier:

1. **BPSK Degradation:** Multiplying $s(t) = \pm A\cos(2\pi f_c t)$ by $\cos(2\pi f_c t + \phi)$ scales the baseband matched-filter output amplitude by **$\cos\phi$** (exactly as in DSB-SC, §2.1.3!), while the AWGN variance remains $N_0/2$! Therefore, the effective bit energy drops by $\cos^2\phi$:
   $$P_{b,\text{BPSK}}(\phi) = Q\!\left(\sqrt{\frac{2E_b}{N_0}\cos^2\phi}\right)$$
   * At $\phi = 10^\circ$: $\cos^2(10^\circ) = 0.970 \implies$ only **$0.13\text{ dB}$ loss** (negligible!).
   * At $\phi = 30^\circ$: $\cos^2(30^\circ) = 0.75 \implies$ **$1.25\text{ dB}$ loss**.
   * At $\phi = 90^\circ$: total signal blackout ($P_b = 0.5$)!
2. **QPSK / $M$-QAM Degradation (Much More Severe!):** Look at what a phase error $\phi$ does to a 2D QPSK constellation $(\pm\sqrt{E_b}, \pm\sqrt{E_b})$—it **rotates the entire constellation by angle $\phi$**, introducing **I/Q crosstalk**!
   $$r_I = a_I\sqrt{E_b}\cos\phi - a_Q\sqrt{E_b}\sin\phi + n_I$$
   Half the time ($a_I$ and $a_Q$ have opposite signs), crosstalk *helps* ($\cos\phi + \sin\phi$); the other half of the time, crosstalk **subtracts** from the desired signal ($\cos\phi - \sin\phi$), dominating the average BER:
   $$P_{b,\text{QPSK}}(\phi) = \frac{1}{2}Q\!\left(\sqrt{\frac{2E_b}{N_0}}(\cos\phi + \sin\phi)\right) + \frac{1}{2}Q\!\left(\sqrt{\frac{2E_b}{N_0}}(\cos\phi - \sin\phi)\right)$$
   At $\phi = 10^\circ$, $(\cos 10^\circ - \sin 10^\circ)^2 = 0.658 \implies$ **$1.82\text{ dB}$ loss** (more than $10\times$ worse than BPSK's $0.13\text{ dB}$)! For $64\text{-QAM}$, even a $2^\circ$ phase error severely closes the outer constellation corners!

### 12.1.2 Pilot-aided vs. blind carrier recovery: Squaring Loop and $M$-th Power Loop

Why can't we simply lock an ordinary PLL directly onto a received BPSK or DSB-SC signal $s(t) = a(t)\cos(2\pi f_c t + \theta)$? Because the random data $a(t) \in \{+1, -1\}$ flips the carrier phase by $180^\circ$ every bit, making the **average carrier line at $f_c$ identically ZERO**!

Two solutions exist:
* **Pilot-Aided Carrier Recovery:** Insert a weak unmodulated **pilot tone** (like the $19\text{ kHz}$ FM stereo pilot in §4.1.2, or pilot subcarriers in Wi-Fi/LTE OFDM!) alongside the data. Clean and ambiguity-free, *but* sacrifices a small fraction of transmit power and bandwidth to the pilot.
* **Blind (Non-Data-Aided) Carrier Recovery — Squaring Loop & $M$-th Power Loop:** Destroy the random data modulation via a **memoryless nonlinearity** to regenerate a pure discrete carrier harmonic!
  - **Squaring Loop (for BPSK / DSB-SC):** Square the received waveform! Since $a^2(t) = (\pm 1)^2 \equiv +1$:
    $$\big[a(t)\cos(2\pi f_c t + \theta)\big]^2 = \frac{1}{2} + \frac{1}{2}\cos\!\big(4\pi f_c t + 2\theta\big)$$
    **Boom!** The random data $a(t)$ vanished completely, leaving a rock-solid discrete spectral line at **$2f_c$**! A narrowband BPF at $2f_c$ + PLL locks onto $2f_c$ (phase $2\theta$), and a digital **$\div 2$ frequency divider** outputs the clean recovered carrier $\cos(2\pi f_c t + \theta)$!
  - **$M$-th Power Loop (for $M$-PSK):** Raising an $M$-PSK wave $\cos\big(2\pi f_c t + \theta + \frac{2\pi i}{M}\big)$ to the $M$-th power multiplies the data phase $\frac{2\pi i}{M}$ by $M$ to get $2\pi i \equiv 0 \pmod{2\pi}$—wiping out all $M$-PSK data modulation and creating a pure spectral line at **$M f_c$**! Lock a PLL to $M f_c$ and divide by $M$! (For QPSK, $M = 4$: 4th-power loop!)
  - **Noise Penalty (Squaring Loss):** Raising signal + noise to the $M$-th power creates noise $\times$ noise cross-terms that increase phase jitter at low SNR.

### 12.1.3 Costas Loop for suppressed-carrier BPSK/QPSK and $180^\circ$ phase ambiguity resolution (differential encoding / preambles)

The **Costas Loop** (John P. Costas, 1956) achieves the *exact same* mathematical performance as a Squaring Loop **entirely at baseband**—requiring NO high-frequency squarer and NO $2f_c$ RF bandpass filter, while simultaneously outputting the demodulated message!

```mermaid
flowchart LR
    IN["s(t) = m(t) cos(ω_c t + θ)"] --> MI["In-Phase Mixer (×)"]
    IN --> MQ["Quadrature Mixer (×)"]
    VCO["VCO: cos(ω_c t + θ̂)"] --> MI
    VCO --> PS["-90° Shifter: sin(ω_c t + θ̂)"] --> MQ
    MI --> LI["LPF (I-Arm)"] -->|"y_I = (1/2)m(t) cos φ"| OUT["Demodulated Data Out"]
    MQ --> LQ["LPF (Q-Arm)"] -->|"y_Q = -(1/2)m(t) sin φ"| PMUL(("Phase Error ×"))
    LI --> PMUL
    PMUL -->|"e(t) = -(1/8)m²(t) sin(2φ)"| LF["Loop Filter"] --> VCO
```

![Figure 12.1](./assets/Figure-12.1.png)
> *Figure 12.1: Costas Loop carrier recovery circuit for DSB-SC and BPSK showing I/Q baseband arms, baseband product phase detector generating $\sin(2\phi)$ error, and its $180^\circ$-periodic S-curve with two stable lock points ($\phi = 0, \pi$).*

**Exact Algebraic Proof of Costas Loop Operation:**
Let $\phi = \theta - \hat{\theta}$ be the carrier phase error between the incoming signal $m(t)\cos(\omega_c t + \theta)$ and the VCO:
1. **I-arm** (multiply by $\cos(\omega_c t + \hat{\theta})$ and LPF): $y_I(t) = \dfrac{1}{2}m(t)\cos\phi$.
2. **Q-arm** (multiply by $-\sin(\omega_c t + \hat{\theta})$ and LPF): $y_Q(t) = \dfrac{1}{2}m(t)\sin\phi$.
3. **Multiply I-arm and Q-arm together:**
   $$e(t) = y_I(t)\,y_Q(t) = \frac{1}{4}m^2(t)\sin\phi\cos\phi = \frac{1}{8}\,m^2(t)\sin(2\phi)$$
   Because $m^2(t) \ge 0$ is strictly **positive** (for BPSK, $m^2(t) = (+1)^2 = (-1)^2 = +1$!), the sign of $e(t)$ depends *solely* on $\sin(2\phi) \approx 2\phi$—driving the VCO smoothly to lock at $\phi = 0$!

#### The $180^\circ$ (and $90^\circ$) Phase Ambiguity Problem!

Look carefully at the error signal $\sin(2\phi)$: it has **TWO identical stable lock points** in $[0, 2\pi)$: **$\phi = 0$** AND **$\phi = \pi$ ($180^\circ$)**! (Equivalently, in a Squaring Loop, dividing $2\theta$ by $2$ yields $\theta$ OR $\theta + \pi$!)
* If the Costas Loop locks at $\phi = 180^\circ$, **every single decoded BPSK bit is inverted** (`1` $\leftrightarrow$ `0`)!
* Similarly, a 4th-power / QPSK Costas loop suffers a **$90^\circ$ four-fold phase ambiguity** ($\phi \in \{0^\circ, 90^\circ, 180^\circ, 270^\circ\}$)!

**Two Standard Engineering Fixes:**
1. **Unique Preamble / Training Word:** Transmit a known synchronization header at the start of every frame; if the receiver correlates it to $-1$ instead of $+1$, it simply flips the sign of all following bits!
2. **Differential Encoding with Coherent Detection (DE-BPSK):** Encode data into bit *transitions* ($d_k = b_k \oplus d_{k-1}$) before BPSK, demodulate coherently with a Costas loop, and compute $\hat{b}_k = \hat{d}_k \oplus \hat{d}_{k-1}$! Inverting all $\hat{d}_k$ leaves every XOR transition unchanged—completely immune to $180^\circ$ ambiguity! (Cost: single channel errors double $P_b \approx 2Q(\sqrt{2E_b/N_0})$, only $\approx 0.3\text{ dB}$ SNR penalty!)

### 12.1.4 Decision-Directed carrier phase estimation and PLL loop bandwidth trade-off

At moderate-to-high SNR, instead of multiplying $y_Q$ by noisy $y_I$ (Costas loop), a **Decision-Directed (DD) Carrier Loop** slices $y_I$ first to obtain the clean decided symbol $\hat{a}_k \in \{+1, -1\}$, and computes $e_k = \hat{a}_k y_Q[k] \approx \frac{1}{2}\sin\phi$ (for QPSK/QAM: $e_k = \operatorname{Im}\{y_k \hat{a}_k^*\}$)—avoiding noise $\times$ noise squaring loss!

**Fundamental PLL Loop Bandwidth ($B_L$) Trade-Off:**
* **Narrow $B_L$:** Averages AWGN over many symbols $\implies$ tiny **phase jitter variance** $\sigma_\phi^2 \approx \dfrac{1}{\text{SNR}_{\text{loop}}} = \dfrac{N_0 B_L}{P_c}$ (clean tracking!).
* **Wide $B_L$:** Fast **acquisition (pull-in) time** and tracks rapid oscillator phase noise / mobile Doppler frequency ramps!
* Typical design: $B_L \approx 0.001 R_s$ to $0.05 R_s$ (often switching from a wide acquisition bandwidth to a narrow tracking bandwidth once locked).

---

## 12.2 Symbol Timing and Frame Synchronization

Even with a *perfect* carrier phase ($\phi = 0$), the receiver still doesn't know **when** each symbol starts and ends! Sampling the matched filter at $t = kT_s + \tau$ instead of the exact peak $t = kT_s$ causes two simultaneous hits:

### 12.2.1 Impact of symbol-timing offset $\tau$ on matched-filter output and ISI

1. **Signal Amplitude Loss:** For a rectangular NRZ pulse (triangular matched-filter output), a timing offset $|\tau|$ drops the peak sample linearly by $\left(1 - \dfrac{|\tau|}{T_s}\right)$ (e.g., a $10\%$ timing error loses $10\%$ voltage $= 0.92\text{ dB}$ SNR!).
2. **Self-Induced ISI:** Worse still, sampling away from the exact Nyquist zero crossings injects **ISI** from neighboring symbols—opening the door to an error floor on bandlimited pulses! (For rectangular pulses, neighboring symbols leak in with weight $|\tau|/T_s$, turning a $10\%$ offset into a worst-case $20\%$ eye closure = **$1.94\text{ dB}$ loss**!)

### 12.2.2 Early-Late Gate synchronizer, Gardner timing error detector, and Mueller-Müller algorithm

How does a digital receiver automatically nudge its sampling clock right onto the exact peak of the matched filter? By exploiting the **even symmetry** of the matched-filter autocorrelation pulse $R_s(t - T_s)$ around its peak!

1. **Early–Late Gate (ELG) Synchronizer:** Samples the matched filter at three points per symbol:
   * **Early sample** at $t = kT_s - \delta$ (amplitude $|y_E|$)
   * **On-time (Prompt) sample** at $t = kT_s$ (used for data decision!)
   * **Late sample** at $t = kT_s + \delta$ (amplitude $|y_L|$, typically $\delta = T_s/4$ to $T_s/2$)
   Forms the timing error signal:
   $$e_{\text{ELG}}[k] = |y_L|^2 - |y_E|^2 \quad (\text{or } |y_L| - |y_E|)$$
   * If clock is **exact** ($\tau = 0$): by symmetry $|y_E| = |y_L| \implies e = 0$!
   * If clock is **early** ($\tau < 0$): $|y_L| > |y_E| \implies e > 0$ (nudge clock later!).
   * If clock is **late** ($\tau > 0$): $|y_E| > |y_L| \implies e < 0$ (nudge clock earlier!).

![Figure 12.2](./assets/Figure-12.2.png)
> *Figure 12.2: Principle of the Early–Late Gate timing synchronizer on a symmetric matched-filter peak—showing equal early/late magnitudes at zero offset ($\tau = 0$) and nonzero error difference $|y_L| - |y_E|$ whenever the sampling instant drifts early or late.*

2. **Gardner Timing Error Detector (Modern DSP Standard, 2 Samples/Symbol):** Needs only **2 samples per symbol** (on-time samples $y[k-1], y[k]$ plus the midpoint sample $y[k - \frac{1}{2}]$) and is **100% blind (non-data-aided) and carrier-phase invariant**—so timing locks *before* carrier recovery!
   $$e_{\text{Gardner}}[k] = \operatorname{Re}\Big\{y^*\!\left(k - \tfrac{1}{2}\right)\Big(y[k] - y[k - 1]\Big)\Big\}$$
   *Intuition:* When a data transition occurs ($y[k] \ne y[k-1]$), the exact zero crossing should sit right at the midpoint $k - \frac{1}{2}$! If $y(k-\frac{1}{2}) \ne 0$, its sign times the transition slope $(y[k] - y[k-1])$ immediately reveals whether the clock is early or late!
3. **Mueller–Müller (M&M) Algorithm (1 Sample/Symbol, Baud-Rate):** Works at just **1 sample per symbol** (minimizing ADC speed in ultra-high-rate optical/wireline links!) using decided symbols $\hat{a}_k$:
   $$e_{\text{MM}}[k] = \operatorname{Re}\Big\{\hat{a}_{k-1}\,y[k] - \hat{a}_k\,y[k - 1]\Big\}$$
   Because it relies on $\hat{a}_k$, M&M is **decision-directed** (works best after carrier lock and at high SNR).

### 12.2.3 Frame synchronization using Barker sequences and unique correlation words

Once bits are recovered cleanly, the receiver still sees an endless ribbon of `011010010110...`—where does Packet #1 start?! **Frame Synchronization** prepends a special known bit pattern (**Sync Word / Preamble**) to every frame; the receiver slides a digital correlator across the incoming stream and declares "Frame Start!" when the correlation exceeds a sharp threshold!

**What makes a great Sync Word?** Its aperiodic autocorrelation $R[k] = \sum_i c_i c_{i+k}$ ($c_i \in \{+1, -1\}$) must have a **huge peak ($N$) at zero lag ($k = 0$)** and **tiny sidelobes ($\le 1$) at every nonzero lag ($k \ne 0$)** so a slight misalignment never triggers a false frame lock!

**Barker Sequences** are the mathematically optimal finite binary sequences satisfying the strictest possible sidelobe bound $|R[k]| \le 1$ for all $k \ne 0$! Only nine lengths are known (max length $N = 13$):
* Length 7: `+1 +1 +1 -1 -1 +1 -1`
* Length 11 (used in **IEEE 802.11b Wi-Fi**!): `+1 +1 +1 -1 -1 -1 +1 -1 -1 +1 -1` (peak $11$, max sidelobe $1 \implies 20.8\text{ dB}$ peak-to-sidelobe ratio!)
* Length 13: `+1 +1 +1 +1 +1 -1 -1 +1 +1 -1 +1 -1 +1` (peak $13$, max sidelobe $1 \implies 22.3\text{ dB}$!)

![Figure 12.3](./assets/Figure-12.3.png)
> *Figure 12.3: Aperiodic autocorrelation of the 11-bit Barker sequence used in IEEE 802.11b Wi-Fi demonstrating its sharp zero-lag peak ($R[0] = 11$) and ultra-low sidelobes ($|R[k]| \le 1$ for all $k \ne 0$).*

---

## 12.3 RF Link Budget Fundamentals

Whether you are designing a $2.4\text{ GHz}$ Wi-Fi router across a house, a $28\text{ GHz}$ 5G base station, or a $36{,}000\text{ km}$ GEO satellite link (Chapter 20), every physical wireless link must pass one unforgiving accounting test: **the RF Link Budget**—tracking every dB of gain and loss from the transmitter power amplifier all the way to the receiver's $E_b/N_0$!

### 12.3.1 Decibel units ($\text{dB}, \text{dBm}, \text{dBW}, \text{dBi}$), Effective Isotropic Radiated Power (EIRP), and antenna gain

Decibels convert messy multiplications of $10^{-16}$ and $10^{+6}$ into simple **addition and subtraction**:

* **Power Ratio (dB):** $G_{\text{dB}} = 10\log_{10}(P_2 / P_1)$ (remember: $+3\text{ dB} = 2\times$, $+10\text{ dB} = 10\times$, $-3\text{ dB} = 0.5\times$!).
* **Absolute Power ($\text{dBW}$ and $\text{dBm}$):**
  $$P_{\text{dBW}} = 10\log_{10}\!\left(\frac{P}{1\text{ W}}\right), \qquad P_{\text{dBm}} = 10\log_{10}\!\left(\frac{P}{1\text{ mW}}\right) = P_{\text{dBW}} + 30$$
  *(Quick check: $1\text{ W} = 0\text{ dBW} = +30\text{ dBm}$; $100\text{ mW} = +20\text{ dBm}$; $1\text{ mW} = 0\text{ dBm}$.)*
* **Antenna Gain ($\text{dBi}$):** An ideal **isotropic radiator** sprays power equally in all $4\pi$ steradians ($G = 1 = 0\text{ dBi}$). A directional antenna (like a parabolic dish of physical aperture area $A$ and aperture efficiency $\eta_a \approx 0.55\text{–}0.70$) focuses energy into a narrow beam with peak gain:
  $$G = \frac{4\pi A_e}{\lambda^2} = \eta_a\left(\frac{\pi D}{\lambda}\right)^2, \qquad G_{\text{dBi}} = 10\log_{10}(G)$$
  where $A_e = \eta_a A$ is the **effective aperture** and $D$ is the dish diameter! *(Notice: at higher frequency / smaller $\lambda$, the SAME dish diameter $D$ yields quadratically higher gain $G \propto f^2$!)*
* **Effective Isotropic Radiated Power (EIRP):** The power an isotropic antenna would need to radiate to produce the *same* peak power density in the main beam direction as our real transmitter + feeder cable (loss $L_t$) + directional antenna ($G_t$):
  $$\text{EIRP} = \frac{P_t G_t}{L_t} \quad \Longleftrightarrow \quad \text{EIRP}_{\text{dBW}} = P_{t,\text{dBW}} + G_{t,\text{dBi}} - L_{t,\text{dB}}$$

### 12.3.2 Friis Free-Space Transmission Formula and Free-Space Path Loss (FSPL)

An antenna radiating $\text{EIRP}$ watts into free space creates a spherical power flux density at distance $d$ equal to $\mathcal{S} = \dfrac{\text{EIRP}}{4\pi d^2}$ ($\text{W/m}^2$). A receiving antenna of effective aperture $A_{er} = \dfrac{G_r \lambda^2}{4\pi}$ intercepts received power $P_r = \mathcal{S} \cdot A_{er}$, yielding the iconic **Friis Free-Space Transmission Equation** (assuming zero feeder losses):

$$P_r = P_t G_t G_r \left(\frac{\lambda}{4\pi d}\right)^2$$

Define the dimensionless **Free-Space Path Loss (FSPL)** as the reciprocal spreading factor:

$$\text{FSPL} = \left(\frac{4\pi d}{\lambda}\right)^2 = \left(\frac{4\pi d f}{c}\right)^2$$

In decibels (with $d$ in km and $f$ in MHz, or $f$ in GHz—memorize the constant **$92.45\text{ dB}$**!):

$$\text{FSPL}_{\text{dB}} = 20\log_{10}\!\left(\frac{4\pi d f}{c}\right) = \mathbf{32.45 + 20\log_{10}(d_{\text{km}}) + 20\log_{10}(f_{\text{MHz}})}$$

$$= \mathbf{92.45 + 20\log_{10}(d_{\text{km}}) + 20\log_{10}(f_{\text{GHz}})}$$

> [!warning] Don't Fall for the "Higher Frequency Always Has More Path Loss" Myth!
> Yes, for **fixed antenna gains** ($G_t, G_r$ constant, e.g. isotropic/dipole antennas), $\text{FSPL} \propto f^2$ increases by $6\text{ dB}$ every time you double frequency (because a fixed-gain receive antenna has smaller physical capture area $A_{er} \propto \lambda^2$!). **However**, for **fixed physical dish diameters** ($A_{et}, A_{er}$ constant), substituting $G_t, G_r \propto 1/\lambda^2$ into Friis's formula gives $P_r = P_t \frac{A_{et} A_{er}}{\lambda^2 d^2} \propto f^2$—so received power actually **INCREASES** with frequency in free space (until atmospheric rain absorption intervenes above $10\text{ GHz}$)!

### 12.3.3 Receiver noise figure, system noise temperature $T_{\text{sys}}$, figure of merit $G/T$, and $C/N_0 \leftrightarrow E_b/N_0$ conversion

To find the received Carrier-to-Noise Ratio, combine the **antenna sky/ground noise temperature** $T_A$ with the receiver's own cascaded equivalent noise temperature $T_e = (F_{\text{rx}} - 1)T_0$ (§6.3.3) to get the **System Noise Temperature**:

$$T_{\text{sys}} = T_A + T_e = T_A + (F_{\text{rx}} - 1)T_0 \qquad (\text{with feeder loss } L_r \text{ before LNA: } T_{\text{sys}} = \frac{T_A}{L_r} + \frac{L_r - 1}{L_r}T_0 + T_e)$$

Then the one-sided thermal noise PSD at the receiver input is $N_0 = k T_{\text{sys}}$ (where $k = 1.38 \times 10^{-23}\text{ J/K} \implies 10\log_{10} k = \mathbf{-228.6\text{ dBW/(K}\cdot\text{Hz)}}$)!

Dividing received carrier power $C = P_r$ by $N_0 = k T_{\text{sys}}$ yields the fundamental **Carrier-to-Noise-Density Ratio ($C/N_0$, in $\text{Hz}$ or $\text{dB-Hz}$)**:

$$\frac{C}{N_0} = \frac{\text{EIRP} \cdot (G_r / T_{\text{sys}})}{\text{FSPL} \cdot L_{\text{misc}} \cdot k}$$

In decibels, this is the **Universal RF & Satellite Link Equation**:

$$\left(\frac{C}{N_0}\right)_{\text{dB-Hz}} = \text{EIRP}_{\text{dBW}} - \text{FSPL}_{\text{dB}} - L_{\text{misc, dB}} + \left(\frac{G_r}{T_{\text{sys}}}\right)_{\text{dB/K}} + 228.6$$

Look at that clean separation of engineering responsibility:
* **Transmitter quality** is encapsulated in one number: **$\text{EIRP}$**.
* **Channel propagation** is encapsulated in: **$\text{FSPL} + L_{\text{misc}}$** (atmospheric, rain, pointing, polarization, fading losses).
* **Receiver quality** is encapsulated in one figure of merit: **$G/T$** ($\text{dB/K}$)!

#### Converting Between $C/N_0$, $C/N$ (SNR), and $E_b/N_0$ (GATE Mandatory!)

Since received carrier power $C = E_b R_b$ (energy per bit $\times$ bits per second) and noise in bandwidth $B$ is $N = N_0 B$:

$$\frac{C}{N_0} = \left(\frac{E_b}{N_0}\right) R_b \implies \mathbf{\left(\frac{E_b}{N_0}\right)_{\text{dB}} = \left(\frac{C}{N_0}\right)_{\text{dB-Hz}} - 10\log_{10}(R_b)}$$

$$\frac{C}{N} = \text{SNR} = \frac{E_b}{N_0}\cdot\frac{R_b}{B} \implies \left(\frac{E_b}{N_0}\right)_{\text{dB}} = \text{SNR}_{\text{dB}} - 10\log_{10}\!\left(\frac{R_b}{B}\right)$$

### 12.3.4 Complete end-to-end RF link margin calculation with fading and implementation losses

```mermaid
flowchart LR
    TX["Tx Power P_t + Gain G_t - Cable L_t = EIRP"] --> PATH["- FSPL - Rain/Misc Losses L_misc"]
    PATH --> RX["+ Rx Gain G_r - Rx Cable L_r = Received C"]
    RX --> NOISE["- Noise Floor (k T_sys R_b) = Achieved E_b/N_0"]
    NOISE --> MARGIN["- Required E_b/N_0 (for target BER) - Impl. Loss = Link Margin M (dB)"]
```

![Figure 12.4](./assets/Figure-12.4.png)
> *Figure 12.4: Graphical RF link-budget waterfall diagram tracking power level (dBm) from transmitter PA through antenna gain, free-space path loss, receiver gain, thermal noise floor $N_0 R_b$, required $E_b/N_0$, and final positive Link Margin.*

The **Link Margin ($M$, in dB)** is the safety cushion separating actual received $E_b/N_0$ from the minimum required $(E_b/N_0)_{\text{req}}$ (including modem implementation loss $L_{\text{impl}} \approx 1\text{–}2\text{ dB}$ for imperfect sync/quantization):

$$M_{\text{dB}} = \left(\frac{E_b}{N_0}\right)_{\text{achieved, dB}} - \left(\frac{E_b}{N_0}\right)_{\text{req, dB}} - L_{\text{impl, dB}} > 0\text{ dB}$$

A link "closes" reliably iff $M_{\text{dB}} \ge M_{\text{target}}$ (typically $3\text{–}6\text{ dB}$ for satellite links, $10\text{–}20\text{ dB}$ fade margin for terrestrial wireless).

#### Worked Example 12.1: Complete End-to-End Microwave Digital Link Budget

**Problem:** A $6\text{ GHz}$ terrestrial line-of-sight microwave link spans $d = 25\text{ km}$ carrying QPSK data at $R_b = 50\text{ Mbps}$ (target BER $= 10^{-5}$, requiring uncoded $(E_b/N_0)_{\text{req}} = 9.6\text{ dB}$). Parameters:
* Transmitter: $P_t = 2\text{ W}$, transmit waveguide loss $L_t = 1.5\text{ dB}$, dish gain $G_t = 35\text{ dBi}$.
* Channel: Free-space path loss plus atmospheric/rain loss $L_{\text{atm}} = 4.0\text{ dB}$.
* Receiver: Dish gain $G_r = 35\text{ dBi}$, antenna temperature $T_A = 150\text{ K}$, receiver cable loss $L_r = 0\text{ dB}$ (LNA mounted at dish!), receiver Noise Figure $\text{NF} = 3.0\text{ dB}$ ($F = 2.0$), modem implementation loss $L_{\text{impl}} = 1.5\text{ dB}$.
Calculate: (a) $\text{EIRP}$, (b) $\text{FSPL}$, (c) $T_{\text{sys}}$ and $G_r / T_{\text{sys}}$, (d) achieved $C/N_0$ and $E_b/N_0$, and (e) final Link Margin $M_{\text{dB}}$.

**Solution:**
1. **EIRP:** $P_t = 10\log_{10}(2) = +3.01\text{ dBW}$.
   $$\text{EIRP} = 3.01 + 35.0 - 1.5 = \mathbf{+36.51\text{ dBW}}$$
2. **Free-Space Path Loss ($d = 25\text{ km}$, $f = 6\text{ GHz}$):**
   $$\text{FSPL}_{\text{dB}} = 92.45 + 20\log_{10}(25) + 20\log_{10}(6) = 92.45 + 27.96 + 15.56 = \mathbf{135.97\text{ dB}}$$
3. **System Noise Temperature & Receiver $G/T$:**
   * $T_e = (F - 1)T_0 = (2.0 - 1)(290) = 290\text{ K}$.
   * $T_{\text{sys}} = T_A + T_e = 150 + 290 = \mathbf{440\text{ K}} \implies 10\log_{10}(440) = 26.43\text{ dB-K}$.
   * $\dfrac{G_r}{T_{\text{sys}}} = 35.0 - 26.43 = \mathbf{+8.57\text{ dB/K}}$.
4. **Achieved $C/N_0$ and $E_b/N_0$:**
   $$\left(\frac{C}{N_0}\right)_{\text{dB-Hz}} = 36.51 - 135.97 - 4.0 + 8.57 + 228.6 = \mathbf{133.71\text{ dB-Hz}}$$
   With $R_b = 50 \times 10^6\text{ bps} \implies 10\log_{10}(R_b) = 76.99\text{ dB-Hz}$:
   $$\left(\frac{E_b}{N_0}\right)_{\text{achieved}} = 133.71 - 76.99 = \mathbf{56.72\text{ dB}}$$
5. **Link Margin:**
   $$M_{\text{dB}} = 56.72 - 9.6 - 1.5 = \mathbf{+45.62\text{ dB}}$$
   This link has an abundant $45.6\text{ dB}$ fade margin—easily surviving severe tropical multipath fading, or allowing upgrade to $256\text{-QAM}$ for $4\times$ higher data rate!

---

## Chapter 12 Summary & Key Formulas

| Concept | Key Formula | Core Engineering Takeaway |
| :--- | :--- | :--- |
| **Phase Error Loss** | BPSK: $Q(\sqrt{\frac{2E_b}{N_0}\cos^2\phi})$; QPSK: $(\cos\phi \pm \sin\phi)$ | QPSK/QAM are far more sensitive to $\phi$ than BPSK due to I/Q crosstalk. |
| **Blind Carrier Recovery** | Squaring/Costas ($e \propto m^2\sin 2\phi$); $M$-th Power Loop | Regenerates suppressed carrier; $180^\circ$ ($360^\circ/M$) ambiguity resolved via preamble or diff. coding. |
| **Symbol Timing Sync** | ELG: $|y_L|^2 - |y_E|^2$; Gardner: $\operatorname{Re}\{y^*(k-\frac{1}{2})(y[k]-y[k-1])\}$ | Gardner locks blindly at 2 samples/symbol before carrier phase lock! |
| **Frame Sync (Barker)** | $|R[k]| \le 1$ ($k \ne 0$), peak $R[0] = N$ (max $N=13$) | Sharp correlation spike prevents false packet-start detection. |
| **EIRP & Friis FSPL** | $\text{EIRP} = P_t G_t / L_t$; $\;\text{FSPL}_{\text{dB}} = 92.45 + 20\log d_{\text{km}} + 20\log f_{\text{GHz}}$ | Fundamental geometric spreading loss in free space. |
| **Link Equation & $E_b/N_0$** | $(C/N_0) = \text{EIRP} - \text{FSPL} - L + G/T + 228.6$; $\;E_b/N_0 = C/N_0 - 10\log R_b$ | Master accounting law linking hardware power/antennas directly to digital BER! |

---

[[INDEX|← Syllabus]] | [[11-Digital-Passband-Modulation-Coherent-and-Non-Coherent|← Previous]] | [[13-Information-Theory-Entropy-and-Source-Coding|Next →]] | [[CHEATSHEET|Cheat Sheet]]
