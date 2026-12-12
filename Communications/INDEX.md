# EC Concepts

## Communications

### [[01-Introduction-to-Communication-Systems-and-Spectral-Review|Chapter 1: Introduction to Communication Systems and Spectral Review]]

- [[01-Introduction-to-Communication-Systems-and-Spectral-Review#1.1 Elements of a Communication System|1.1 Elements of a Communication System]]
  - 1.1.1 Information source, input transducer, transmitter, channel, receiver, and destination
  - 1.1.2 Analog vs. digital communication architectures and primary resources (bandwidth and transmit power)
  - 1.1.3 Electromagnetic frequency bands, propagation modes, and why modulation is essential
  - 1.1.4 Fundamental channel impairments: attenuation, distortion, interference, and noise
- [[01-Introduction-to-Communication-Systems-and-Spectral-Review#1.2 Essential Spectral and System Tools for Communications|1.2 Essential Spectral and System Tools for Communications]]
  - 1.2.1 Review of Fourier transform properties: linearity, time/frequency shifting, duality, modulation, and Parseval's theorem
  - 1.2.2 Energy Spectral Density (ESD), Power Spectral Density (PSD), and transmission through LTI channels
  - 1.2.3 Conditions for distortionless transmission and group delay vs. phase delay
- [[01-Introduction-to-Communication-Systems-and-Spectral-Review#1.3 Hilbert Transform, Analytic Signals, and Complex Baseband Equivalent|1.3 Hilbert Transform, Analytic Signals, and Complex Baseband Equivalent]]
  - 1.3.1 Definition and frequency response of the Hilbert transform ($-90^\circ$ phase shifter)
  - 1.3.2 Key Hilbert transform pairs and Bedrosian's product theorem
  - 1.3.3 Pre-envelope (analytic signal) $x_+(t)$ and suppression of negative frequencies
  - 1.3.4 Complex envelope $\tilde{x}(t)$, in-phase $x_I(t)$ and quadrature $x_Q(t)$ components of bandpass signals
  - 1.3.5 Bandpass LTI filtering via equivalent low-pass impulse response $\tilde{h}(t)$

### [[02-Amplitude-Modulation-DSB-AM-SSB-VSB|Chapter 2: Amplitude Modulation: DSB-SC, Conventional AM, SSB, and VSB]]

- [[02-Amplitude-Modulation-DSB-AM-SSB-VSB#2.1 Double-Sideband Suppressed-Carrier (DSB-SC) Modulation|2.1 Double-Sideband Suppressed-Carrier (DSB-SC) Modulation]]
  - 2.1.1 Time-domain waveform, frequency spectrum, and transmission bandwidth ($2W$)
  - 2.1.2 Generation circuits: product modulators, balanced modulators, and ring (switching) modulators
  - 2.1.3 Coherent (synchronous) demodulation and sensitivity to carrier phase and frequency errors
  - 2.1.4 Quadrature-Carrier Multiplexing (QCM) and phase-error crosstalk
- [[02-Amplitude-Modulation-DSB-AM-SSB-VSB#2.2 Conventional Amplitude Modulation (AM / DSB-LC)|2.2 Conventional Amplitude Modulation (AM / DSB-LC)]]
  - 2.2.1 AM signal equation, modulation index ($\mu$), overmodulation distortion, and envelope condition
  - 2.2.2 Single-tone and multi-tone AM spectra, total sideband power, and power efficiency ($\eta$)
  - 2.2.3 Generation of AM: square-law modulator and switching modulator
  - 2.2.4 Non-coherent envelope detector: RC time-constant design and diagonal clipping condition
- [[02-Amplitude-Modulation-DSB-AM-SSB-VSB#2.3 Single-Sideband (SSB-SC) Modulation|2.3 Single-Sideband (SSB-SC) Modulation]]
  - 2.3.1 Bandwidth halving ($W$): canonical Hilbert-transform time-domain representation of USB and LSB
  - 2.3.2 Frequency-discrimination (filtering) method and guard-band limitation
  - 2.3.3 Phase-discrimination (Hartley) method and Weaver's third method
  - 2.3.4 Coherent demodulation of SSB and effect of local-oscillator phase/frequency offset
- [[02-Amplitude-Modulation-DSB-AM-SSB-VSB#2.4 Vestigial Sideband (VSB) Modulation|2.4 Vestigial Sideband (VSB) Modulation]]
  - 2.4.1 Motivation for VSB (video/TV signals with low-frequency content) and vestigial shaping filter
  - 2.4.2 Exact vestigial symmetry condition $H(f_c + f) + H(f_c - f) = 2H(f_c)$ for distortionless recovery
  - 2.4.3 Comprehensive comparison of AM, DSB-SC, SSB-SC, and VSB systems

### [[03-Angle-Modulation-PM-and-FM|Chapter 3: Angle Modulation: Phase Modulation (PM) and Frequency Modulation (FM)]]

- [[03-Angle-Modulation-PM-and-FM#3.1 Fundamentals of Instantaneous Phase and Frequency|3.1 Fundamentals of Instantaneous Phase and Frequency]]
  - 3.1.1 Constant-envelope intuition and definitions of instantaneous phase $\theta_i(t)$ and frequency $f_i(t)$
  - 3.1.2 Phase Modulation (PM) and Frequency Modulation (FM) equations and their integral-derivative duality
  - 3.1.3 Single-tone FM: peak frequency deviation ($\Delta f$), modulation index ($\beta = \Delta f / f_m$), and deviation ratio ($D$)
- [[03-Angle-Modulation-PM-and-FM#3.2 Narrowband and Wideband FM Spectral Analysis|3.2 Narrowband and Wideband FM Spectral Analysis]]
  - 3.2.1 Narrowband FM (NBFM, $\beta \ll 1$): phasor comparison with conventional AM
  - 3.2.2 Wideband FM (WBFM): Fourier-series expansion via Bessel functions of the first kind $J_n(\beta)$
  - 3.2.3 Properties of $J_n(\beta)$, carrier-null points, and constant total transmitted power ($A_c^2/2$)
  - 3.2.4 Transmission bandwidth of FM: universal Bessel curve and Carson's rule ($B_T \approx 2(\Delta f + f_m)$)
- [[03-Angle-Modulation-PM-and-FM#3.3 Generation of FM Signals|3.3 Generation of FM Signals]]
  - 3.3.1 Direct FM generation using voltage-controlled oscillators (varactor diode VCO) and AFC stabilization
  - 3.3.2 Indirect (Armstrong) FM generation: NBFM modulator, frequency multipliers, and frequency mixers
- [[03-Angle-Modulation-PM-and-FM#3.4 Demodulation of FM Signals|3.4 Demodulation of FM Signals]]
  - 3.4.1 Ideal frequency discriminator (differentiator + envelope detector) and hard limiter
  - 3.4.2 Practical slope detectors: balanced slope detector, Foster-Seeley discriminator, and ratio detector
  - 3.4.3 Zero-crossing detector and Phase-Locked Loop (PLL) FM demodulator (linearized model)
  - 3.4.4 Nonlinear interference effects in FM and side-by-side comparison of AM, PM, and FM

### [[04-Radio-Transmitters-Superheterodyne-Receivers-and-Multiplexing|Chapter 4: Radio Transmitters, Superheterodyne Receivers, and Multiplexing]]

- [[04-Radio-Transmitters-Superheterodyne-Receivers-and-Multiplexing#4.1 Analog Radio Transmitters|4.1 Analog Radio Transmitters]]
  - 4.1.1 Low-level vs. high-level AM broadcast transmitter architectures
  - 4.1.2 Direct and Armstrong FM stereo broadcast transmitter architectures
  - 4.1.3 Frequency translation (heterodyning/mixing) and sideband inversion
- [[04-Radio-Transmitters-Superheterodyne-Receivers-and-Multiplexing#4.2 Radio Receivers and the Superheterodyne Architecture|4.2 Radio Receivers and the Superheterodyne Architecture]]
  - 4.2.1 Tuned Radio Frequency (TRF) receiver limitations (variable selectivity and stability)
  - 4.2.2 Superheterodyne receiver block diagram: RF amplifier, local oscillator, mixer, IF strip, detector, and AGC
  - 4.2.3 Choice of Intermediate Frequency ($455\text{ kHz}$ AM, $10.7\text{ MHz}$ FM) and high-side vs. low-side injection
  - 4.2.4 Image frequency ($f_{si} = f_s + 2f_{\text{IF}}$), image-rejection ratio (IRR), and double-conversion receivers
  - 4.2.5 Adjacent-channel selectivity, sensitivity, fidelity, and receiver tracking (three-point tracking)
- [[04-Radio-Transmitters-Superheterodyne-Receivers-and-Multiplexing#4.3 Multiplexing Techniques (FDM and TDM)|4.3 Multiplexing Techniques (FDM and TDM)]]
  - 4.3.1 Frequency-Division Multiplexing (FDM): carrier allocation, guard bands, and telephony group/supergroup hierarchy
  - 4.3.2 Time-Division Multiplexing (TDM): commutator/decommutator, frame synchronization, and Nyquist bandwidth
  - 4.3.3 Comparison of FDM and TDM and role of multiplexing in modern communication networks

### [[05-Probability-Theory-and-Random-Variables-for-Communications|Chapter 5: Probability Theory and Random Variables for Communications]]

- [[05-Probability-Theory-and-Random-Variables-for-Communications#5.1 Axiomatic Probability and Conditional Inference|5.1 Axiomatic Probability and Conditional Inference]]
  - 5.1.1 Sample space, events, Kolmogorov's axioms, and basic probability theorems
  - 5.1.2 Conditional probability, statistical independence, Total Probability Theorem, and Bayes' Rule
  - 5.1.3 Binary channel error-probability intuition using Bayes' theorem
- [[05-Probability-Theory-and-Random-Variables-for-Communications#5.2 Random Variables, Distributions, and Moments|5.2 Random Variables, Distributions, and Moments]]
  - 5.2.1 Discrete and continuous random variables: CDF $F_X(x)$, PDF $f_X(x)$, and PMF properties
  - 5.2.2 Statistical expectation, mean, variance, standard deviation, and $n$-th moments
  - 5.2.3 Characteristic function $\Phi_X(\omega)$, moment-generating function, and Chebyshev/Markov inequalities
- [[05-Probability-Theory-and-Random-Variables-for-Communications#5.3 Canonical Distributions in Communication Engineering|5.3 Canonical Distributions in Communication Engineering]]
  - 5.3.1 Bernoulli, Binomial, Poisson, and Uniform distributions
  - 5.3.2 Gaussian (Normal) distribution, standard normal tail $Q(x)$, error function $\operatorname{erfc}(x)$, and tight bounds on $Q(x)$
  - 5.3.3 Exponential, Rayleigh, Rician, and Chi-square distributions (envelope and fading statistics)
- [[05-Probability-Theory-and-Random-Variables-for-Communications#5.4 Multiple Random Variables and Transformations|5.4 Multiple Random Variables and Transformations]]
  - 5.4.1 Joint, marginal, and conditional PDFs; covariance, correlation coefficient $\rho$, and uncorrelatedness vs. independence
  - 5.4.2 Functions of a single random variable ($f_Y(y)$ via Jacobian) and sum of independent random variables (PDF convolution)
  - 5.4.3 Bivariate/multivariate Gaussian distributions and the Central Limit Theorem (CLT)

### [[06-Random-Processes-PSD-and-AWGN|Chapter 6: Random Processes, Autocorrelation, Power Spectral Density, and AWGN]]

- [[06-Random-Processes-PSD-and-AWGN#6.1 Fundamentals of Random (Stochastic) Processes|6.1 Fundamentals of Random (Stochastic) Processes]]
  - 6.1.1 Ensemble of sample functions, time averages vs. ensemble averages, and first/second-order statistics
  - 6.1.2 Strict-Sense Stationary (SSS) vs. Wide-Sense Stationary (WSS) processes
  - 6.1.3 Ergodicity (mean-ergodic and autocorrelation-ergodic) and why single-realization measurement works
  - 6.1.4 Properties of the autocorrelation function $R_X(\tau)$ and cross-correlation $R_{XY}(\tau)$
- [[06-Random-Processes-PSD-and-AWGN#6.2 Power Spectral Density (PSD) and LTI Filtering|6.2 Power Spectral Density (PSD) and LTI Filtering]]
  - 6.2.1 Wiener–Khinchin–Einstein theorem: Fourier transform pair $R_X(\tau) \leftrightarrow S_X(f)$
  - 6.2.2 Properties of $S_X(f)$ and total average power $E[X^2(t)] = R_X(0) = \int S_X(f)\,df$
  - 6.2.3 Transmission of a WSS process through an LTI system: $S_Y(f) = |H(f)|^2 S_X(f)$ and output autocorrelation
  - 6.2.4 Input-output cross-correlation and cross-spectral density
- [[06-Random-Processes-PSD-and-AWGN#6.3 Physical Noise Sources, White Noise, and Equivalent Noise Bandwidth|6.3 Physical Noise Sources, White Noise, and Equivalent Noise Bandwidth]]
  - 6.3.1 Thermal (Johnson-Nyquist) noise, shot noise, flicker ($1/f$) noise, and available noise power $kTB$
  - 6.3.2 Ideal Additive White Gaussian Noise (AWGN): $S_W(f) = N_0/2$ and $R_W(\tau) = \frac{N_0}{2}\delta(\tau)$
  - 6.3.3 Noise Figure ($F$), equivalent noise temperature ($T_e$), and Friis's formula for cascaded stages
  - 6.3.4 Equivalent noise bandwidth ($B_N$) of practical filters
- [[06-Random-Processes-PSD-and-AWGN#6.4 Narrowband (Bandpass) Noise Representation|6.4 Narrowband (Bandpass) Noise Representation]]
  - 6.4.1 Rice's in-phase and quadrature decomposition $n(t) = n_I(t)\cos(2\pi f_c t) - n_Q(t)\sin(2\pi f_c t)$
  - 6.4.2 Exact PSDs and statistical properties of $n_I(t)$ and $n_Q(t)$ (zero mean, equal variance, uncorrelated at same $t$)
  - 6.4.3 Envelope and phase representation of narrowband noise (Rayleigh envelope, uniform phase) and signal-plus-noise Rician envelope

### [[07-Noise-Performance-of-Analog-Modulation-Systems|Chapter 7: Noise Performance of Analog Modulation Systems]]

- [[07-Noise-Performance-of-Analog-Modulation-Systems#7.1 Receiver Noise Model and Figure of Merit|7.1 Receiver Noise Model and Figure of Merit]]
  - 7.1.1 Baseband reference system: channel signal-to-noise ratio $\gamma = \text{SNR}_c = S_T / (N_0 W)$
  - 7.1.2 Definition of Output SNR ($\text{SNR}_o$) and Figure of Merit ($\text{FOM} = \text{SNR}_o / \text{SNR}_c$)
- [[07-Noise-Performance-of-Analog-Modulation-Systems#7.2 Noise in Linear (Amplitude) Modulation Receivers|7.2 Noise in Linear (Amplitude) Modulation Receivers]]
  - 7.2.1 Coherent DSB-SC receiver in AWGN: exact proof that $\text{SNR}_o = \gamma$ ($\text{FOM} = 1$)
  - 7.2.2 Coherent SSB-SC receiver in AWGN: exact proof that $\text{SNR}_o = \gamma$ ($\text{FOM} = 1$) despite half bandwidth
  - 7.2.3 Conventional AM with coherent and envelope detection: derivation of $\text{FOM} = \frac{\mu^2 P_{m_n}}{1 + \mu^2 P_{m_n}} \le \frac{1}{3}$ (for single tone)
  - 7.2.4 AM threshold effect in envelope detectors at low carrier-to-noise ratio
- [[07-Noise-Performance-of-Analog-Modulation-Systems#7.3 Noise in Angle Modulation (PM and FM) Receivers|7.3 Noise in Angle Modulation (PM and FM) Receivers]]
  - 7.3.1 High-CNR phasor analysis of narrowband noise entering an ideal FM discriminator
  - 7.3.2 Parabolic output noise PSD $S_{n_o}(f) = \frac{N_0 f^2}{A_c^2}$ and exact derivation of $\text{SNR}_o = \frac{3}{2}\beta^2 \gamma$ (single tone)
  - 7.3.3 Power-bandwidth exchange in WBFM ($\text{SNR}_o \propto \beta^2$) vs. PM noise performance
  - 7.3.4 FM threshold effect (noise clicks), Carson-bandwidth threshold limit, and FM capture effect
- [[07-Noise-Performance-of-Analog-Modulation-Systems#7.4 Pre-Emphasis, De-Emphasis, and Overall Analog Comparison|7.4 Pre-Emphasis, De-Emphasis, and Overall Analog Comparison]]
  - 7.4.1 Physical motivation: exploiting the parabolic FM noise PSD with first-order RC networks
  - 7.4.2 Exact derivation of Pre-Emphasis / De-Emphasis SNR improvement factor ($I_{\text{PE/DE}}$)
  - 7.4.3 Master performance comparison table of Baseband, DSB-SC, SSB-SC, AM, PM, and FM

### [[08-Sampling-Quantization-PCM-and-Delta-Modulation|Chapter 8: Sampling, Quantization, PCM, Companding, DPCM, and Delta Modulation]]

- [[08-Sampling-Quantization-PCM-and-Delta-Modulation#8.1 Sampling and Analog Pulse Modulation (PAM, PWM, PPM)|8.1 Sampling and Analog Pulse Modulation (PAM, PWM, PPM)]]
  - 8.1.1 Nyquist-Shannon sampling theorem, aliasing, anti-aliasing filters, and practical flat-top aperture effect
  - 8.1.2 Pulse Amplitude Modulation (PAM), Pulse Width Modulation (PWM), and Pulse Position Modulation (PPM)
- [[08-Sampling-Quantization-PCM-and-Delta-Modulation#8.2 Uniform and Non-Uniform Quantization|8.2 Uniform and Non-Uniform Quantization]]
  - 8.2.1 Mid-rise vs. mid-tread uniform quantizers, step size $\Delta = 2m_p/L$, and quantization error variance $\Delta^2/12$
  - 8.2.2 Signal-to-Quantization-Noise Ratio (SQNR): exact derivation of $\text{SQNR}_{\text{dB}} = 6.02n + 1.76\text{ dB}$ (sinusoid) and $6.02n + 4.77 - 20\log_{10}(\text{crest factor})$
  - 8.2.3 Motivation for non-uniform quantization (weak speech signals) and Bennett's integral
  - 8.2.4 Companding laws: $\mu$-law (North America/Japan) and $A$-law (Europe/ITU-T) compressor-expander curves
- [[08-Sampling-Quantization-PCM-and-Delta-Modulation#8.3 Pulse Code Modulation (PCM)|8.3 Pulse Code Modulation (PCM)]]
  - 8.3.1 PCM transmitter, regenerative repeaters (why digital beats analog over long hops), and receiver
  - 8.3.2 Bit rate $R_b = n f_s$, minimum transmission bandwidth $B_{\text{PCM}} \ge R_b/2$, and binary/M-ary PCM
  - 8.3.3 Channel bit-error noise in PCM and combined quantization + channel-error SNR (PCM threshold)
- [[08-Sampling-Quantization-PCM-and-Delta-Modulation#8.4 Differential PCM (DPCM), Delta Modulation (DM), and ADM|8.4 Differential PCM (DPCM), Delta Modulation (DM), and ADM]]
  - 8.4.1 Exploiting sample-to-sample correlation via linear prediction: DPCM encoder/decoder and prediction gain
  - 8.4.2 Delta Modulation (1-bit DPCM): staircase approximation, transmitter/receiver, and minimum bandwidth
  - 8.4.3 Slope overload distortion ($\Delta f_s < \max|\dot{m}(t)|$) vs. granular noise and exact DM SQNR derivation
  - 8.4.4 Adaptive Delta Modulation (ADM) and ADPCM overview

### [[09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization|Chapter 9: Baseband Pulse Transmission, Line Coding, ISI, Nyquist Criterion, and Equalization]]

- [[09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization#9.1 Line Coding and Spectral Shaping|9.1 Line Coding and Spectral Shaping]]
  - 9.1.1 Desirable properties of line codes: zero DC, self-clocking, narrow bandwidth, transparency, and error detection
  - 9.1.2 Unipolar NRZ/RZ, Polar NRZ/RZ, Bipolar AMI, Manchester (split-phase), and HDB3/B8ZS waveforms
  - 9.1.3 General PSD derivation for random binary pulse trains $S_X(f) = \frac{1}{T_b}|P(f)|^2 \sum R_k e^{-j2\pi f k T_b}$
  - 9.1.4 Exact PSD formulas, null bandwidths, and comparison table of major line codes
- [[09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization#9.2 Inter-Symbol Interference (ISI) and the Eye Pattern|9.2 Inter-Symbol Interference (ISI) and the Eye Pattern]]
  - 9.2.1 Baseband PAM system model and exact origin of Inter-Symbol Interference in bandlimited channels
  - 9.2.2 Eye diagram construction and diagnostic metrics: noise margin, timing jitter, sensitivity to timing error, and zero-crossing distortion
- [[09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization#9.3 Nyquist's Criterion for Zero ISI and Raised-Cosine Pulses|9.3 Nyquist's Criterion for Zero ISI and Raised-Cosine Pulses]]
  - 9.3.1 Derivation of Nyquist's first criterion in time ($p(kT_b) = \delta[k]$) and frequency ($\sum P(f - m/T_b) = T_b$)
  - 9.3.2 Ideal Nyquist channel ($\text{sinc}$ pulse) and its practical flaws (non-causality, $1/t$ tail sensitivity)
  - 9.3.3 Raised-Cosine (RC) roll-off spectrum, roll-off factor $\alpha \in [0, 1]$, bandwidth $B = \frac{R_s}{2}(1 + \alpha)$, and Root-Raised-Cosine (RRC) split
- [[09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization#9.4 Correlative-Level (Partial-Response) Coding and Equalization|9.4 Correlative-Level (Partial-Response) Coding and Equalization]]
  - 9.4.1 Controlled ISI: Duobinary ($1 + D$) and Modified Duobinary ($1 - D^2$) signaling achieving $R_b/2$ bandwidth
  - 9.4.2 Error propagation problem and differential precoding solution
  - 9.4.3 Adaptive channel equalization: Zero-Forcing (ZF) equalizer, MMSE equalizer, LMS algorithm, and Decision-Feedback Equalizer (DFE)

### [[10-Geometric-Signal-Space-Matched-Filter-and-Optimal-Detection|Chapter 10: Geometric Signal-Space Representation, Matched Filter, and Optimal MAP/ML Detection]]

- [[10-Geometric-Signal-Space-Matched-Filter-and-Optimal-Detection#10.1 Geometric Representation of Signals (Signal Space)|10.1 Geometric Representation of Signals (Signal Space)]]
  - 10.1.1 Inner product, norm, signal energy, Euclidean distance, and $N$-dimensional vector space intuition
  - 10.1.2 Gram–Schmidt Orthogonalization Procedure (GSOP): full step-by-step algorithm and basis synthesis
  - 10.1.3 Representing AWGN in signal space: Theorem of Irrelevance (orthogonal noise components carry zero information)
- [[10-Geometric-Signal-Space-Matched-Filter-and-Optimal-Detection#10.2 Matched Filter and Correlation Receiver|10.2 Matched Filter and Correlation Receiver]]
  - 10.2.1 Maximizing output SNR at sampling instant $T$: Cauchy–Schwarz derivation of $h_{\text{opt}}(t) = k\,s(T - t)$
  - 10.2.2 Key properties of matched filters: peak $\text{SNR}_{\max} = 2E/N_0$ depends ONLY on signal energy $E$ (not pulse shape!)
  - 10.2.3 Exact equivalence between the Matched Filter bank and the Correlation Receiver
  - 10.2.4 Integrate-and-Dump filter for rectangular pulses and matched filtering in colored noise (whitening filter)
- [[10-Geometric-Signal-Space-Matched-Filter-and-Optimal-Detection#10.3 Optimal Hypothesis Testing: MAP and ML Receivers|10.3 Optimal Hypothesis Testing: MAP and ML Receivers]]
  - 10.3.1 Minimum-probability-of-error criterion and derivation of the Maximum A Posteriori (MAP) decision rule
  - 10.3.2 Maximum Likelihood (ML) rule for equiprobable symbols and Minimum Euclidean Distance geometry
  - 10.3.3 Decision regions (Voronoi cells), optimal threshold shift for unequal priors, and binary error probability $P_e = Q\left(\frac{d_{12}}{2\sqrt{N_0/2}}\right)$
  - 10.3.4 Exact $P_e$ vs. Union Bound and Nearest-Neighbor Approximation for $M$-ary constellations

### [[11-Digital-Passband-Modulation-Coherent-and-Non-Coherent|Chapter 11: Coherent and Non-Coherent Digital Passband Modulation]]

- [[11-Digital-Passband-Modulation-Coherent-and-Non-Coherent#11.1 Binary Coherent Modulation Schemes|11.1 Binary Coherent Modulation Schemes]]
  - 11.1.1 Binary Amplitude Shift Keying (BASK / OOK): constellation, PSD, bandwidth, and $P_e = Q\left(\sqrt{E_b/N_0}\right)$
  - 11.1.2 Binary Phase Shift Keying (BPSK): antipodal optimality, $P_e = Q\left(\sqrt{2E_b/N_0}\right)$, and $3\text{ dB}$ advantage over FSK/ASK
  - 11.1.3 Coherent Binary Frequency Shift Keying (BFSK): orthogonal tone spacing ($\Delta f = 1/2T_b$), Sunde's FSK, and $P_e = Q\left(\sqrt{E_b/N_0}\right)$
- [[11-Digital-Passband-Modulation-Coherent-and-Non-Coherent#11.2 Quadrature and $M$-ary Coherent Modulation Schemes|11.2 Quadrature and $M$-ary Coherent Modulation Schemes]]
  - 11.2.1 QPSK: two orthogonal BPSK streams, Gray coding, identical BER to BPSK with double spectral efficiency ($2\text{ bps/Hz}$)
  - 11.2.2 Offset QPSK (OQPSK) and $\pi/4$-QPSK (reducing $180^\circ$ phase transitions for nonlinear amplifiers)
  - 11.2.3 $M$-ary PSK ($M$-PSK): circular constellation, symbol error probability $P_s \approx 2Q\left(\sqrt{\frac{2E_s}{N_0}}\sin\frac{\pi}{M}\right)$, and power penalty
  - 11.2.4 $M$-ary QAM (16-QAM, 64-QAM): rectangular lattice, average energy $E_{\text{avg}}$, exact square-QAM $P_s$, and superiority over $M$-PSK for $M \ge 8$
  - 11.2.5 $M$-ary Orthogonal FSK ($M$-FSK): power efficiency improving with $M$ at the expense of bandwidth
- [[11-Digital-Passband-Modulation-Coherent-and-Non-Coherent#11.3 Continuous-Phase Modulation: MSK and GMSK|11.3 Continuous-Phase Modulation: MSK and GMSK]]
  - 11.3.1 Continuous-Phase FSK (CPFSK) and Minimum Shift Keying (MSK, $h = 0.5$) with half-sinusoid pulse shaping
  - 11.3.2 MSK properties: constant envelope, rapid $1/f^4$ sidelobe decay, and BPSK-equivalent BER
  - 11.3.3 Gaussian Minimum Shift Keying (GMSK) used in GSM
- [[11-Digital-Passband-Modulation-Coherent-and-Non-Coherent#11.4 Non-Coherent and Differentially Coherent Modulation|11.4 Non-Coherent and Differentially Coherent Modulation]]
  - 11.4.1 Differential PSK (DPSK): differential encoding, suboptimal/optimal receiver, and $P_e = \frac{1}{2}e^{-E_b/N_0}$
  - 11.4.2 Non-coherent BFSK (envelope/square-law detector): derivation of $P_e = \frac{1}{2}e^{-E_b/(2N_0)}$ and tone spacing $\Delta f = 1/T_b$
  - 11.4.3 Non-coherent BASK and master comparative table of all digital modulation schemes (BER, bandwidth efficiency, power efficiency)

### [[12-Synchronization-and-RF-Link-Budget-Fundamentals|Chapter 12: Carrier Recovery, Symbol Timing Synchronization, and RF Link Budgets]]

- [[12-Synchronization-and-RF-Link-Budget-Fundamentals#12.1 Carrier Phase and Frequency Synchronization|12.1 Carrier Phase and Frequency Synchronization]]
  - 12.1.1 Impact of carrier phase error $\phi$ ($\cos^2\phi$ SNR loss in BPSK; I/Q crosstalk in QPSK)
  - 12.1.2 Pilot-aided vs. blind carrier recovery: Squaring Loop and $M$-th Power Loop
  - 12.1.3 Costas Loop for suppressed-carrier BPSK/QPSK and $180^\circ$ phase ambiguity resolution (differential encoding / preambles)
  - 12.1.4 Decision-Directed carrier phase estimation and PLL loop bandwidth trade-off
- [[12-Synchronization-and-RF-Link-Budget-Fundamentals#12.2 Symbol Timing and Frame Synchronization|12.2 Symbol Timing and Frame Synchronization]]
  - 12.2.1 Impact of symbol-timing offset $\tau$ on matched-filter output and ISI
  - 12.2.2 Early-Late Gate synchronizer, Gardner timing error detector, and Mueller-Müller algorithm
  - 12.2.3 Frame synchronization using Barker sequences and unique correlation words
- [[12-Synchronization-and-RF-Link-Budget-Fundamentals#12.3 RF Link Budget Fundamentals|12.3 RF Link Budget Fundamentals]]
  - 12.3.1 Decibel units ($\text{dB}, \text{dBm}, \text{dBW}, \text{dBi}$), Effective Isotropic Radiated Power (EIRP), and antenna gain
  - 12.3.2 Friis Free-Space Transmission Formula and Free-Space Path Loss (FSPL)
  - 12.3.3 Receiver noise figure, system noise temperature $T_{\text{sys}}$, figure of merit $G/T$, and $C/N_0 \leftrightarrow E_b/N_0$ conversion
  - 12.3.4 Complete end-to-end RF link margin calculation with fading and implementation losses

### [[13-Information-Theory-Entropy-and-Source-Coding|Chapter 13: Information Theory: Entropy, Mutual Information, and Source Coding]]

- [[13-Information-Theory-Entropy-and-Source-Coding#13.1 Information Measure and Source Entropy|13.1 Information Measure and Source Entropy]]
  - 13.1.1 Physical intuition of surprise/uncertainty and axiomatic derivation of self-information $I(x_i) = -\log_2 P(x_i)$
  - 13.1.2 Source entropy $H(X)$, bounds $0 \le H(X) \le \log_2 M$, binary entropy function $H_b(p)$, and source information rate $R = r_s H(X)$
  - 13.1.3 Extension of a Discrete Memoryless Source (DMS) and Markov source entropy
- [[13-Information-Theory-Entropy-and-Source-Coding#13.2 Joint Entropy, Conditional Entropy, and Mutual Information|13.2 Joint Entropy, Conditional Entropy, and Mutual Information]]
  - 13.2.1 Joint entropy $H(X, Y)$, conditional entropy (equivocation) $H(X|Y)$, and chain rule $H(X,Y) = H(X) + H(Y|X)$
  - 13.2.2 Mutual information $I(X; Y) = H(X) - H(X|Y) = H(Y) - H(Y|X)$ and Venn diagram representation
  - 13.2.3 Kullback–Leibler divergence $D_{\text{KL}}(P \| Q) \ge 0$, Gibbs' inequality, and Data Processing Inequality
- [[13-Information-Theory-Entropy-and-Source-Coding#13.3 Lossless Source Coding (Data Compression)|13.3 Lossless Source Coding (Data Compression)]]
  - 13.3.1 Fixed-length vs. variable-length codes, uniquely decodable codes, and prefix-free (instantaneous) codes
  - 13.3.2 Kraft–McMillan inequality $\sum D^{-l_i} \le 1$ and binary code trees
  - 13.3.3 Shannon's First (Source Coding) Theorem: $H(X) \le \bar{L} < H(X) + 1$, coding efficiency $\eta$, and redundancy
  - 13.3.4 Shannon–Fano coding vs. Huffman coding (optimal prefix code construction and variance minimization)
  - 13.3.5 Dictionary-based universal compression: Lempel–Ziv (LZ77/LZ78/LZW) and Arithmetic Coding overview

### [[14-Channel-Capacity-and-Shannon-Hartley-Theorem|Chapter 14: Channel Capacity, Shannon–Hartley Theorem, and Power–Bandwidth Trade-Offs]]

- [[14-Channel-Capacity-and-Shannon-Hartley-Theorem#14.1 Discrete Memoryless Channels (DMC) and Channel Capacity|14.1 Discrete Memoryless Channels (DMC) and Channel Capacity]]
  - 14.1.1 Channel transition probability matrix $P(Y|X)$ and formal definition of capacity $C = \max_{P(X)} I(X; Y)$
  - 14.1.2 Lossless, deterministic, and noiseless channel capacities
  - 14.1.3 Binary Symmetric Channel (BSC): exact derivation of $C_{\text{BSC}} = 1 - H_b(p)$
  - 14.1.4 Binary Erasure Channel (BEC): exact derivation of $C_{\text{BEC}} = 1 - \epsilon$ and symmetric/cascaded channels
  - 14.1.5 Shannon's Second (Noisy-Channel Coding) Theorem: reliable communication iff $R < C$
- [[14-Channel-Capacity-and-Shannon-Hartley-Theorem#14.2 Differential Entropy and the AWGN Channel Capacity|14.2 Differential Entropy and the AWGN Channel Capacity]]
  - 14.2.1 Continuous (differential) entropy $h(X)$ and proof that Gaussian maximizes $h(X)$ for fixed variance $\sigma^2$
  - 14.2.2 Exact derivation of the Shannon–Hartley Capacity Theorem: $C = B \log_2\left(1 + \frac{S}{N_0 B}\right)$
  - 14.2.3 Bandwidth-limited vs. power-limited regimes and infinite-bandwidth limit $C_\infty = 1.44 \frac{S}{N_0}$
- [[14-Channel-Capacity-and-Shannon-Hartley-Theorem#14.3 The Ultimate Shannon Limit and Spectral-Efficiency Plane|14.3 The Ultimate Shannon Limit and Spectral-Efficiency Plane]]
  - 14.3.1 Derivation of the Shannon Limit $\left(\frac{E_b}{N_0}\right)_{\min} = \ln 2 \approx 0.693 = -1.59\text{ dB}$ as $B \to \infty$
  - 14.3.2 Bandwidth efficiency diagram ($\eta = R_b/B$ vs. $E_b/N_0$): plotting BPSK, QPSK, M-QAM, M-FSK against the Shannon boundary
  - 14.3.3 Water-filling capacity allocation for parallel/colored-noise Gaussian channels

### [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC|Chapter 15: Error-Control Coding: Block, Cyclic, Convolutional, Turbo, and LDPC Codes]]

- [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC#15.1 Fundamentals of Channel Coding and Distance Bounds|15.1 Fundamentals of Channel Coding and Distance Bounds]]
  - 15.1.1 Forward Error Correction (FEC) vs. ARQ, code rate $R_c = k/n$, and coding gain
  - 15.1.2 Hamming weight $w(\mathbf{c})$, Hamming distance $d(\mathbf{c}_1, \mathbf{c}_2)$, and minimum distance $d_{\min}$
  - 15.1.3 Error detection ($d_{\min} - 1$) and error correction ($t = \lfloor (d_{\min} - 1)/2 \rfloor$) capabilities; Hamming & Singleton bounds
- [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC#15.2 Linear Block Codes (LBC)|15.2 Linear Block Codes (LBC)]]
  - 15.2.1 Systematic Generator matrix $\mathbf{G} = [\mathbf{I}_k \mid \mathbf{P}]$ and Parity-Check matrix $\mathbf{H} = [\mathbf{P}^T \mid \mathbf{I}_{n-k}]$ with $\mathbf{G}\mathbf{H}^T = \mathbf{0}$
  - 15.2.2 Syndrome calculation $\mathbf{s} = \mathbf{r}\mathbf{H}^T = \mathbf{e}\mathbf{H}^T$, standard array, coset leaders, and syndrome decoding
  - 15.2.3 Single-error-correcting Hamming codes $(7,4)$ and Reed-Solomon (RS) burst-error codes overview
- [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC#15.3 Cyclic Codes and CRC|15.3 Cyclic Codes and CRC]]
  - 15.3.1 Polynomial representation over $\text{GF}(2)$, generator polynomial $g(x)$ dividing $x^n + 1$, and systematic encoding
  - 15.3.2 Shift-register encoder/syndrome circuits and Cyclic Redundancy Check (CRC) error detection in networking
- [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC#15.4 Convolutional Codes and the Viterbi Algorithm|15.4 Convolutional Codes and the Viterbi Algorithm]]
  - 15.4.1 Convolutional encoder parameters $(n, k, K)$, impulse-response polynomials, state diagram, code tree, and trellis diagram
  - 15.4.2 Hard-decision (Hamming) vs. soft-decision (Euclidean) Maximum-Likelihood decoding via the Viterbi Algorithm
  - 15.4.3 Free distance $d_{\text{free}}$, transfer function bound, and coding gain
- [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC#15.5 Capacity-Approaching Modern Codes|15.5 Capacity-Approaching Modern Codes]]
  - 15.5.1 Turbo codes: parallel concatenated RSC encoders, interleaver, and iterative extrinsic-information (BCJR/MAP) exchange
  - 15.5.2 Low-Density Parity-Check (LDPC) codes: sparse $\mathbf{H}$ matrix, Tanner graphs, belief propagation, and Polar codes (5G)

### [[16-Spread-Spectrum-Modulation-and-CDMA|Chapter 16: Spread-Spectrum Modulation (DSSS, FHSS) and CDMA]]

- [[16-Spread-Spectrum-Modulation-and-CDMA#16.1 Principles of Spread-Spectrum Communications|16.1 Principles of Spread-Spectrum Communications]]
  - 16.1.1 Motivation: anti-jamming, low probability of intercept (LPI), multipath resolution, and multiple access
  - 16.1.2 Pseudo-Noise (PN) maximal-length ($m$-sequence) generation via LFSRs: balance, run, and two-valued autocorrelation properties
  - 16.1.3 Gold codes and Walsh-Hadamard orthogonal spreading codes
- [[16-Spread-Spectrum-Modulation-and-CDMA#16.2 Direct-Sequence Spread Spectrum (DSSS)|16.2 Direct-Sequence Spread Spectrum (DSSS)]]
  - 16.2.1 DSSS/BPSK transmitter and despreading receiver: chip rate $R_c \gg R_b$ and spectral spreading
  - 16.2.2 Processing Gain ($G_p = T_b/T_c = W_{ss}/R_b$) and Jamming Margin ($J/S$ tolerance)
  - 16.2.3 Narrowband interference rejection intuition (despreading collapses signal while spreading jammer)
  - 16.2.4 PN code acquisition (sliding correlator) and tracking (Delay-Locked Loop, DLL)
- [[16-Spread-Spectrum-Modulation-and-CDMA#16.3 Frequency-Hopping Spread Spectrum (FHSS)|16.3 Frequency-Hopping Spread Spectrum (FHSS)]]
  - 16.3.1 Slow Frequency Hopping (SFH) vs. Fast Frequency Hopping (FFH) architectures and hop-set bandwidth
  - 16.3.2 Partial-band jamming vulnerability and comparison between DSSS and FHSS
- [[16-Spread-Spectrum-Modulation-and-CDMA#16.4 Code-Division Multiple Access (CDMA)|16.4 Code-Division Multiple Access (CDMA)]]
  - 16.4.1 Multi-user interference (MUI) model, SINR, and soft capacity limit of CDMA
  - 16.4.2 The Near-Far Problem, closed-loop power control, and the RAKE receiver for multipath combining

### [[17-Wireless-Fading-Channels-and-Multipath-Propagation|Chapter 17: Wireless Fading Channels: Path Loss, Shadowing, and Multipath Propagation]]

- [[17-Wireless-Fading-Channels-and-Multipath-Propagation#17.1 Large-Scale Propagation Modeling|17.1 Large-Scale Propagation Modeling]]
  - 17.1.1 Free-space path loss vs. two-ray ground-reflection model ($d^{-4}$ roll-off beyond crossover distance)
  - 17.1.2 Simplified log-distance path-loss model (path-loss exponent $\gamma$) and log-normal shadowing ($X_\sigma$)
  - 17.1.3 Outage probability and cell-coverage area estimation under path loss + shadowing
- [[17-Wireless-Fading-Channels-and-Multipath-Propagation#17.2 Small-Scale Multipath Fading and Channel Characterization|17.2 Small-Scale Multipath Fading and Channel Characterization]]
  - 17.2.1 Physical origin of multipath waves, time-varying impulse response $h(\tau, t)$, and Power Delay Profile (PDP)
  - 17.2.2 Delay spread ($\tau_{\max}$, RMS delay spread $\sigma_\tau$) and Coherence Bandwidth ($B_c \approx \frac{1}{5\sigma_\tau}$)
  - 17.2.3 Mobility, Doppler shift ($f_d = \frac{v}{\lambda}\cos\theta$), Doppler spread ($B_D = 2f_{d,\max}$), and Coherence Time ($T_c \approx \frac{0.423}{f_{d,\max}}$)
  - 17.2.4 Four-quadrant fading classification: Flat vs. Frequency-Selective and Slow vs. Fast fading
- [[17-Wireless-Fading-Channels-and-Multipath-Propagation#17.3 Statistical Fading Models and Performance Impact|17.3 Statistical Fading Models and Performance Impact]]
  - 17.3.1 Clarke/Jakes isotropic scattering model: Rayleigh envelope PDF (NLOS) and exponential instantaneous SNR $\gamma$
  - 17.3.2 Rician fading PDF (LOS component, $K$-factor) and Nakagami-$m$ fading
  - 17.3.3 Level Crossing Rate (LCR) and Average Fade Duration (AFD)
  - 17.3.4 Average BER in Rayleigh fading: exact proof of $P_b \approx \frac{1}{4\bar{\gamma}}$ (inverse-linear decay vs. AWGN exponential!) and outage capacity

### [[18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems|Chapter 18: Diversity Techniques, OFDM, MIMO Systems, and Modern Cellular Architecture]]

- [[18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems#18.1 Diversity Combining Techniques|18.1 Diversity Combining Techniques]]
  - 18.1.1 Diversity principle: fighting deep fades via $L$ independent fading branches (time, frequency, space, polarization)
  - 18.1.2 Selection Combining (SC), Equal-Gain Combining (EGC), and Maximal-Ratio Combining (MRC) SNR derivations
  - 18.1.3 Diversity order $L$ turning BER from $\bar{\gamma}^{-1}$ into $\bar{\gamma}^{-L}$ and Alamouti $2\times 1$ Space-Time Block Coding (STBC)
- [[18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems#18.2 Orthogonal Frequency-Division Multiplexing (OFDM)|18.2 Orthogonal Frequency-Division Multiplexing (OFDM)]]
  - 18.2.1 Converting a frequency-selective wideband channel into $N$ parallel flat-fading orthogonal subcarriers ($\Delta f = 1/T_u$)
  - 18.2.2 Efficient IFFT/FFT baseband implementation of OFDM transceiver
  - 18.2.3 Cyclic Prefix (CP): turning linear channel convolution into circular convolution for single-tap frequency-domain equalization
  - 18.2.4 Practical OFDM challenges: Peak-to-Average Power Ratio (PAPR), Carrier Frequency Offset (CFO) / ICI, and SC-FDMA
- [[18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems#18.3 Multiple-Input Multiple-Output (MIMO) Systems|18.3 Multiple-Input Multiple-Output (MIMO) Systems]]
  - 18.3.1 Narrowband MIMO channel matrix $\mathbf{y} = \mathbf{H}\mathbf{x} + \mathbf{n}$ and SVD decomposition into parallel eigen-channels
  - 18.3.2 Spatial multiplexing gain ($\min(N_t, N_r)$), diversity–multiplexing trade-off, and beamforming / massive MIMO
  - 18.3.3 Ergodic MIMO capacity $C = \log_2 \det\left(\mathbf{I} + \frac{\text{SNR}}{N_t}\mathbf{H}\mathbf{H}^H\right)$
- [[18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems#18.4 Cellular Concept and Evolution Toward 4G LTE / 5G NR|18.4 Cellular Concept and Evolution Toward 4G LTE / 5G NR]]
  - 18.4.1 Hexagonal cell geometry, cluster size $N = i^2 + ij + j^2$, frequency reuse distance $D = R\sqrt{3N}$, and Co-Channel Interference (SIR)
  - 18.4.2 Cell splitting, sectoring, handoff, and Erlang-B trunking capacity
  - 18.4.3 Evolution from 1G–3G to 4G LTE (OFDMA) and 5G NR (mmWave, Massive MIMO, flexible numerology, eMBB/URLLC/mMTC)

### [[19-Optical-Fiber-Communications|Chapter 19: Optical Fiber Communications]]

- [[19-Optical-Fiber-Communications#19.1 Ray Optics and Waveguide Propagation in Optical Fibers|19.1 Ray Optics and Waveguide Propagation in Optical Fibers]]
  - 19.1.1 Optical fiber structure (core $n_1$, cladding $n_2$, jacket) and Total Internal Reflection (TIR)
  - 19.1.2 Acceptance angle ($\theta_a$), Numerical Aperture ($\text{NA} = \sqrt{n_1^2 - n_2^2} \approx n_1\sqrt{2\Delta}$), and fractional index difference $\Delta$
  - 19.1.3 Normalized frequency ($V$-number), single-mode cutoff condition ($V < 2.405$), and mode count $M \approx V^2/2$
  - 19.1.4 Step-Index Single-Mode (SMF), Step-Index Multimode (MMF), and Graded-Index (GRIN) fiber profiles
- [[19-Optical-Fiber-Communications#19.2 Fiber Attenuation and Dispersion Mechanisms|19.2 Fiber Attenuation and Dispersion Mechanisms]]
  - 19.2.1 Attenuation coefficient $\alpha$ ($\text{dB/km}$): intrinsic Rayleigh scattering ($\propto \lambda^{-4}$), IR/UV absorption, OH⁻ water peaks, and bending losses
  - 19.2.2 Three low-loss optical transmission windows ($850\text{ nm}$, $1310\text{ nm}$ O-band, $1550\text{ nm}$ C-band)
  - 19.2.3 Intermodal (modal) dispersion in step-index vs. GRIN fibers and bandwidth-distance product ($B \cdot L$)
  - 19.2.4 Intramodal (chromatic) dispersion (material + waveguide), zero-dispersion wavelength ($1310\text{ nm}$), dispersion-shifted fibers, and PMD
- [[19-Optical-Fiber-Communications#19.3 Optical Sources, Photodetectors, Amplifiers, and WDM|19.3 Optical Sources, Photodetectors, Amplifiers, and WDM]]
  - 19.3.1 Light-Emitting Diodes (LEDs: spontaneous emission) vs. Laser Diodes (LDs: stimulated emission, coherence, linewidth, threshold current)
  - 19.3.2 Photodetectors: PIN photodiode vs. Avalanche Photodiode (APD), quantum efficiency $\eta$, responsivity $\mathcal{R} = \frac{\eta q \lambda}{hc}$, shot & thermal noise
  - 19.3.3 Optical fiber link power budget and rise-time budget
  - 19.3.4 Erbium-Doped Fiber Amplifiers (EDFA at $1550\text{ nm}$) and Dense Wavelength-Division Multiplexing (DWDM)

### [[20-Satellite-Communications|Chapter 20: Satellite Communications]]

- [[20-Satellite-Communications#20.1 Orbital Mechanics and Satellite Constellations|20.1 Orbital Mechanics and Satellite Constellations]]
  - 20.1.1 Newton's gravitation and Kepler's three laws of planetary motion ($T^2 = \frac{4\pi^2}{\mu}a^3$)
  - 20.1.2 Orbital elements (apogee, perigee, eccentricity, inclination) and velocity/period derivations
  - 20.1.3 Geostationary Earth Orbit (GEO: altitude $35{,}786\text{ km}$, round-trip delay $\approx 240\text{–}280\text{ ms}$) vs. MEO and LEO constellations
  - 20.1.4 Earth-station look angles (elevation and azimuth), eclipse periods, and sun transit outages
- [[20-Satellite-Communications#20.2 Satellite Subsystems and Frequency Allocations|20.2 Satellite Subsystems and Frequency Allocations]]
  - 20.2.1 Space segment: attitude/orbit control (station keeping), solar power, thermal control, TT&C, and bent-pipe vs. regenerative transponders
  - 20.2.2 Microwave frequency bands (L, S, C, X, Ku, Ka) and trade-offs between antenna size and rain attenuation
- [[20-Satellite-Communications#20.3 Satellite Link Budget Analysis|20.3 Satellite Link Budget Analysis]]
  - 20.3.1 Uplink and downlink equations: EIRP, Free-Space Path Loss, atmospheric/rain attenuation, and Earth-station Figure of Merit ($G/T$)
  - 20.3.2 Carrier-to-Noise-Density ratio $(C/N_0)$ in dB-Hz and flux density / input back-off (IBO) of TWTA transponders
  - 20.3.3 Combined overall uplink + downlink performance: $\left(\frac{C}{N_0}\right)_{\text{total}}^{-1} = \left(\frac{C}{N_0}\right)_U^{-1} + \left(\frac{C}{N_0}\right)_D^{-1} + \left(\frac{C}{I_0}\right)^{-1}$
  - 20.3.4 Worked end-to-end GEO Ku-band satellite link budget numerical design
- [[20-Satellite-Communications#20.4 Satellite Multiple Access Schemes|20.4 Satellite Multiple Access Schemes]]
  - 20.4.1 FDMA (SCPC/MCPC) and transponder intermodulation back-off penalty
  - 20.4.2 TDMA frame structure (reference burst, guard time, preamble), frame efficiency, and single-carrier full-power operation
  - 20.4.3 CDMA and modern High-Throughput Satellites (HTS) with multi-beam frequency reuse
