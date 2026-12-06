---
subject: "Communications"
topic: 18
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[17-Wireless-Fading-Channels-and-Multipath-Propagation|← Previous]] | [[19-Optical-Fiber-Communications|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 18. Diversity, OFDM, MIMO, and Modern Cellular Systems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

Chapter 17 left us with two severe wireless crises: (1) **deep multipath fades** crush single-antenna Rayleigh error rates from an exponential AWGN waterfall down to a brutal $1/(4\bar{\gamma})$ inverse-linear crawl, costing $>34\text{ dB}$ at $P_b = 10^{-5}$; and (2) **wideband frequency-selective channels** smear high-rate symbols across dozens of symbol periods, making traditional time-domain equalization computationally explosive.

Over the past three decades, wireless engineers turned multipath from an enemy into an astonishing ally through **four pillar architectures** that power Wi-Fi, 4G LTE, and 5G NR today:
1. **Diversity Combining & Space-Time Coding:** Send independent replicas across space, time, or frequency so all copies rarely fade simultaneously.
2. **OFDM (Orthogonal Frequency-Division Multiplexing):** Slice a wideband frequency-selective channel into thousands of flat-fading subcarriers using an IFFT/FFT and a Cyclic Prefix.
3. **MIMO (Multiple-Input Multiple-Output):** Use rich multipath scattering and multiple antennas at both ends to create parallel spatial pipelines through the exact same spectrum.
4. **Cellular Frequency Reuse:** Partition geography into hexagonal cells so a finite block of spectrum serves millions of subscribers simultaneously.

```mermaid
mindmap
  root((18. Diversity, OFDM, MIMO & Cellular))
    18.1 Diversity Combining
      Time / Freq / Space / Polarization
      SC, EGC & MRC SNR Proofs
      Diversity Order L -> gamma^-L
      Alamouti 2x1 STBC
    18.2 OFDM
      N Orthogonal Subcarriers df = 1/T_u
      IFFT / FFT Architecture
      Cyclic Prefix & Circular Convolution
      PAPR, CFO / ICI & SC-FDMA
    18.3 MIMO Systems
      y = Hx + n & SVD Eigen-Channels
      Spatial Multiplexing min(N_t, N_r)
      DMT, Beamforming & Massive MIMO
      Ergodic MIMO Capacity
    18.4 Cellular Systems
      Hex Geometry N = i^2 + ij + j^2
      Reuse Distance D = R*sqrt(3N) & SIR
      Splitting, Sectoring, Handoff, Erlang-B
      1G-3G -> 4G LTE -> 5G NR
```

---

## 18.1 Diversity Combining Techniques

### 18.1.1 Diversity principle: fighting deep fades via $L$ independent fading branches (time, frequency, space, polarization)

Why did Rayleigh fading perform so poorly in Chapter 17? Because if a single path has probability $p \approx \gamma_{\text{th}}/\bar{\gamma}$ of falling into a deep fade (say $p = 10^{-2}$), communication breaks $1\%$ of the time. Now suppose the receiver obtains **$L$ statistically independent replicas** of the same information-bearing signal. For all $L$ branches to fade simultaneously below $\gamma_{\text{th}}$, all $L$ independent events must occur at once:
$$P_{\text{out, } L} = \prod_{\ell=1}^{L} P(\gamma_\ell < \gamma_{\text{th}}) = p^L \approx \left(\frac{\gamma_{\text{th}}}{\bar{\gamma}}\right)^L$$
If $p = 10^{-2}$ on a single branch, just $L = 4$ independent branches crash the outage probability from $10^{-2}$ down to **$10^{-8}$**—without increasing total transmitted power!

How do we create $L$ independent (or weakly correlated) fading branches in nature?

| Diversity Domain | Physical Mechanism | Independence Condition | Classic Application |
| :--- | :--- | :--- | :--- |
| **Space (Antenna) Diversity** | Multiple spatially separated TX or RX antennas | Separation $\Delta d \ge \lambda/2$ (mobile) or $10\lambda$ (elevated BS) | Multi-antenna base stations, MIMO phones |
| **Time Diversity** | Interleaving + channel coding / ARQ retransmission across fades | Separation $\Delta t > T_c$ (coherence time) | GSM, LTE turbo/LDPC + HARQ (fails for static users!) |
| **Frequency Diversity** | Transmit over frequencies separated across band | Separation $\Delta f > B_c$ (coherence bandwidth) | Coded OFDM, FHSS, RAKE receiver in CDMA |
| **Polarization Diversity** | Orthogonal EM polarizations (vertical / horizontal or $\pm 45^\circ$) | Orthogonal electric fields scatter independently ($L = 2$) | Compact dual-polarized base-station panels |
| **Angle / Pattern Diversity** | Directional beams pointing at different scatterer clusters | Non-overlapping beamwidths | mmWave 5G arrays |

### 18.1.2 Selection Combining (SC), Equal-Gain Combining (EGC), and Maximal-Ratio Combining (MRC) SNR derivations

Consider a **Single-Input Multiple-Output (SIMO)** receiver with $L$ independent Rayleigh-fading branches receiving the flat-faded signal:
$$r_\ell = h_\ell s + n_\ell, \qquad \ell = 1, 2, \dots, L$$
where $h_\ell = \alpha_\ell e^{j\theta_\ell}$ are i.i.d. complex Gaussian $\mathcal{CN}(0, \Omega)$ with identical per-branch average SNR $\bar{\gamma}$, and $n_\ell \sim \mathcal{CN}(0, N_0)$ are independent AWGN noise samples. A linear combiner forms the weighted sum $y = \sum_{\ell=1}^L w_\ell r_\ell$. Three classic combining strategies govern the complexity-vs.-performance trade-off:

#### 1. Selection Combining (SC)
The receiver monitors all $L$ branches and simply **selects the single branch with the highest instantaneous SNR**:
$$\gamma_{\text{SC}} = \max(\gamma_1, \gamma_2, \dots, \gamma_L)$$
- **Outage CDF:** Since branches are independent and each $\gamma_\ell$ is exponential with mean $\bar{\gamma}$:
  $$F_{\gamma_{\text{SC}}}(\gamma) = P\big(\max_\ell \gamma_\ell \le \gamma\big) = \prod_{\ell=1}^L P(\gamma_\ell \le \gamma) = \left(1 - e^{-\gamma/\bar{\gamma}}\right)^L$$
- **Average Output SNR:** Integrating $\mathbb{E}[\gamma_{\text{SC}}] = \int_0^\infty [1 - F_{\gamma_{\text{SC}}}(\gamma)]\,d\gamma$ yields the harmonic sum:
  $$\bar{\gamma}_{\text{SC}} = \bar{\gamma} \sum_{k=1}^{L} \frac{1}{k}$$
  - For $L = 2$: $\bar{\gamma}_{\text{SC}} = 1.5\,\bar{\gamma}$ ($+1.76\text{ dB}$).
  - For $L = 4$: $\bar{\gamma}_{\text{SC}} = 2.083\,\bar{\gamma}$ ($+3.19\text{ dB}$).
- **Advantage:** Only one RF receiver chain is needed (or simple switching); requires no co-phasing. **Drawback:** Throws away all energy arriving on the other $L - 1$ branches.

#### 2. Maximal-Ratio Combining (MRC) — Optimal Linear Combiner
Every branch is first **co-phased** (canceling $\theta_\ell$) and then weighted proportionally to its channel amplitude $\alpha_\ell$ (so noisy faded branches are attenuated while strong branches dominate).

Let us **prove** the optimal weights $\mathbf{w} = [w_1, \dots, w_L]^T$ using the **Cauchy-Schwarz inequality**. With combined signal $\sum_{\ell=1}^L w_\ell h_\ell s$ and noise variance $N_0 \sum_{\ell=1}^L |w_\ell|^2$, the combined output SNR is:
$$\gamma_{\text{out}} = \frac{E_s}{N_0} \cdot \frac{\left|\sum_{\ell=1}^L w_\ell h_\ell\right|^2}{\sum_{\ell=1}^L |w_\ell|^2} \le \frac{E_s}{N_0} \cdot \frac{\left(\sum_{\ell=1}^L |w_\ell|^2\right)\left(\sum_{\ell=1}^L |h_\ell|^2\right)}{\sum_{\ell=1}^L |w_\ell|^2} = \frac{E_s}{N_0} \sum_{\ell=1}^L |h_\ell|^2 = \sum_{\ell=1}^L \gamma_\ell$$
Equality holds **if and only if** $w_\ell = c\, h_\ell^*$ (the matched-filter weight across space!). Thus:
$$\gamma_{\text{MRC}} = \sum_{\ell=1}^L \gamma_\ell$$
- **Average Output SNR:** By linearity of expectation:
  $$\bar{\gamma}_{\text{MRC}} = L\,\bar{\gamma}$$
  MRC achieves the full **$L$-fold array (power) gain** ($+10\log_{10} L\text{ dB}$) **in addition** to the $L$-th order diversity gain!
- **PDF of $\gamma_{\text{MRC}}$:** Being the sum of $L$ i.i.d. exponential random variables, $\gamma_{\text{MRC}}$ follows an **Erlang / Chi-square ($\chi_{2L}^2$) distribution**:
  $$f_{\gamma_{\text{MRC}}}(\gamma) = \frac{\gamma^{L-1}}{(L-1)!\,\bar{\gamma}^L} e^{-\gamma/\bar{\gamma}} u(\gamma)$$
- **Drawback:** Requires full RF chains and accurate channel amplitude + phase estimation ($h_\ell$) on every branch.

#### 3. Equal-Gain Combining (EGC)
To avoid amplitude estimation while keeping co-phasing, EGC sets unit-magnitude phase-canceling weights $w_\ell = e^{-j\theta_\ell}$:
$$y_{\text{EGC}} = \left(\sum_{\ell=1}^L \alpha_\ell\right) s + \sum_{\ell=1}^L e^{-j\theta_\ell} n_\ell$$
Because the noise powers add to $L N_0$, the combined SNR is:
$$\gamma_{\text{EGC}} = \frac{E_s}{L N_0} \left(\sum_{\ell=1}^L \alpha_\ell\right)^2$$
Using $\mathbb{E}[\alpha_\ell^2] = 2\sigma^2$ and $\mathbb{E}[\alpha_\ell] = \sigma\sqrt{\pi/2}$ for i.i.d. Rayleigh branches:
$$\bar{\gamma}_{\text{EGC}} = \bar{\gamma}\left[1 + (L - 1)\frac{\pi}{4}\right]$$
Look at the asymptotic ratio as $L \to \infty$: $\frac{\bar{\gamma}_{\text{EGC}}}{\bar{\gamma}_{\text{MRC}}} \to \frac{\pi}{4} \approx 0.7854$, which is only **$-1.05\text{ dB}$ worse than optimal MRC**—making EGC an attractive low-complexity compromise!

| Combiner | Weight $w_\ell$ | Instantaneous SNR $\gamma_{\text{out}}$ | Average SNR $\bar{\gamma}_{\text{out}}$ | Gain vs. $L=1$ (for $L=4$) |
| :--- | :---: | :---: | :---: | :---: |
| **SC** | $1$ for $\arg\max \gamma_\ell$, else $0$ | $\max_\ell \gamma_\ell$ | $\bar{\gamma}\sum_{k=1}^L \frac{1}{k}$ | $2.08\,\bar{\gamma}$ ($+3.19\text{ dB}$) |
| **EGC** | $e^{-j\theta_\ell}$ | $\frac{E_s}{LN_0}\big(\sum \alpha_\ell\big)^2$ | $\bar{\gamma}\big[1 + (L-1)\frac{\pi}{4}\big]$ | $3.36\,\bar{\gamma}$ ($+5.26\text{ dB}$) |
| **MRC** | $h_\ell^* = \alpha_\ell e^{-j\theta_\ell}$ | $\sum_{\ell=1}^L \gamma_\ell$ | $L\,\bar{\gamma}$ | $4.00\,\bar{\gamma}$ ($+6.02\text{ dB}$) |

### 18.1.3 Diversity order $L$ turning BER from $\bar{\gamma}^{-1}$ into $\bar{\gamma}^{-L}$ and Alamouti $2\times 1$ Space-Time Block Coding (STBC)

#### Diversity Order ($d$) and High-SNR BER
Averaging coherent BPSK BER $Q(\sqrt{2\gamma})$ over the $\chi_{2L}^2$ MRC PDF $f_{\gamma_{\text{MRC}}}(\gamma)$ produces the exact closed-form formula:
$$\bar{P}_{b,\text{MRC}} = \left(\frac{1 - \mu}{2}\right)^L \sum_{k=0}^{L-1} \binom{L - 1 + k}{k} \left(\frac{1 + \mu}{2}\right)^k, \qquad \mu = \sqrt{\frac{\bar{\gamma}}{1 + \bar{\gamma}}}$$
At high SNR ($\bar{\gamma} \gg 1$), $\frac{1 - \mu}{2} \approx \frac{1}{4\bar{\gamma}}$ and $\frac{1 + \mu}{2} \approx 1$, simplifying dramatically to:

> [!important] Key Result — Asymptotic BER with $L$-Branch MRC Diversity
> $$\bar{P}_{b,\text{MRC}} \approx \binom{2L - 1}{L} \frac{1}{(4\bar{\gamma})^L}$$
> Formally, the **diversity order (diversity gain)** is the negative asymptotic log-log slope of the BER curve:
> $$d \triangleq -\lim_{\bar{\gamma}\to\infty} \frac{\log \bar{P}_b(\bar{\gamma})}{\log \bar{\gamma}} = L$$

Check the numbers at $\bar{P}_b = 10^{-5}$:
- $L = 1$: $\bar{\gamma} \approx 44\text{ dB}$ ($-10\text{ dB/decade}$ slope).
- $L = 2$: $\bar{\gamma} \approx 24\text{ dB}$ ($-20\text{ dB/decade}$ slope — **saves $20\text{ dB}$!**).
- $L = 4$: $\bar{\gamma} \approx 15\text{ dB}$ ($-40\text{ dB/decade}$ slope — within $\sim 5\text{ dB}$ of AWGN!).

Notably, SC, EGC, and MRC **all achieve the exact same diversity order $d = L$** (identical high-SNR slope); they differ only by a horizontal SNR shift (**array/coding gain**).

![Figure 18.1](./assets/Figure-18.1.png)
> *Figure 18.1: Average BER versus per-branch average SNR $\bar{\gamma}$ for coherent BPSK with $L$-branch Maximal-Ratio Combining ($L = 1, 2, 4, 8$) in Rayleigh fading, showing how increasing diversity order steepens the BER slope ($\propto \bar{\gamma}^{-L}$) toward the non-fading AWGN bound.*

#### Transmit Diversity: Alamouti $2\times 1$ Space-Time Block Code (STBC)
Putting multiple antennas on a macro base station is easy, whereas cramming multiple RF receive chains into a tiny handset or IoT sensor is expensive. Can we get **diversity order $L = 2$** on the downlink using **2 transmit antennas at the base station and only 1 receive antenna at the mobile**—*without* the transmitter even knowing the channel?

In 1998, Siavash Alamouti discovered an astonishingly elegant **rate-1 orthogonal Space-Time Block Code** spanning two symbol periods ($t$ and $t+T_s$) over two transmit antennas ($\text{Tx}_1, \text{Tx}_2$) with flat quasi-static channels $h_1, h_2$:

| Symbol Period | Antenna 1 ($\text{Tx}_1$) | Antenna 2 ($\text{Tx}_2$) |
| :---: | :---: | :---: |
| **Time $t_1$** | $s_1$ | $s_2$ |
| **Time $t_2$** | $-s_2^*$ | $s_1^*$ |

Each antenna transmits half the total power ($E_s/2$) so total radiated power equals that of a single antenna. The single receive antenna observes:
$$r_1 = h_1 s_1 + h_2 s_2 + n_1$$
$$r_2 = -h_1 s_2^* + h_2 s_1^* + n_2$$
Conjugating the second equation gives a clean $2\times 2$ linear matrix system:
$$\begin{bmatrix} r_1 \\ r_2^* \end{bmatrix} = \underbrace{\begin{bmatrix} h_1 & h_2 \\ h_2^* & -h_1^* \end{bmatrix}}_{\mathbf{H}_{\text{eff}}} \begin{bmatrix} s_1 \\ s_2 \end{bmatrix} + \begin{bmatrix} n_1 \\ n_2^* \end{bmatrix}$$
Look at the columns of $\mathbf{H}_{\text{eff}}$: their inner product is $h_1^* h_2 + h_2 (-h_1^*) = 0$—they are **strictly orthogonal**! Multiplying by $\mathbf{H}_{\text{eff}}^H$ completely decouples $s_1$ and $s_2$ with simple linear processing (no joint ML search!):
$$\mathbf{H}_{\text{eff}}^H \begin{bmatrix} r_1 \\ r_2^* \end{bmatrix} = \begin{bmatrix} |h_1|^2 + |h_2|^2 & 0 \\ 0 & |h_1|^2 + |h_2|^2 \end{bmatrix} \begin{bmatrix} s_1 \\ s_2 \end{bmatrix} + \tilde{\mathbf{n}}$$
Thus each symbol sees an effective SNR of:
$$\gamma_{\text{Alamouti}} = \frac{|h_1|^2 + |h_2|^2}{2} \cdot \frac{E_s}{N_0}$$
- **Full diversity order $d = 2$** (identical slope to $1\times 2$ RX MRC!).
- **Rate $= 1$** ($2$ symbols in $2$ time slots, zero bandwidth expansion!).
- **Only $3\text{ dB}$ shift** relative to $1\times 2$ RX MRC because total transmit power is split across 2 TX antennas without TX CSI (no array gain), whereas RX MRC captures double the RF aperture energy.

---

## 18.2 Orthogonal Frequency-Division Multiplexing (OFDM)

### 18.2.1 Converting a frequency-selective wideband channel into $N$ parallel flat-fading orthogonal subcarriers ($\Delta f = 1/T_u$)

Suppose you want to transmit $R_s = 20\text{ Mbaud}$ over a $B = 20\text{ MHz}$ urban channel whose RMS delay spread is $\sigma_\tau = 1\ \mu\text{s}$ ($B_c \approx 200\text{ kHz}$). Because $T_s = 50\text{ ns} \ll \sigma_\tau$, each transmitted symbol smears across $\sim 20\text{–}50$ neighboring symbols! A single-carrier time-domain equalizer would need dozens of adaptive taps updated every millisecond.

**Multicarrier modulation** solves this brilliantly by **divide and conquer**: instead of sending one blazingly fast serial stream of rate $R_s$ over bandwidth $B$, demultiplex the data into **$N$ parallel slow streams**, each with symbol period $T_u = N T_s$ and narrow bandwidth $\Delta f = B / N \ll B_c$. Now each narrow subchannel sees **flat fading** (a single complex scalar multiplier $H_k$)!

Traditional Frequency-Division Multiplexing (FDM) wasted up to $50\%$ of the spectrum on empty **guard bands** between subchannels so bandpass filters could separate them. **OFDM** eliminates guard bands completely by packing $N$ subcarriers at the **minimum orthogonal spacing**:
$$\Delta f = \frac{1}{T_u}$$
Consider two rectangular-windowed complex exponential subcarriers $g_k(t) = e^{j2\pi k \Delta f t}$ and $g_m(t) = e^{j2\pi m \Delta f t}$ over one useful OFDM symbol interval $t \in [0, T_u]$:
$$\frac{1}{T_u} \int_0^{T_u} e^{j2\pi k \Delta f t} e^{-j2\pi m \Delta f t}\, dt = \frac{1}{T_u} \int_0^{T_u} e^{j2\pi (k - m) t / T_u}\, dt = \begin{cases} 1, & k = m \\ 0, & k \neq m \end{cases}$$
In the frequency domain, the Fourier transform of a rectangular pulse of width $T_u$ on subcarrier $k$ is $\operatorname{sinc}\big((f - k\Delta f)T_u\big)$. At the center frequency $f = m\Delta f$ of **every other subcarrier** ($m \neq k$), $\operatorname{sinc}(m - k) = 0$! Although adjacent subcarrier spectra overlap by $50\%$, every subcarrier sits squarely on the **exact zero-crossings** of all $N - 1$ other subcarriers—achieving maximum spectral efficiency with **zero Inter-Carrier Interference (ICI)**!

![Figure 18.2](./assets/Figure-18.2.png)
> *Figure 18.2: Frequency-domain spectra of overlapping orthogonal OFDM subcarriers spaced by $\Delta f = 1/T_u$, showing that the spectral peak of each $\operatorname{sinc}$ subcarrier coincides precisely with the nulls of all other subcarriers.*

### 18.2.2 Efficient IFFT/FFT baseband implementation of OFDM transceiver

Building $N = 2048$ analog local oscillators and matched correlators would be absurdly expensive. In 1971, Weinstein and Ebert recognized a mathematical miracle: sampling the continuous-time baseband OFDM waveform
$$x(t) = \frac{1}{\sqrt{N}} \sum_{k=0}^{N-1} X_k e^{j2\pi k \Delta f t}, \qquad 0 \le t < T_u$$
at the Nyquist rate $t = n T_s = n \frac{T_u}{N}$ (for $n = 0, 1, \dots, N-1$) produces:
$$x[n] = \frac{1}{\sqrt{N}} \sum_{k=0}^{N-1} X_k e^{j\frac{2\pi}{N} k n} = \operatorname{IDFT}_N\{X_k\}$$
- **OFDM Modulation** is literally an **$N$-point Inverse Fast Fourier Transform (IFFT)** running in $O(N \log_2 N)$ operations!
- **OFDM Demodulation** at the receiver is literally an **$N$-point Fast Fourier Transform (FFT)**:
  $$Y_k = \frac{1}{\sqrt{N}} \sum_{n=0}^{N-1} y[n] e^{-j\frac{2\pi}{N} k n} = \operatorname{DFT}_N\{y[n]\}$$

```mermaid
flowchart LR
    BITS["Input Bits"] --> MAP["QAM Mapper<br/>S/P (N symbols X_k)"]
    MAP --> IFFT["N-point<br/>IFFT"]
    IFFT --> CP["Add Cyclic<br/>Prefix (N_CP)"]
    CP --> DAC["P/S + DAC<br/>+ RF Upconv"]
    DAC --> CH(("Multipath Channel<br/>h[n] + w[n]"))
    CH --> ADC["RF Downconv<br/>+ ADC + S/P"]
    ADC --> RMCP["Remove<br/>Cyclic Prefix"]
    RMCP --> FFT["N-point<br/>FFT"]
    FFT --> EQ["1-Tap FEQ<br/>X̂_k = Y_k / H_k"]
    EQ --> DEMAP["QAM Demapper<br/>P/S -> Bits"]
```

### 18.2.3 Cyclic Prefix (CP): turning linear channel convolution into circular convolution for single-tap frequency-domain equalization

Wait: a physical multipath channel of discrete length $L_h$ taps ($h[0], h[1], \dots, h[L_h - 1]$) performs **linear convolution** $y[n] = (h * x)[n] + w[n]$, which creates two disasters if we just feed raw IFFT blocks into the channel:
1. The tail of OFDM symbol $i-1$ leaks into the start of symbol $i$ (**Inter-Symbol Interference, ISI**).
2. The DFT multiplication property ($\operatorname{DFT}\{h \circledast x\} = H_k X_k$) holds **only for circular convolution**, NOT linear convolution! Without circularity, subcarriers lose orthogonality (**ICI**).

**The Cyclic Prefix (CP) Trick:** Before transmitting the $N$-sample IFFT block $\{x[0], \dots, x[N-1]\}$, copy the **last $N_{\text{CP}}$ samples** and prepend them to the front of the block, choosing the CP duration $T_{\text{CP}} = N_{\text{CP}} T_s \ge \tau_{\max}$ (i.e., $N_{\text{CP}} \ge L_h - 1$):
$$x_{\text{tx}} = \big[\underbrace{x[N - N_{\text{CP}}], \dots, x[N-1]}_{\text{Cyclic Prefix } (N_{\text{CP}} \text{ samples})},\ \underbrace{x[0], x[1], \dots, x[N-1]}_{\text{Useful OFDM Symbol } (N \text{ samples})}\big]$$

At the receiver, discard the first $N_{\text{CP}}$ received samples (which absorbed all ISI from the previous OFDM symbol!). For the remaining $N$ samples ($n = 0, \dots, N-1$), the channel's linear convolution sum $\sum_{\ell=0}^{L_h-1} h[\ell] x_{\text{tx}}[n - \ell]$ wraps indices cleanly modulo $N$ because $x_{\text{tx}}[-m] = x[N - m]$ for $1 \le m \le N_{\text{CP}}$! Thus linear convolution becomes **exact $N$-point circular convolution**:
$$y[n] = (h \circledast_N x)[n] + w[n] \quad \xrightarrow{\text{N-pt FFT}} \quad Y_k = H_k X_k + W_k, \qquad k = 0, 1, \dots, N-1$$
where $H_k = \sum_{\ell=0}^{L_h-1} h[\ell] e^{-j\frac{2\pi}{N}k\ell}$ is simply the $N$-point DFT of the channel impulse response!

> [!important] Why OFDM Conquered Modern Wireless
> Equalization collapses from a complex $L_h$-tap time-domain matrix inversion into a **single complex division per subcarrier (1-Tap Frequency-Domain Equalizer)**:
> $$\hat{X}_k = \frac{Y_k}{H_k} \quad (\text{Zero-Forcing}) \qquad \text{or} \qquad \hat{X}_k = \frac{H_k^*}{|H_k|^2 + \sigma_w^2/E_s} Y_k \quad (\text{MMSE})$$
> The price paid is a small spectral/power overhead efficiency factor:
> $$\eta_{\text{CP}} = \frac{T_u}{T_u + T_{\text{CP}}} = \frac{N}{N + N_{\text{CP}}}$$
> (e.g., in 4G LTE normal CP, $T_{\text{CP}} \approx 4.7\ \mu\text{s}$ and $T_u = 66.7\ \mu\text{s}$, giving $\eta_{\text{CP}} \approx 93.4\%$!).

![Figure 18.3](./assets/Figure-18.3.png)
> *Figure 18.3: Time-domain OFDM symbol structure showing how prepending the last $N_{\text{CP}}$ samples ($T_{\text{CP}} \ge \tau_{\max}$) absorbs inter-symbol multipath spillover and guarantees exact circular convolution within the $N$-sample FFT window.*

### 18.2.4 Practical OFDM challenges: Peak-to-Average Power Ratio (PAPR), Carrier Frequency Offset (CFO) / ICI, and SC-FDMA

OFDM is not magic—it comes with three critical engineering headaches:

1. **High Peak-to-Average Power Ratio (PAPR):**
   Because $x[n] = \frac{1}{\sqrt{N}}\sum_{k=0}^{N-1} X_k e^{j2\pi kn/N}$ sums $N$ independent complex QAM symbols, by the Central Limit Theorem $x[n]$ behaves like a complex Gaussian waveform with occasional **huge constructive spikes**. If all $N$ subcarriers align in phase, the worst-case PAPR is:
   $$\text{PAPR} = \frac{\max_{n} |x[n]|^2}{\mathbb{E}[|x[n]|^2]} \le N \quad (\text{e.g., } 10\log_{10} N \approx 30\text{ dB for } N=1024, \text{ typical } 10\text{–}12\text{ dB})$$
   High PAPR forces the RF High-Power Amplifier (HPA) to operate with massive **output back-off** to avoid nonlinear clipping and spectral regrowth—slashing power efficiency and draining smartphone batteries! Mitigation techniques include clipping & filtering, Selective Mapping (SLM), Partial Transmit Sequences (PTS), and tone reservation.

2. **Sensitivity to Carrier Frequency Offset (CFO) and Doppler Spread:**
   If the receiver local oscillator differs from the transmitter by $\delta f$ (normalized CFO $\varepsilon = \delta f / \Delta f$), the FFT samples the shifted sincs slightly off their zero crossings! Even a small $\varepsilon = 0.05$ causes severe **Inter-Carrier Interference (ICI)** across all subcarriers, degrading SNR roughly as $\text{SINR}_{\text{ICI}} \propto \frac{1}{(\pi\varepsilon)^2}$. Thus OFDM requires tight frequency synchronization (using cyclic-prefix correlation or training preambles) and subcarrier spacing $\Delta f \gg f_{d,\max}$.

3. **SC-FDMA (DFT-Spread OFDM) for Mobile Uplinks:**
   Because mobile handsets are strictly battery-limited, 4G LTE (and optional 5G NR uplink) uses **SC-FDMA (Single-Carrier FDMA / DFT-s-OFDM)** on the uplink. Before mapping symbols to the $N$-point IFFT, the transmitter applies an extra **$M$-point DFT precoding block** ($M < N$). Mathematically, the $M$-point DFT and $N$-point IFFT partially cancel, producing a **single-carrier-like time-domain waveform** with **$2\text{–}4\text{ dB}$ lower PAPR** while retaining OFDM's cyclic prefix and 1-tap frequency-domain equalization at the base station!

#### Worked Example 18.1 (OFDM System Design — LTE/Wi-Fi Style)
An OFDM system operates over a total bandwidth $B = 10\text{ MHz}$ in an urban channel with maximum excess delay $\tau_{\max} = 4\ \mu\text{s}$ and maximum Doppler shift $f_{d,\max} = 200\text{ Hz}$. Choose $N = 1024$ subcarriers (all active, with 16-QAM and rate-$3/4$ channel coding) and a cyclic prefix of $T_{\text{CP}} = 5\ \mu\text{s}$. Calculate:
1. Subcarrier spacing $\Delta f$, useful symbol duration $T_u$, and total symbol duration $T_{\text{sym}}$.
2. Number of CP samples $N_{\text{CP}}$ and CP efficiency $\eta_{\text{CP}}$.
3. Net user data rate $R_b$ and verify whether the channel is flat and slow per subcarrier.

**Solution:**
1. **Timing and spacing:**
   $$\Delta f = \frac{B}{N} = \frac{10\text{ MHz}}{1024} = 9.766\text{ kHz}$$
   $$T_u = \frac{1}{\Delta f} = \frac{1024}{10\text{ MHz}} = 102.4\ \mu\text{s}$$
   $$T_{\text{sym}} = T_u + T_{\text{CP}} = 102.4 + 5.0 = 107.4\ \mu\text{s}$$
2. **CP samples & efficiency:**
   Sample period $T_s = 1/B = 0.1\ \mu\text{s} \implies N_{\text{CP}} = \frac{5\ \mu\text{s}}{0.1\ \mu\text{s}} = 50\text{ samples}$ (and $T_{\text{CP}} = 5\ \mu\text{s} > \tau_{\max} = 4\ \mu\text{s}$, eliminating ISI!).
   $$\eta_{\text{CP}} = \frac{102.4}{107.4} = 95.34\%$$
3. **Net data rate & channel check:**
   16-QAM carries $\log_2(16) = 4\text{ coded bits/subcarrier}$; with $R_c = 3/4$, each subcarrier carries $3\text{ info bits}$ per OFDM symbol:
   $$R_b = \frac{N \cdot \log_2(16) \cdot R_c}{T_{\text{sym}}} = \frac{1024 \times 4 \times 0.75}{107.4 \times 10^{-6}} = \frac{3072}{107.4 \times 10^{-6}} \approx 28.60\text{ Mbps}$$
   - Flatness check: $B_c \approx \frac{1}{5\tau_{\max}} \approx 50\text{ kHz} \gg \Delta f = 9.77\text{ kHz}$ $\implies$ **flat fading per subcarrier**.
   - Slowness check: $f_{d,\max} = 200\text{ Hz} \ll \Delta f = 9.77\text{ kHz}$ ($f_{d,\max} T_u \approx 0.02 \ll 1$) $\implies$ **slow fading, negligible ICI**.

---

## 18.3 Multiple-Input Multiple-Output (MIMO) Systems

What happens when we place **$N_t$ antennas at the transmitter AND $N_r$ antennas at the receiver** simultaneously in a richly scattered multipath environment? Beyond merely fighting fading (diversity), MIMO unlocks a revolutionary new resource: **spatial degrees of freedom** that multiply channel capacity **without adding a single Hz of bandwidth or a single Watt of power**.

### 18.3.1 Narrowband MIMO channel matrix $\mathbf{y} = \mathbf{H}\mathbf{x} + \mathbf{n}$ and SVD decomposition into parallel eigen-channels

For a narrowband flat-fading $N_r \times N_t$ MIMO link (or a single subcarrier of a MIMO-OFDM system), the complex baseband input-output model is:
$$\mathbf{y} = \mathbf{H}\mathbf{x} + \mathbf{n}$$
where:
- $\mathbf{x} \in \mathbb{C}^{N_t \times 1}$ is the transmitted symbol vector with total average power constraint $\mathbb{E}[\mathbf{x}^H \mathbf{x}] \le P_t$,
- $\mathbf{y} \in \mathbb{C}^{N_r \times 1}$ is the received signal vector,
- $\mathbf{n} \sim \mathcal{CN}(\mathbf{0}, N_0 \mathbf{I}_{N_r})$ is spatially white AWGN,
- $\mathbf{H} \in \mathbb{C}^{N_r \times N_t}$ is the channel gain matrix whose entry $h_{ij}$ is the complex fading coefficient from transmit antenna $j$ to receive antenna $i$.

#### Singular Value Decomposition (SVD) — Diagonalizing Space
Suppose both transmitter and receiver know $\mathbf{H}$ (full CSI). Every complex matrix $\mathbf{H}$ of rank $r \le \min(N_t, N_r)$ admits a **Singular Value Decomposition (SVD)**:
$$\mathbf{H} = \mathbf{U}\mathbf{\Sigma}\mathbf{V}^H$$
where $\mathbf{U} \in \mathbb{C}^{N_r \times N_r}$ and $\mathbf{V} \in \mathbb{C}^{N_t \times N_t}$ are **unitary matrices** ($\mathbf{U}^H \mathbf{U} = \mathbf{I}$, $\mathbf{V}^H \mathbf{V} = \mathbf{I}$), and $\mathbf{\Sigma} \in \mathbb{R}^{N_r \times N_t}$ is diagonal with non-negative singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ (where $\sigma_i^2 = \lambda_i$ are the nonzero eigenvalues of $\mathbf{H}\mathbf{H}^H$).

Now perform **linear precoding** $\mathbf{x} = \mathbf{V}\tilde{\mathbf{x}}$ at the transmitter and **linear shaping** $\tilde{\mathbf{y}} = \mathbf{U}^H \mathbf{y}$ at the receiver:
$$\tilde{\mathbf{y}} = \mathbf{U}^H \big(\mathbf{U}\mathbf{\Sigma}\mathbf{V}^H \mathbf{V}\tilde{\mathbf{x}} + \mathbf{n}\big) = \mathbf{\Sigma}\tilde{\mathbf{x}} + \tilde{\mathbf{n}}$$
Because $\mathbf{U}^H$ is unitary, the transformed noise $\tilde{\mathbf{n}} = \mathbf{U}^H \mathbf{n}$ has the exact same distribution $\mathcal{CN}(\mathbf{0}, N_0 \mathbf{I}_{N_r})$! Writing this component by component:
$$\tilde{y}_i = \sigma_i \tilde{x}_i + \tilde{n}_i, \qquad i = 1, 2, \dots, r$$

> [!important] Core Insight of MIMO
> Through SVD precoding/combining, a coupled $N_r \times N_t$ MIMO channel splits cleanly into **$r = \operatorname{rank}(\mathbf{H}) \le \min(N_t, N_r)$ completely independent parallel scalar AWGN eigen-channels** with power gains $\lambda_i = \sigma_i^2$!

![Figure 18.4](./assets/Figure-18.4.png)
> *Figure 18.4: SVD-based MIMO architecture transforming the coupled $N_r \times N_t$ spatial channel $\mathbf{H}$ into $r = \operatorname{rank}(\mathbf{H})$ interference-free parallel spatial eigen-channels with gains $\sigma_1, \dots, \sigma_r$.*

### 18.3.2 Spatial multiplexing gain ($\min(N_t, N_r)$), diversity–multiplexing trade-off, and beamforming / massive MIMO

Rich multipath scattering is essential for MIMO! In pure unobstructed free space (LOS only), every antenna sees nearly identical rays, making $\mathbf{H}$ a **rank-1 matrix** ($r = 1$): no spatial multiplexing is possible, only directional beamforming. Conversely, in rich urban multipath where entries $h_{ij}$ are i.i.d. Rayleigh, $\mathbf{H}$ is **full rank** with probability $1$, unlocking $r = \min(N_t, N_r)$ independent spatial streams!

MIMO antennas can be spent in **two fundamentally different ways**:
1. **Diversity Gain ($d$):** Send redundant copies of the *same* data across antennas to maximize reliability. Maximum achievable diversity order is the total number of independent paths:
   $$d_{\max} = N_t N_r$$
2. **Spatial Multiplexing Gain ($r_{\text{mux}}$):** Send *independent* data streams simultaneously across antennas to multiply peak data rate. Maximum spatial multiplexing gain (high-SNR capacity pre-log factor) is:
   $$r_{\max} = \min(N_t, N_r)$$

#### Zheng–Tse Diversity–Multiplexing Trade-Off (DMT)
Can we get both maximum diversity $N_t N_r$ AND maximum multiplexing $\min(N_t, N_r)$ at the exact same time? **No!** Zheng and Tse (2003) proved that for an i.i.d. Rayleigh $N_r \times N_t$ channel (for block length $T \ge N_t + N_r - 1$), achieving integer multiplexing gain $k \in \{0, 1, \dots, \min(N_t, N_r)\}$ restricts the maximum achievable diversity order to the piecewise-linear curve:
$$d^*(k) = (N_t - k)(N_r - k)$$
- At $k = 0$ (fixed rate): $d^*(0) = N_t N_r$ (pure diversity, e.g., $2\times 2$ gives $d = 4$).
- At $k = \min(N_t, N_r)$ (full multiplexing): $d^*(k) = 0$ (zero diversity margin left).
- Intermediate operating points trade rate for reliability cleanly along straight line segments connecting integer $(k, d^*(k))$ vertices.

#### Beamforming & Massive MIMO
- **Beamforming:** Concentrate transmit/receive energy along the dominant singular vector ($\mathbf{v}_1, \mathbf{u}_1$ corresponding to $\sigma_{\max}$) to boost SNR by up to $N_t N_r$ (array gain) and steer nulls toward interferers—especially critical at high-path-loss **mmWave** frequencies ($28\text{–}70\text{ GHz}$).
- **Massive MIMO (5G NR):** Equip the base station with $M = 64\text{ to }256$ antennas serving $K \ll M$ single-antenna users simultaneously (**Multi-User MIMO / MU-MIMO**). By the Law of Large Numbers, users' channel vectors become asymptotically **mutually orthogonal** ($\frac{1}{M}\mathbf{h}_i^H \mathbf{h}_k \to 0$ for $i \neq k$, *favorable propagation*), so simple linear Zero-Forcing or Matched-Filter beamforming suppresses inter-user interference, eliminates small-scale fading (*channel hardening*), and cuts required transmit power by a factor of $M$!

### 18.3.3 Ergodic MIMO capacity $C = \log_2 \det\left(\mathbf{I} + \frac{\text{SNR}}{N_t}\mathbf{H}\mathbf{H}^H\right)$

For a given realization of $\mathbf{H}$ with transmit covariance $\mathbf{Q} = \mathbb{E}[\mathbf{x}\mathbf{x}^H]$ subject to $\operatorname{Tr}(\mathbf{Q}) \le P_t$, the mutual information per complex dimension (bits/s/Hz) is:
$$I(\mathbf{x}; \mathbf{y} \mid \mathbf{H}) = \log_2 \det\left(\mathbf{I}_{N_r} + \frac{1}{N_0}\mathbf{H}\mathbf{Q}\mathbf{H}^H\right)$$

1. **CSIR Only (Transmitter does NOT know $\mathbf{H}$, Receiver knows $\mathbf{H}$):**
   Without knowing which spatial directions are strong, the optimal strategy is equal isotropic power allocation across all $N_t$ transmit antennas: $\mathbf{Q} = \frac{P_t}{N_t}\mathbf{I}_{N_t}$. Letting $\text{SNR} = P_t / N_0$, the **ergodic MIMO capacity** (averaged over channel realizations) is the celebrated **Telatar–Foschini formula**:

   > [!important] Key Result — Ergodic MIMO Capacity (CSIR Only)
   > $$C = \mathbb{E}_{\mathbf{H}}\left[\log_2 \det\left(\mathbf{I}_{N_r} + \frac{\text{SNR}}{N_t}\mathbf{H}\mathbf{H}^H\right)\right] = \mathbb{E}_{\mathbf{H}}\left[\sum_{i=1}^{r} \log_2\left(1 + \frac{\text{SNR}}{N_t}\lambda_i\right)\right] \quad \text{[bits/s/Hz]}$$
   > where $\lambda_i = \sigma_i^2$ are the nonzero eigenvalues of $\mathbf{H}\mathbf{H}^H$ (equivalently of $\mathbf{H}^H\mathbf{H}$).

2. **Full CSIT + CSIR (Transmitter ALSO knows $\mathbf{H}$):**
   Using SVD, allocate unequal powers $P_1, \dots, P_r$ across the $r$ parallel eigen-channels via **water-filling** (Chapter 14!):
   $$P_i^* = \left(\mu - \frac{N_0}{\lambda_i}\right)^+, \qquad \sum_{i=1}^r P_i^* = P_t, \qquad C_{\text{CSIT}} = \sum_{i=1}^r \log_2\left(1 + \frac{P_i^* \lambda_i}{N_0}\right)$$
   At high SNR, water-filling gives diminishing returns over equal power, whereas at low SNR it pours all power into the strongest eigenmode ($\lambda_{\max}$).

#### Capacity Scaling Contrast (Why MIMO Changed Information Theory)
- **SISO ($1\times 1$):** $C \approx \log_2(\text{SNR})$ (grows logarithmically with power).
- **SIMO ($1\times N_r$) or MISO ($N_t\times 1$):** $C \approx \log_2(1 + N_r\text{SNR})$ (array gain inside the log—still only logarithmic!).
- **MIMO ($N \times N$ i.i.d. Rayleigh):** $C \approx N \log_2(\text{SNR})$ — **linear capacity growth with $N = \min(N_t, N_r)$!** Doubling antennas at both ends doubles data rate at fixed bandwidth and power.

#### Worked Example 18.2 (Exact $2\times 2$ MIMO Capacity — Full Rank vs. Rank-1 LOS)
Compute the instantaneous spectral efficiency (bits/s/Hz) at $\text{SNR} = 20\text{ dB}$ ($\text{SNR} = 100$) with equal transmit power ($\mathbf{Q} = \frac{P_t}{2}\mathbf{I}_2$) for two $2\times 2$ MIMO channels having the same total Frobenius energy $\|\mathbf{H}\|_F^2 = 4$:
1. **Rich multipath orthogonal channel:** $\mathbf{H}_1 = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$
2. **Pure LOS rank-1 channel:** $\mathbf{H}_2 = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$

**Solution:**
Here $N_t = 2$, so $\frac{\text{SNR}}{N_t} = \frac{100}{2} = 50$.
1. **Rich multipath ($\mathbf{H}_1$):**
   $$\mathbf{H}_1 \mathbf{H}_1^H = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix} \implies \lambda_1 = 2,\ \lambda_2 = 2$$
   $$C_1 = \log_2(1 + 50\cdot 2) + \log_2(1 + 50\cdot 2) = 2\log_2(101) = 2(6.658) = \mathbf{13.32\text{ bits/s/Hz}}$$
2. **Pure LOS ($\mathbf{H}_2$):**
   $$\mathbf{H}_2 \mathbf{H}_2^H = \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} \implies \lambda_1 = 4,\ \lambda_2 = 0 \quad (\text{rank } 1!)$$
   $$C_2 = \log_2(1 + 50\cdot 4) + \log_2(1 + 0) = \log_2(201) = \mathbf{7.65\text{ bits/s/Hz}}$$
Despite identical total channel power, rich multipath scattering boosts capacity by **nearly $2\times$** ($13.32$ vs. $7.65\text{ bits/s/Hz}$)!

---

## 18.4 Cellular Concept and Evolution Toward 4G LTE / 5G NR

Before the 1970s, mobile radiotelephone systems used one gigantic high-power hilltop tower covering an entire city of $50\text{ km}$ radius—allowing only ~12 simultaneous calls in New York City! Bell Labs broke this bottleneck with the **cellular concept**: replace one high-power transmitter with many low-power **cells** and **reuse the exact same frequencies** in cells separated far enough apart that mutual interference stays harmless.

### 18.4.1 Hexagonal cell geometry, cluster size $N = i^2 + ij + j^2$, frequency reuse distance $D = R\sqrt{3N}$, and Co-Channel Interference (SIR)

Why model cells as **regular hexagons**? Among regular polygons that tile a 2D plane without gaps (triangles, squares, hexagons), the **hexagon** covers the largest area for a given maximum vertex distance (cell radius $R$) and best approximates an omnidirectional circular radiation footprint.

Divide the total available duplex channels $S$ equally among **$N$ cells** forming a **cluster** (each cell gets $k = S/N$ channels, with zero frequency overlap inside a cluster). Then tile the entire coverage area with $M$ identical clusters, yielding total system capacity:
$$C_{\text{sys}} = M \cdot S = M \cdot k \cdot N$$
Clearly, **smaller cluster size $N$** gives each cell more channels ($k = S/N$) and higher capacity—at the cost of closer co-channel interferers!

#### Allowed Cluster Sizes ($N$) and Reuse Distance ($D$)
Place the center of a reference hexagon at the origin in skewed $60^\circ$ hexagonal lattice coordinates $(u, v)$. To move to the nearest **co-channel cell** (same frequency set), step $i$ cells along one hex axis, turn $60^\circ$ counterclockwise, and step $j$ cells (where $i, j$ are non-negative integers, not both zero). By the Law of Cosines with center-to-center adjacent cell spacing $d_{\text{adj}} = \sqrt{3}\,R$:
$$D^2 = (i d_{\text{adj}})^2 + (j d_{\text{adj}})^2 - 2(i d_{\text{adj}})(j d_{\text{adj}})\cos(120^\circ) = 3 R^2 (i^2 + ij + j^2)$$
Because the area of a cluster equals $N$ times one cell's area, geometry forces:

> [!important] Key Formulas — Cellular Hexagonal Geometry
> - **Allowed cluster sizes:**
>   $$N = i^2 + ij + j^2 \in \{1, 3, 4, 7, 9, 12, 13, 16, 19, 21, \dots\}$$
> - **Co-channel reuse ratio ($Q$) and reuse distance ($D$):**
>   $$Q \triangleq \frac{D}{R} = \sqrt{3N} \implies D = R\sqrt{3N}$$

#### Co-Channel Interference Ratio (SIR / $C/I$)
In cellular systems, **co-channel interference (CCI)** from nearby cells reusing the same frequency dominates over thermal noise. In a hexagonal grid, every cell has **$i_0 = 6$ first-tier co-channel interfering cells** at approximate distance $D$ from the cell center.

Consider a mobile sitting in the worst-case position at the **cell edge** (distance $R$ from its own base station). Assuming identical transmit power per cell and path-loss exponent $\gamma$ ($P_r \propto d^{-\gamma}$), approximating all $i_0$ first-tier interferers at distance $D$ yields:
$$\text{SIR} = \frac{S}{I} = \frac{R^{-\gamma}}{\sum_{k=1}^{i_0} D_k^{-\gamma}} \approx \frac{R^{-\gamma}}{i_0 D^{-\gamma}} = \frac{(D/R)^\gamma}{i_0} = \frac{(\sqrt{3N})^\gamma}{i_0}$$
For omnidirectional antennas ($i_0 = 6$) and typical urban $\gamma = 4$:
$$\text{SIR} \approx \frac{(3N)^2}{6} = \frac{3}{2}N^2$$
- For $N = 7$ (classic 1G AMPS): $\text{SIR} = \frac{3}{2}(49) = 73.5 \approx \mathbf{18.7\text{ dB}}$ (meets the $18\text{ dB}$ analog FM quality threshold!).
- *(Exact worst-case distances from a cell-edge mobile to the 6 first-tier interferers are two at $D-R$, two at $D$, and two at $D+R$, giving a slightly more conservative SIR $\approx 17.3\text{ dB}$ for $N=7, \gamma=4$.)*

![Figure 18.5](./assets/Figure-18.5.png)
> *Figure 18.5: Hexagonal cellular frequency reuse geometry for cluster size $N = 7$ ($i = 2, j = 1$), depicting cell radius $R$, center-to-center co-channel distance $D = R\sqrt{3N}$, the $6$ first-tier co-channel interferers, and $120^\circ$ directional sectoring reducing interferers from $6$ to $2$.*

### 18.4.2 Cell splitting, sectoring, handoff, and Erlang-B trunking capacity

When subscriber traffic outgrows initial capacity, operators expand network capacity using three core engineering tools:
1. **Cell Splitting:** Subdivide congested macrocells of radius $R$ into smaller microcells of radius $R' = R/2$ with lower transmit power (preserving $D/R$ and SIR!). Halving the radius **quadruples ($4\times$) the number of cells per unit area** and quadruples system capacity—at the cost of more base stations and more frequent handoffs.
2. **Cell Sectoring:** Replace the $360^\circ$ omnidirectional base-station antenna with **$120^\circ$ (3-sector)** or **$60^\circ$ (6-sector)** directional antennas.
   - With $120^\circ$ sectoring, a mobile only sees **$i_0 = 2$** first-tier co-channel interferers instead of $6$ $\implies$ SIR improves by $6/2 = 3\times$ (**$+4.77\text{ dB}$**), allowing a smaller cluster size $N$!
   - With $60^\circ$ sectoring, only **$i_0 = 1$** interferer remains (**$+7.78\text{ dB}$** SIR gain).
   - *Trade-off:* Splitting a cell's $C$ channels into 3 separate pools of $C/3$ channels slightly lowers **trunking efficiency** and increases inter-sector handoffs.
3. **Handoff (Handover):** Seamless transfer of an active session when a mobile crosses a cell boundary.
   - **Hard Handoff ("break-before-make"):** Used in FDMA/TDMA/LTE—drops old frequency channel before tuning to the new one; hysteresis margin $\Delta_{\text{hys}}$ prevents rapid "ping-pong" switching at the cell edge.
   - **Soft Handoff ("make-before-break"):** Used in 3G CDMA (where adjacent cells share $N = 1$ frequency)—the mobile simultaneously connects to two or more base stations via its RAKE receiver, providing **macro-diversity**.

#### Traffic Theory & Erlang-B Trunking Formula
Cellular networks exploit **trunking** (statistical sharing of $C$ channels among a large population of $U \gg C$ intermittent users). Traffic intensity is measured in **Erlangs**:
- One user generating average call arrival rate $\lambda$ (calls/hr) with average call duration $H$ (hours/call) offers traffic $A_u = \lambda H$ Erlangs (e.g., 2 calls/hr lasting 3 min each $\implies A_u = 2 \times \frac{3}{60} = 0.1\text{ Erlang}$).
- Total offered traffic from $U$ users: $A = U A_u$ Erlangs.

Under a **Blocked Calls Cleared (BCC)** queueing model (M/M/C/C queue—blocked calls are immediately dropped without waiting), the blocking probability (**Grade of Service, GoS**) is given by the **Erlang-B formula**:
$$P_B = \text{GoS} = \frac{A^C / C!}{\sum_{k=0}^{C} \frac{A^k}{k!}}$$
Key property (**trunking gain**): One large shared pool of $C = 30$ channels carries significantly *more* total traffic at $2\%$ GoS ($21.9\text{ Erlangs}$) than three separate $10$-channel pools ($3 \times 5.08 = 15.24\text{ Erlangs}$)—explaining the trunking penalty of sectoring!

#### Worked Example 18.3 (Cellular Reuse, SIR, and Sectoring Gain)
A cellular operator is allocated $12.5\text{ MHz}$ of total duplex bandwidth, with each duplex voice channel requiring $25\text{ kHz}$ (ignore control channels). Minimum required $\text{SIR} = 15\text{ dB}$ in an urban environment with $\gamma = 4$.
1. Find the minimum valid cluster size $N$ with omnidirectional antennas ($i_0 = 6$) and the number of channels per cell.
2. If the operator adopts $120^\circ$ sectoring ($i_0 = 2$), find the new minimum valid cluster size $N'$ and the resulting percentage increase in channels per cell.

**Solution:**
Total duplex channels: $S = \frac{12.5\text{ MHz}}{25\text{ kHz}} = 500\text{ channels}$.
Required linear SIR: $15\text{ dB} \implies 10^{1.5} = 31.62$.
1. **Omnidirectional ($i_0 = 6$, $\gamma = 4$):**
   $$\text{SIR} = \frac{(\sqrt{3N})^4}{6} = \frac{9N^2}{6} = 1.5 N^2 \ge 31.62 \implies N^2 \ge 21.08 \implies N \ge 4.59$$
   The smallest valid hexagonal cluster size ($N = i^2 + ij + j^2$) satisfying $N \ge 4.59$ is **$N = 7$** ($i = 2, j = 1$).
   - Channels per cell: $k = \lfloor 500 / 7 \rfloor = \mathbf{71\text{ channels/cell}}$ (with $\text{SIR} = 1.5 \times 49 = 73.5 = 18.66\text{ dB}$).
2. **$120^\circ$ Sectoring ($i_0 = 2$, $\gamma = 4$):**
   $$\text{SIR} = \frac{9N'^2}{2} = 4.5 N'^2 \ge 31.62 \implies N'^2 \ge 7.03 \implies N' \ge 2.65$$
   The smallest valid cluster size is **$N' = 3$** ($i = 1, j = 1$)!
   - Channels per cell: $k' = \lfloor 500 / 3 \rfloor = \mathbf{166\text{ channels/cell}}$ ($\approx 55$ per sector).
   - Capacity increase per cell: $\frac{166 - 71}{71} \times 100\% = \mathbf{+133.8\%}$ (more than doubled)!

### 18.4.3 Evolution from 1G–3G to 4G LTE (OFDMA) and 5G NR (mmWave, Massive MIMO, flexible numerology, eMBB/URLLC/mMTC)

Every cellular generation reflects a leap in the exact communication building blocks studied across Chapters 2–18:

| Generation | Representative Standard | Multiple Access & Modulation | Peak Rate | Key Architectural Milestone |
| :---: | :--- | :--- | :---: | :--- |
| **1G** (1980s) | AMPS, NMT | FDMA + Analog FM ($30\text{ kHz}$) | Voice only | First cellular frequency reuse ($N=7$) |
| **2G** (1990s) | GSM, IS-95 | TDMA+GMSK (GSM); DS-CDMA (IS-95) | $9.6\text{–}384\text{ kbps}$ | Digital voice, SMS, encryption, SIM |
| **3G** (2000s) | UMTS/WCDMA, CDMA2000 | Wideband DS-CDMA ($5\text{ MHz}$), QPSK/16-QAM | $2\text{–}42\text{ Mbps}$ | Universal reuse ($N=1$), mobile internet, Turbo codes |
| **4G** (2010s) | **LTE / LTE-Advanced** | **OFDMA** (DL), **SC-FDMA** (UL), up to 256-QAM, $4\times 4 / 8\times 8$ MIMO | $100\text{ Mbps–}1\text{ Gbps}$ | All-IP flat network, $N=1$ reuse via ICIC, Turbo + HARQ, fixed $\Delta f = 15\text{ kHz}$ |
| **5G** (2020s) | **5G NR** (3GPP Rel. 15+) | **CP-OFDM** (DL & UL) + optional DFT-s-OFDM (UL), **Massive MIMO**, **LDPC** (data) & **Polar** (control) | $10\text{–}20\text{ Gbps}$ | **mmWave** ($24\text{–}52\text{ GHz}$ FR2), **flexible numerology** ($\Delta f = 15\cdot 2^\mu\text{ kHz}$), beam management, network slicing |

#### Four Defining Pillars of 5G NR
1. **Flexible OFDM Numerology:** Unlike 4G LTE's rigid $\Delta f = 15\text{ kHz}$, 5G NR scales subcarrier spacing as $\Delta f = 15 \times 2^\mu\text{ kHz}$ ($\mu \in \{0, 1, 2, 3, 4\} \implies 15, 30, 60, 120, 240\text{ kHz}$). Narrow $15\text{ kHz}$ maximizes outdoor macrocell CP protection, while wide $120\text{ kHz}$ shrinks slot durations to $0.125\text{ ms}$ (slashing latency and resisting huge phase noise & Doppler at mmWave!).
2. **mmWave Spectrum (FR2, $24\text{–}52.6\text{ GHz}$):** Unlocks massive contiguous channels ($100\text{–}400\text{ MHz}$ wide) while tiny $\lambda \approx 1\text{ cm}$ wavelengths allow packing $64\text{–}256$ antenna elements onto a postcard-sized phased array for pencil-sharp directional beamforming that compensates for high free-space path loss.
3. **Massive MIMO & Modern FEC:** Replaces 4G's Turbo codes with **QC-LDPC codes** (high-throughput data channel) and **Polar codes** (short control packets, Chapter 15).
4. **Three Diverse Service Triangles:**
   - **eMBB (Enhanced Mobile Broadband):** Multi-Gbps peak rates, high spectral efficiency.
   - **URLLC (Ultra-Reliable Low-Latency Communications):** $<1\text{ ms}$ air-interface latency and $99.999\%$ reliability for autonomous vehicles, telesurgery, and industrial robotics.
   - **mMTC (Massive Machine-Type Communications):** Up to $10^6\text{ IoT devices/km}^2$ with 10-year battery life.

---

## Chapter 18 Summary & Key Formulas

| Concept | Key Mathematical Expression | Physical Meaning / Exam Note |
| :--- | :--- | :--- |
| **SC Average SNR** | $\bar{\gamma}_{\text{SC}} = \bar{\gamma}\sum_{k=1}^L \dfrac{1}{k}$ | Picks strongest branch; 1 RF chain |
| **EGC Average SNR** | $\bar{\gamma}_{\text{EGC}} = \bar{\gamma}\big[1 + (L-1)\frac{\pi}{4}\big]$ | Co-phased unit weights; within $1.05\text{ dB}$ of MRC |
| **MRC Instantaneous & Avg SNR** | $\gamma_{\text{MRC}} = \sum_{\ell=1}^L \gamma_\ell,\quad \bar{\gamma}_{\text{MRC}} = L\bar{\gamma}$ | Optimal linear combiner ($w_\ell = h_\ell^*$) |
| **MRC High-SNR BER (BPSK)** | $\bar{P}_{b,\text{MRC}} \approx \dbinom{2L-1}{L}\dfrac{1}{(4\bar{\gamma})^L}$ | Diversity order $d = L$ (slope $-10L\text{ dB/dec}$) |
| **Alamouti $2\times 1$ STBC** | $\mathbf{S} = \begin{bmatrix} s_1 & -s_2^* \\ s_2 & s_1^* \end{bmatrix}$ | Full diversity $d=2$, rate $1$, no CSIT, $3\text{ dB}$ power split |
| **OFDM Orthogonality & CP** | $\Delta f = \dfrac{1}{T_u},\quad T_{\text{CP}} \ge \tau_{\max},\quad \eta_{\text{CP}} = \dfrac{N}{N + N_{\text{CP}}}$ | IFFT/FFT + CP $\implies Y_k = H_k X_k + W_k$ (1-tap FEQ) |
| **OFDM Worst-Case PAPR** | $\text{PAPR} \le N$ | Mitigated on UL via DFT-precoded **SC-FDMA** |
| **MIMO SVD & Capacity** | $C = \mathbb{E}\left[\log_2\det\left(\mathbf{I}_{N_r} + \dfrac{\text{SNR}}{N_t}\mathbf{H}\mathbf{H}^H\right)\right]$ | $r \le \min(N_t, N_r)$ parallel spatial eigen-channels |
| **Zheng–Tse DMT** | $d^*(k) = (N_t - k)(N_r - k)$ | Fundamental rate–reliability trade-off ($d_{\max} = N_t N_r$) |
| **Cellular Cluster & Reuse** | $N = i^2 + ij + j^2,\quad Q = \dfrac{D}{R} = \sqrt{3N}$ | Valid $N \in \{1, 3, 4, 7, 9, 12, 13, \dots\}$ |
| **Co-Channel SIR** | $\text{SIR} \approx \dfrac{(\sqrt{3N})^\gamma}{i_0}$ | $i_0 = 6$ (omni), $2$ ($120^\circ$ sector), $1$ ($60^\circ$ sector) |
| **Erlang-B Blocking (GoS)** | $P_B = \dfrac{A^C / C!}{\sum_{k=0}^C A^k / k!}$ | Blocked Calls Cleared (M/M/C/C) trunking model |

---

[[INDEX|← Syllabus]] | [[17-Wireless-Fading-Channels-and-Multipath-Propagation|← Previous]] | [[19-Optical-Fiber-Communications|Next →]] | [[CHEATSHEET|Cheat Sheet]]
