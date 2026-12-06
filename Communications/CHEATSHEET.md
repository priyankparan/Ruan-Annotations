---
subject: "Communications"
status: complete
tags:
  - ec
  - communications
  - cheatsheet
---

[[INDEX|← Syllabus]] | [[01-Introduction-to-Communication-Systems-and-Spectral-Review|Chapter 1]] | [[20-Satellite-Communications|Chapter 20]]

# Communications — Master Cheatsheet

## 1. Signal & Spectral Review, Baseband Equivalent & Hilbert Transform (Ch. 1)

* **Energy, Power & Parseval's Theorem:**
  $$E_x = \int_{-\infty}^{\infty} |x(t)|^2 dt = \int_{-\infty}^{\infty} |X(f)|^2 df; \qquad P_x = \lim_{T\to\infty}\frac{1}{T}\int_{-T/2}^{T/2} |x(t)|^2 dt = \int_{-\infty}^{\infty} S_x(f)\,df$$
* **Hilbert Transform, Pre-Envelope & Complex Envelope:**
  $$\hat{x}(t) = x(t) * \frac{1}{\pi t} \iff \hat{X}(f) = -j\operatorname{sgn}(f)\,X(f); \qquad x_+(t) = x(t) + j\hat{x}(t) \iff X_+(f) = 2u(f)X(f)$$
  $$s(t) = \operatorname{Re}\big\{\tilde{s}(t)e^{j2\pi f_c t}\big\} = s_I(t)\cos(2\pi f_c t) - s_Q(t)\sin(2\pi f_c t), \qquad P_s = \frac{1}{2}P_{\tilde{s}} = \frac{1}{2}\big(P_{s_I} + P_{s_Q}\big)$$
* **Distortionless LTI Transmission & Bandwidth:** $H(f) = K e^{-j2\pi f t_0}$ (flat amplitude, linear phase $\implies$ constant group delay $\tau_g = -\frac{1}{2\pi}\frac{d\theta}{df} = t_0$).

## 2. Analog Modulation: AM, DSB-SC, SSB, VSB & Angle (FM/PM) (Ch. 2–4)

* **Amplitude Modulation Comparison (Message $m(t)$ with bandwidth $W$):**

| Scheme | Time-Domain Signal $s(t)$ | Bandwidth $B_T$ | Power / Efficiency (Single-Tone $\mu$) | Demodulation |
| :--- | :--- | :---: | :--- | :--- |
| **Conventional AM** | $A_c[1 + k_a m(t)]\cos\omega_c t$ | $2W$ | $P_t = P_c\big(1 + \frac{\mu^2}{2}\big),\ \eta = \frac{\mu^2}{2+\mu^2} \le 33.3\%$ | Envelope detector ($|k_a m(t)| \le 1$) |
| **DSB-SC** | $A_c m(t)\cos\omega_c t$ | $2W$ | $P_t = \frac{A_c^2}{2}P_m,\ \eta = 100\%$ | Coherent / Costas loop |
| **SSB-SC (USB/LSB)** | $\frac{A_c}{2}[m(t)\cos\omega_c t \mp \hat{m}(t)\sin\omega_c t]$ | $W$ | $P_t = \frac{A_c^2}{4}P_m,\ \eta = 100\%$ | Coherent (carrier sync) |
| **VSB** | DSB-SC passed through $H_V(f)$ | $W + f_v$ | $H_V(f_c + f) + H_V(f_c - f) = 2H_V(f_c)$ | Coherent (or envelope with carrier) |

* **Envelope Detector RC Criterion (Single-Tone $f_m$, Index $\mu$):**
  $$\frac{1}{f_c} \ll RC \le \frac{\sqrt{1 - \mu^2}}{2\pi f_m \mu} \qquad \text{(avoids diagonal clipping)}$$
* **Angle Modulation (PM & FM, Constant Envelope $P_t = A_c^2/2$):**
  $$s_{\text{PM}}(t) = A_c\cos\big(\omega_c t + k_p m(t)\big), \qquad s_{\text{FM}}(t) = A_c\cos\!\left(\omega_c t + 2\pi k_f \int_{-\infty}^t m(\tau)\,d\tau\right)$$
  $$\Delta f = k_f |m(t)|_{\max}, \qquad \beta = \frac{\Delta f}{f_m}\text{ (single-tone)}, \qquad D = \frac{\Delta f}{W}\text{ (deviation ratio)}$$
  $$s_{\text{FM}}(t) = A_c \sum_{n=-\infty}^{\infty} J_n(\beta)\cos\big((\omega_c + n\omega_m)t\big), \qquad \sum_{n=-\infty}^{\infty} J_n^2(\beta) = 1$$
* **Carson's Rule & Armstrong Indirect FM:**
  $$B_{\text{FM}} = 2(\Delta f + W) = 2(D + 1)W \qquad (\text{NBFM } \beta \ll 1 \implies B_T \approx 2W;\ \text{WBFM } \beta \gg 1 \implies B_T \approx 2\Delta f)$$
  * Frequency multiplier ($\times n$): scales both $f_c$ and $\Delta f$ (and $\beta$) by $n$. Mixer: shifts $f_c$ only ($\Delta f, \beta$ unchanged!).
* **Superheterodyne Receiver (High-Side Injection $f_{\text{LO}} = f_s + f_{\text{IF}}$):**
  $$f_{\text{im}} = f_s + 2 f_{\text{IF}}, \qquad \text{IRR} = \sqrt{1 + Q^2 \rho^2}, \quad \rho = \frac{f_{\text{im}}}{f_s} - \frac{f_s}{f_{\text{im}}}$$
  *(Standard IFs: AM broadcast $455\text{ kHz}$, FM broadcast $10.7\text{ MHz}$.)*

## 3. Probability, Random Processes, PSD, AWGN & Analog Noise (Ch. 5–7)

* **Gaussian Tail & Q-Function:**
  $$Q(x) = \frac{1}{\sqrt{2\pi}}\int_x^\infty e^{-t^2/2}\,dt = \frac{1}{2}\operatorname{erfc}\!\left(\frac{x}{\sqrt{2}}\right), \qquad Q(-x) = 1 - Q(x), \qquad Q(x) \le \frac{1}{2}e^{-x^2/2}\ (x \ge 0)$$
* **WSS Processes, Wiener-Khinchin & LTI Filtering:**
  $$S_X(f) = \mathcal{F}\{R_X(\tau)\}, \qquad P_X = R_X(0) = \int_{-\infty}^{\infty} S_X(f)\,df, \qquad S_Y(f) = |H(f)|^2 S_X(f)$$
* **AWGN & Narrowband Noise ($n(t) = n_I(t)\cos\omega_c t - n_Q(t)\sin\omega_c t$):**
  $$S_w(f) = \frac{N_0}{2}, \qquad R_w(\tau) = \frac{N_0}{2}\delta(\tau), \qquad \mathbb{E}[n^2] = \mathbb{E}[n_I^2] = \mathbb{E}[n_Q^2] = N_0 B_T \quad (\text{ideal BPF of bandwidth } B_T)$$
* **Analog Modulation Figure of Merit ($\text{FOM} = \text{SNR}_o / \gamma$, where $\gamma = \frac{S_R}{N_0 W}$):**

| System | Output SNR ($\text{SNR}_o$) | Figure of Merit ($\text{FOM}$) | Notes / Threshold |
| :--- | :---: | :---: | :--- |
| **Baseband / DSB-SC / SSB-SC** | $\gamma$ | **$1$** | Identical SNR for equal received signal power $S_R$! |
| **Conventional AM** | $\dfrac{k_a^2 P_m}{1 + k_a^2 P_m}\gamma$ | $\dfrac{\mu^2}{2+\mu^2} \le \dfrac{1}{3}$ (tone) | Envelope detector threshold at $\text{SNR}_i \approx 10\text{ dB}$ |
| **FM (Single-Tone, Above Thresh.)** | $\dfrac{3}{2}\beta^2 \gamma$ | **$\dfrac{3}{2}\beta^2$** | Noise PSD parabolic $S_{n_o}(f) \propto f^2$; threshold $\text{SNR}_i \approx 10\text{–}13\text{ dB}$ |
| **FM (General $m(t)$, Above Thresh.)** | $3 D^2 \dfrac{P_m}{m_p^2}\gamma$ | $3 D^2 \dfrac{P_m}{m_p^2}$ | Pre-emphasis/De-emphasis ($f_1 = 2.1\text{ kHz}$): $+13\text{ dB}$ gain |
| **PM (Single-Tone, Above Thresh.)** | $\dfrac{1}{2}k_p^2 m_p^2 \gamma$ | $\dfrac{1}{2}\beta_p^2$ | Flat output noise PSD; $\text{SNR}_{\text{FM}}/\text{SNR}_{\text{PM}} = 3$ for equal $\beta$ |

## 4. Sampling, Quantization, PCM, DPCM & Delta Modulation (Ch. 8)

* **Sampling & Nyquist Rate:** Lowpass $W \implies f_s \ge 2W$; Bandpass $[f_L, f_H]$ ($B = f_H - f_L$, $k = \lfloor f_H/B \rfloor$) $\implies f_{s,\min} = \frac{2 f_H}{k}$.
* **Uniform PCM ($n$ bits/sample, $L = 2^n$ levels, step $\Delta = \frac{2m_p}{L}$):**
  $$P_q = \frac{\Delta^2}{12}, \qquad \text{SQNR}_{\text{sinusoid}} = \frac{3}{2}L^2 \implies \mathbf{\text{SQNR}_{\text{dB}} = 6.02\,n + 1.76\text{ dB}}$$
  $$R_b = n f_s, \qquad B_{\text{PCM, min}} = \frac{R_b}{2} = \frac{n f_s}{2}$$
* **Non-Uniform Companding ($\mu$-law / A-law):** $\mu$-law ($\mu = 255$, North America/Japan); A-law ($A = 87.6$, Europe/India): constant SQNR over wide dynamic range.
* **Linear Delta Modulation (DM, step $\Delta$, sampling rate $f_s$):**
  * **No Slope Overload (tone $A_m\cos 2\pi f_m t$):** $\Delta f_s \ge 2\pi f_m A_m$.
  * **Output SQNR (below overload, post-LPF $W$):** $\text{SQNR}_{\text{DM}} = \dfrac{3 f_s^3}{8\pi^2 f_m^2 W}$ (scales as $f_s^3$, $+9\text{ dB/octave}$!).

## 5. Baseband Pulses, Line Codes, ISI & Nyquist Criterion (Ch. 9)

* **Nyquist First Criterion (Zero ISI):** $\sum_{k=-\infty}^{\infty} P(f - k R_s) = T_s$ (flat folded spectrum) $\implies B_{\min} = \frac{R_s}{2}$ (ideal sinc pulse).
* **Raised-Cosine (RC) Pulse (Roll-off factor $\alpha \in [0, 1]$):**
  $$B_{\text{RC}} = \frac{R_s}{2}(1 + \alpha) \qquad \text{(Passband } B_{\text{pass}} = R_s(1 + \alpha)\text{)}$$
  *(Split equally as **Root-Raised-Cosine (RRC)** at TX and RX so cascade is RC + matched filter!)*
* **Duobinary (Correlative Coding):** $c_k = a_k + a_{k-1}$ achieves $B = R_s/2$ with realizable filter; **precoding** $d_k = b_k \oplus d_{k-1}$ prevents error propagation.
* **Zero-Forcing vs. MMSE Equalizer:** $H_{\text{ZF}}(f) = \frac{1}{H_c(f)}$ (zero ISI, amplifies noise at nulls); $H_{\text{MMSE}}(f) = \frac{H_c^*(f)}{|H_c(f)|^2 + N_0/E_s}$ (optimal balance).

## 6. Signal Space, Matched Filter & Passband Digital Modulation (Ch. 10–12)

* **Matched Filter & Optimal AWGN Detection:**
  $$h_{\text{opt}}(t) = s(T - t), \qquad \text{SNR}_{\max}(T) = \frac{2 E_s}{N_0}, \qquad P_e\text{ (2 equiprobable signals)} = Q\!\left(\frac{d_{12}}{\sqrt{2 N_0}}\right)$$
* **Passband Modulation Master Table (AWGN, $\gamma_b = E_b/N_0$, $M = 2^k$, Gray coding):**

| Modulation | Bit Error Probability $P_b$ (or Symbol $P_s$) | Null-to-Null BW ($B_{\text{null}}$) | Min Nyquist Passband BW | Coherent? |
| :--- | :--- | :---: | :---: | :---: |
| **BPSK** | $P_b = Q\big(\sqrt{2\gamma_b}\big)$ | $2 R_b$ | $R_b$ | Yes |
| **QPSK / 4-QAM** | $P_b = Q\big(\sqrt{2\gamma_b}\big)$ | $R_b$ | $R_b / 2$ | Yes |
| **Coherent BFSK** | $P_b = Q\big(\sqrt{\gamma_b}\big)$ (orthogonal) | $2R_b + \Delta f$ | $R_b + \Delta f$ | Yes |
| **Non-coherent BFSK** | $P_b = \frac{1}{2}e^{-\gamma_b / 2}$ | $2R_b + \Delta f$ | $R_b + \Delta f$ | No |
| **DPSK** | $P_b = \frac{1}{2}e^{-\gamma_b}$ | $2 R_b$ | $R_b$ | Diff. |
| **MSK ($\Delta f = R_b/2$, $h = 0.5$)** | $P_b = Q\big(\sqrt{2\gamma_b}\big)$ | $1.5 R_b$ | — | Yes |
| **$M$-PSK ($M > 4$)** | $P_s \approx 2Q\!\left(\sqrt{2k\gamma_b}\sin\frac{\pi}{M}\right),\ P_b \approx \frac{P_s}{k}$ | $\frac{2R_b}{k}$ | $\frac{R_b}{k}$ | Yes |
| **Square $M$-QAM** | $P_s \approx 4\!\left(1 - \frac{1}{\sqrt{M}}\right)Q\!\left(\sqrt{\frac{3k\gamma_b}{M-1}}\right)$ | $\frac{2R_b}{k}$ | $\frac{R_b}{k}$ | Yes |

* **RF Link Budget & Friis Noise Cascade (Ch. 12):**
  $$P_r = P_t G_t G_r \left(\frac{\lambda}{4\pi d}\right)^2, \qquad F_{\text{tot}} = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3 - 1}{G_1 G_2} + \dots, \qquad T_e = T_0(F - 1)\ (T_0 = 290\text{ K})$$

## 7. Information Theory, Channel Capacity & Error-Control Coding (Ch. 13–15)

* **Entropy, Mutual Information & Source Coding (Ch. 13):**
  $$H(X) = -\sum_i p_i \log_2 p_i \le \log_2 M, \qquad I(X;Y) = H(X) - H(X|Y) = H(Y) - H(Y|X)$$
  $$\text{Kraft Inequality (prefix code): } \sum_{i=1}^M D^{-\ell_i} \le 1; \qquad \text{Huffman: } H(X) \le \bar{L} < H(X) + 1$$
* **Channel Capacity & Shannon-Hartley Limit (Ch. 14):**
  * **BSC ($p$):** $C = 1 - H_b(p)$. **BEC ($\epsilon$):** $C = 1 - \epsilon$.
  * **AWGN:** $C = B\log_2\!\left(1 + \frac{S}{N_0 B}\right)\text{ [bps]}$; as $B \to \infty$, $C_\infty = \frac{S}{N_0}\log_2 e \approx 1.44\,\frac{S}{N_0}$.
  * **Ultimate Shannon Power Limit:** $\left(\frac{E_b}{N_0}\right)_{\min} = \ln 2 \approx 0.693 = \mathbf{-1.59\text{ dB}}$.
* **Error-Control Coding (Ch. 15):**
  * **Minimum Distance ($d_{\min}$):** Detects $e_d = d_{\min} - 1$ errors; corrects $t = \lfloor(d_{\min} - 1)/2\rfloor$ errors.
  * **Linear Block Code $(n, k)$:** $\mathbf{c} = \mathbf{m}\mathbf{G}$, $\mathbf{G} = [\mathbf{I}_k \mid \mathbf{P}]$, $\mathbf{H} = [\mathbf{P}^T \mid \mathbf{I}_{n-k}]$, $\mathbf{G}\mathbf{H}^T = \mathbf{0}$, syndrome $\mathbf{s} = \mathbf{r}\mathbf{H}^T = \mathbf{e}\mathbf{H}^T$.
  * **Hamming Bound (Sphere-Packing):** $2^{n-k} \ge \sum_{i=0}^{t}\binom{n}{i}$ (equality = perfect code, e.g., $(2^m-1, 2^m-1-m)$ Hamming with $d_{\min}=3, t=1$).
  * **Singleton Bound:** $d_{\min} \le n - k + 1$ (equality = MDS, e.g., Reed-Solomon codes!).
  * **Cyclic Codes:** Generator $g(x) \mid (x^n + 1)$ of degree $n - k$; systematic codeword $c(x) = x^{n-k}m(x) + \operatorname{rem}[x^{n-k}m(x)/g(x)]$.
  * **Convolutional Codes:** Rate $k/n$, constraint length $K$, $2^{K-1}$ trellis states; **Viterbi algorithm** performs optimal ML sequence decoding ($d_{\text{free}}$ sets coding gain). **Turbo** (parallel concatenated + BCJR) and **LDPC** (sparse $\mathbf{H}$ + Tanner graph belief propagation) approach within $<0.1\text{ dB}$ of Shannon limit.

## 8. Spread Spectrum, Wireless Fading, OFDM, MIMO & Cellular (Ch. 16–18)

* **DS-SS & CDMA (Ch. 16):** Processing gain $G_p = \frac{T_b}{T_c} = \frac{W_{\text{ss}}}{R_b}$; Jamming margin $\text{JM}_{\text{dB}} = (G_p)_{\text{dB}} - (E_b/N_0)_{\text{req,dB}}$; CDMA capacity (single cell, perfect power control) $K \le 1 + \frac{G_p}{(E_b/N_0)_{\text{req}}}$. Maximum-length PN sequence ($m$-stage LFSR): period $N = 2^m - 1$.
* **Large-Scale & Small-Scale Wireless Fading (Ch. 17):**
  * **Two-Ray Asymptotic ($d \gg d_c = \frac{4\pi h_t h_r}{\lambda}$):** $P_r \approx P_t G_t G_r \frac{h_t^2 h_r^2}{d^4}$ ($40\text{ dB/dec}$).
  * **Shadowing Outage:** $P_{\text{out}}(d) = Q\!\left(\frac{\bar{P}_r(d) - P_{\min}}{\sigma_{\text{dB}}}\right)$.
  * **Coherence Bandwidth & Coherence Time:** $B_c \approx \frac{1}{5\sigma_\tau}$, $\quad f_{d,\max} = \frac{v}{\lambda}$, $\quad B_D = 2f_{d,\max}$, $\quad T_c \approx \frac{0.423}{f_{d,\max}}$.
  * **Fading Regimes:** Flat ($B_s \ll B_c$) vs. Freq-Selective ($B_s > B_c$); Slow ($T_s \ll T_c$) vs. Fast ($T_s > T_c$).
  * **Rayleigh Fading BPSK BER:** $\bar{P}_b = \frac{1}{2}\!\left(1 - \sqrt{\frac{\bar{\gamma}}{1+\bar{\gamma}}}\right) \approx \mathbf{\frac{1}{4\bar{\gamma}}}$ ($-10\text{ dB/decade}$ vs. AWGN exponential!).
* **Diversity, OFDM, MIMO & Cellular (Ch. 18):**
  * **MRC ($L$ branches):** $\gamma_{\text{MRC}} = \sum_{\ell=1}^L \gamma_\ell$, $\bar{\gamma}_{\text{MRC}} = L\bar{\gamma}$, $\bar{P}_b \approx \binom{2L-1}{L}\frac{1}{(4\bar{\gamma})^L}$ (diversity order $d = L$).
  * **OFDM:** $\Delta f = \frac{1}{T_u}$, $T_{\text{CP}} \ge \tau_{\max}$, $\eta_{\text{CP}} = \frac{N}{N+N_{\text{CP}}}$, IFFT/FFT yields $Y_k = H_k X_k + W_k$ (1-tap FEQ).
  * **MIMO Capacity & DMT:** $C = \mathbb{E}\!\left[\log_2\det\!\left(\mathbf{I}_{N_r} + \frac{\text{SNR}}{N_t}\mathbf{H}\mathbf{H}^H\right)\right]$; spatial multiplexing $\le \min(N_t, N_r)$; $d^*(k) = (N_t - k)(N_r - k)$.
  * **Cellular Reuse & SIR:** $N = i^2 + ij + j^2$, $Q = \frac{D}{R} = \sqrt{3N}$, $\text{SIR} \approx \frac{(\sqrt{3N})^\gamma}{i_0}$ ($i_0 = 6$ omni, $2$ for $120^\circ$ sector, $1$ for $60^\circ$ sector).

## 9. Optical Fiber & Satellite Communications (Ch. 19–20)

* **Optical Fiber (Ch. 19):**
  $$\text{NA} = n_0\sin\theta_a = \sqrt{n_1^2 - n_2^2} \approx n_1\sqrt{2\Delta}, \qquad V = \frac{2\pi a}{\lambda}\text{NA} < 2.405\text{ (SMF)}, \qquad M_{\text{step}} \approx \frac{V^2}{2},\ M_{\text{GRIN}} \approx \frac{V^2}{4}$$
  $$\Delta\tau_{\text{step}} \approx \frac{n_1 L \Delta}{c}, \qquad \Delta\tau_{\text{GRIN}} \approx \frac{n_1 L \Delta^2}{8c}, \qquad \Delta\tau_{\text{chrom}} = |D|\,\Delta\lambda\,L, \qquad \mathcal{R} = \frac{\eta q\lambda}{hc} \approx \frac{\eta\,\lambda[\mu\text{m}]}{1.24}\text{ [A/W]}$$
  * **Windows:** $850\text{ nm}$ (MMF), $1310\text{ nm}$ (zero chromatic dispersion in SMF), $1550\text{ nm}$ (min loss $\approx 0.2\text{ dB/km}$ + EDFA + DWDM).
  * **Budgets:** $P_t - P_{r,\text{sens}} = \alpha L + L_c + L_s + M_s$; $\quad t_{\text{sys}} = \sqrt{t_{\text{tx}}^2 + t_{\text{modal}}^2 + t_{\text{chrom}}^2 + t_{\text{rx}}^2} \le 0.70\,T_b\text{ (NRZ)}$.
* **Satellite Communications (Ch. 20):**
  $$T = 2\pi\sqrt{\frac{a^3}{\mu}}\ (\mu = 3.986\times 10^5\text{ km}^3/\text{s}^2), \qquad h_{\text{GEO}} = 35{,}786\text{ km},\ r_{\text{GEO}} = 42{,}164\text{ km},\ v_{\text{GEO}} = 3.075\text{ km/s}$$
  $$\text{FSPL}_{\text{dB}} = 92.45 + 20\log_{10}(d_{\text{km}}) + 20\log_{10}(f_{\text{GHz}})$$
  $$\left(\frac{C}{N_0}\right)_{\text{dB-Hz}} = \text{EIRP}_{\text{dBW}} - \text{FSPL}_{\text{dB}} - L_{\text{misc}} + \left(\frac{G}{T}\right)_{\text{dB/K}} + 228.6$$
  $$\left(\frac{C}{N_0}\right)_{\text{total}}^{-1} = \left(\frac{C}{N_0}\right)_U^{-1} + \left(\frac{C}{N_0}\right)_D^{-1} + \left(\frac{C}{I_0}\right)^{-1}\ (\textbf{linear ratios!}), \qquad \eta_F = 1 - \frac{N_R(b_R+b_G) + N_T(b_P+b_G)}{R_T T_F}$$

---

[[INDEX|← Syllabus]] | [[01-Introduction-to-Communication-Systems-and-Spectral-Review|Chapter 1]] | [[20-Satellite-Communications|Chapter 20]]
