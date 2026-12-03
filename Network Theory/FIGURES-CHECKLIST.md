# Figures Checklist — Network Theory

Tracks all figures referenced across Network Theory notes (`assets/Figure-X.Y.png`).

**Progress:** 56 / 56 figures ready in `assets/`

## [1. Basic Network Concepts](./01-Basic-Network-Concepts.md) (7 figures)

- [x] **Figure 1.1** (`assets/Figure-1.1.png`) — Passive sign convention across a two-terminal network element showing (a) power absorption ($p = vi > 0$ when current enters the $+$ terminal) and (b) power delivery ($p = vi < 0$), alongside basic network topology definitions (node, branch, loop, and mesh).
- [x] **Figure 1.2** (`assets/Figure-1.2.png`) — Terminal symbols, passive-sign-convention $v\text{-}i$ constitutive relations, and linear $v\text{-}i$, $\lambda\text{-}i$, and $q\text{-}v$ characteristic curves for (a) resistor $R$, (b) inductor $L$, and (c) capacitor $C$.
- [x] **Figure 1.3** (`assets/Figure-1.3.png`) — Standard IEEE symbols for independent voltage/current sources, the four dependent sources (VCVS, VCCS, CCVS, CCCS), and practical source transformation between Thévenin ($v_s, R_s$) and Norton ($i_s, R_s$) models.
- [x] **Figure 1.4** (`assets/Figure-1.4.png`) — (a) Geometric overlay of Star ($Y$) and Delta ($\Delta$) three-terminal resistor networks illustrating node correspondence, and (b) Wheatstone bridge network with detector branch $R_G$ between nodes $a$ and $b$.
- [x] **Figure 1.5** (`assets/Figure-1.5.png`) — Illustration of topological exceptions in systematic network analysis: (a) a supermesh enclosing a shared current source $I_s$, and (b) a supernode enclosing a floating voltage source $V_s$.
- [x] **Figure 1.6** (`assets/Figure-1.6.png`) — Graphical window-dot construction of a planar dual network transforming a series $R\text{-}L\text{-}C$ voltage-driven circuit into its exact dual parallel $G\text{-}C\text{-}L$ current-driven circuit.
- [x] **Figure 1.7** (`assets/Figure-1.7.png`) — Fundamental singularity functions and waveform synthesis: (a) unit step $u(t)$, (b) unit ramp $r(t)$, (c) unit impulse $\delta(t)$, and (d) rectangular gate pulse $u(t - t_1) - u(t - t_2)$.

## [2. Network Theorems (DC Circuits)](./02-Network-Theorems-DC-Circuits.md) (3 figures)

- [x] **Figure 2.1** (`assets/Figure-2.1.png`) — Thévenin and Norton equivalence at terminals $a\text{-}b$: (a) general linear two-terminal network $\mathcal{N}_A$ driving load $R_L$, (b) Thévenin equivalent ($V_{\text{Th}}$ in series with $R_{\text{Th}}$), (c) Norton equivalent ($I_N$ in parallel with $R_N$), and (d) terminal $v_{ab}\text{-}i_L$ load line.
- [x] **Figure 2.2** (`assets/Figure-2.2.png`) — Normalized load power $P_L / P_{\max}$ and power transfer efficiency $\eta$ versus normalized load resistance $R_L / R_{\text{Th}}$, illustrating the maximum power peak and $50\%$ efficiency at $R_L = R_{\text{Th}}$.
- [x] **Figure 2.3** (`assets/Figure-2.3.png`) — Miller's Theorem transformation splitting a floating bridging impedance $Z$ between nodes with voltage ratio $K = V_2 / V_1$ into equivalent grounded shunt impedances $Z_1 = Z / (1 - K)$ and $Z_2 = K Z / (K - 1)$.

## [3. Single-Phase AC Circuits](./03-Single-Phase-AC-Circuits.md) (6 figures)

- [x] **Figure 3.1** (`assets/Figure-3.1.png`) — Sinusoidal waveform $v(t) = V_m \cos(\omega t + \theta_v)$ and $i(t) = I_m \cos(\omega t + \theta_i)$ in the time domain alongside their stationary complex-plane phasor diagram showing phase angle $\Delta\theta = \theta_v - \theta_i$.
- [x] **Figure 3.2** (`assets/Figure-3.2.png`) — Time-domain waveforms and phasor diagrams for sinusoidal steady-state excitation of (a) an ideal resistor ($\mathbf{V}_R$ in phase with $\mathbf{I}$), (b) an ideal inductor ($\mathbf{V}_L$ leads $\mathbf{I}$ by $90^\circ$), and (c) an ideal capacitor ($\mathbf{V}_C$ lags $\mathbf{I}$ by $90^\circ$).
- [x] **Figure 3.3** (`assets/Figure-3.3.png`) — (a) Impedance triangle and admittance triangle geometry, and (b) series $R\text{-}L\text{-}C$ circuit voltage phasor diagram showing opposing reactive drops $\mathbf{V}_L$ and $\mathbf{V}_C$ summing vectorially with $\mathbf{V}_R$ to equal supply voltage $\mathbf{V}$.
- [x] **Figure 3.4** (`assets/Figure-3.4.png`) — AC power triangle and shunt-capacitor power-factor correction showing reduction of reactive power from $Q_1$ to $Q_2$ (and apparent power from $S_1$ to $S_2$) at constant real power $P$.
- [x] **Figure 3.5** (`assets/Figure-3.5.png`) — Complex-plane locus diagrams for a series $R\text{-}L$ circuit with fixed $R$ and variable $X_L$: (a) vertical half-line impedance locus $\mathbf{Z} = R + j X_L$, and (b) semicircular current locus $\mathbf{I} = \mathbf{V}/\mathbf{Z}$ of diameter $V/R$ obtained by complex inversion.
- [x] **Figure 3.6** (`assets/Figure-3.6.png`) — Reactance versus frequency curves showing $X_L(\omega) = \omega L$, $-X_C(\omega) = -1/(\omega C)$, and net series $L\text{-}C$ reactance $X(\omega) = \omega L - 1/(\omega C)$ crossing zero at the resonant frequency $\omega_0 = 1/\sqrt{LC}$.

## [4. Resonance](./04-Resonance.md) (4 figures)

- [x] **Figure 4.1** (`assets/Figure-4.1.png`) — Series $R\text{-}L\text{-}C$ resonance characteristics versus frequency: (a) impedance magnitude $|\mathbf{Z}(f)|$, reactances $X_L, X_C$, and impedance phase $\theta_Z(f)$, and (b) current resonance curve $I(f)$ showing peak current $I_0 = V/R$, half-power current $I_0/\sqrt{2}$, and bandwidth $BW = f_2 - f_1$.
- [x] **Figure 4.2** (`assets/Figure-4.2.png`) — Practical parallel tank circuit (lossy coil $R_L + j\omega L$ in parallel with capacitor $C$) showing (a) circuit schematic and branch current phasors at resonance, and (b) input impedance $|\mathbf{Z}(f)|$ peaking at dynamic impedance $Z_d = L/(R_L C)$ alongside line current dip $I(f)$.
- [x] **Figure 4.3** (`assets/Figure-4.3.png`) — (a) Complex $s$-plane pole-zero geometry of a high-$Q$ second-order resonator showing conjugate poles at $-\alpha \pm j\omega_d$ on a circle of radius $\omega_0$, and (b) Universal Resonance Curves showing normalized magnitude and phase versus fractional detuning parameter $2Q\delta$.
- [x] **Figure 4.4** (`assets/Figure-4.4.png`) — Bode magnitude (in $\text{dB}$) and phase (in degrees) plots illustrating exact curves versus piecewise-linear straight-line asymptotes for (a) a first-order low-pass pole $(1 + j\omega/\omega_p)^{-1}$ and (b) a second-order underdamped pole pair showing resonant peaking for $\zeta < 0.707$.

## [5. Network Theorems (AC Circuits)](./05-Network-Theorems-AC-Circuits.md) (2 figures)

- [x] **Figure 5.1** (`assets/Figure-5.1.png`) — AC Thévenin equivalent ($\mathbf{V}_{\text{Th}}, \mathbf{Z}_{\text{Th}} = R_{\text{Th}} + j X_{\text{Th}}$) and AC Norton equivalent ($\mathbf{I}_N, \mathbf{Y}_N = G_N + j B_N$) connected to an arbitrary complex load impedance $\mathbf{Z}_L = R_L + j X_L$.
- [x] **Figure 5.2** (`assets/Figure-5.2.png`) — Standard four-arm AC bridge topologies: (a) Maxwell inductance-capacitance bridge, (b) Hay high-$Q$ inductance bridge, (c) Schering capacitance/dissipation-factor bridge, and (d) Wien frequency bridge.

## [6. Coupled Circuits](./06-Coupled-Circuits.md) (4 figures)

- [x] **Figure 6.1** (`assets/Figure-6.1.png`) — Physical winding sense on a shared magnetic core and the resulting schematic dot convention, illustrating (a) aiding fluxes (both currents entering dotted terminals, $+M$) and (b) opposing fluxes (one current entering dotted, one entering undotted, $-M$).
- [x] **Figure 6.2** (`assets/Figure-6.2.png`) — Conductively coupled T-equivalent circuits for two coupled coils sharing a common ground terminal: (a) dots at the same end ($L_a = L_1 - M,\ L_b = L_2 - M,\ L_c = M$) and (b) dots at opposite ends ($L_a = L_1 + M,\ L_b = L_2 + M,\ L_c = -M$).
- [x] **Figure 6.3** (`assets/Figure-6.3.png`) — (a) Ideal transformer ($N_1 : N_2$) showing voltage/current scaling and reflected input impedance $\mathbf{Z}_{\text{in}} = (N_1/N_2)^2 \mathbf{Z}_L$, and (b) Steinmetz exact equivalent circuit of a practical iron-core transformer including winding resistances ($R_1, R_2$), leakage reactances ($X_{\ell 1}, X_{\ell 2}$), and shunt magnetizing branch ($R_c \parallel j X_m$).
- [x] **Figure 6.4** (`assets/Figure-6.4.png`) — Double-tuned synchronously coupled resonant circuit and normalized secondary current frequency response $|\mathbf{I}_2(f)|$ comparing undercoupled ($k < k_c$, single low peak), critically coupled ($k = k_c$, maximally flat peak), and overcoupled ($k > k_c$, wide double-humped passband) regimes.

## [7. Three-Phase Circuits](./07-Three-Phase-Circuits.md) (3 figures)

- [x] **Figure 7.1** (`assets/Figure-7.1.png`) — Balanced three-phase sinusoidal waveforms $v_{an}(t), v_{bn}(t), v_{cn}(t)$ separated by $120^\circ$ alongside their complex-plane phasor diagrams for (a) positive ($ABC$) phase sequence and (b) negative ($ACB$) phase sequence.
- [x] **Figure 7.2** (`assets/Figure-7.2.png`) — Circuit schematics and phasor constructions for (a) balanced Star ($Y$) connection illustrating $\mathbf{V}_{AB} = \mathbf{V}_{an} - \mathbf{V}_{bn} = \sqrt{3}\,\mathbf{V}_{an}\angle +30^\circ$, and (b) balanced Delta ($\Delta$) connection illustrating $\mathbf{I}_A = \mathbf{I}_{AB} - \mathbf{I}_{CA} = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ$.
- [x] **Figure 7.3** (`assets/Figure-7.3.png`) — Two-wattmeter power measurement in a three-phase three-wire circuit: (a) connection diagram with common potential reference on line $C$, and (b) phasor diagram showing the $30^\circ \mp \theta$ angles between line voltages $\mathbf{V}_{AC}, \mathbf{V}_{BC}$ and line currents $\mathbf{I}_A, \mathbf{I}_B$.

## [8. Network Topology](./08-Network-Topology.md) (3 figures)

- [x] **Figure 8.1** (`assets/Figure-8.1.png`) — (a) An electrical network and its corresponding oriented linear graph ($N = 4, B = 6$), and (b) Kuratowski's two fundamental non-planar graphs: the complete graph $K_5$ and the bipartite graph $K_{3,3}$.
- [x] **Figure 8.2** (`assets/Figure-8.2.png`) — Decomposition of a 4-node, 6-branch oriented graph into a chosen spanning tree $\mathcal{T}$ ($N - 1 = 3$ solid twigs) and its complementary cotree $\overline{\mathcal{T}}$ ($B - N + 1 = 3$ dashed links).
- [x] **Figure 8.3** (`assets/Figure-8.3.png`) — Construction of (a) a fundamental loop (tie-set) defined by a single link plus twigs, and (b) a fundamental cut-set defined by cutting a single twig plus bridging links.

## [9. Transient Analysis](./09-Transient-Analysis.md) (4 figures)

- [x] **Figure 9.1** (`assets/Figure-9.1.png`) — First-order exponential transient waveforms showing (a) charging response $1 - e^{-t/\tau}$ with initial tangent intersecting steady state at $t = \tau$, and (b) source-free decay response $e^{-t/\tau}$ highlighting values at $1\tau, 2\tau, 3\tau, 4\tau,$ and $5\tau$.
- [x] **Figure 9.2** (`assets/Figure-9.2.png`) — Step response $v_C(t)/V_s$ of a second-order $R\text{-}L\text{-}C$ circuit comparing overdamped ($\zeta > 1$), critically damped ($\zeta = 1$), underdamped ($0 < \zeta < 1$, showing peak overshoot $M_p$, peak time $t_p$, and settling envelope $e^{-\zeta\omega_n t}$), and undamped lossless ($\zeta = 0$) regimes.
- [x] **Figure 9.3** (`assets/Figure-9.3.png`) — Effect of switching phase angle $\psi$ in an inductive $R\text{-}L$ AC circuit showing (a) transient-free immediate steady-state response when $\psi = \theta$, and (b) worst-case asymmetrical DC offset reaching nearly $2 I_m$ peak current when $\psi - \theta = -\pi/2$.
- [x] **Figure 9.4** (`assets/Figure-9.4.png`) — First-order $R\text{-}C$ circuit responses to singularity and pulse excitations: (a) unit impulse response $h(t) = \frac{1}{\tau}e^{-t/\tau}u(t)$, (b) unit step response $s(t) = (1 - e^{-t/\tau})u(t)$, (c) unit ramp response showing steady-state lag $\tau$, and (d) rectangular pulse response $V_0[s(t) - s(t - T_p)]$.

## [10. Application of Laplace Transform in Network Analysis](./10-Application-of-Laplace-Transform-in-Network-Analysis.md) (2 figures)

- [x] **Figure 10.1** (`assets/Figure-10.1.png`) — Time-domain elements and their exact $s$-domain series (Thévenin) and parallel (Norton) equivalent circuits incorporating initial inductor current $i_L(0^-)$ and initial capacitor voltage $v_C(0^-)$.
- [x] **Figure 10.2** (`assets/Figure-10.2.png`) — Complete $s$-domain network analysis workflow converting a switched time-domain $R\text{-}L\text{-}C$ circuit with initial stored energy into an algebraic $s$-domain circuit, solving via nodal/mesh equations, and inverting back to $y(t)$.

## [11. Network Functions](./11-Network-Functions.md) (3 figures)

- [x] **Figure 11.1** (`assets/Figure-11.1.png`) — Complex $s$-plane pole-zero plot showing conjugate poles (`×`), zeros (`○`), and the correspondence between pole locations in the left-half plane (LHP), on the $j\omega$-axis, and in the right-half plane (RHP) and their natural time-domain waveforms $h(t)$.
- [x] **Figure 11.2** (`assets/Figure-11.2.png`) — Graphical $s$-plane vector evaluation of frequency response $H(j\omega)$ showing zero vectors $M_{zi}\angle\theta_{zi}$ and pole vectors $N_{pk}\angle\phi_{pk}$ drawn to test frequency $s = j\omega$ on the imaginary axis.
- [x] **Figure 11.3** (`assets/Figure-11.3.png`) — Graphical convolution procedure $y(t) = \int_0^t x(\tau) h(t - \tau)\, d\tau$ illustrating reflection $h(-\tau)$, shifting by $t$, and piecewise overlap integration intervals.

## [12. Two-Port Networks](./12-Two-Port-Networks.md) (4 figures)

- [x] **Figure 12.1** (`assets/Figure-12.1.png`) — Standard two-port network reference polarities showing port voltages ($V_1, V_2$) and inward-directed port currents ($I_1, I_2$) for $Z, Y, h, g$ formulations versus outward output current ($-I_2$) for $ABCD$ transmission formulations.
- [x] **Figure 12.2** (`assets/Figure-12.2.png`) — Two-port equivalent circuits: (a) reciprocal T-equivalent from $Z$-parameters, (b) reciprocal $\Pi$-equivalent from $Y$-parameters, and (c) general non-reciprocal hybrid ($h$-parameter) controlled-source equivalent circuit.
- [x] **Figure 12.3** (`assets/Figure-12.3.png`) — Five canonical two-port interconnections and their corresponding matrix algebra rules: (a) Series ($\mathbf{Z}_a + \mathbf{Z}_b$), (b) Parallel ($\mathbf{Y}_a + \mathbf{Y}_b$), (c) Cascade ($\mathbf{T}_a \mathbf{T}_b$), (d) Series-Parallel ($\mathbf{h}_a + \mathbf{h}_b$), and (e) Parallel-Series ($\mathbf{g}_a + \mathbf{g}_b$).
- [x] **Figure 12.4** (`assets/Figure-12.4.png`) — Special two-port topologies: (a) symmetrical lattice network ($Z_0 = \sqrt{Z_a Z_b}$), (b) bridged-T network, and (c) inductorless twin-T RC notch network producing a transmission zero at $\omega_0 = 1/(RC)$.

## [13. Fourier Analysis](./13-Fourier-Analysis.md) (3 figures)

- [x] **Figure 13.1** (`assets/Figure-13.1.png`) — Canonical periodic waveform symmetries illustrating (a) even symmetry ($b_n = 0$), (b) odd symmetry ($a_0 = a_n = 0$), (c) half-wave symmetry (odd harmonics only), and (d) odd quarter-wave symmetry.
- [x] **Figure 13.2** (`assets/Figure-13.2.png`) — (a) Periodic rectangular pulse train of width $\tau$ and period $T$, and (b) its double-sided discrete amplitude line spectrum $|c_n| = \frac{V_m\tau}{T}|\operatorname{sinc}(n\tau/T)|$ showing spectral line spacing $\omega_0 = 2\pi/T$ and first envelope null at $\omega = 2\pi/\tau$.
- [x] **Figure 13.3** (`assets/Figure-13.3.png`) — Fundamental Fourier transform pairs illustrating time-bandwidth duality: (a) rectangular time pulse $\Pi(t/\tau) \leftrightarrow \tau\,\operatorname{sinc}(\omega\tau/2\pi)$, and (b) causal exponential $e^{-at}u(t) \leftrightarrow (a + j\omega)^{-1}$.

## [14. Filters and Attenuators](./14-Filters-and-Attenuators.md) (5 figures)

- [x] **Figure 14.1** (`assets/Figure-14.1.png`) — Ideal brick-wall versus practical realizable magnitude attenuation responses for (a) low-pass, (b) high-pass, (c) band-pass, and (d) band-stop filters showing pass-band, transition-band, and stop-band boundaries.
- [x] **Figure 14.2** (`assets/Figure-14.2.png`) — Symmetrical prototype filter building blocks: (a) T-section ($Z_1/2, Z_2, Z_1/2$) and (b) $\Pi$-section ($2Z_2, Z_1, 2Z_2$) with their characteristic impedances $Z_{0T}$ and $Z_{0\Pi}$.
- [x] **Figure 14.3** (`assets/Figure-14.3.png`) — (a) Series $m$-derived low-pass T-section and attenuation profile showing the sharp notch at $f_\infty = f_c/\sqrt{1-m^2}$ compared against a constant-$k$ section, and (b) normalized image impedance $Z_{I\Pi,m}(f)/R_0$ demonstrating maximally flat impedance matching for $m = 0.6$.
- [x] **Figure 14.4** (`assets/Figure-14.4.png`) — Comparison of 4th-order low-pass filter magnitude responses $|H(j\omega)|$ for Butterworth (maximally flat), Chebyshev Type I (pass-band equiripple, steeper roll-off), Elliptic (pass-band and stop-band equiripple, steepest cutoff), and Bessel (linear phase).
- [x] **Figure 14.5** (`assets/Figure-14.5.png`) — Standard resistive attenuator topologies for characteristic resistance $R_0$: (a) symmetrical T-pad, (b) symmetrical $\Pi$-pad, (c) symmetrical lattice pad, (d) bridged-T pad, and (e) asymmetrical L-pad.

## [15. Network Synthesis](./15-Network-Synthesis.md) (3 figures)

- [x] **Figure 15.1** (`assets/Figure-15.1.png`) — Four canonical lossless $LC$ synthesis topologies for the same driving-point impedance $Z_{LC}(s)$: (a) Foster I (series tanks), (b) Foster II (parallel series-branches), (c) Cauer I (low-pass ladder), and (d) Cauer II (high-pass ladder).
- [x] **Figure 15.2** (`assets/Figure-15.2.png`) — Four canonical $RC$ impedance synthesis networks for $Z_{RC}(s)$: (a) Foster I, (b) Foster II, (c) Cauer I ($R$-series / $C$-shunt ladder), and (d) Cauer II ($C$-series / $R$-shunt ladder).
- [x] **Figure 15.3** (`assets/Figure-15.3.png`) — Inductorless active $RC$ synthesis building blocks: (a) Antoniou two-op-amp gyrator simulating a grounded inductor $L_{\text{eq}} = \frac{R_1 R_3 R_4}{R_2} C$, and (b) Sallen-Key second-order low-pass active filter topology.