---
subject: "Communications"
topic: 11
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[10-Geometric-Signal-Space-Matched-Filter-and-Optimal-Detection|← Previous]] | [[12-Synchronization-and-RF-Link-Budget-Fundamentals|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 11. Coherent and Non-Coherent Digital Passband Modulation

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Digital Passband Modulation))
    Binary Coherent Schemes
      BASK OOK P_e = Q sqrt(E_b/N_0)
      BPSK Antipodal P_e = Q sqrt(2E_b/N_0)
      Coherent BFSK Orthogonal Delta f = 1/2T_b
    Quadrature and M-ary Coherent
      QPSK Gray Coding and 2 bps/Hz
      OQPSK and pi/4-QPSK Constant Envelope
      M-PSK Circular Constellation
      M-QAM Rectangular Lattice vs M-PSK
      M-ary Orthogonal FSK Power Efficiency
    Continuous-Phase Modulation
      CPFSK and MSK h = 0.5 Half-Sinusoid
      MSK 1/f^4 Roll-Off and BPSK BER
      GMSK Gaussian Pre-Filter for GSM
    Non-Coherent and Differential
      DPSK Differential Encoding and 0.5 exp(-E_b/N_0)
      Non-Coherent BFSK 0.5 exp(-E_b/2N_0)
      Non-Coherent BASK and Master Comparison
```

---

## 11.1 Binary Coherent Modulation Schemes

Baseband pulses (Chapter 9) travel down copper cables, but wireless radio, optical, and satellite channels require **passband carrier modulation**—mapping discrete bits onto the **amplitude** (ASK), **phase** (PSK), **frequency** (FSK), or **amplitude + phase** (QAM) of a high-frequency carrier $f_c \gg 1/T_b$. Thanks to the geometric signal-space theorem from Chapter 10, deriving the exact optimal Bit Error Rate (BER) of every coherent binary scheme takes just **three lines** using $P_e = Q\!\left(\dfrac{d_{12}}{\sqrt{2N_0}}\right)$!

> [!tip] Always Compare Systems at Equal Average Energy Per Bit ($E_b$)!
> For an $M$-ary scheme carrying $k = \log_2 M$ bits per symbol of average symbol energy $E_s$, the **average energy per bit** is $E_b = E_s / \log_2 M$. All fair power comparisons are made at identical **$E_b / N_0$**!

### 11.1.1 Binary Amplitude Shift Keying (BASK / OOK): constellation, PSD, bandwidth, and $P_e = Q\left(\sqrt{E_b/N_0}\right)$

In **Binary ASK / On–Off Keying (OOK)**, we switch the carrier ON for bit `1` and OFF for bit `0` over $[0, T_b]$:

$$s_1(t) = A\cos(2\pi f_c t) = \sqrt{E_1}\,\phi_1(t), \qquad s_2(t) = 0$$

where the single orthonormal basis function is $\phi_1(t) = \sqrt{\dfrac{2}{T_b}}\cos(2\pi f_c t)$ on $[0, T_b]$ (assuming $f_c T_b$ is an integer or $f_c \gg 1/T_b$).
* **Energy per bit:** $E_1 = \dfrac{A^2 T_b}{2}$ and $E_2 = 0$. For equiprobable bits, the **average** energy per bit is:
  $$E_b = \frac{E_1 + E_2}{2} = \frac{E_1}{2} \implies E_1 = 2E_b$$
* **1D Constellation & Distance:** $s_1 = \sqrt{2E_b}$ and $s_2 = 0 \implies d_{12} = \sqrt{2E_b}$.
* **Optimal Coherent BER:** Directly from $P_e = Q\!\left(\frac{d_{12}}{\sqrt{2N_0}}\right)$:
  $$P_{e,\text{BASK (coh)}} = Q\!\left(\frac{\sqrt{2E_b}}{\sqrt{2N_0}}\right) = \mathbf{Q\!\left(\sqrt{\frac{E_b}{N_0}}\right)}$$
* **PSD & Bandwidth:** Shifting Unipolar NRZ (§9.1.4) up to $\pm f_c$ gives a continuous $\operatorname{sinc}^2\big((f - f_c)T_b\big)$ lobe **plus discrete carrier lines at $\pm f_c$**, with first-null passband bandwidth **$B_{\text{null}} = 2R_b$** (and minimum Nyquist passband bandwidth $B_{\min} = R_b$).

### 11.1.2 Binary Phase Shift Keying (BPSK): antipodal optimality, $P_e = Q\left(\sqrt{2E_b/N_0}\right)$, and $3\text{ dB}$ advantage over FSK/ASK

In **Binary Phase Shift Keying (BPSK)**, bit `1` sends $+A\cos(2\pi f_c t)$ (phase $0^\circ$) and bit `0` sends $-A\cos(2\pi f_c t) = A\cos(2\pi f_c t + \pi)$ (phase $180^\circ$):

$$s_1(t) = +\sqrt{E_b}\,\phi_1(t), \qquad s_2(t) = -\sqrt{E_b}\,\phi_1(t), \qquad \phi_1(t) = \sqrt{\frac{2}{T_b}}\cos(2\pi f_c t)$$

* **1D Antipodal Constellation & Distance:** $s_1 = +\sqrt{E_b}$, $s_2 = -\sqrt{E_b}$ (strictly antipodal: $\rho = -1$!) $\implies$
  $$d_{12} = 2\sqrt{E_b}$$
* **Optimal Coherent BER:**
  $$P_{e,\text{BPSK}} = Q\!\left(\frac{2\sqrt{E_b}}{\sqrt{2N_0}}\right) = \mathbf{Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right)}$$
* **Exact $3\text{ dB}$ Power Advantage:** Comparing $Q\!\big(\sqrt{2E_b/N_0}\big)$ (BPSK) against $Q\!\big(\sqrt{E_b/N_0}\big)$ (coherent BASK and coherent BFSK): to hit the **exact same BER**, BPSK needs exactly **half the average transmit power ($3.01\text{ dB}$ less $E_b/N_0$)**! Indeed, among *all* binary modulation schemes in AWGN, antipodal BPSK achieves the **absolute theoretical minimum BER**!
* **PSD & Bandwidth:** Shifting Polar NRZ up to $\pm f_c$ gives a **suppressed-carrier** spectrum (no impulses at $\pm f_c$!):
  $$S_{\text{BPSK}}(f) = \frac{E_b}{2}\Big[\operatorname{sinc}^2\!\big((f - f_c)T_b\big) + \operatorname{sinc}^2\!\big((f + f_c)T_b\big)\Big]$$
  Null-to-null passband bandwidth **$B_{\text{null}} = 2R_b$**; with Raised-Cosine shaping, $B_{\text{RF}} = R_b(1 + \alpha)$ (minimum Nyquist $B_{\min} = R_b$).

### 11.1.3 Coherent Binary Frequency Shift Keying (BFSK): orthogonal tone spacing ($\Delta f = 1/2T_b$), Sunde's FSK, and $P_e = Q\left(\sqrt{E_b/N_0}\right)$

In **Coherent BFSK**, bit `1` transmits a constant-envelope carrier at frequency $f_1$ and bit `0` transmits at frequency $f_2$:

$$s_1(t) = \sqrt{\frac{2E_b}{T_b}}\cos(2\pi f_1 t), \qquad s_2(t) = \sqrt{\frac{2E_b}{T_b}}\cos(2\pi f_2 t), \qquad 0 \le t \le T_b$$

#### Exact Minimum Orthogonal Frequency Spacing ($\Delta f = 1/(2T_b)$)

Compute the inner product $\langle s_1, s_2 \rangle$ (assuming $f_1 + f_2 \gg 1/T_b$ so the sum-frequency integral vanishes):

$$\int_{0}^{T_b} \cos(2\pi f_1 t)\cos(2\pi f_2 t)\,dt \approx \frac{1}{2}\int_{0}^{T_b} \cos\!\big(2\pi(f_1 - f_2)t\big)\,dt = \frac{\sin(2\pi \Delta f T_b)}{4\pi \Delta f}$$

This inner product equals **exact zero** (making $s_1 \perp s_2$) whenever $2\pi \Delta f T_b = k\pi$ ($k = 1, 2, \dots$), i.e., **$\Delta f = \dfrac{k}{2T_b}$**!
* **Minimum Coherent Orthogonal Spacing:** **$\Delta f_{\min,\text{coh}} = \dfrac{1}{2T_b} = \dfrac{R_b}{2}$** (used in **MSK**!).
* **Sunde's FSK** chooses $k = 2 \implies \Delta f = \dfrac{1}{T_b} = R_b$, which keeps phase continuous at bit boundaries and creates clean discrete spectral lines at $f_1, f_2$ for synchronization.
* **2D Orthogonal Constellation & BER:** With $\phi_1(t) = \sqrt{\frac{2}{T_b}}\cos(2\pi f_1 t)$ and $\phi_2(t) = \sqrt{\frac{2}{T_b}}\cos(2\pi f_2 t)$, $\mathbf{s}_1 = [\sqrt{E_b}, 0]^T$ and $\mathbf{s}_2 = [0, \sqrt{E_b}]^T \implies d_{12} = \sqrt{E_b + E_b} = \sqrt{2E_b}$!
  $$P_{e,\text{BFSK (coh)}} = Q\!\left(\frac{\sqrt{2E_b}}{\sqrt{2N_0}}\right) = \mathbf{Q\!\left(\sqrt{\frac{E_b}{N_0}}\right)}$$
* **Bandwidth:** Two overlapping $\operatorname{sinc}^2$ lobes centered at $f_1$ and $f_2$: $B_{\text{null}} = \Delta f + 2R_b$ (e.g., $3R_b$ for Sunde's FSK; $2.5R_b$ for $\Delta f = R_b/2$)—**wider than BPSK** and $3\text{ dB}$ worse in power!

![Figure 11.1](./assets/Figure-11.1.png)
> *Figure 11.1: Signal-space constellations and Voronoi decision boundaries for coherent BASK/OOK (1D, $d = \sqrt{2E_b}$), BPSK (1D antipodal, $d = 2\sqrt{E_b}$), Coherent BFSK (2D orthogonal, $d = \sqrt{2E_b}$), and Gray-coded QPSK (2D square, $d = \sqrt{2E_s} = 2\sqrt{E_b}$).*

---

## 11.2 Quadrature and $M$-ary Coherent Modulation Schemes

Binary BPSK achieves the best possible binary BER, *but* only delivers $1\text{ bit/s/Hz}$ of spectral efficiency (at $\alpha = 0$). How do Wi-Fi, 4G LTE, and 5G NR squeeze $2, 4, 6, 8,$ or $10\text{ bits/s/Hz}$ into precious radio spectrum? By packing $k = \log_2 M$ bits into each **$M$-ary passband symbol** of duration $T_s = k T_b$!

### 11.2.1 QPSK: two orthogonal BPSK streams, Gray coding, identical BER to BPSK with double spectral efficiency ($2\text{ bps/Hz}$)

**Quadrature Phase Shift Keying (QPSK)** transmits **two independent BPSK streams simultaneously**—one on the in-phase carrier $\phi_1(t) = \sqrt{\frac{2}{T_s}}\cos(2\pi f_c t)$ and the other on the quadrature carrier $\phi_2(t) = \sqrt{\frac{2}{T_s}}\sin(2\pi f_c t)$—packing **$k = 2$ bits per symbol** ($T_s = 2T_b$, $E_s = 2E_b$):

$$s_i(t) = \sqrt{\frac{2E_s}{T_s}}\cos\!\left(2\pi f_c t + (2i - 1)\frac{\pi}{4}\right) = \pm\sqrt{E_b}\,\phi_1(t) \pm \sqrt{E_b}\,\phi_2(t), \qquad i = 1, 2, 3, 4$$

Look at the four constellation points $(\pm\sqrt{E_b}, \pm\sqrt{E_b})$ sitting at the corners of a square of radius $\sqrt{E_s} = \sqrt{2E_b}$:

1. **Exact Symbol Error Probability ($P_s$):** Because the $I$-axis noise $n_1 \sim \mathcal{N}(0, N_0/2)$ and $Q$-axis noise $n_2 \sim \mathcal{N}(0, N_0/2)$ are **statistically independent**, a QPSK symbol is decoded **correctly** iff *both* orthogonal BPSK axes are decoded correctly simultaneously!
   $$P_c = \left[1 - Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right)\right]^2$$
   $$P_{s,\text{QPSK}} = 1 - P_c = \mathbf{2\,Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right) - Q^2\!\left(\sqrt{\frac{2E_b}{N_0}}\right)} \approx 2\,Q\!\left(\sqrt{\frac{E_s}{N_0}}\right)$$
2. **Gray Coding & Exact Bit Error Probability ($P_b$):** Assign adjacent constellation corners labels that differ in **only 1 bit** (`00`, `01`, `11`, `10` going around the circle—**Gray Coding**!). Because each axis independently carries 1 bit of the Gray label, an error on the $I$-axis flips *only* the first bit and an error on the $Q$-axis flips *only* the second bit! Therefore, the **exact BER of Gray-coded QPSK** is:
   $$P_{b,\text{QPSK}} = \mathbf{Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right)} = P_{b,\text{BPSK}}!$$

> [!tip] The Miracle of QPSK!
> **QPSK achieves the EXACT SAME Bit Error Rate as BPSK at the exact same $E_b/N_0$, while cutting the required RF bandwidth IN HALF ($B_{\text{null}} = R_b$ vs. $2R_b$; spectral efficiency $= 2\text{ bps/Hz}$ vs. $1\text{ bps/Hz}$)!** That is why QPSK is the universal workhorse of satellite, GPS, and cellular control channels.

### 11.2.2 Offset QPSK (OQPSK) and $\pi/4$-QPSK (reducing $180^\circ$ phase transitions for nonlinear amplifiers)

In ordinary QPSK, if *both* the $I$ bit and $Q$ bit flip simultaneously (e.g., `00` $\to$ `11`), the carrier phase jumps by **$180^\circ$**, forcing the filtered waveform's envelope straight through **zero**! When a zero-crossing envelope passes through a nonlinear satellite/handset power amplifier (TWTA/SSPA), clipping causes **spectral regrowth** (splattering interference into adjacent radio channels!).

Two clever variants prevent $180^\circ$ phase jumps:
1. **Offset QPSK (OQPSK / Staggered QPSK):** Delays the $Q$-branch bitstream by exactly **half a symbol ($T_b = T_s/2$)** relative to the $I$-branch! Now $I$ and $Q$ can *never* switch at the same instant, so phase transitions are strictly restricted to **$\pm 90^\circ$ max**—keeping envelope fluctuations small while preserving the **exact same BER and PSD** as QPSK!
2. **$\pi/4$-QPSK:** Alternates every symbol between *two* QPSK constellations rotated by $45^\circ$ ($\pi/4$) from each other! Result:
   * Maximum phase jump is capped at **$\pm 135^\circ$** (never $180^\circ$, avoiding envelope zeros!).
   * Minimum phase jump is **$\pm 45^\circ$** (never $0^\circ$!)—guaranteeing a phase transition in **every single symbol** for easy clock recovery and supporting simple **differential detection** ($\pi/4$-DQPSK, used in 2G IS-136 / TETRA)!

### 11.2.3 $M$-ary PSK ($M$-PSK): circular constellation, symbol error probability $P_s \approx 2Q\left(\sqrt{\frac{2E_s}{N_0}}\sin\frac{\pi}{M}\right)$, and power penalty

Generalizing QPSK to $M = 2^k$ equally spaced phase points around a single circle of radius $\sqrt{E_s}$ gives **$M$-PSK**:

$$s_i(t) = \sqrt{\frac{2E_s}{T_s}}\cos\!\left(2\pi f_c t + \frac{2\pi i}{M}\right), \qquad i = 0, 1, \dots, M-1$$

* **Minimum Euclidean Distance ($d_{\min}$):** By basic circle chord geometry, two adjacent points separated by angle $\frac{2\pi}{M}$ on a circle of radius $\sqrt{E_s}$ have chord length:
  $$d_{\min} = 2\sqrt{E_s}\,\sin\!\left(\frac{\pi}{M}\right)$$
* **Symbol & Bit Error Probability (Nearest-Neighbor Approximation, exact for $M=2$, very tight for $M \ge 4$):** Each point has exactly $2$ nearest neighbors at distance $d_{\min}$, so by §10.3.4:
  $$P_{s,M\text{-PSK}} \approx 2\,Q\!\left(\frac{d_{\min}}{\sqrt{2N_0}}\right) = \mathbf{2\,Q\!\left(\sqrt{\frac{2E_s}{N_0}}\sin\frac{\pi}{M}\right)} = 2\,Q\!\left(\sqrt{\frac{2(\log_2 M)E_b}{N_0}}\sin\frac{\pi}{M}\right)$$
  With **Gray coding** (nearest-neighbor symbol error flips only $1$ of the $\log_2 M$ bits):
  $$P_{b,M\text{-PSK}} \approx \frac{P_s}{\log_2 M}$$
* **Bandwidth Efficiency vs. Power Penalty:** Null passband bandwidth drops to $B_{\text{null}} = 2R_s = \dfrac{2R_b}{\log_2 M}$ (spectral efficiency grows as $\log_2 M\text{ bps/Hz}$!). **However**, squeezing $M$ points onto one circle shrinks $\sin(\pi/M)$ rapidly for $M \ge 8$:
  - $8\text{-PSK}$ needs **$3.6\text{ dB}$ more $E_b/N_0$** than QPSK!
  - $16\text{-PSK}$ needs **$8.2\text{ dB}$ more $E_b/N_0$** than QPSK!
  Why waste the whole empty interior of the circle when we can pack points across a 2D grid?! Enter **$M$-QAM**!

### 11.2.4 $M$-ary QAM (16-QAM, 64-QAM): rectangular lattice, average energy $E_{\text{avg}}$, exact square-QAM $P_s$, and superiority over $M$-PSK for $M \ge 8$

**$M$-ary Quadrature Amplitude Modulation ($M$-QAM)** modulates **both** amplitude and phase simultaneously by sending two independent $\sqrt{M}$-level PAM streams on $\phi_1(t)$ and $\phi_2(t)$! For square $M$-QAM ($M = 4, 16, 64, 256$; $L = \sqrt{M}$ levels per axis: $\{\pm d, \pm 3d, \dots, \pm (L-1)d\}$, so $d_{\min} = 2d$):

1. **Exact Average Symbol Energy ($E_{\text{avg}} = E_s$):**
   On each axis, the mean-square coordinate of $L$ uniform odd levels $\{\pm 1, \pm 3, \dots, \pm(L-1)\}$ scaled by $d$ is $\frac{L^2 - 1}{3}d^2$. Summing $I$ and $Q$ axes gives:
   $$E_s = E_{\text{avg}} = \frac{2(M - 1)}{3}\,d^2 \iff d = \sqrt{\frac{3E_s}{2(M - 1)}}, \qquad d_{\min} = 2d = \sqrt{\frac{6E_s}{M - 1}}$$
   Check for **16-QAM** ($M = 16$, $d_{\min} = 2d$): points sit at $(\pm d, \pm d)$ [$E = 2d^2$, 4 pts], $(\pm 3d, \pm d)$ & $(\pm d, \pm 3d)$ [$E = 10d^2$, 8 pts], and $(\pm 3d, \pm 3d)$ [$E = 18d^2$, 4 pts]:
   $$E_s = \frac{4(2d^2) + 8(10d^2) + 4(18d^2)}{16} = \frac{160 d^2}{16} = \mathbf{10\,d^2} = \frac{2(15)}{3}d^2 \quad \checkmark$$
2. **Exact Symbol Error Probability for Square $M$-QAM:** Because $I$ and $Q$ are two independent $\sqrt{M}$-PAM streams, each axis has exact 1D PAM error probability $P_{\sqrt{M}} = 2\left(1 - \frac{1}{\sqrt{M}}\right)Q\!\left(\sqrt{\frac{3E_s}{(M-1)N_0}}\right)$! Hence:
   $$P_{s, M\text{-QAM}} = 1 - \big(1 - P_{\sqrt{M}}\big)^2 \approx \mathbf{4\left(1 - \frac{1}{\sqrt{M}}\right)Q\!\left(\sqrt{\frac{3E_s}{(M - 1)N_0}}\right)}$$
   And with Gray coding, $P_b \approx P_s / \log_2 M$.
3. **Why 16-QAM Crushes 16-PSK by $> 4\text{ dB}$!** Compare $d_{\min}^2 / E_s$ at $M = 16$:
   * **16-QAM:** $d_{\min}^2 / E_s = \dfrac{6}{16 - 1} = \mathbf{0.400}$
   * **16-PSK:** $d_{\min}^2 / E_s = 4\sin^2(\pi/16) = \mathbf{0.1522}$
   * **Exact Asymptotic Power Advantage of 16-QAM over 16-PSK:**
     $$10\log_{10}\!\left(\frac{0.400}{0.1522}\right) = \mathbf{+4.20\text{ dB!}}$$
   At $64$-ary, $64\text{-QAM}$ beats $64\text{-PSK}$ by a massive **$+9.95\text{ dB}$**! That is why every high-speed standard (Wi-Fi, 4G/5G, DOCSIS cable, DVB-C) switches to **$M$-QAM** for all $M \ge 16$ (accepting a slightly higher Peak-to-Average Power Ratio requiring linear amplifiers).

![Figure 11.2](./assets/Figure-11.2.png)
> *Figure 11.2: 16-PSK (circular, tightly crowded spacing $d_{\min}$) vs. 16-QAM (rectangular lattice, $4.2\text{ dB}$ larger $d_{\min}^2/E_s$) at equal average symbol energy $E_s$.*

### 11.2.5 $M$-ary Orthogonal FSK ($M$-FSK): power efficiency improving with $M$ at the expense of bandwidth

What if you have **plenty of bandwidth** and **almost zero battery power** (deep-space Voyager probe, LoRa IoT)? Use **$M$-ary Orthogonal FSK**: $M$ mutually orthogonal tones spaced by $\Delta f = \frac{1}{2T_s}$ (coherent) or $\frac{1}{T_s}$ (non-coherent), living in an **$M$-dimensional** space where *every* pair of points is separated by $d_{ik} = \sqrt{2E_s} = \sqrt{2(\log_2 M)E_b}$!

* **Union Bound on Symbol Error Probability:** Each point has $(M - 1)$ equidistant neighbors:
  $$P_{s, M\text{-FSK}} \le (M - 1)\,Q\!\left(\sqrt{\frac{(\log_2 M)E_b}{N_0}}\right), \qquad P_b = \frac{M/2}{M - 1}\,P_s$$
* **Amazing Power–Bandwidth Trade-Off:** Unlike $M$-PSK and $M$-QAM (where increasing $M$ *hurts* $E_b/N_0$ to save bandwidth), in **$M$-FSK increasing $M$ REDUCES the required $E_b/N_0$**—in fact, as $M \to \infty$, coherent $M$-FSK asymptotically reaches the **ultimate Shannon Limit $E_b/N_0 = \ln 2 = -1.59\text{ dB}$** (Chapter 14)!! The catch? Its required bandwidth explodes exponentially as $B \approx \dfrac{M}{2\log_2 M}R_b$!

---

## 11.3 Continuous-Phase Modulation: MSK and GMSK

### 11.3.1 Continuous-Phase FSK (CPFSK) and Minimum Shift Keying (MSK, $h = 0.5$) with half-sinusoid pulse shaping

Ordinary FSK switching abruptly between two free-running oscillators creates harsh phase discontinuities at bit edges, causing wide spectral sidelobes that decay slowly as $1/f^2$. **Continuous-Phase FSK (CPFSK)** drives a single VCO so the phase $\theta(t)$ changes smoothly and continuously across bit transitions! Its **modulation index** is defined as:

$$h = (f_1 - f_2)T_b = \Delta f \cdot T_b$$

Setting $h = \mathbf{0.5}$ ($\Delta f = \frac{1}{2T_b}$, the *minimum* spacing for coherent orthogonality!) produces **Minimum Shift Keying (MSK)**—a truly remarkable waveform that is simultaneously **CPFSK ($h=0.5$)** AND **OQPSK shaped by half-sinusoid pulses**!

Writing the MSK signal over $[0, T_b]$ with carrier $f_c = (f_1 + f_2)/2$ and bits $b_k \in \{+1, -1\}$:

$$s_{\text{MSK}}(t) = \sqrt{\frac{2E_b}{T_b}}\cos\!\left(2\pi f_c t + b_k\frac{\pi t}{2T_b} + \phi_k\right)$$

Expanding via $\cos(A + B)$ transforms MSK cleanly into **half-sinusoid pulse-shaped OQPSK**:

$$s_{\text{MSK}}(t) = a_I(t)\cos\!\left(\frac{\pi t}{2T_b}\right)\cos(2\pi f_c t) + a_Q(t)\sin\!\left(\frac{\pi t}{2T_b}\right)\sin(2\pi f_c t)$$

where $a_I(t)$ and $a_Q(t)$ are staggered $\pm 1$ bit streams of symbol duration $2T_b$! Notice that $\cos^2(\frac{\pi t}{2T_b}) + \sin^2(\frac{\pi t}{2T_b}) \equiv 1$ at *every* instant $t$—guaranteeing a **100% flat constant envelope**!

![Figure 11.3](./assets/Figure-11.3.png)
> *Figure 11.3: MSK phase-trellis diagram showing continuous linear phase ramps of $\pm\pi/2$ per bit interval $T_b$, alongside its PSD comparison against BPSK and QPSK illustrating MSK's ultra-fast $1/f^4$ sidelobe decay.*

### 11.3.2 MSK properties: constant envelope, rapid $1/f^4$ sidelobe decay, and BPSK-equivalent BER

1. **Strictly Constant Envelope:** Permits high-efficiency nonlinear Class-C amplifiers with zero spectral regrowth!
2. **Rapid Spectral Roll-Off ($1/f^4$):** Because the phase is continuous with smooth half-sinusoid I/Q shaping, MSK's main lobe is slightly wider than QPSK's ($1.5R_b$ null-to-null vs. $1.0R_b$ for QPSK), **but** its out-of-band sidelobes plunge as **$1/f^4$** (compared to slow $1/f^2$ for BPSK/QPSK)—meaning **$99\%$ of MSK power fits inside just $1.2R_b$** (vs. $8R_b$ for unfiltered QPSK!).
3. **Optimal BPSK-Equivalent BER:** When coherently demodulated over a full $2T_b$ observation window using matched half-sinusoid I/Q correlators, MSK achieves:
   $$P_{b,\text{MSK}} = \mathbf{Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right)} \qquad (\text{exact match to BPSK and QPSK!})$$

### 11.3.3 Gaussian Minimum Shift Keying (GMSK) used in GSM

Even though MSK's phase is continuous, its *frequency* still jumps abruptly at bit transitions ($+1/(4T_b) \leftrightarrow -1/(4T_b)$). **Gaussian MSK (GMSK)**—the modulation powering global **2G GSM** cellular networks and **Bluetooth**—passes the NRZ bitstream through a **Gaussian low-pass pre-modulation filter** (characterized by normalized bandwidth-time product **$BT_b$**, e.g., $BT_b = 0.3$ in GSM) *before* feeding the FM modulator!
* **Gain:** Makes both phase *and* frequency infinitely smooth, slashing out-of-band adjacent-channel emissions by $> 60\text{ dB}$ while preserving a 100% constant envelope!
* **Trade-off:** Filtering smears pulses across adjacent bits, introducing a small controlled ISI that costs roughly **$0.5\text{–}1.0\text{ dB}$** in $E_b/N_0$ (recovered via a Viterbi MLSE equalizer in GSM receivers).

---

## 11.4 Non-Coherent and Differentially Coherent Modulation

Coherent receivers (BPSK, QPSK, QAM) require locking a local oscillator to the exact incoming carrier phase—which becomes hard or expensive in rapidly fading mobile channels or ultra-cheap IoT nodes. **Differential** and **Non-Coherent** receivers eliminate carrier phase recovery completely, paying only a modest $1\text{–}3\text{ dB}$ SNR penalty!

### 11.4.1 Differential PSK (DPSK): differential encoding, suboptimal/optimal receiver, and $P_e = \frac{1}{2}e^{-E_b/N_0}$

**Intuition:** Instead of comparing the received carrier phase against an absolute local oscillator (whose phase we don't know!), **use the PREVIOUS received symbol's carrier phase as the phase reference for the CURRENT symbol!** Provided the unknown channel phase $\theta$ stays roughly constant over two adjacent bits ($2T_b$), it cancels out automatically!

1. **Differential Encoding at Transmitter:** Let input data bits be $\{b_k\} \in \{0, 1\}$. Generate differentially encoded bits $\{d_k\}$ starting from an arbitrary reference bit $d_0$:
   $$d_k = \overline{b_k \oplus d_{k-1}} \quad (\text{or } d_k = b_k \oplus d_{k-1})$$
   Under the XNOR convention: **`1` $\implies$ NO phase change** ($d_k = d_{k-1}$); **`0` $\implies$ $180^\circ$ phase flip** ($d_k \ne d_{k-1}$). Then BPSK-modulate $\{d_k\}$.
2. **DPSK Receiver (1-Bit Delay & Correlate):** Multiplies the received waveform $r(t)$ by a 1-bit delayed version $r(t - T_b)$ (or computes the dot product of successive matched-filter complex baseband samples $\operatorname{Re}\{z_k z_{k-1}^*\}$) and compares against threshold $0$!

```mermaid
flowchart LR
    RX["Received r(t)"] --> BPF["Matched Bandpass Filter"] --> SPLIT((" "))
    SPLIT --> MUL(("×"))
    SPLIT --> DLY["Delay T_b"] --> MUL
    MUL --> INT["Integrate / LPF"] --> SLICER["Compare to 0 → b̂_k"]
```

3. **Exact Optimal DPSK Bit Error Probability:** Notice why DPSK is slightly noisier than coherent BPSK: *both* $z_k$ AND the reference $z_{k-1}$ contain AWGN! Treating $(s_1, s_2)$ over the $2T_b$ pair as non-coherent orthogonal signals of energy $2E_b$ yields the celebrated exact result:
   $$P_{b,\text{DPSK}} = \mathbf{\frac{1}{2}\exp\!\left(-\frac{E_b}{N_0}\right)}$$
   Compare at high SNR ($P_b = 10^{-5}$):
   * Coherent BPSK needs $E_b/N_0 = \mathbf{9.6\text{ dB}}$.
   * Optimal DPSK needs $E_b/N_0 = \mathbf{10.3\text{ dB}}$—only **$0.7\text{ dB}$ penalty** for completely eliminating the carrier-recovery PLL! (Note: because each noisy bit affects *two* adjacent comparisons, DPSK errors tend to occur in **pairs**!)

### 11.4.2 Non-coherent BFSK (envelope/square-law detector): derivation of $P_e = \frac{1}{2}e^{-E_b/(2N_0)}$ and tone spacing $\Delta f = 1/T_b$

What if we cannot assume the carrier phase stays constant even across adjacent bits? Use **Non-Coherent BFSK**!
* **Minimum Non-Coherent Orthogonal Tone Spacing:** To guarantee zero energy leakage from tone $f_1$ into the envelope detector of tone $f_2$ **for ANY unknown random phase $\theta \in [0, 2\pi)$**, *both* the $\cos$ and $\sin$ quadratures must be orthogonal—doubling the minimum tone separation from $1/(2T_b)$ to:
  $$\Delta f_{\min,\text{non-coh}} = \frac{1}{T_b} = R_b$$
* **Optimal Non-Coherent Receiver Architecture:** Two parallel quadrature matched-filter **envelope (or square-law) detectors** tuned to $f_1$ and $f_2$, outputting envelopes $R_1 = \sqrt{r_{1I}^2 + r_{1Q}^2}$ and $R_2 = \sqrt{r_{2I}^2 + r_{2Q}^2}$, deciding $\hat{m} = 1$ if $R_1 > R_2$ and $\hat{m} = 0$ otherwise!

![Figure 11.4](./assets/Figure-11.4.png)
> *Figure 11.4: Optimal Non-Coherent BFSK quadrature envelope receiver computing $R_1$ and $R_2$ via in-phase/quadrature correlators to achieve phase-invariant detection.*

#### Exact Derivation of $P_e = \frac{1}{2}e^{-E_b / (2N_0)}$

Suppose $s_1(t)$ (frequency $f_1$) was transmitted with unknown phase $\theta$:
* Branch 2 (wrong tone) sees **pure noise** ($I, Q \sim \mathcal{N}(0, \sigma^2)$ with $\sigma^2 = N_0/2$): its envelope $R_2$ is **Rayleigh-distributed** (§5.3.3)!
* Branch 1 (true tone) sees **signal ($\sqrt{E_b}$) + noise**: its envelope $R_1$ is **Rician-distributed** (§5.3.3)!
* An error occurs iff $R_2 > R_1$:
  $$P_e = P(R_2 > R_1 \mid s_1) = \int_{0}^{\infty} f_{R_1}(r_1)\left[\int_{r_1}^{\infty} f_{R_2}(r_2)\,dr_2\right]dr_1$$
  Because the Rayleigh tail integral is simply $\int_{r_1}^{\infty} \frac{r_2}{\sigma^2}e^{-r_2^2/(2\sigma^2)}\,dr_2 = e^{-r_1^2/(2\sigma^2)}$, substituting $f_{R_1}(r_1)$ gives:
  $$P_e = \int_{0}^{\infty} \frac{r_1}{\sigma^2}\exp\!\left(-\frac{2r_1^2 + E_b}{2\sigma^2}\right) I_0\!\left(\frac{r_1\sqrt{E_b}}{\sigma^2}\right)dr_1$$
  Changing variables $u = \sqrt{2}\,r_1$ and factoring out $\frac{1}{2}e^{-E_b/(4\sigma^2)}$ turns the remaining integral into a normalized Rician PDF whose total integral equals **$1$**! Substituting $\sigma^2 = N_0/2$ ($4\sigma^2 = 2N_0$) yields the famous exact result:

$$P_{e,\text{BFSK (non-coh)}} = \mathbf{\frac{1}{2}\exp\!\left(-\frac{E_b}{2N_0}\right)}$$

Notice immediately: **Non-Coherent BFSK is EXACTLY $3\text{ dB}$ worse than DPSK** ($E_b/(2N_0)$ vs. $E_b/N_0$), and only $\approx 1\text{ dB}$ worse than Coherent BFSK at $P_e = 10^{-5}$!

### 11.4.3 Non-coherent BASK and master comparative table of all digital modulation schemes (BER, bandwidth efficiency, power efficiency)

* **Non-Coherent BASK (OOK Envelope Detector):** Compares a single envelope detector $R$ against an adaptive threshold $\gamma_{\text{th}} \approx \sqrt{E_b/2}$ (which unfortunately depends on signal amplitude $A$, making OOK vulnerable to fading!). At high SNR, its BER is approximately:
  $$P_{e,\text{BASK (non-coh)}} \approx \frac{1}{2}\exp\!\left(-\frac{E_b}{2N_0}\right) \qquad (\text{ties Non-Coherent BFSK at high SNR!})$$

![Figure 11.5](./assets/Figure-11.5.png)
> *Figure 11.5: Waterfall BER curves ($P_b$ vs. $E_b/N_0$ in dB) comparing Coherent BPSK/QPSK/MSK, Optimal DPSK, Coherent BFSK/BASK, Non-Coherent BFSK, 16-QAM, and 16-PSK.*

#### Worked Example 11.1: Comparing BPSK, QPSK, 16-QAM, and DPSK Power & Bandwidth (GATE Master Problem)

**Problem:** A digital wireless link must deliver $R_b = 20\text{ Mbps}$ over a passband channel with Raised-Cosine shaping ($\alpha = 0.25$) at a target bit error probability $P_b = 10^{-5}$. (Use $Q(4.265) = 10^{-5}$, $Q(4.417) = 5 \times 10^{-6}$, $Q(4.482) = 3.7 \times 10^{-6}$, and $\ln(2 \times 10^{-5}) = -10.82$.)
Compute the **required passband RF bandwidth $B_{\text{RF}}$** and **required $E_b/N_0$ (in dB)** for: (a) Coherent BPSK, (b) Coherent QPSK, (c) Optimal DPSK, and (d) Coherent 16-QAM.

**Solution:**
Recall passband RC bandwidth $B_{\text{RF}} = R_s(1 + \alpha) = \dfrac{R_b}{\log_2 M}(1.25)$:
1. **Coherent BPSK ($M = 2$, $k = 1$):**
   * $B_{\text{RF}} = 20 \times 1.25 = \mathbf{25.0\text{ MHz}}$.
   * $Q\!\big(\sqrt{2E_b/N_0}\big) = 10^{-5} \implies \sqrt{2E_b/N_0} = 4.265 \implies E_b/N_0 = \dfrac{4.265^2}{2} = 9.095 \implies \mathbf{9.59\text{ dB}}$.
2. **Coherent QPSK ($M = 4$, $k = 2$):**
   * $B_{\text{RF}} = \frac{20}{2} \times 1.25 = \mathbf{12.5\text{ MHz}}$ (half of BPSK!).
   * Exact same BER formula as BPSK $\implies E_b/N_0 = \mathbf{9.59\text{ dB}}$!
3. **Optimal DPSK ($M = 2$, $k = 1$):**
   * $B_{\text{RF}} = \mathbf{25.0\text{ MHz}}$.
   * $\frac{1}{2}e^{-E_b/N_0} = 10^{-5} \implies E_b/N_0 = -\ln(2 \times 10^{-5}) = 10.82 \implies \mathbf{10.34\text{ dB}}$ (just $0.75\text{ dB}$ penalty!).
4. **Coherent 16-QAM ($M = 16$, $k = 4$, $E_s = 4E_b$):**
   * $B_{\text{RF}} = \frac{20}{4} \times 1.25 = \mathbf{6.25\text{ MHz}}$ (one-fourth of BPSK!).
   * $P_b \approx \frac{1}{4}\cdot 4\left(1 - \frac{1}{4}\right)Q\!\left(\sqrt{\frac{3(4E_b)}{15 N_0}}\right) = \frac{3}{4}Q\!\left(\sqrt{\frac{4E_b}{5N_0}}\right) = 10^{-5} \implies Q\!\left(\sqrt{\frac{4E_b}{5N_0}}\right) = 1.333 \times 10^{-5}$ (argument $\approx 4.20$).
   * $\frac{4E_b}{5N_0} \approx 4.20^2 = 17.64 \implies E_b/N_0 \approx 22.05 \implies \mathbf{13.43\text{ dB}}$ ($3.84\text{ dB}$ more power buys a **$4\times$ reduction in bandwidth**!).

![Figure 11.6](./assets/Figure-11.6.png)
> *Figure 11.6: Power–bandwidth trade-off map plotting spectral efficiency $\eta = R_b/B$ (bps/Hz) vs. required $E_b/N_0$ (dB) at $P_b = 10^{-5}$ for BPSK, QPSK, 8-PSK, 16-QAM, 64-QAM, DPSK, and $M$-FSK.*

#### Master Comparative Table of Digital Passband Modulation Schemes

| Scheme | Dim. $N$ | Exact / Approx. BER ($P_b$) | Min. Passband BW ($B_{\min}$, $\alpha=0$) | Null-to-Null BW ($B_{\text{null}}$) | Spectral Eff. ($\eta = R_b/B_{\min}$) | $E_b/N_0$ for $P_b=10^{-5}$ | Constant Envelope? |
| :--- | :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| **Coherent BASK (OOK)** | $1$ | $Q\!\left(\sqrt{E_b/N_0}\right)$ | $R_b$ | $2R_b$ | $1$ | $12.6\text{ dB}$ | No |
| **Non-Coh. BASK** | $1$ | $\approx \frac{1}{2}e^{-E_b/(2N_0)}$ | $R_b$ | $2R_b$ | $1$ | $13.4\text{ dB}$ | No |
| **Coherent BPSK** | $1$ | $Q\!\left(\sqrt{2E_b/N_0}\right)$ | $R_b$ | $2R_b$ | $1$ | **$9.6\text{ dB}$** | Yes (unfiltered) |
| **Optimal DPSK** | $1$ | $\frac{1}{2}e^{-E_b/N_0}$ | $R_b$ | $2R_b$ | $1$ | $10.3\text{ dB}$ | Yes (unfiltered) |
| **Coherent BFSK** | $2$ | $Q\!\left(\sqrt{E_b/N_0}\right)$ | $\Delta f + R_b$ | $\Delta f + 2R_b$ | $< 0.67$ | $12.6\text{ dB}$ | Yes |
| **Non-Coh. BFSK** | $2$ | $\frac{1}{2}e^{-E_b/(2N_0)}$ | $2R_b$ | $3R_b$ | $0.5$ | $13.4\text{ dB}$ | Yes |
| **Coherent QPSK / OQPSK** | $2$ | $Q\!\left(\sqrt{2E_b/N_0}\right)$ | $R_b/2$ | $R_b$ | **$2$** | **$9.6\text{ dB}$** | Near (OQPSK) |
| **MSK** | $2$ | $Q\!\left(\sqrt{2E_b/N_0}\right)$ | $\approx 0.6R_b$ ($99\%$: $1.2R_b$) | $1.5R_b$ | $\approx 1.67$ | **$9.6\text{ dB}$** | **Strictly Yes** |
| **8-PSK (Gray)** | $2$ | $\approx \frac{2}{3}Q\!\big(\sqrt{6\sin^2(\pi/8)\,E_b/N_0}\big)$ | $R_b/3$ | $2R_b/3$ | $3$ | $13.0\text{ dB}$ | Yes |
| **16-QAM (Gray)** | $2$ | $\approx \frac{3}{4}Q\!\left(\sqrt{\frac{4}{5}E_b/N_0}\right)$ | $R_b/4$ | $R_b/2$ | **$4$** | $13.4\text{ dB}$ | No |
| **64-QAM (Gray)** | $2$ | $\approx \frac{7}{12}Q\!\left(\sqrt{\frac{2}{7}E_b/N_0}\right)$ | $R_b/6$ | $R_b/3$ | **$6$** | $17.8\text{ dB}$ | No |
| **Coherent $M$-FSK** | $M$ | $\le \frac{M}{2}Q\!\big(\sqrt{(\log_2 M)E_b/N_0}\big)$ | $\frac{M}{2\log_2 M}R_b$ | $\approx \frac{M+3}{2\log_2 M}R_b$ | $\frac{2\log_2 M}{M}$ | Drops toward $-1.59\text{ dB}$! | **Strictly Yes** |

---

## Chapter 11 Summary & Key Formulas

| Modulation Family | Core Formulas | Key Insight |
| :--- | :--- | :--- |
| **Binary Coherent** | BPSK: $Q(\sqrt{2E_b/N_0})$; BFSK/BASK: $Q(\sqrt{E_b/N_0})$ | BPSK beats BFSK & BASK by exact $3\text{ dB}$; coherent BFSK needs $\Delta f = 1/(2T_b)$. |
| **QPSK & Variants** | $P_b = Q(\sqrt{2E_b/N_0})$ (Gray); $P_s = 2Q - Q^2$; $B_{\text{null}} = R_b$ | Same BER as BPSK in half the bandwidth! OQPSK / $\pi/4$-QPSK prevent $180^\circ$ flips. |
| **$M$-PSK vs. $M$-QAM** | $M$-PSK: $d_{\min} = 2\sqrt{E_s}\sin\frac{\pi}{M}$; Square $M$-QAM: $d_{\min} = \sqrt{\frac{6E_s}{M-1}}$ | 16-QAM beats 16-PSK by **$4.2\text{ dB}$**; 64-QAM beats 64-PSK by **$10\text{ dB}$**. |
| **MSK & GMSK** | CPFSK with $h = 0.5$ = half-sinusoid OQPSK; $P_b = Q(\sqrt{2E_b/N_0})$ | Strictly constant envelope + $1/f^4$ sidelobes; GMSK ($BT_b=0.3$) powers GSM. |
| **DPSK & Non-Coherent** | DPSK: $\frac{1}{2}e^{-E_b/N_0}$; Non-Coh. BFSK: $\frac{1}{2}e^{-E_b/(2N_0)}$ ($\Delta f = 1/T_b$) | No carrier PLL needed; DPSK costs only $\approx 0.7\text{ dB}$ vs. BPSK at $10^{-5}$. |

---

[[INDEX|← Syllabus]] | [[10-Geometric-Signal-Space-Matched-Filter-and-Optimal-Detection|← Previous]] | [[12-Synchronization-and-RF-Link-Budget-Fundamentals|Next →]] | [[CHEATSHEET|Cheat Sheet]]
