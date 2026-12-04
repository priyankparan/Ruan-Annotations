# Figures Checklist — Signals and System

Tracks all figures referenced across Signals and System notes (`assets/Figure-X.Y.png`).

**Progress:** 160 / 160 figures ready in `assets/`

## [Chapter 1: Signals](./01-Signals.md) (23 figures)

- [x] **Figure 1.1** (`assets/Figure-1.1.png`) — A continuous-time signal x(t), the sampled discrete-time signal x[n], and the quantised digital signal.
- [x] **Figure 1.2** (`assets/Figure-1.2.png`) — Graphical (stem) representation of the sequence x[n] = {1, 2, 3, 2, 1}.
- [x] **Figure 1.3** (`assets/Figure-1.3.png`) — Unit step functions u(t) and u[n]; delayed step u(t − a) and advanced step u(t + a).
- [x] **Figure 1.4** (`assets/Figure-1.4.png`) — Unit ramp function r(t) and r[n]; delayed ramp r(t − a).
- [x] **Figure 1.5** (`assets/Figure-1.5.png`) — Unit parabolic function p(t).
- [x] **Figure 1.6** (`assets/Figure-1.6.png`) — Unit impulse δ(t) shown as an arrow of unit strength; δ[n]; and the limiting rectangular pulse of width Δ and height 1/Δ.
- [x] **Figure 1.7** (`assets/Figure-1.7.png`) — CT sinusoid with amplitude A, period T0 and phase φ; DT sinusoid cos(πn/6) showing 12-sample period.
- [x] **Figure 1.8** (`assets/Figure-1.8.png`) — Growing and decaying real exponentials in CT; the DT cases α > 1, 0 < α < 1, −1 < α < 0, α < −1.
- [x] **Figure 1.9** (`assets/Figure-1.9.png`) — Real and imaginary parts of a damped complex exponential e^{(−σ + jω0)t}; rotating phasor in the complex plane.
- [x] **Figure 1.10** (`assets/Figure-1.10.png`) — Rectangular (gate) pulse of width τ centred at the origin.
- [x] **Figure 1.11** (`assets/Figure-1.11.png`) — Triangular pulse of unit height.
- [x] **Figure 1.12** (`assets/Figure-1.12.png`) — Signum function sgn(t).
- [x] **Figure 1.13** (`assets/Figure-1.13.png`) — Sinc function showing main lobe, side lobes and zero crossings.
- [x] **Figure 1.14** (`assets/Figure-1.14.png`) — Gaussian pulse.
- [x] **Figure 1.15** (`assets/Figure-1.15.png`) — A signal x(t), its delayed version x(t − 2) and advanced version x(t + 1).
- [x] **Figure 1.16** (`assets/Figure-1.16.png`) — A signal x(t) and its time-reversed version x(−t).
- [x] **Figure 1.17** (`assets/Figure-1.17.png`) — A signal x(t) with its compressed version x(2t) and expanded version x(t/2).
- [x] **Figure 1.18** (`assets/Figure-1.18.png`) — Step-by-step construction of x(−2t + 3) from x(t).
- [x] **Figure 1.19** (`assets/Figure-1.19.png`) — Addition and multiplication of two signals (e.g. sine + ramp, and sine × rectangular pulse).
- [x] **Figure 1.20** (`assets/Figure-1.20.png`) — A periodic CT waveform with its fundamental period T0 marked, and a non-periodic signal for comparison.
- [x] **Figure 1.21** (`assets/Figure-1.21.png`) — Examples of causal, anti-causal and non-causal signals.
- [x] **Figure 1.22** (`assets/Figure-1.22.png`) — A signal x(t) decomposed into its even part xe(t) and odd part xo(t).
- [x] **Figure 1.23** (`assets/Figure-1.23.png`) — Side-by-side beginner comparison of Continuous-Time $x(t)$, Discrete-Time $x[n]$ (sampled in time), and Digital (sampled and amplitude-quantized) signals.

## [Chapter 2: Systems](./02-Systems.md) (10 figures)

- [x] **Figure 2.1** (`assets/Figure-2.1.png`) — Block diagram representation of a continuous-time system $y(t) = \mathcal{T}\{x(t)\}$ and a discrete-time system $y[n] = \mathcal{T}\{x[n]\}$.
- [x] **Figure 2.2** (`assets/Figure-2.2.png`) — Basic system interconnections: (a) series (cascade), (b) parallel, and (c) negative feedback.
- [x] **Figure 2.3** (`assets/Figure-2.3.png`) — Comparison between a lumped-parameter $RLC$ circuit (governed by an ODE) and a distributed-parameter transmission line of incremental sections $\Delta z$ (governed by a PDE).
- [x] **Figure 2.4** (`assets/Figure-2.4.png`) — (a) Static system: resistive voltage divider $v_{\text{out}}(t) = R_2/(R_1+R_2)\,v_{\text{in}}(t)$; (b) Dynamic CT system: capacitor $v(t) = \frac{1}{C}\int_{-\infty}^{t} i(\tau)\,d\tau$; (c) Dynamic DT system: unit delay $y[n] = x[n-1]$.
- [x] **Figure 2.5** (`assets/Figure-2.5.png`) — Time-axis dependence for causal vs non-causal systems: a causal system at $t_0$ only uses $x(t)$ for $t \le t_0$, whereas a non-causal system also accesses $t > t_0$.
- [x] **Figure 2.6** (`assets/Figure-2.6.png`) — Block diagram of the superposition test: the output from the weighted sum of inputs (top path) must equal the weighted sum of individual outputs (bottom path).
- [x] **Figure 2.7** (`assets/Figure-2.7.png`) — Shift-before vs shift-after test for time invariance: passing $x(t - t_0)$ through $\mathcal{T}$ must yield the exact same signal as shifting $y(t)$ by $t_0$.
- [x] **Figure 2.8** (`assets/Figure-2.8.png`) — Response to a bounded unit step input $x(t) = u(t)$: (a) BIBO stable system output remains bounded ($|y(t)| \le M_y$); (b) BIBO unstable system output grows without bound.
- [x] **Figure 2.9** (`assets/Figure-2.9.png`) — Invertibility: cascading a system $\mathcal{T}$ with its inverse $\mathcal{T}^{-1}$ yields the identity system, recovering $x(t)$ from $y(t)$.
- [x] **Figure 2.10** (`assets/Figure-2.10.png`) — (a) Non-recursive FIR filter structure and its finite-duration impulse response $h[n]$; (b) Recursive IIR filter structure with feedback and its infinite-duration decaying impulse response $h[n]$.

## [Chapter 3: Signal Analysis](./03-Signal-Analysis.md) (9 figures)

- [x] **Figure 3.1** (`assets/Figure-3.1.png`) — Geometric projection of vector $\mathbf{A}_1$ onto $\mathbf{A}_2$. The approximation $c_{12}\mathbf{A}_2$ minimizes the length of the error vector $\mathbf{e} = \mathbf{A}_1 - c_{12}\mathbf{A}_2$ when $\mathbf{e}$ is perpendicular to $\mathbf{A}_2$.
- [x] **Figure 3.2** (`assets/Figure-3.2.png`) — Approximating a signal $f_1(t)$ over $[t_1, t_2]$ by $c_{12}f_2(t)$, showing $f_1(t)$, the scaled component $c_{12}f_2(t)$, and the residual error signal $e(t) = f_1(t) - c_{12}f_2(t)$.
- [x] **Figure 3.3** (`assets/Figure-3.3.png`) — Graphical evaluation of $c_{12}$ for a triangular/ramp signal $f_1(t)$ projected onto a bipolar rectangular pulse $f_2(t)$ over $[0, 2]$. Shown vertically aligned: $f_1(t)$, $f_2(t)$, the product $f_1(t)f_2(t)$ with shaded positive/negative areas, and $f_2^2(t)$.
- [x] **Figure 3.4** (`assets/Figure-3.4.png`) — A 3-D orthogonal vector space with mutually perpendicular basis vectors $\mathbf{x}_1, \mathbf{x}_2, \mathbf{x}_3$, showing an arbitrary vector $\mathbf{A}$ decomposed as $\mathbf{A} = c_1\mathbf{x}_1 + c_2\mathbf{x}_2 + c_3\mathbf{x}_3$.
- [x] **Figure 3.5** (`assets/Figure-3.5.png`) — The first four Walsh functions $W_0(t), W_1(t), W_2(t), W_3(t)$ on $[0, 1]$, illustrating a mutually orthogonal (in fact orthonormal) set of piecewise-constant signals taking values $\pm 1$.
- [x] **Figure 3.6** (`assets/Figure-3.6.png`) — Sinusoidal approximation of the bipolar square wave $f(t)$ on $[0, 2\pi]$ using 1 term ($\frac{4}{\pi}\sin t$), 2 terms ($\frac{4}{\pi}\sin t + \frac{4}{3\pi}\sin 3t$), and 3 terms ($\frac{4}{\pi}\sin t + \frac{4}{3\pi}\sin 3t + \frac{4}{5\pi}\sin 5t$), along with the corresponding error signals $e_N(t)$.
- [x] **Figure 3.7** (`assets/Figure-3.7.png`) — Mean-square error $\varepsilon_N$ versus number of sinusoidal harmonics $N$ for the square-wave approximation, showing monotonic decay from $0.1894$ ($1$ term) toward $0$ as $N \to \infty$.
- [x] **Figure 3.8** (`assets/Figure-3.8.png`) — Approximation of $f(t) = \sin(\pi t)$ on $[0, 1]$ by Walsh functions $W_0(t)$ and $W_1(t)$, showing the constant/staircase approximation $\frac{2}{\pi}W_0(t)$ and the residual error $e(t)$.
- [x] **Figure 3.9** (`assets/Figure-3.9.png`) — Complex-plane (Argand) interpretation of $e^{jk\omega_0 t}$ as a phasor rotating on the unit circle. Over one fundamental period $T = 2\pi/\omega_0$, the phasor completes $|k|$ full revolutions ($k = m - n \ne 0$), so its net vector sum (integral) is zero.

## [Chapter 4: Fourier Series Representation of Periodic Signals](./04-Fourier-Series.md) (15 figures)

- [x] **Figure 4.1** (`assets/Figure-4.1.png`) — A periodic signal x(t) with fundamental period T_0 decomposed into its DC component, fundamental sinusoid (frequency \omega_0), and higher harmonics (2\omega_0, 3\omega_0, ...), whose sum reconstructs x(t).
- [x] **Figure 4.2** (`assets/Figure-4.2.png`) — (a) A piecewise-continuous periodic signal satisfying Dirichlet conditions, showing convergence to the midpoint (x(t_0^-) + x(t_0^+))/2 at a jump discontinuity t_0. (b) Pathological signals violating Dirichlet conditions: 1/t (infinite area) and sin(2\pi/t) (infinitely many extrema near t = 0).
- [x] **Figure 4.3** (`assets/Figure-4.3.png`) — Bipolar square wave x(t) of amplitude A and period T_0, together with its fundamental (4A/\pi)sin(\omega_0 t), third harmonic (4A/3\pi)sin(3\omega_0 t), and partial sums S_1(t), S_3(t), S_5(t).
- [x] **Figure 4.4** (`assets/Figure-4.4.png`) — Right-triangle / vector representation showing how a_n and b_n combine to form magnitude C_n = \sqrt{a_n^2 + b_n^2} and phase angle \theta_n = atan2(b_n, a_n) in the (a_n, b_n) plane.
- [x] **Figure 4.5** (`assets/Figure-4.5.png`) — Example of an even-symmetric periodic signal (e.g., even square wave or full-wave rectified cosine) showing mirror symmetry about t = 0: x(-t) = x(t).
- [x] **Figure 4.6** (`assets/Figure-4.6.png`) — Example of an odd-symmetric periodic signal (e.g., bipolar sawtooth wave) showing 180-degree rotational symmetry about the origin: x(-t) = -x(t).
- [x] **Figure 4.7** (`assets/Figure-4.7.png`) — Example of a half-wave symmetric signal (neither even nor odd) satisfying x(t + T_0/2) = -x(t), showing that the negative half-cycle is an inverted copy of the positive half-cycle.
- [x] **Figure 4.8** (`assets/Figure-4.8.png`) — (a) Even quarter-wave symmetric triangular wave (only odd cosines). (b) Odd quarter-wave symmetric triangular wave (only odd sines), highlighting the fundamental quarter-period [0, T_0/4].
- [x] **Figure 4.9** (`assets/Figure-4.9.png`) — Periodic rectangular pulse train x(t) of amplitude A, pulse duration \tau, and fundamental period T_0, centered at the origin.
- [x] **Figure 4.10** (`assets/Figure-4.10.png`) — Two-sided magnitude spectrum |c_n| and phase spectrum \angle c_n of the periodic rectangular pulse train (for T_0 = 4\tau), showing the sinc envelope, line spacing \omega_0 = 2\pi/T_0, zero crossings at multiples of 2\pi/\tau, and \pi phase reversals.
- [x] **Figure 4.11** (`assets/Figure-4.11.png`) — Comparison of (a) two-sided spectrum (|c_n|, \angle c_n) and (b) one-sided spectrum (C_n, \phi_n) for a general real periodic signal, illustrating C_0 = |c_0| and C_n = 2|c_n| for n \ge 1.
- [x] **Figure 4.12** (`assets/Figure-4.12.png`) — Discrete power spectrum P_n = |c_n|^2 of the bipolar square wave, showing that 81.06% of the total power resides in the fundamental harmonic (n = \pm 1).
- [x] **Figure 4.13** (`assets/Figure-4.13.png`) — Gibbs phenomenon for the bipolar square wave showing partial sums S_N(t) for N = 5, 15, and 50. As N increases, the ringing frequency increases and the overshoot compresses toward t = 0, but the peak overshoot remains fixed at ~8.95% (~9%) of the jump height \Delta = 2A.
- [x] **Figure 4.14** (`assets/Figure-4.14.png`) — Visual summary of key CTFS properties: (a) time shifting x(t - t_0) preserves |c_n| while tilting the phase \angle c_n linearly, (b) time scaling x(\alpha t) stretches the frequency spacing to \alpha\omega_0 without changing c_n, and (c) differentiation multiplies high-frequency lines by jn\omega_0.
- [x] **Figure 4.15** (`assets/Figure-4.15.png`) — Comparison of trigonometric ($a_n, b_n$), compact cosine-phase ($C_n, \\theta_n$), and two-sided complex exponential ($c_n$) Fourier series amplitude spectra.

## [Chapter 5: Fourier Transforms](./05-Fourier-Transforms.md) (20 figures)

- [x] **Figure 5.1** (`assets/Figure-5.1.png`) — (a) An aperiodic pulse x(t); (b) its periodic extension x_{T_0}(t) with period T_0; (c) as T_0 \to \infty, the neighbouring repetitions move away to \pm\infty, leaving x(t) isolated.
- [x] **Figure 5.2** (`assets/Figure-5.2.png`) — Transition from the discrete line spectrum T_0 c_n = X(n\omega_0) with spacing \omega_0 = 2\pi/T_0 to the continuous spectrum X(\omega) as T_0 \to \infty and \omega_0 \to d\omega.
- [x] **Figure 5.3** (`assets/Figure-5.3.png`) — Illustration of conjugate symmetry for a real signal x(t): even magnitude spectrum |X(\omega)| = |X(-\omega)| and odd phase spectrum \angle X(-\omega) = -\angle X(\omega).
- [x] **Figure 5.4** (`assets/Figure-5.4.png`) — Unit impulse \delta(t) in the time domain and its flat magnitude spectrum |X(\omega)| = 1 and zero phase spectrum \angle X(\omega) = 0.
- [x] **Figure 5.5** (`assets/Figure-5.5.png`) — Single-sided decaying exponential x(t) = e^{-at}u(t) (a > 0), its even magnitude spectrum |X(\omega)| = 1/\sqrt{a^2+\omega^2}, and its odd phase spectrum \angle X(\omega) = -\tan^{-1}(\omega/a).
- [x] **Figure 5.6** (`assets/Figure-5.6.png`) — Double-sided exponential x(t) = e^{-a|t|} (a > 0) and its purely real, positive, even Lorentzian spectrum X(\omega) = 2a/(a^2+\omega^2).
- [x] **Figure 5.7** (`assets/Figure-5.7.png`) — Spectrum of the complex exponential e^{j\omega_0 t}: a single Dirac impulse 2\pi\delta(\omega - \omega_0) at \omega = \omega_0.
- [x] **Figure 5.8** (`assets/Figure-5.8.png`) — Constant signal x(t) = 1 and its Fourier transform X(\omega) = 2\pi\delta(\omega), an impulse of weight 2\pi at the origin.
- [x] **Figure 5.9** (`assets/Figure-5.9.png`) — Signum function \text{sgn}(t), its approximating function e^{-a|t|}\text{sgn}(t), its magnitude spectrum |X(\omega)| = 2/|\omega|, and its phase spectrum \angle X(\omega) = -(\pi/2)\text{sgn}(\omega).
- [x] **Figure 5.10** (`assets/Figure-5.10.png`) — Unit step function u(t) = \frac{1}{2} + \frac{1}{2}\text{sgn}(t), its magnitude spectrum |U(\omega)| = \pi\delta(\omega) + 1/|\omega|, and its phase spectrum \angle U(\omega) = -(\pi/2)\text{sgn}(\omega).
- [x] **Figure 5.11** (`assets/Figure-5.11.png`) — Rectangular pulse \text{rect}(t/\tau), its real spectrum X(\omega) = \tau\,\text{sinc}(\omega\tau/2\pi) showing zero crossings at \pm 2\pi/\tau, \pm 4\pi/\tau, its magnitude spectrum |X(\omega)|, and its phase spectrum alternating between 0 and \pm\pi.
- [x] **Figure 5.12** (`assets/Figure-5.12.png`) — Triangular pulse \Lambda(t/\tau) of height 1 and support [-\tau, \tau], and its non-negative, real spectrum X(\omega) = \tau\,\text{sinc}^2(\omega\tau/2\pi) with zero phase everywhere.
- [x] **Figure 5.13** (`assets/Figure-5.13.png`) — Cosine wave \cos(\omega_0 t) and its real, even spectrum consisting of two positive impulses of area \pi at \omega = \pm\omega_0.
- [x] **Figure 5.14** (`assets/Figure-5.14.png`) — Sine wave \sin(\omega_0 t), its magnitude spectrum (impulses of weight \pi at \pm\omega_0), and its phase spectrum (+\pi/2 at -\omega_0 and -\pi/2 at +\omega_0).
- [x] **Figure 5.15** (`assets/Figure-5.15.png`) — Amplitude modulation in the frequency domain: a baseband spectrum X(\omega) of bandwidth B is shifted to +\omega_0 and -\omega_0 with half the amplitude when multiplied by \cos(\omega_0 t).
- [x] **Figure 5.16** (`assets/Figure-5.16.png`) — A periodic impulse train \sum \delta(t - nT_0) with spacing T_0 and its Fourier transform \omega_0 \sum \delta(\omega - k\omega_0) with spacing \omega_0 = 2\pi/T_0.
- [x] **Figure 5.17** (`assets/Figure-5.17.png`) — Block diagram of an LTI system in the time domain (y(t) = h(t) * x(t)) and in the frequency domain (Y(\omega) = H(\omega)X(\omega)).
- [x] **Figure 5.18** (`assets/Figure-5.18.png`) — Frequency response of the Hilbert transformer: flat all-pass magnitude |H_{\mathcal{H}}(\omega)| = 1 (\omega \ne 0) and phase \angle H_{\mathcal{H}}(\omega) = -(\pi/2)\text{sgn}(\omega).
- [x] **Figure 5.19** (`assets/Figure-5.19.png`) — Spectrum of a real signal X(\omega) (two-sided) vs. the spectrum of its analytic signal Z(\omega) = 2u(\omega)X(\omega) (one-sided, negative frequencies suppressed).
- [x] **Figure 5.20** (`assets/Figure-5.20.png`) — Dirichlet integrability conditions illustrating absolutely integrable signals ($\\int |x(t)|dt < \\infty$) versus non-integrable signals requiring impulse transforms.

## [Chapter 6: Signal Transmission through Linear Systems](./06-Signal-Transmission-Through-Linear-Systems.md) (14 figures)

- [x] **Figure 6.1** (`assets/Figure-6.1.png`) — Black-box representation of a continuous-time system $\mathcal{T}$ transforming input $x(t)$ into output $y(t)$, and a discrete-time system transforming $x[n]$ into $y[n]$.
- [x] **Figure 6.2** (`assets/Figure-6.2.png`) — Commutative property of LTI systems: swapping the input $x(t)$ and impulse response $h(t)$ yields the identical output $y(t)$.
- [x] **Figure 6.3** (`assets/Figure-6.3.png`) — Distributive property: two LTI systems $h_1(t)$ and $h_2(t)$ in parallel simplify to a single LTI system $h_{\text{eq}}(t) = h_1(t) + h_2(t)$.
- [x] **Figure 6.4** (`assets/Figure-6.4.png`) — Associative and commutative properties for cascaded LTI systems: $h_1$ followed by $h_2$ is equivalent to $h_2$ followed by $h_1$, and both equal a single system $h_{\text{eq}} = h_1 * h_2$.
- [x] **Figure 6.5** (`assets/Figure-6.5.png`) — Impulse response of a causal LTI system ($h(t) = 0$ for $t < 0$) versus a non-causal LTI system ($h(t) \neq 0$ for $t < 0$).
- [x] **Figure 6.6** (`assets/Figure-6.6.png`) — Impulse response $h(t) = 3e^{-2t}u(t)$ and its corresponding unit step response $s(t) = \frac{3}{2}(1 - e^{-2t})u(t)$, illustrating that $s(t)$ is the running integral of $h(t)$.
- [x] **Figure 6.7** (`assets/Figure-6.7.png`) — Block diagram of an LTI system in the time domain ($y(t) = x(t)*h(t)$) versus the frequency domain ($Y(\omega) = H(\omega)X(\omega)$) and $s$-domain ($Y(s) = H(s)X(s)$).
- [x] **Figure 6.8** (`assets/Figure-6.8.png`) — Magnitude response $|H(\omega)| = K$ and phase response $\theta(\omega) = -\omega t_d$ of an ideal distortionless transmission system, along with an example input $x(t)$ and delayed, scaled output $y(t) = K x(t - t_d)$.
- [x] **Figure 6.9** (`assets/Figure-6.9.png`) — Comparison of signal bandwidth definitions on a typical baseband magnitude spectrum $|X(f)|$: $3\text{ dB}$ bandwidth, first-null bandwidth, and 99% energy bandwidth.
- [x] **Figure 6.10** (`assets/Figure-6.10.png`) — Magnitude response $|H(\omega)|$ of a first-order RC low-pass filter showing the $-3\text{ dB}$ cutoff frequency $\omega_{3\text{dB}} = 1/(RC)$, alongside a band-pass filter showing $B_{\text{sys}} = f_2 - f_1$.
- [x] **Figure 6.11** (`assets/Figure-6.11.png`) — Magnitude responses $|H(\omega)|$ and impulse responses $h(t)$ of the four ideal filters: (a) Ideal LPF, (b) Ideal HPF, (c) Ideal BPF, and (d) Ideal BSF.
- [x] **Figure 6.12** (`assets/Figure-6.12.png`) — Paley-Wiener criterion comparison: (a) Ideal LPF ($|H(\omega)|=0$ on a band $\implies$ violates), (b) Gaussian filter ($|H(\omega)|=e^{-a\omega^2}$ decays too fast $\implies$ violates), and (c) Practical RC/Butterworth LPF ($|H(\omega)|$ decays algebraically $\implies$ satisfies).
- [x] **Figure 6.13** (`assets/Figure-6.13.png`) — Unit step response $s(t) = (1 - e^{-t/(RC)})u(t)$ of a first-order RC low-pass filter, marking $t_{10\%} \approx 0.105 RC$, $t_{90\%} \approx 2.303 RC$, and the rise time $t_r = t_{90\%} - t_{10\%} \approx 2.2 RC$.
- [x] **Figure 6.14** (`assets/Figure-6.14.png`) — Ideal brick-wall versus practical realizable magnitude $|H(j\\omega)|$ and linear-phase responses for LPF, HPF, BPF, and BSF systems.

## [Chapter 7: Convolution and Correlation of Signals](./07-Convolution-and-Correlation.md) (13 figures)

- [x] **Figure 7.1** (`assets/Figure-7.1.png`) — (a) Block diagram of a continuous-time LTI system with input x(t), impulse response h(t), and output y(t) = x(t) * h(t). (b) Physical intuition: x(t) is decomposed into weighted shifted impulses x(τ)δ(t − τ)dτ, each producing a scaled, shifted impulse response x(τ)h(t − τ)dτ whose superposition forms y(t).
- [x] **Figure 7.2** (`assets/Figure-7.2.png`) — System-level meaning of convolution properties: (a) Cascade connection (associative & commutative) with h_eq(t) = h_1(t) * h_2(t); (b) Parallel connection (distributive) with h_eq(t) = h_1(t) + h_2(t).
- [x] **Figure 7.3** (`assets/Figure-7.3.png`) — Duality of the Convolution Theorems: (a) Time Convolution Theorem — convolution in time corresponds to multiplication in frequency; (b) Frequency Convolution Theorem — multiplication in time corresponds to (1/2π)-scaled convolution in frequency.
- [x] **Figure 7.4** (`assets/Figure-7.4.png`) — Graphical convolution of two rectangular pulses x(τ) (width 2) and h(τ) (width 4): (a) fixed h(τ) and folded x(−τ); (b)–(d) shifted x(t − τ) in the entering, full-overlap, and exiting regimes; (e) resulting trapezoidal output y(t) with width 6 and area 8; (f) special case of equal-width pulses (W₁ = W₂ = T) yielding a triangle of width 2T.
- [x] **Figure 7.5** (`assets/Figure-7.5.png`) — Cross-correlation in radar/echo ranging: (a) transmitted pulse x_1(t); (b) delayed, attenuated, and noisy received signal x_2(t) = α x_1(t − t_d) + n(t); (c) cross-correlation R_12(τ) exhibiting a sharp peak at τ = −t_d (or R_21(τ) peaking at τ = +t_d), directly revealing the round-trip delay t_d.
- [x] **Figure 7.6** (`assets/Figure-7.6.png`) — Autocorrelation examples: (a) Rectangular pulse x(t) = A rect(t/T) and its triangular autocorrelation R(τ) = A²T(1 − |τ|/T) peaking at R(0) = E = A²T; (b) Sinusoid x(t) = A cos(ω_0 t + θ) and its periodic autocorrelation R(τ) = (A²/2)cos(ω_0 τ) peaking at R(0) = P = A²/2.
- [x] **Figure 7.7** (`assets/Figure-7.7.png`) — Energy Spectral Density (ESD): (a) Magnitude spectrum |X(ω)| and ESD Ψ_x(ω) = |X(ω)|², showing the shaded energy in a frequency band [ω_1, ω_2]; (b) Filtering through an LTI system |H(ω)|² yielding Ψ_y(ω) = |H(ω)|² Ψ_x(ω).
- [x] **Figure 7.8** (`assets/Figure-7.8.png`) — Power Spectral Density (PSD): (a) Continuous PSD S_x(ω) of a non-periodic/band-limited random power signal; (b) Discrete impulse (line) PSD S_x(ω) = 2π Σ |c_n|² δ(ω − nω_0) of a periodic power signal.
- [x] **Figure 7.9** (`assets/Figure-7.9.png`) — The Wiener–Khinchin Theorem: R(τ) and the spectral density (Ψ_x(ω) for energy signals, S_x(ω) for power signals) form a Fourier Transform pair, with τ = 0 yielding total energy E or average power P.
- [x] **Figure 7.10** (`assets/Figure-7.10.png`) — (a) Graphical contrast: convolution folds x_2 before shifting, whereas cross-correlation shifts x_2 without folding. (b) Realizing cross-correlation R_12(t) as an LTI matched filter with impulse response h(t) = x_2*(−t).
- [x] **Figure 7.11** (`assets/Figure-7.11.png`) — Detecting a periodic signal in noise: (a) noisy received signal r(t) = s(t) + n(t) where s(t) is buried; (b) autocorrelation R_rr(τ) showing a large noise spike at τ = 0 that decays for |τ| > τ_c, leaving periodic R_ss(τ); (c) cross-correlation R_{r, s_ref}(τ) completely suppressing the noise across all τ, including τ = 0.
- [x] **Figure 7.12** (`assets/Figure-7.12.png`) — Extraction of a signal from noise by filtering: (a) PSDs S_s(ω) and S_n(ω) with an overlaid extraction filter |H(ω)|² (lowpass/Wiener) passing the signal band and attenuating out-of-band noise; (b) LTI extraction block diagram producing the cleaned waveform ŝ(t) ≈ s(t).
- [x] **Figure 7.13** (`assets/Figure-7.13.png`) — Step-by-step beginner graphical convolution of two rectangular pulses (flip, shift, multiply, integrate) across $t < 0$, partial overlap, full overlap, and exit.

## [Chapter 8: Sampling](./08-Sampling.md) (13 figures)

- [x] **Figure 8.1** (`assets/Figure-8.1.png`) — End-to-end digital signal processing chain: continuous-time input $x(t)$, anti-aliasing filter, sampler, quantiser/encoder (ADC), digital signal processor (DSP), DAC / reconstruction filter, and reconstructed output $\hat{x}(t)$.
- [x] **Figure 8.2** (`assets/Figure-8.2.png`) — Uniform sampling of a continuous-time signal $x(t)$ at intervals $T_s$ to produce the discrete-time sequence $x[n] = x(nT_s)$.
- [x] **Figure 8.3** (`assets/Figure-8.3.png`) — Spectrum $X(\omega)$ of a signal band-limited to $|\omega| \le \omega_m$, and the replicated spectrum $X_s(\omega) = \frac{1}{T_s}\sum_{n=-\infty}^{\infty} X(\omega - n\omega_s)$ when $\omega_s > 2\omega_m$, showing the ideal low-pass reconstruction filter passband.
- [x] **Figure 8.4** (`assets/Figure-8.4.png`) — Sampled spectrum $X_s(\omega)$ in the three regimes: (a) over-sampling ($\omega_s > 2\omega_m$) with guard band, (b) critical sampling ($\omega_s = 2\omega_m$) with touching replicas, and (c) under-sampling ($\omega_s < 2\omega_m$) with overlapping replicas (aliasing).
- [x] **Figure 8.5** (`assets/Figure-8.5.png`) — (a) Frequency folding diagram plotting apparent (aliased) frequency $f_a \in [0, f_s/2]$ versus input frequency $f_0$, showing folding at odd multiples of $f_s/2$. (b) Spectral overlap in $X_s(\omega)$ when $\omega_s < 2\omega_m$, showing high-frequency tails folding into $[-\omega_s/2, \omega_s/2]$.
- [x] **Figure 8.6** (`assets/Figure-8.6.png`) — Practical anti-aliasing filter magnitude response $|H_{aa}(f)|$ showing passband $f_p$, transition band $[f_p, f_{\text{stop}}]$, and stopband $f \ge f_{\text{stop}}$, along with the condition $f_s - f_{\text{stop}} \ge f_p$ that keeps aliased stopband energy out of the useful passband $[0, f_p]$.
- [x] **Figure 8.7** (`assets/Figure-8.7.png`) — Ideal (impulse) sampling: (a) continuous-time signal $x(t)$, (b) impulse train $\delta_{T_s}(t)$, (c) sampled signal $x_s(t)$, and (d) spectrum $X_s(\omega)$ with uniform replica heights $\frac{1}{T_s}$.
- [x] **Figure 8.8** (`assets/Figure-8.8.png`) — Natural sampling: (a) $x(t)$ and rectangular pulse train $p(t)$, (b) naturally sampled signal $x_{\text{nat}}(t)$ whose pulse tops follow $x(t)$, and (c) spectrum $X_{\text{nat}}(\omega)$ showing replicas weighted by the discrete $\text{sinc}(n\tau/T_s)$ envelope.
- [x] **Figure 8.9** (`assets/Figure-8.9.png`) — Flat-top sampling: (a) flat-top sampled waveform $x_{\text{flat}}(t)$ with pulse width $\tau$, (b) spectrum $X_{\text{flat}}(f)$ multiplied by the continuous $\text{sinc}(f\tau)$ envelope showing passband droop (aperture effect), and (c) equaliser magnitude response $H_{\text{eq}}(f) = 1/\text{sinc}(f\tau)$ over $|f| \le f_m$.
- [x] **Figure 8.10** (`assets/Figure-8.10.png`) — Ideal reconstruction: (a) ideal LPF frequency response $H_r(\omega)$, (b) its non-causal impulse response $h_r(t) = \text{sinc}(t/T_s)$, and (c) Whittaker–Shannon interpolation showing individual weighted $\text{sinc}$ pulses summing to reconstruct $x(t)$.
- [x] **Figure 8.11** (`assets/Figure-8.11.png`) — Zero-Order Hold: (a) causal impulse response $h_{\text{ZOH}}(t) = u(t) - u(t - T_s)$, and (b) staircase output $\hat{x}_{\text{ZOH}}(t)$ superimposed on the original continuous-time signal $x(t)$.
- [x] **Figure 8.12** (`assets/Figure-8.12.png`) — Frequency response of the Zero-Order Hold: (a) magnitude $|H_{\text{ZOH}}(\omega)|$ compared with the ideal reconstruction filter $|H_r(\omega)|$, showing zeros at $n\omega_s$, $-3.92\text{ dB}$ droop at $\omega_s/2$, and sidelobes; (b) linear phase $\angle H_{\text{ZOH}}(\omega)$ with slope $-T_s/2$ (plus $\pm\pi$ phase jumps at spectral zeros).
- [x] **Figure 8.13** (`assets/Figure-8.13.png`) — Bandpass sampling: (a) bandpass spectrum on $[-f_H, -f_L] \cup [f_L, f_H]$, (b) interleaved spectral replicas for $f_s = 2f_H/k$ showing the $(k-1)$-th and $k$-th negative-frequency replicas straddling $[f_L, f_H]$ without overlap, and (c) normalised allowable sampling rate $f_s/B$ versus $f_H/B$ (the classic bandpass sampling wedge diagram).

## [Chapter 9: Laplace Transforms](./09-Laplace-Transforms.md) (15 figures)

- [x] **Figure 9.1** (`assets/Figure-9.1.png`) — The complex s-plane (s = σ + jω) showing the real axis σ, imaginary axis jω, and the time-domain behaviour of e^{st}: exponentially decaying oscillations in the left half-plane (σ < 0), sustained oscillations on the jω-axis (σ = 0), and exponentially growing oscillations in the right half-plane (σ > 0).
- [x] **Figure 9.2** (`assets/Figure-9.2.png`) — Comparison of ROCs in the s-plane for two signals sharing the algebraic transform X(s) = 1/(s+a): (a) right-sided signal e^{-at}u(t) with pole at s = -a and shaded ROC Re{s} > -a; (b) left-sided signal -e^{-at}u(-t) with pole at s = -a and shaded ROC Re{s} < -a.
- [x] **Figure 9.3** (`assets/Figure-9.3.png`) — Relation between the Laplace transform and Fourier transform in the s-plane: when the jω-axis lies inside the shaded ROC, evaluating X(s) along s = jω yields the CTFT X(jω).
- [x] **Figure 9.4** (`assets/Figure-9.4.png`) — Pole-zero and ROC plots in the s-plane for standard unilateral signals: (a) u(t), (b) t u(t), (c) e^{-at}u(t), and (d) e^{-αt}cos(ω_0 t)u(t), showing poles (×), zeros (○), and shaded right half-plane ROCs.
- [x] **Figure 9.5** (`assets/Figure-9.5.png`) — Graphical illustration of the Time Periodicity Property: decomposing a causal periodic signal x(t) of period T into shifted copies x_1(t - nT) of the first-period pulse x_1(t).
- [x] **Figure 9.6** (`assets/Figure-9.6.png`) — The Bromwich contour in the s-plane: vertical integration line Re{s} = σ inside the ROC, closed by a large left-hand semicircle C_L for t > 0 (enclosing poles to the left of the ROC) and a right-hand semicircle C_R for t < 0 (enclosing poles to the right of the ROC).
- [x] **Figure 9.7** (`assets/Figure-9.7.png`) — ROC geometries in the s-plane for the four signal classes: (a) right-sided signal (Re{s} > σ_max), (b) left-sided signal (Re{s} < σ_min), (c) two-sided signal (vertical strip σ_1 < Re{s} < σ_2), and (d) finite-duration signal (entire s-plane).
- [x] **Figure 9.8** (`assets/Figure-9.8.png`) — Waveform synthesis by superposition of elementary shifted functions: (a) rectangular pulse A[u(t - t_1) - u(t - t_2)], and (b) triangular pulse constructed from three shifted ramp functions.
- [x] **Figure 9.9** (`assets/Figure-9.9.png`) — s-domain equivalent models of passive circuit elements with initial conditions: (a) resistor R; (b) inductor L with initial current i_L(0^-) as series voltage source or parallel current source; (c) capacitor C with initial voltage v_C(0^-) as series voltage source or parallel current source.
- [x] **Figure 9.10** (`assets/Figure-9.10.png`) — Series R-L circuit in the time domain and s-domain, along with its unit-step current response i(t) = (1/R)(1 - e^{-t/τ})u(t) and unit-impulse current response h(t) = (1/L)e^{-t/τ}u(t) (τ = L/R).
- [x] **Figure 9.11** (`assets/Figure-9.11.png`) — Series R-C circuit in the time domain and s-domain, along with its step responses v_C(t) = V_0(1 - e^{-t/τ})u(t) and i(t) = (V_0/R)e^{-t/τ}u(t) (τ = RC).
- [x] **Figure 9.12** (`assets/Figure-9.12.png`) — Series R-L-C circuit in the time domain and s-domain, together with pole locations in the s-plane and normalized step responses v_C(t)/V_0 for overdamped (ζ > 1), critically damped (ζ = 1), and underdamped (0 < ζ < 1) regimes.
- [x] **Figure 9.13** (`assets/Figure-9.13.png`) — Exponential weighting $e^{-\\sigma t}|x(t)|$ illustrating why $X(s)$ converges for $\\sigma > \\sigma_0$ (inside ROC) and diverges for $\\sigma < \\sigma_0$.
- [x] **Figure 9.14** (`assets/Figure-9.14.png`) — Partial-fraction pole-residue decomposition mapping real, repeated, and complex-conjugate $s$-plane poles to exponential/damped-sinusoid time components.
- [x] **Figure 9.15** (`assets/Figure-9.15.png`) — Complete differential-equation time response $y(t) = y_{zi}(t) + y_{zs}(t)$ decomposing zero-input natural decay and zero-state forced response.

## [Chapter 10: Z-Transforms](./10-Z-Transforms.md) (11 figures)

- [x] **Figure 10.1** (`assets/Figure-10.1.png`) — Mapping from the complex s-plane (s = σ + jΩ) to the complex z-plane (z = r e^{jω}) via z = e^{sT_s}. The left-half s-plane (σ < 0) maps inside the unit circle (|z| < 1), the jΩ-axis maps onto the unit circle (|z| = 1), the right-half s-plane (σ > 0) maps outside the unit circle (|z| > 1), and each horizontal strip of width 2π/T_s in the s-plane maps onto the entire z-plane.
- [x] **Figure 10.2** (`assets/Figure-10.2.png`) — The complex z-plane showing the unit circle |z| = 1 (z = e^{jω}) with key frequency points ω = 0 (z = 1), ω = π/2 (z = j), ω = ±π (z = −1), and ω = −π/2 (z = −j), lying inside an annular Region of Convergence r_1 < |z| < r_2 (r_1 < 1 < r_2).
- [x] **Figure 10.3** (`assets/Figure-10.3.png`) — Comparison of pole-zero plots and Regions of Convergence for (a) the causal sequence a^n u[n] (ROC: |z| > |a|, shaded exterior) and (b) the anti-causal sequence −a^n u[−n−1] (ROC: |z| < |a|, shaded interior). Both have the identical pole at z = a and zero at z = 0.
- [x] **Figure 10.4** (`assets/Figure-10.4.png`) — Pole-zero plot and ROC for the damped cosinusoidal sequence r_0^n cos(ω_0 n) u[n], showing complex conjugate poles at z = r_0 e^{±jω_0}, zeros at z = 0 and z = r_0 cos(ω_0), and the shaded ROC |z| > r_0.
- [x] **Figure 10.5** (`assets/Figure-10.5.png`) — The four canonical ROC geometries in the z-plane: (a) Right-sided sequence (ROC: |z| > r_max, exterior to outermost pole); (b) Left-sided sequence (ROC: |z| < r_min, interior to innermost pole); (c) Two-sided sequence (ROC: r_1 < |z| < r_2, annular ring between poles); (d) Empty ROC when r_1 > r_2 (no common convergence region, Z-transform does not exist).
- [x] **Figure 10.6** (`assets/Figure-10.6.png`) — Counterclockwise integration contour C in the z-plane lying inside an annular ROC r_1 < |z| < r_2, enclosing the origin and all poles with |p_k| ≤ r_1 (while excluding poles with |p_k| ≥ r_2).
- [x] **Figure 10.7** (`assets/Figure-10.7.png`) — LTI system interconnections in the z-domain: (a) Cascade connection H_eq(z) = H_1(z)H_2(z), (b) Parallel connection H_eq(z) = H_1(z) + H_2(z), and (c) Negative feedback connection H_eq(z) = G(z) / [1 + G(z)H(z)].
- [x] **Figure 10.8** (`assets/Figure-10.8.png`) — Stability and causality in the z-plane: (a) Causal and BIBO stable system — all poles strictly inside |z| = 1, ROC |z| > r_max contains the unit circle; (b) Causal and unstable system — a pole outside |z| = 1, ROC |z| > r_max excludes the unit circle; (c) Non-causal and BIBO stable system — poles inside and outside |z| = 1, annular ROC r_1 < |z| < r_2 contains the unit circle.
- [x] **Figure 10.9** (`assets/Figure-10.9.png`) — Z-plane Regions of Convergence (ROC) for finite-duration right-sided ($z \\neq 0$), left-sided ($z \\neq \\infty$), and two-sided ($0 < |z| < \\infty$) sequences.
- [x] **Figure 10.10** (`assets/Figure-10.10.png`) — Z-transform scaling property ($a^n x[n] \\leftrightarrow X(z/a)$) showing radial pole-zero scaling and angular rotation in the $z$-plane.
- [x] **Figure 10.11** (`assets/Figure-10.11.png`) — Discrete-time difference-equation stem plots comparing zero-input response $y_{zi}[n]$, zero-state response $y_{zs}[n]$, and total response $y[n]$.

## [Chapter 11: System Realization](./11-System-Realization.md) (5 figures)

- [x] **Figure 11.1** (`assets/Figure-11.1.png`) — The three elementary building blocks for continuous-time system realization: (a) Summer/Subtractor, (b) Scalar Multiplier with gain K, and (c) Integrator shown in both time-domain (integral) and s-domain (1/s) notation.
- [x] **Figure 11.2** (`assets/Figure-11.2.png`) — General Direct Form-I realization of an N-th order continuous-time LTI system. The left-hand feed-forward section implements W(s) = H_1(s)X(s) using M (up to N) integrators, and the right-hand feedback section implements Y(s) = H_2(s)W(s) using N integrators, requiring N + M integrators in total.
- [x] **Figure 11.3** (`assets/Figure-11.3.png`) — General Direct Form-II (canonical) realization of an N-th order continuous-time LTI system. A single shared chain of N integrators generates W(s), s^-1 W(s), ..., s^-N W(s); the left-hand feedback paths implement the poles (coefficients -a_k) and the right-hand feed-forward paths implement the zeros (coefficients b_k).
- [x] **Figure 11.4** (`assets/Figure-11.4.png`) — General Cascade Form realization of H(s) = K H_1(s) H_2(s) ... H_L(s). Each first- or second-order section H_k(s) is realized in Direct Form-II, and the sections are connected in series.
- [x] **Figure 11.5** (`assets/Figure-11.5.png`) — General Parallel Form realization of H(s) = C + H_1(s) + H_2(s) + ... + H_L(s). All branches receive the common input X(s) and their outputs are combined by a single output summer to produce Y(s).

## [Chapter 12: Discrete-Time Fourier Transform](./12-Discrete-Time-Fourier-Transform.md) (12 figures)

- [x] **Figure 12.1** (`assets/Figure-12.1.png`) — Transition from the DTFS discrete line spectrum (period $N$, spacing $2\pi/N$) to the continuous, $2\pi$-periodic DTFT spectrum $X(e^{j\omega})$ as $N \to \infty$.
- [x] **Figure 12.2** (`assets/Figure-12.2.png`) — Magnitude $|X(e^{j\omega})|$ and phase $\angle X(e^{j\omega})$ of $x[n] = a^n u[n]$ over $\omega \in [-2\pi, 2\pi]$ for $a = 0.6$ (low-pass) and $a = -0.6$ (high-pass), illustrating $2\pi$-periodicity.
- [x] **Figure 12.3** (`assets/Figure-12.3.png`) — Symmetric rectangular pulse $x[n]$ for $M = 3$ (length $7$) and its DTFT $X(e^{j\omega}) = \frac{\sin(3.5\omega)}{\sin(\omega/2)}$ over $\omega \in [-2\pi, 2\pi]$, showing the main lobe of height $7$ and $2\pi$-periodicity.
- [x] **Figure 12.4** (`assets/Figure-12.4.png`) — Gibbs phenomenon in the DTFT approximation $X_N(e^{j\omega})$ of the ideal low-pass filter ($\omega_c = \pi/2$) for $N = 10, 30, 100$, showing the persistent ~9% overshoot near $\omega = \pm\omega_c$.
- [x] **Figure 12.5** (`assets/Figure-12.5.png`) — Impulse-based DTFT spectra over $\omega \in [-2\pi, 2\pi]$ for (a) $x[n] = 1$, (b) $x[n] = e^{j\omega_0 n}$, and (c) $x[n] = \cos(\omega_0 n)$, showing periodic Dirac delta trains with period $2\pi$.
- [x] **Figure 12.6** (`assets/Figure-12.6.png`) — Complex $z$-plane showing (a) the unit circle $|z| = 1$ inside the ROC $|z| > |a|$ for $|a| < 1$ (DTFT exists), (b) $|z| = 1$ outside the ROC $|z| > |a|$ for $|a| > 1$ (DTFT does not exist), and (c) pole-zero vectors from poles/zeros to the point $z = e^{j\omega}$ on the unit circle.
- [x] **Figure 12.7** (`assets/Figure-12.7.png`) — Ideal low-pass filter frequency response $H(e^{j\omega})$ (periodic brick-wall with cutoff $\omega_c = \pi/3$) and its corresponding sinc impulse response $h[n] = \frac{\sin(\pi n / 3)}{\pi n}$.
- [x] **Figure 12.8** (`assets/Figure-12.8.png`) — Windowing in time ($x_w[n] = x[n]w[n]$) and periodic convolution in frequency, illustrating how multiplying a sinusoid by a rectangular window smears its impulse spectrum into Dirichlet-kernel main lobes and sidelobes.
- [x] **Figure 12.9** (`assets/Figure-12.9.png`) — Modulation theorem: baseband spectrum $X(e^{j\omega})$ (bandlimited to $|\omega| \le \omega_m$) and the modulated spectrum $\frac{1}{2}[X(e^{j(\omega-\omega_0)}) + X(e^{j(\omega+\omega_0)})]$ of $x[n]\cos(\omega_0 n)$.
- [x] **Figure 12.10** (`assets/Figure-12.10.png`) — Magnitude response $|H(e^{j\omega})|$ and phase response $\angle H(e^{j\omega})$ over $\omega \in [-\pi, \pi]$ for the first-order IIR system $H(e^{j\omega}) = \frac{1}{1 - ae^{-j\omega}}$ with $a = 0.8$ (low-pass) and $a = -0.8$ (high-pass).
- [x] **Figure 12.11** (`assets/Figure-12.11.png`) — Magnitude response $|H(e^{j\omega})| = |\cos(\omega/2)|$ and linear phase response $\angle H(e^{j\omega}) = -\omega/2$ over $\omega \in [-\pi, \pi]$ for the 2-point moving average filter.
- [x] **Figure 12.12** (`assets/Figure-12.12.png`) — Evaluating DTFT frequency response $H(e^{j\\omega})$ magnitude and phase geometrically from $z$-plane pole/zero vectors around the unit circle $|z| = 1$.
