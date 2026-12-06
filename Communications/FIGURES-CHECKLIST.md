# Figures Checklist — Communications

Tracks all figures referenced across Communications notes (`assets/Figure-X.Y.png`).

**Progress:** 0 / 97 figures ready in `assets/`

## [1. Introduction to Communication Systems and Spectral Review](./01-Introduction-to-Communication-Systems-and-Spectral-Review.md) (5 figures)

- [ ] **Figure 1.1** (`assets/Figure-1.1.png`) — General block diagram of a point-to-point communication system illustrating signal conversion from message $m(t)$ through transmitted signal $s(t)$, noisy channel corruption $r(t)$, and estimated message $\hat{m}(t)$.
- [ ] **Figure 1.2** (`assets/Figure-1.2.png`) — Distortionless transmission criteria over the signal passband—flat magnitude response $|H(f)| = K$ and strictly linear phase response $\theta(f) = -2\pi f t_d$—contrasted with a dispersive channel exhibiting non-constant group delay.
- [ ] **Figure 1.3** (`assets/Figure-1.3.png`) — Frequency response of an ideal Hilbert transformer showing unity magnitude $|H_H(f)| = 1$ ($f \ne 0$) and odd-symmetric phase shift $-\frac{\pi}{2}\operatorname{sgn}(f)$, alongside its non-causal impulse response $h_H(t) = 1/(\pi t)$.
- [ ] **Figure 1.4** (`assets/Figure-1.4.png`) — Spectral progression from a real bandpass signal $X(f)$ (two-sided at $\pm f_c$), to its analytic pre-envelope $X_+(f)$ (one-sided at $+f_c$), and finally down-converted to its complex baseband envelope $\tilde{X}(f)$ centered at $f = 0$.
- [ ] **Figure 1.5** (`assets/Figure-1.5.png`) — Equivalence between real RF bandpass filtering $y(t) = x(t) * h(t)$ and complex low-pass filtering $\tilde{y}(t) = \tilde{x}(t) * \tilde{h}(t)$, expanded into its real I/Q cross-coupled baseband filter structure.

## [2. Amplitude Modulation: DSB-SC, Conventional AM, SSB, and VSB](./02-Amplitude-Modulation-DSB-AM-SSB-VSB.md) (6 figures)

- [ ] **Figure 2.1** (`assets/Figure-2.1.png`) — DSB-SC modulation in time and frequency—showing $180^\circ$ carrier phase reversals at every zero crossing of $m(t)$ and the symmetric two-sided passband spectrum of bandwidth $2W$ with no carrier impulse.
- [ ] **Figure 2.2** (`assets/Figure-2.2.png`) — Double-balanced diode ring modulator circuit showing carrier-controlled polarity switching ($+m(t)$ vs. $-m(t)$) and its odd-harmonic output spectrum filtered to extract DSB-SC.
- [ ] **Figure 2.3** (`assets/Figure-2.3.png`) — Conventional AM waveforms for undermodulation ($\mu = 0.5$), critical $100\%$ modulation ($\mu = 1.0$), and overmodulation ($\mu = 1.4$) demonstrating envelope folding and phase reversal when $1 + k_a m(t) < 0$.
- [ ] **Figure 2.4** (`assets/Figure-2.4.png`) — Envelope detector output waveform comparing proper $RC$ tracking against excessive carrier ripple ($RC$ too small) and diagonal clipping distortion ($RC$ too large to follow the steepest downward envelope slope).
- [ ] **Figure 2.5** (`assets/Figure-2.5.png`) — Spectral comparison of DSB-SC (bandwidth $2W$), SSB-USB (bandwidth $W$), SSB-LSB (bandwidth $W$), and VSB (bandwidth $W + f_v$) highlighting the sharp filter transition problem near $f_c$ when $M(f)$ has energy near DC.
- [ ] **Figure 2.6** (`assets/Figure-2.6.png`) — VSB shaping filter frequency response $H(f)$ displaying odd (complementary) symmetry about $(f_c, 0.5)$ across $[f_c - f_v, f_c + f_v]$, so that folding the LSB vestige onto the tapered USB yields a perfectly flat baseband sum.

## [3. Angle Modulation: Phase Modulation (PM) and Frequency Modulation (FM)](./03-Angle-Modulation-PM-and-FM.md) (6 figures)

- [ ] **Figure 3.1** (`assets/Figure-3.1.png`) — Time-domain comparison of a baseband message $m(t)$ (square/sinusoidal) with its corresponding AM, FM (carrier compresses at positive peaks of $m(t)$), and PM (carrier compresses at positive slopes of $m(t)$) waveforms.
- [ ] **Figure 3.2** (`assets/Figure-3.2.png`) — Phasor diagrams comparing Conventional AM (resultant sideband vector collinear with carrier, causing pure amplitude modulation) and Narrowband FM (inverted LSB rotates resultant sideband vector $90^\circ$ in quadrature to the carrier, causing phase modulation).
- [ ] **Figure 3.3** (`assets/Figure-3.3.png`) — Plots of Bessel functions $J_0(\beta)$ through $J_4(\beta)$ versus modulation index $\beta$ highlighting the first carrier-null point at $\beta = 2.405$, alongside WBFM line spectra for $\beta = 0.5, 2.405,$ and $5.0$.
- [ ] **Figure 3.4** (`assets/Figure-3.4.png`) — Indirect (Armstrong) wideband FM transmitter architecture showing crystal-stabilized NBFM generation, frequency multiplication ($\times n_1, \times n_2$), and heterodyne frequency mixing to independently hit target $f_c$ and $\Delta f$.
- [ ] **Figure 3.5** (`assets/Figure-3.5.png`) — FM discriminator S-curve ($v_o$ vs. instantaneous frequency $f_i$ centered at $f_c$) showing the linear operating region across $\pm \Delta f$ formed by subtracting two staggered resonant slopes in a balanced slope detector.
- [ ] **Figure 3.6** (`assets/Figure-3.6.png`) — Linearized baseband phase-domain feedback model of a Phase-Locked Loop (PLL) FM demodulator showing input phase $\phi_1(t)$, phase error $\phi_e(t)$, loop filter $H(s)$, and VCO integration $2\pi k_v / s$.

## [4. Radio Transmitters, Superheterodyne Receivers, and Multiplexing](./04-Radio-Transmitters-Superheterodyne-Receivers-and-Multiplexing.md) (5 figures)

- [ ] **Figure 4.1** (`assets/Figure-4.1.png`) — Baseband frequency spectrum of commercial FM stereo broadcasting showing the mono-compatible $(L+R)$ sum channel ($0\text{–}15\text{ kHz}$), the $19\text{ kHz}$ pilot tone, the $38\text{ kHz}$ DSB-SC $(L-R)$ difference channel ($23\text{–}53\text{ kHz}$), and the $57\text{ kHz}$ RDS subcarrier.
- [ ] **Figure 4.2** (`assets/Figure-4.2.png`) — Complete block diagram of a superheterodyne radio receiver showing ganged RF preselector and local oscillator tuning, frequency conversion to fixed $f_{\text{IF}}$, sharp IF selectivity, detection, and AGC feedback.
- [ ] **Figure 4.3** (`assets/Figure-4.3.png`) — Superheterodyne spectral map illustrating high-side LO injection ($f_{\text{LO}} = f_s + f_{\text{IF}}$), the mirror-symmetric image frequency at $f_{si} = f_s + 2f_{\text{IF}}$, and the mandatory preselector RF bandpass filter attenuating $f_{si}$ prior to mixing.
- [ ] **Figure 4.4** (`assets/Figure-4.4.png`) — Frequency-Division Multiplexing (FDM) composite spectrum showing $N$ SSB-modulated voice channels allocated at distinct subcarriers separated by finite guard bands $B_g$ to accommodate practical filter roll-off.
- [ ] **Figure 4.5** (`assets/Figure-4.5.png`) — Time-Division Multiplexing (TDM) frame structure illustrating one complete commutator revolution ($T_s = 1/f_s$) partitioned into $N$ user sample slots plus a frame-synchronization marker and inter-slot guard times.

## [5. Probability Theory and Random Variables for Communications](./05-Probability-Theory-and-Random-Variables-for-Communications.md) (4 figures)

- [ ] **Figure 5.1** (`assets/Figure-5.1.png`) — Relationship between a continuous Probability Density Function $f_X(x)$ (shaded tail area giving $P(a \le X \le b)$) and its monotonically rising Cumulative Distribution Function $F_X(x) \in [0, 1]$.
- [ ] **Figure 5.2** (`assets/Figure-5.2.png`) — Standard Gaussian PDF $\mathcal{N}(0, 1)$ illustrating the tail area $Q(x)$ (left), alongside a semi-log plot comparing exact $Q(x)$ against the Chernoff bound $\frac{1}{2}e^{-x^2/2}$ and tight asymptotic bound $\frac{1}{\sqrt{2\pi}x}e^{-x^2/2}$ (right).
- [ ] **Figure 5.3** (`assets/Figure-5.3.png`) — Comparison of Rayleigh ($A = 0$) and Rician ($A/\sigma = 2, 4$) envelope PDFs demonstrating the smooth transition from skewed Rayleigh fading to a symmetric Gaussian bell centered at $A$ at high carrier-to-noise ratio.
- [ ] **Figure 5.4** (`assets/Figure-5.4.png`) — Visual demonstration of the Central Limit Theorem via repeated PDF convolution of i.i.d. $\operatorname{Uniform}(-1, 1)$ random variables for $n = 1$ (box), $n = 2$ (triangle), $n = 3$ (piecewise quadratic), and $n = 12$ (virtually indistinguishable from a Gaussian bell curve).

## [6. Random Processes, Autocorrelation, Power Spectral Density, and AWGN](./06-Random-Processes-PSD-and-AWGN.md) (5 figures)

- [ ] **Figure 6.1** (`assets/Figure-6.1.png`) — Ensemble of sample functions $x_1(t), x_2(t), \dots, x_k(t)$ of a random process $X(t)$, contrasting a vertical ensemble slice at $t = t_1$ (statistical ensemble average) against a horizontal average along a single realization (time average).
- [ ] **Figure 6.2** (`assets/Figure-6.2.png`) — Two-sided Power Spectral Density $S_W(f) = N_0/2$ and Dirac-delta autocorrelation $R_W(\tau) = \frac{N_0}{2}\delta(\tau)$ of ideal AWGN, contrasted with bandlimited white noise whose autocorrelation is $N_0 W \operatorname{sinc}(2W\tau)$.
- [ ] **Figure 6.3** (`assets/Figure-6.3.png`) — Geometric definition of Equivalent Noise Bandwidth $B_N$ for a 1st-order RC low-pass filter—the rectangular area $|H(0)|^2 B_N$ equals the exact area under the squared magnitude curve $|H(f)|^2$, yielding $B_N = \frac{\pi}{2}f_{3\text{dB}}$.
- [ ] **Figure 6.4** (`assets/Figure-6.4.png`) — Spectral mapping from bandpass white noise $S_N(f) = N_0/2$ over $[f_c - B_T/2, f_c + B_T/2]$ (and its mirror at $-f_c$) to the baseband in-phase and quadrature noise PSDs $S_{n_I}(f) = S_{n_Q}(f) = N_0$ over $[-B_T/2, +B_T/2]$.
- [ ] **Figure 6.5** (`assets/Figure-6.5.png`) — Phasor diagram of a strong carrier $A_c$ plus narrowband noise components $n_I(t)$ and $n_Q(t)$, illustrating why at high CNR amplitude jitter is governed solely by $n_I(t)$ and phase jitter $\Theta(t) \approx n_Q(t)/A_c$ is governed solely by $n_Q(t)$.

## [7. Noise Performance of Analog Modulation Systems](./07-Noise-Performance-of-Analog-Modulation-Systems.md) (5 figures)

- [ ] **Figure 7.1** (`assets/Figure-7.1.png`) — Output SNR versus channel SNR $\gamma$ (in dB) comparing DSB-SC/SSB-SC (linear $\text{FOM}=1$), coherent AM ($-4.77\text{ dB}$ offset, no threshold), and envelope-detected AM showing abrupt threshold degradation below $\gamma \approx 10\text{ dB}$.
- [ ] **Figure 7.2** (`assets/Figure-7.2.png`) — Comparison of flat baseband noise PSD in AM/DSB/PM versus the parabolic ($f^2$) output noise PSD of an FM discriminator $S_{n_o}(f) = N_0 f^2 / A_c^2$ over $[-W, +W]$, showing heavy noise concentration at high audio frequencies.
- [ ] **Figure 7.3** (`assets/Figure-7.3.png`) — FM threshold behavior—phasor encirclement of the origin producing a $2\pi$ phase jump and sharp discriminator "click" impulse (top), and curves of $\text{SNR}_o$ vs. $\gamma$ showing the steep threshold knee shifting right as $\beta$ increases (bottom).
- [ ] **Figure 7.4** (`assets/Figure-7.4.png`) — Complementary magnitude responses of first-order Pre-Emphasis ($+20\text{ dB/dec}$ above $f_0 = 2.1\text{ kHz}$) and De-Emphasis ($-20\text{ dB/dec}$) RC filters, and the resulting dramatic suppression of parabolic FM output noise PSD across $[-W, +W]$.
- [ ] **Figure 7.5** (`assets/Figure-7.5.png`) — Unified performance landscape comparing $\text{SNR}_o$ versus channel SNR $\gamma$ (dB) across Baseband, DSB-SC/SSB-SC, $100\%$ AM, WBFM ($\beta = 2, 5$), and WBFM with $75\text{ }\mu\text{s}$ pre-emphasis/de-emphasis.

## [8. Sampling, Quantization, PCM, Companding, DPCM, and Delta Modulation](./08-Sampling-Quantization-PCM-and-Delta-Modulation.md) (4 figures)

- [ ] **Figure 8.1** (`assets/Figure-8.1.png`) — Spectral comparison of properly sampled ($f_s > 2W$), undersampled/aliased ($f_s < 2W$), and flat-top sampled signals showing the $\operatorname{sinc}(f\tau)$ aperture-effect roll-off across the baseband spectrum.
- [ ] **Figure 8.2** (`assets/Figure-8.2.png`) — Input–output transfer characteristics and sawtooth quantization error $q = m_q - m$ for mid-tread (zero level included) and mid-rise (decision threshold at zero) uniform quantizers with step size $\Delta$.
- [ ] **Figure 8.3** (`assets/Figure-8.3.png`) — $\mu$-law ($\mu = 255$) and $A$-law ($A = 87.6$) compressor transfer curves versus linear (uniform) quantization (left), and the resulting dramatic flatness of SQNR vs. input signal level across a 40 dB dynamic range (right).
- [ ] **Figure 8.4** (`assets/Figure-8.4.png`) — Delta Modulation staircase tracking $m_q(t)$ against a continuous waveform $m(t)$, clearly contrasting Slope Overload Distortion (steep signal regions where $|\dot{m}(t)| > \Delta f_s$) and Granular Noise (flat regions where $m_q(t)$ hunts back and forth by $\pm\Delta$).

## [9. Baseband Pulse Transmission, Line Coding, ISI, Nyquist Criterion, and Equalization](./09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization.md) (5 figures)

- [ ] **Figure 9.1** (`assets/Figure-9.1.png`) — Time-domain line-coding waveforms for the bit sequence `1 0 1 1 0 0 0 1` comparing Unipolar NRZ, Polar NRZ, Polar RZ, Bipolar AMI, and Manchester (Split-Phase) signaling.
- [ ] **Figure 9.2** (`assets/Figure-9.2.png`) — Normalized Power Spectral Densities $S_X(f)/(A^2 T_b)$ of Polar NRZ, Bipolar AMI (NRZ), and Manchester codes versus $f T_b$, contrasting low-frequency energy around DC and first-null bandwidths ($R_b$ vs. $2R_b$).
- [ ] **Figure 9.3** (`assets/Figure-9.3.png`) — Annotated baseband binary Eye Diagram displaying vertical eye opening (noise margin), optimal sampling instant, slope of eye closure (sensitivity to timing error), horizontal width of zero-crossings (timing jitter), and peak-to-peak ISI distortion.
- [ ] **Figure 9.4** (`assets/Figure-9.4.png`) — Raised-Cosine frequency spectra $P_{\text{RC}}(f)$ (top) and time-domain pulses $p_{\text{RC}}(t)$ (bottom) for $\alpha = 0, 0.5,$ and $1.0$, illustrating how increasing excess bandwidth dramatically damps the sidelobe tails from $1/t$ down to $1/t^3$.
- [ ] **Figure 9.5** (`assets/Figure-9.5.png`) — Structure of a linear tapped-delay-line adaptive equalizer (Zero-Forcing / MMSE updated via LMS) contrasted with a nonlinear Decision-Feedback Equalizer (DFE) canceling post-cursor ISI without noise enhancement.

## [10. Geometric Signal-Space Representation, Matched Filter, and Optimal MAP/ML Detection](./10-Geometric-Signal-Space-Matched-Filter-and-Optimal-Detection.md) (5 figures)

- [ ] **Figure 10.1** (`assets/Figure-10.1.png`) — Step-by-step Gram–Schmidt Orthogonalization Procedure transforming three pulse waveforms $\{s_1(t), s_2(t), s_3(t)\}$ into a two-dimensional orthonormal basis $\{\phi_1(t), \phi_2(t)\}$ and their corresponding 2D signal-space constellation.
- [ ] **Figure 10.2** (`assets/Figure-10.2.png`) — Construction of a Matched Filter $h_{\text{opt}}(t) = s(T - t)$ (time-reversed and shifted copy of a ramp pulse $s(t)$), and its symmetric autocorrelation output $s_o(t)$ peaking sharply to value $E$ at the exact sampling instant $t = T$.
- [ ] **Figure 10.3** (`assets/Figure-10.3.png`) — Side-by-side schematic equivalence of the $N$-branch Correlation Receiver (multiply by $\phi_j(t)$ + integrate over $[0, T]$) and the $N$-branch Matched Filter Bank ($h_j(t) = \phi_j(T - t)$ sampled at $t = T$).
- [ ] **Figure 10.4** (`assets/Figure-10.4.png`) — 2D signal-space Voronoi decision regions formed by perpendicular bisectors around a 4-point constellation, alongside 1D Gaussian likelihood PDFs illustrating the optimal MAP threshold shift $\gamma_{\text{opt}}$ when $P(m_1) \ne P(m_2)$.
- [ ] **Figure 10.5** (`assets/Figure-10.5.png`) — Geometric interpretation of the Union Bound on a 2D constellation showing pairwise error half-planes overlapping in the corners (explaining why the Union Bound is slightly conservative, yet asymptotically tight at high SNR).

## [11. Coherent and Non-Coherent Digital Passband Modulation](./11-Digital-Passband-Modulation-Coherent-and-Non-Coherent.md) (6 figures)

- [ ] **Figure 11.1** (`assets/Figure-11.1.png`) — Signal-space constellations and Voronoi decision boundaries for coherent BASK/OOK (1D, $d = \sqrt{2E_b}$), BPSK (1D antipodal, $d = 2\sqrt{E_b}$), Coherent BFSK (2D orthogonal, $d = \sqrt{2E_b}$), and Gray-coded QPSK (2D square, $d = \sqrt{2E_s} = 2\sqrt{E_b}$).
- [ ] **Figure 11.2** (`assets/Figure-11.2.png`) — 16-PSK (circular, tightly crowded spacing $d_{\min}$) vs. 16-QAM (rectangular lattice, $4.2\text{ dB}$ larger $d_{\min}^2/E_s$) at equal average symbol energy $E_s$.
- [ ] **Figure 11.3** (`assets/Figure-11.3.png`) — MSK phase-trellis diagram showing continuous linear phase ramps of $\pm\pi/2$ per bit interval $T_b$, alongside its PSD comparison against BPSK and QPSK illustrating MSK's ultra-fast $1/f^4$ sidelobe decay.
- [ ] **Figure 11.4** (`assets/Figure-11.4.png`) — Optimal Non-Coherent BFSK quadrature envelope receiver computing $R_1$ and $R_2$ via in-phase/quadrature correlators to achieve phase-invariant detection.
- [ ] **Figure 11.5** (`assets/Figure-11.5.png`) — Waterfall BER curves ($P_b$ vs. $E_b/N_0$ in dB) comparing Coherent BPSK/QPSK/MSK, Optimal DPSK, Coherent BFSK/BASK, Non-Coherent BFSK, 16-QAM, and 16-PSK.
- [ ] **Figure 11.6** (`assets/Figure-11.6.png`) — Power–bandwidth trade-off map plotting spectral efficiency $\eta = R_b/B$ (bps/Hz) vs. required $E_b/N_0$ (dB) at $P_b = 10^{-5}$ for BPSK, QPSK, 8-PSK, 16-QAM, 64-QAM, DPSK, and $M$-FSK.

## [12. Carrier Recovery, Symbol Timing Synchronization, and RF Link Budgets](./12-Synchronization-and-RF-Link-Budget-Fundamentals.md) (4 figures)

- [ ] **Figure 12.1** (`assets/Figure-12.1.png`) — Costas Loop carrier recovery circuit for DSB-SC and BPSK showing I/Q baseband arms, baseband product phase detector generating $\sin(2\phi)$ error, and its $180^\circ$-periodic S-curve with two stable lock points ($\phi = 0, \pi$).
- [ ] **Figure 12.2** (`assets/Figure-12.2.png`) — Principle of the Early–Late Gate timing synchronizer on a symmetric matched-filter peak—showing equal early/late magnitudes at zero offset ($\tau = 0$) and nonzero error difference $|y_L| - |y_E|$ whenever the sampling instant drifts early or late.
- [ ] **Figure 12.3** (`assets/Figure-12.3.png`) — Aperiodic autocorrelation of the 11-bit Barker sequence used in IEEE 802.11b Wi-Fi demonstrating its sharp zero-lag peak ($R[0] = 11$) and ultra-low sidelobes ($|R[k]| \le 1$ for all $k \ne 0$).
- [ ] **Figure 12.4** (`assets/Figure-12.4.png`) — Graphical RF link-budget waterfall diagram tracking power level (dBm) from transmitter PA through antenna gain, free-space path loss, receiver gain, thermal noise floor $N_0 R_b$, required $E_b/N_0$, and final positive Link Margin.

## [13. Information Theory: Entropy, Mutual Information, and Source Coding](./13-Information-Theory-Entropy-and-Source-Coding.md) (4 figures)

- [ ] **Figure 13.1** (`assets/Figure-13.1.png`) — Binary entropy function $H_b(p)$ vs. symbol probability $p \in [0, 1]$ illustrating strict concavity, symmetry $H_b(p) = H_b(1-p)$, zero uncertainty at deterministic endpoints, and maximum uncertainty $1\text{ bit}$ at $p = 0.5$.
- [ ] **Figure 13.2** (`assets/Figure-13.2.png`) — Information-theoretic Venn diagram visually unifying $H(X)$, $H(Y)$, joint entropy $H(X, Y)$, equivocation $H(X \mid Y)$, noise entropy $H(Y \mid X)$, and their overlap—mutual information $I(X; Y)$.
- [ ] **Figure 13.3** (`assets/Figure-13.3.png`) — Binary code tree representation of a prefix-free code $\{0, 10, 110, 111\}$ showing every codeword terminating strictly at leaf nodes and satisfying Kraft's sum $2^{-1} + 2^{-2} + 2^{-3} + 2^{-3} = 1$.
- [ ] **Figure 13.4** (`assets/Figure-13.4.png`) — Comparison of the minimum-variance Huffman tree (lengths $2,2,2,3,3$; $\sigma_L^2 = 0.16$) vs. bottom-tie Huffman tree (lengths $1,2,3,4,4$; $\sigma_L^2 = 1.36$) for the exact same probability distribution.

## [14. Channel Capacity, Shannon–Hartley Theorem, and Power–Bandwidth Trade-Offs](./14-Channel-Capacity-and-Shannon-Hartley-Theorem.md) (4 figures)

- [ ] **Figure 14.1** (`assets/Figure-14.1.png`) — Comparison of Binary Symmetric Channel capacity $C_{\text{BSC}} = 1 - H_b(p)$ vs. Binary Erasure Channel capacity $C_{\text{BEC}} = 1 - \epsilon$, illustrating why knowing error locations preserves $50\%$ capacity even at $\epsilon = 0.5$.
- [ ] **Figure 14.2** (`assets/Figure-14.2.png`) — AWGN channel capacity $C$ versus bandwidth $B$ for fixed signal power $S$ and noise PSD $N_0$, illustrating linear growth in the bandwidth-limited zone saturating smoothly to the hard asymptote $C_\infty = 1.443\,S/N_0$ as $B \to \infty$.
- [ ] **Figure 14.3** (`assets/Figure-14.3.png`) — The Bandwidth-Efficiency Plane ($\eta = R_b/B$ vs. $E_b/N_0$ in dB) displaying the Shannon Capacity Boundary $\frac{E_b}{N_0} = (2^\eta - 1)/\eta$, the vertical $-1.59\text{ dB}$ wall, the unattainable region, and uncoded modulation operating points ($P_b = 10^{-5}$) showing the $8\text{–}9\text{ dB}$ gap closed by Turbo/LDPC codes.
- [ ] **Figure 14.4** (`assets/Figure-14.4.png`) — Geometric Water-Filling interpretation—pouring total power $P_{\text{total}}$ like water into a vessel whose uneven bottom height equals the effective noise floor $N_i / |H_i|^2$; deep clean subchannels receive the most power while noisy subchannels above the water level $\mu$ receive zero power.

## [15. Error-Control Coding: Block, Cyclic, Convolutional, Turbo, and LDPC Codes](./15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC.md) (5 figures)

- [ ] **Figure 15.1** (`assets/Figure-15.1.png`) — Geometric Hamming-sphere packing around valid codewords separated by $d_{\min}$, showing disjoint spheres of error-correction radius $t = \lfloor(d_{\min}-1)/2\rfloor$.
- [ ] **Figure 15.2** (`assets/Figure-15.2.png`) — Systematic LFSR shift-register encoder circuit for the $(7, 4)$ cyclic code generated by $g(x) = 1 + x + x^3$, showing feedback switch positions during message shifting and parity readout.
- [ ] **Figure 15.3** (`assets/Figure-15.3.png`) — Complete $(2, 1, 3)$ convolutional encoder ($\mathbf{g}^{(1)}=111, \mathbf{g}^{(2)}=101$) shown via its 4-state transition diagram and time-expanded Trellis diagram with surviving Maximum-Likelihood paths highlighted.
- [ ] **Figure 15.4** (`assets/Figure-15.4.png`) — Iterative Turbo Decoder loop showing two soft-input soft-output (SISO) BCJR/MAP decoders exchanging extrinsic log-likelihood ratios (LLRs) through an interleaver $\Pi$ and de-interleaver $\Pi^{-1}$ across successive iterations.
- [ ] **Figure 15.5** (`assets/Figure-15.5.png`) — Bipartite Tanner Graph representation of a sparse LDPC parity-check matrix $\mathbf{H}$ illustrating iterative belief-propagation message passing between Variable Nodes ($v_1 \dots v_n$) and Check Nodes ($c_1 \dots c_r$).

## [16. Spread-Spectrum Modulation (DSSS, FHSS) and CDMA](./16-Spread-Spectrum-Modulation-and-CDMA.md) (4 figures)

- [ ] **Figure 16.1** (`assets/Figure-16.1.png`) — Periodic autocorrelation function $R_c(\tau)$ of an $m$-sequence (period $N T_c$) exhibiting a razor-sharp triangular peak of base width $2T_c$ and constant tiny off-peak floor $-1/N$.
- [ ] **Figure 16.2** (`assets/Figure-16.2.png`) — Spectral view of DSSS anti-jamming—showing the wide, low-PSD desired signal and tall narrowband jammer before despreading (top), and the collapsed narrowband signal with flattened, filtered-out jammer after multiplying by $c(t)$ (bottom).
- [ ] **Figure 16.3** (`assets/Figure-16.3.png`) — Time–frequency spectrogram illustrating Slow Frequency Hopping (multiple symbols per hop dwelling on one carrier) versus Fast Frequency Hopping (multiple frequency hops within each single symbol interval).
- [ ] **Figure 16.4** (`assets/Figure-16.4.png`) — Architecture of an $L$-finger CDMA RAKE receiver locking separate PN correlator fingers onto individually resolved multipath echoes ($\tau_1, \dots, \tau_L$) and coherently weighting them via MRC.

## [17. Wireless Fading Channels and Multipath Propagation](./17-Wireless-Fading-Channels-and-Multipath-Propagation.md) (5 figures)

- [ ] **Figure 17.1** (`assets/Figure-17.1.png`) — Received power versus log-distance for the two-ray ground-reflection model compared with free-space Friis propagation, showing near-field interference fringes, the crossover distance $d_c = 4\pi h_t h_r / \lambda$, and the asymptotic $40\text{ dB/decade}$ ($d^{-4}$) decay.
- [ ] **Figure 17.2** (`assets/Figure-17.2.png`) — Physical multipath propagation from base station to mobile receiver and the corresponding discrete/continuous Power Delay Profile $A_c(\tau)$ highlighting mean excess delay $\bar{\tau}$, RMS delay spread $\sigma_\tau$, and maximum excess delay $\tau_{\max}$.
- [ ] **Figure 17.3** (`assets/Figure-17.3.png`) — Four-quadrant small-scale fading classification chart illustrating how signal parameters $(B_s, T_s)$ relative to channel parameters $(B_c, T_c)$ determine flat vs. frequency-selective and slow vs. fast fading regimes.
- [ ] **Figure 17.4** (`assets/Figure-17.4.png`) — (a) Fading envelope PDFs comparing Rayleigh ($K=0, m=1$), Rician ($K=3, 10$), and Nakagami-$m$ ($m=0.5, 2$) for unit average power $\Omega = 1$; (b) Clarke/Jakes U-shaped Doppler power spectral density $S_J(f)$ showing spectral peaks at $\pm f_{d,\max}$.
- [ ] **Figure 17.5** (`assets/Figure-17.5.png`) — Bit Error Rate versus average SNR $\bar{\gamma}_b$ (dB) comparing coherent BPSK in AWGN (exponential waterfall) against Rayleigh fading (inverse-linear $-10\text{ dB/decade}$ slope), demonstrating the $34.4\text{ dB}$ fading penalty at $P_b = 10^{-5}$.

## [18. Diversity, OFDM, MIMO, and Modern Cellular Systems](./18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems.md) (5 figures)

- [ ] **Figure 18.1** (`assets/Figure-18.1.png`) — Average BER versus per-branch average SNR $\bar{\gamma}$ for coherent BPSK with $L$-branch Maximal-Ratio Combining ($L = 1, 2, 4, 8$) in Rayleigh fading, showing how increasing diversity order steepens the BER slope ($\propto \bar{\gamma}^{-L}$) toward the non-fading AWGN bound.
- [ ] **Figure 18.2** (`assets/Figure-18.2.png`) — Frequency-domain spectra of overlapping orthogonal OFDM subcarriers spaced by $\Delta f = 1/T_u$, showing that the spectral peak of each $\operatorname{sinc}$ subcarrier coincides precisely with the nulls of all other subcarriers.
- [ ] **Figure 18.3** (`assets/Figure-18.3.png`) — Time-domain OFDM symbol structure showing how prepending the last $N_{\text{CP}}$ samples ($T_{\text{CP}} \ge \tau_{\max}$) absorbs inter-symbol multipath spillover and guarantees exact circular convolution within the $N$-sample FFT window.
- [ ] **Figure 18.4** (`assets/Figure-18.4.png`) — SVD-based MIMO architecture transforming the coupled $N_r \times N_t$ spatial channel $\mathbf{H}$ into $r = \operatorname{rank}(\mathbf{H})$ interference-free parallel spatial eigen-channels with gains $\sigma_1, \dots, \sigma_r$.
- [ ] **Figure 18.5** (`assets/Figure-18.5.png`) — Hexagonal cellular frequency reuse geometry for cluster size $N = 7$ ($i = 2, j = 1$), depicting cell radius $R$, center-to-center co-channel distance $D = R\sqrt{3N}$, the $6$ first-tier co-channel interferers, and $120^\circ$ directional sectoring reducing interferers from $6$ to $2$.

## [19. Optical Fiber Communications](./19-Optical-Fiber-Communications.md) (5 figures)

- [ ] **Figure 19.1** (`assets/Figure-19.1.png`) — Optical fiber cross-section and meridional ray path illustrating external acceptance cone ($\theta_a$), air-core refraction ($\theta_r$), critical angle ($\theta_c$) at the core-cladding interface, and guided propagation via Total Internal Reflection.
- [ ] **Figure 19.2** (`assets/Figure-19.2.png`) — Side-by-side comparison of refractive index profiles $n(r)$, ray trajectories, and output optical pulse spreading for Step-Index Multimode (SI-MMF), Parabolic Graded-Index (GRIN), and Single-Mode (SMF) fibers.
- [ ] **Figure 19.3** (`assets/Figure-19.3.png`) — Attenuation spectrum ($\text{dB/km}$) of fused-silica optical fiber versus wavelength showing the falling Rayleigh scattering limit ($\propto \lambda^{-4}$), rising infrared absorption tail, $\text{OH}^-$ water absorption peaks, and the $850\text{ nm}$, $1310\text{ nm}$, and $1550\text{ nm}$ transmission windows.
- [ ] **Figure 19.4** (`assets/Figure-19.4.png`) — Chromatic dispersion curves $D(\lambda)$ versus wavelength illustrating material dispersion $D_M$, waveguide dispersion $D_W$, and total dispersion $D_T = D_M + D_W$ crossing zero at $1310\text{ nm}$ for standard SMF and shifted to $1550\text{ nm}$ in Dispersion-Shifted Fiber (DSF).
- [ ] **Figure 19.5** (`assets/Figure-19.5.png`) — (a) Optical power vs. drive current ($L\text{–}I$) and spectral linewidth comparison between LED and Laser Diode (LD); (b) Long-haul DWDM optical link multiplexing $N$ C-band wavelengths amplified simultaneously by in-line Erbium-Doped Fiber Amplifiers (EDFAs).

## [20. Satellite Communications](./20-Satellite-Communications.md) (5 figures)

- [ ] **Figure 20.1** (`assets/Figure-20.1.png`) — (a) Elliptical Keplerian orbit illustrating Earth at one focus, semi-major axis $a$, perigee $r_p$, apogee $r_a$, and orbital inclination $i$; (b) Scale comparison of LEO, MEO, and GEO altitudes and footprint coverage.
- [ ] **Figure 20.2** (`assets/Figure-20.2.png`) — Earth-station look-angle geometry depicting geocentric angle $\gamma$, slant range $d$, elevation angle $E$, and azimuth angle $A$, together with the equinox alignment causing GEO solar eclipses and sun transit outages.
- [ ] **Figure 20.3** (`assets/Figure-20.3.png`) — Bent-pipe satellite transponder block diagram and nonlinear TWTA input-output power transfer characteristic illustrating the saturation point, Input Back-Off (IBO), Output Back-Off (OBO), and intermodulation distortion growth near saturation.
- [ ] **Figure 20.4** (`assets/Figure-20.4.png`) — End-to-end GEO satellite uplink and downlink power/noise budget cascade showing EIRP, $>205\text{ dB}$ FSPL, rain fade, $G/T$, and reciprocal combination of $(C/N_0)_U$, $(C/N_0)_D$, and $(C/I_0)$ into $(C/N_0)_{\text{total}}$.
- [ ] **Figure 20.5** (`assets/Figure-20.5.png`) — Comparison of satellite multiple-access schemes: (a) FDMA multi-carrier allocation with guard bands; (b) TDMA frame timing showing reference burst, traffic bursts, preambles, and guard times; (c) High-Throughput Satellite (HTS) 4-color spot-beam frequency/polarization reuse map.
