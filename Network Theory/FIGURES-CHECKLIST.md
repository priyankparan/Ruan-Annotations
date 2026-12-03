# Figures Checklist — Network Theory

Tracks all figures referenced across Network Theory notes (`assets/Figure-X.Y.png`).

**Progress:** 164 / 164 figures ready in `assets/`

## [1. Basic Network Concepts](./01-Basic-Network-Concepts.md) (18 figures)

- [x] **Figure 1.1** (`assets/Figure-1.1.png`) — Passive sign convention across a two-terminal network element showing (a) power absorption ($p = vi > 0$ when current enters the $+$ terminal) and (b) power delivery ($p = vi < 0$), alongside basic network topology definitions (node, branch, loop, and mesh).
- [x] **Figure 1.2** (`assets/Figure-1.2.png`) — Terminal symbols, passive-sign-convention $v\text{-}i$ constitutive relations, and linear $v\text{-}i$, $\lambda\text{-}i$, and $q\text{-}v$ characteristic curves for (a) resistor $R$, (b) inductor $L$, and (c) capacitor $C$.
- [x] **Figure 1.3** (`assets/Figure-1.3.png`) — Standard IEEE symbols for independent voltage/current sources, the four dependent sources (VCVS, VCCS, CCVS, CCCS), and practical source transformation between Thévenin ($v_s, R_s$) and Norton ($i_s, R_s$) models.
- [x] **Figure 1.4** (`assets/Figure-1.4.png`) — (a) Geometric overlay of Star ($Y$) and Delta ($\Delta$) three-terminal resistor networks illustrating node correspondence, and (b) Wheatstone bridge network with detector branch $R_G$ between nodes $a$ and $b$.
- [x] **Figure 1.5** (`assets/Figure-1.5.png`) — Illustration of topological exceptions in systematic network analysis: (a) a supermesh enclosing a shared current source $I_s$, and (b) a supernode enclosing a floating voltage source $V_s$.
- [x] **Figure 1.6** (`assets/Figure-1.6.png`) — Graphical window-dot construction of a planar dual network transforming a series $R\text{-}L\text{-}C$ voltage-driven circuit into its exact dual parallel $G\text{-}C\text{-}L$ current-driven circuit.
- [x] **Figure 1.7** (`assets/Figure-1.7.png`) — Fundamental singularity functions and waveform synthesis: (a) unit step $u(t)$, (b) unit ramp $r(t)$, (c) unit impulse $\delta(t)$, and (d) rectangular gate pulse $u(t - t_1) - u(t - t_2)$.
- [x] **Figure 1.8** (`assets/Figure-1.8.png`) — Series and parallel combinations of resistors ($R_{eq}$), inductors ($L_{eq}$), and capacitors ($C_{eq}$) with equivalent two-terminal reductions.
- [x] **Figure 1.9** (`assets/Figure-1.9.png`) — Ideal versus practical voltage and current sources showing internal series/parallel resistance $R_s$ and their terminal $v$-$i$ characteristic curves.
- [x] **Figure 1.10** (`assets/Figure-1.10.png`) — Voltage divider circuit (series $R_1, R_2$) and current divider circuit (parallel $R_1, R_2$) with branch voltage and current division formulas.
- [x] **Figure 1.11** (`assets/Figure-1.11.png`) — Source shifting transformations: $V$-shift pushing an independent voltage source through a node into parallel branches, and $I$-shift splitting a current source around a loop.
- [x] **Figure 1.12** (`assets/Figure-1.12.png`) — Standard periodic waveforms (square, triangular, sawtooth, half-wave rectified, and full-wave rectified) annotated with their average, RMS, form factor, and peak factor values.
- [x] **Figure 1.13** (`assets/Figure-1.13.png`) — Signal transformations of a prototype waveform $x(t)$: time-shifted $x(t - t_0)$, time-reversed $x(-t)$, and time-scaled $x(at)$.
- [x] **Figure 1.14** (`assets/Figure-1.14.png`) — Classification $v$-$i$ characteristic curves comparing linear vs. nonlinear elements and bilateral vs. unilateral elements.
- [x] **Figure 1.15** (`assets/Figure-1.15.png`) — Step-by-step series-parallel and ladder resistance reduction compressing a multi-loop resistive network down to a single equivalent resistance $R_{eq}$.
- [x] **Figure 1.16** (`assets/Figure-1.16.png`) — Lumped $R, L, C$ element model versus a distributed transmission-line model divided into differential $\\Delta x$ sections with per-unit-length $R', L', G', C'$.
- [x] **Figure 1.17** (`assets/Figure-1.17.png`) — Beginner intuition: conventional current versus electron flow, voltage as potential difference ($V_{AB} = V_A - V_B$), and reference ground node ($0\\text{ V}$).
- [x] **Figure 1.18** (`assets/Figure-1.18.png`) — Visual KCL node-junction arrow balance ($\\sum I_{\\text{in}} = \\sum I_{\\text{out}}$) and KVL closed-loop walk ($\\sum V_{\\text{rise}} = \\sum V_{\\text{drop}}$).

## [2. Network Theorems (DC Circuits)](./02-Network-Theorems-DC-Circuits.md) (13 figures)

- [x] **Figure 2.1** (`assets/Figure-2.1.png`) — Thévenin and Norton equivalence at terminals $a\text{-}b$: (a) general linear two-terminal network $\mathcal{N}_A$ driving load $R_L$, (b) Thévenin equivalent ($V_{\text{Th}}$ in series with $R_{\text{Th}}$), (c) Norton equivalent ($I_N$ in parallel with $R_N$), and (d) terminal $v_{ab}\text{-}i_L$ load line.
- [x] **Figure 2.2** (`assets/Figure-2.2.png`) — Normalized load power $P_L / P_{\max}$ and power transfer efficiency $\eta$ versus normalized load resistance $R_L / R_{\text{Th}}$, illustrating the maximum power peak and $50\%$ efficiency at $R_L = R_{\text{Th}}$.
- [x] **Figure 2.3** (`assets/Figure-2.3.png`) — Miller's Theorem transformation splitting a floating bridging impedance $Z$ between nodes with voltage ratio $K = V_2 / V_1$ into equivalent grounded shunt impedances $Z_1 = Z / (1 - K)$ and $Z_2 = K Z / (K - 1)$.
- [x] **Figure 2.4** (`assets/Figure-2.4.png`) — Superposition theorem circuit decomposition splitting a multi-source DC network into single-source sub-circuits by shorting independent voltage sources and opening independent current sources.
- [x] **Figure 2.5** (`assets/Figure-2.5.png`) — Test-source method ($v_t, i_t$) applied to a linear network containing dependent sources to determine $R_{th} = v_t / i_t$ after deactivating independent sources.
- [x] **Figure 2.6** (`assets/Figure-2.6.png`) — Norton equivalent circuit ($I_N \\parallel R_N$) and its direct source-transformation equivalence with the Thévenin circuit ($V_{th}$ in series with $R_{th}$).
- [x] **Figure 2.7** (`assets/Figure-2.7.png`) — Reciprocity theorem test setup illustrating interchange of an ideal voltage excitation $V_s$ and ammeter response $I$ between two branches of a bilateral linear network.
- [x] **Figure 2.8** (`assets/Figure-2.8.png`) — Millman's theorem reducing $n$ parallel practical voltage-source branches ($V_k, R_k$) into a single equivalent source $V_M$ in series with $R_M$.
- [x] **Figure 2.9** (`assets/Figure-2.9.png`) — Compensation theorem equivalent circuit replacing a resistance perturbation $\\Delta R$ with a compensating voltage source $V_c = I \\Delta R$ to compute incremental branch changes.
- [x] **Figure 2.10** (`assets/Figure-2.10.png`) — Substitution theorem illustrating replacement of any branch carrying current $I_{ab}$ and voltage $V_{ab}$ with an equivalent independent voltage source $V_{ab}$ or current source $I_{ab}$ without altering the rest of the network.
- [x] **Figure 2.11** (`assets/Figure-2.11.png`) — Dual of Miller's theorem splitting a series impedance $Z$ in a current-gain ($I_2 = K I_1$) two-node network into decoupled series elements.
- [x] **Figure 2.12** (`assets/Figure-2.12.png`) — Tellegen's theorem branch-power conservation ($\sum v_k i_k = 0$) illustrated on a 4-branch directed network obeying KCL and KVL.
- [x] **Figure 2.13** (`assets/Figure-2.13.png`) — Thévenin equivalent of a linear network containing only dependent sources and resistors ($V_{th} = 0$, $R_{th} = v_t / i_t$ measured via external test source).

## [3. Single-Phase AC Circuits](./03-Single-Phase-AC-Circuits.md) (13 figures)

- [x] **Figure 3.1** (`assets/Figure-3.1.png`) — Sinusoidal waveform $v(t) = V_m \cos(\omega t + \theta_v)$ and $i(t) = I_m \cos(\omega t + \theta_i)$ in the time domain alongside their stationary complex-plane phasor diagram showing phase angle $\Delta\theta = \theta_v - \theta_i$.
- [x] **Figure 3.2** (`assets/Figure-3.2.png`) — Time-domain waveforms and phasor diagrams for sinusoidal steady-state excitation of (a) an ideal resistor ($\mathbf{V}_R$ in phase with $\mathbf{I}$), (b) an ideal inductor ($\mathbf{V}_L$ leads $\mathbf{I}$ by $90^\circ$), and (c) an ideal capacitor ($\mathbf{V}_C$ lags $\mathbf{I}$ by $90^\circ$).
- [x] **Figure 3.3** (`assets/Figure-3.3.png`) — (a) Impedance triangle and admittance triangle geometry, and (b) series $R\text{-}L\text{-}C$ circuit voltage phasor diagram showing opposing reactive drops $\mathbf{V}_L$ and $\mathbf{V}_C$ summing vectorially with $\mathbf{V}_R$ to equal supply voltage $\mathbf{V}$.
- [x] **Figure 3.4** (`assets/Figure-3.4.png`) — AC power triangle and shunt-capacitor power-factor correction showing reduction of reactive power from $Q_1$ to $Q_2$ (and apparent power from $S_1$ to $S_2$) at constant real power $P$.
- [x] **Figure 3.5** (`assets/Figure-3.5.png`) — Complex-plane locus diagrams for a series $R\text{-}L$ circuit with fixed $R$ and variable $X_L$: (a) vertical half-line impedance locus $\mathbf{Z} = R + j X_L$, and (b) semicircular current locus $\mathbf{I} = \mathbf{V}/\mathbf{Z}$ of diameter $V/R$ obtained by complex inversion.
- [x] **Figure 3.6** (`assets/Figure-3.6.png`) — Reactance versus frequency curves showing $X_L(\omega) = \omega L$, $-X_C(\omega) = -1/(\omega C)$, and net series $L\text{-}C$ reactance $X(\omega) = \omega L - 1/(\omega C)$ crossing zero at the resonant frequency $\omega_0 = 1/\sqrt{LC}$.
- [x] **Figure 3.7** (`assets/Figure-3.7.png`) — Impedance triangle ($R, X, Z, \\theta$) and admittance triangle ($G, B, Y, -\\theta$) for inductive and capacitive single-phase AC loads.
- [x] **Figure 3.8** (`assets/Figure-3.8.png`) — Parallel $R\\text{-}L$, $R\\text{-}C$, and $R\\text{-}L\\text{-}C$ AC circuits alongside their branch-current phasor diagrams ($\\mathbf{I}_R, \\mathbf{I}_L, \\mathbf{I}_C$) and total supply current $\\mathbf{I}$.
- [x] **Figure 3.9** (`assets/Figure-3.9.png`) — AC power triangle ($P, Q, S, \\theta$) paired with instantaneous power waveform $p(t) = v(t)i(t)$ showing average active power $P$ and double-frequency oscillation.
- [x] **Figure 3.10** (`assets/Figure-3.10.png`) — Combined series-parallel AC impedance network reduced step-by-step into an equivalent impedance $Z_{eq}$ with corresponding branch-current and node-voltage phasors.
- [x] **Figure 3.11** (`assets/Figure-3.11.png`) — AC mesh and nodal phasor analysis of a circuit containing a dependent source and mutual coupling.
- [x] **Figure 3.12** (`assets/Figure-3.12.png`) — Generation of single-phase sinusoidal EMF $e(t) = E_m \\sin(\\omega t)$ by a loop rotating at angular velocity $\\omega$ inside a uniform magnetic field.
- [x] **Figure 3.13** (`assets/Figure-3.13.png`) — Beginner guide to phase lead versus lag on sinusoidal waveforms (identifying which peak occurs earlier in time) and $0^\\circ$, $90^\\circ$, and $180^\\circ$ phase shifts.

## [4. Resonance](./04-Resonance.md) (12 figures)

- [x] **Figure 4.1** (`assets/Figure-4.1.png`) — Series $R\text{-}L\text{-}C$ resonance characteristics versus frequency: (a) impedance magnitude $|\mathbf{Z}(f)|$, reactances $X_L, X_C$, and impedance phase $\theta_Z(f)$, and (b) current resonance curve $I(f)$ showing peak current $I_0 = V/R$, half-power current $I_0/\sqrt{2}$, and bandwidth $BW = f_2 - f_1$.
- [x] **Figure 4.2** (`assets/Figure-4.2.png`) — Practical parallel tank circuit (lossy coil $R_L + j\omega L$ in parallel with capacitor $C$) showing (a) circuit schematic and branch current phasors at resonance, and (b) input impedance $|\mathbf{Z}(f)|$ peaking at dynamic impedance $Z_d = L/(R_L C)$ alongside line current dip $I(f)$.
- [x] **Figure 4.3** (`assets/Figure-4.3.png`) — (a) Complex $s$-plane pole-zero geometry of a high-$Q$ second-order resonator showing conjugate poles at $-\alpha \pm j\omega_d$ on a circle of radius $\omega_0$, and (b) Universal Resonance Curves showing normalized magnitude and phase versus fractional detuning parameter $2Q\delta$.
- [x] **Figure 4.4** (`assets/Figure-4.4.png`) — Bode magnitude (in $\text{dB}$) and phase (in degrees) plots illustrating exact curves versus piecewise-linear straight-line asymptotes for (a) a first-order low-pass pole $(1 + j\omega/\omega_p)^{-1}$ and (b) a second-order underdamped pole pair showing resonant peaking for $\zeta < 0.707$.
- [x] **Figure 4.5** (`assets/Figure-4.5.png`) — Ideal parallel $R\\text{-}L\\text{-}C$ resonant circuit driven by current source $I_s$, showing total admittance $|Y(\\omega)|$ vs. frequency and the cancelling reactive branch currents $\\mathbf{I}_L, \\mathbf{I}_C$ at $\\omega_0$.
- [x] **Figure 4.6** (`assets/Figure-4.6.png`) — Practical parallel tank circuit (lossy coil $R_L + j\\omega L$ in parallel with $C$) shunted by external load resistance $R_p$, illustrating reduced effective quality factor $Q_L$ and widened bandwidth.
- [x] **Figure 4.7** (`assets/Figure-4.7.png`) — Two-branch parallel $R_L\\text{-}L$ and $R_C\\text{-}C$ circuit satisfying $R_L = R_C = \\sqrt{L/C}$ for resonance at all frequencies ($\\text{Im}\\{Y(\\omega)\\} = 0$ for all $\\omega$).
- [x] **Figure 4.8** (`assets/Figure-4.8.png`) — Hybrid series-parallel resonant topologies (such as series $L_1$ with parallel $L_2 \\parallel C$, and tapped tank circuits) exhibiting both series-resonant zero and parallel-resonant pole frequencies.
- [x] **Figure 4.9** (`assets/Figure-4.9.png`) — Capacitor voltage $V_C(\\omega)$ and inductor voltage $V_L(\\omega)$ curves in a series $R\\text{-}L\\text{-}C$ circuit peaking at $\\omega_C < \\omega_0$ and $\\omega_L > \\omega_0$ respectively.
- [x] **Figure 4.10** (`assets/Figure-4.10.png`) — Series $R\\text{-}L\\text{-}C$ selectivity curves comparing high-$Q$ and low-$Q$ current responses, half-power frequencies $f_1, f_2$ at $I_{\\max}/\\sqrt{2}$, and bandwidth $\\Delta f$.
- [x] **Figure 4.11** (`assets/Figure-4.11.png`) — Practical RF/IF tuning and filtering applications: parallel-tuned LC tank amplifier stage and series/parallel wavetrap notch filter.
- [x] **Figure 4.12** (`assets/Figure-4.12.png`) — Current magnification in a parallel $R\\text{-}L\\text{-}C$ tank showing circulating reactive currents $I_L \\approx Q I_s$ and $I_C \\approx Q I_s$ exceeding the small supply current $I_s$.

## [5. Network Theorems (AC Circuits)](./05-Network-Theorems-AC-Circuits.md) (8 figures)

- [x] **Figure 5.1** (`assets/Figure-5.1.png`) — AC Thévenin equivalent ($\mathbf{V}_{\text{Th}}, \mathbf{Z}_{\text{Th}} = R_{\text{Th}} + j X_{\text{Th}}$) and AC Norton equivalent ($\mathbf{I}_N, \mathbf{Y}_N = G_N + j B_N$) connected to an arbitrary complex load impedance $\mathbf{Z}_L = R_L + j X_L$.
- [x] **Figure 5.2** (`assets/Figure-5.2.png`) — Standard four-arm AC bridge topologies: (a) Maxwell inductance-capacitance bridge, (b) Hay high-$Q$ inductance bridge, (c) Schering capacitance/dissipation-factor bridge, and (d) Wien frequency bridge.
- [x] **Figure 5.3** (`assets/Figure-5.3.png`) — AC superposition with sources at different frequencies ($\\omega_1, \\omega_2$): separate phasor-domain circuits solved at each frequency before summing time-domain responses.
- [x] **Figure 5.4** (`assets/Figure-5.4.png`) — AC maximum power transfer circuit ($V_{th}, Z_{th} = R_{th} + jX_{th}$) comparing complex-conjugate load matching ($Z_L = Z_{th}^*$) and pure resistive load matching ($R_L = |Z_{th}|$).
- [x] **Figure 5.5** (`assets/Figure-5.5.png`) — Four classic AC bridge topologies: Maxwell inductance bridge, Hay high-$Q$ inductance bridge, Schering capacitance bridge, and Wien frequency bridge.
- [x] **Figure 5.6** (`assets/Figure-5.6.png`) — AC Miller's theorem splitting a bridging impedance $Z$ across a voltage-gain block ($K = \\mathbf{V}_2/\\mathbf{V}_1$) into decoupled shunt impedances $Z/(1-K)$ and $Z/(1-1/K)$.
- [x] **Figure 5.7** (`assets/Figure-5.7.png`) — AC maximum power transfer curves plotting load power $P_L$ and efficiency $\\eta$ versus load resistance $R_L$ and load reactance $X_L$.
- [x] **Figure 5.8** (`assets/Figure-5.8.png`) — AC maximum power transfer when load impedance magnitude $|Z_L|$ varies at a fixed load phase angle $\\theta_L$, peaking at $|Z_L| = |Z_{th}|$.

## [6. Coupled Circuits](./06-Coupled-Circuits.md) (11 figures)

- [x] **Figure 6.1** (`assets/Figure-6.1.png`) — Physical winding sense on a shared magnetic core and the resulting schematic dot convention, illustrating (a) aiding fluxes (both currents entering dotted terminals, $+M$) and (b) opposing fluxes (one current entering dotted, one entering undotted, $-M$).
- [x] **Figure 6.2** (`assets/Figure-6.2.png`) — Conductively coupled T-equivalent circuits for two coupled coils sharing a common ground terminal: (a) dots at the same end ($L_a = L_1 - M,\ L_b = L_2 - M,\ L_c = M$) and (b) dots at opposite ends ($L_a = L_1 + M,\ L_b = L_2 + M,\ L_c = -M$).
- [x] **Figure 6.3** (`assets/Figure-6.3.png`) — (a) Ideal transformer ($N_1 : N_2$) showing voltage/current scaling and reflected input impedance $\mathbf{Z}_{\text{in}} = (N_1/N_2)^2 \mathbf{Z}_L$, and (b) Steinmetz exact equivalent circuit of a practical iron-core transformer including winding resistances ($R_1, R_2$), leakage reactances ($X_{\ell 1}, X_{\ell 2}$), and shunt magnetizing branch ($R_c \parallel j X_m$).
- [x] **Figure 6.4** (`assets/Figure-6.4.png`) — Double-tuned synchronously coupled resonant circuit and normalized secondary current frequency response $|\mathbf{I}_2(f)|$ comparing undercoupled ($k < k_c$, single low peak), critically coupled ($k = k_c$, maximally flat peak), and overcoupled ($k > k_c$, wide double-humped passband) regimes.
- [x] **Figure 6.5** (`assets/Figure-6.5.png`) — Series-aiding ($L_{eq} = L_1 + L_2 + 2M$) and series-opposing ($L_{eq} = L_1 + L_2 - 2M$) magnetically coupled coils with dot markings and flux directions.
- [x] **Figure 6.6** (`assets/Figure-6.6.png`) — Parallel-aiding and parallel-opposing coupled-coil connections showing dot polarity, branch currents, and equivalent inductance formulas.
- [x] **Figure 6.7** (`assets/Figure-6.7.png`) — Practical transformer equivalent circuit including primary/secondary winding resistances ($R_1, R_2$), leakage reactances ($X_1, X_2$), core-loss resistance $R_c$, and magnetizing reactance $X_m$.
- [x] **Figure 6.8** (`assets/Figure-6.8.png`) — Experimental dot-polarity test using a DC battery, momentary switch, and center-zero voltmeter observing kick deflection polarity upon switch closure.
- [x] **Figure 6.9** (`assets/Figure-6.9.png`) — Air-core transformer primary equivalent circuit incorporating reflected impedance $Z_r = \\omega^2 M^2 / Z_{22}$ from the secondary loop.
- [x] **Figure 6.10** (`assets/Figure-6.10.png`) — Mesh-analysis loop-current setup for magnetically coupled coils showing dot polarities and mutual-voltage terms $\\pm j\\omega M I_k$.
- [x] **Figure 6.11** (`assets/Figure-6.11.png`) — Single-tuned and double-tuned magnetically coupled transformer stages showing primary/secondary resonant tanks and mutual coupling $M$.

## [7. Three-Phase Circuits](./07-Three-Phase-Circuits.md) (10 figures)

- [x] **Figure 7.1** (`assets/Figure-7.1.png`) — Balanced three-phase sinusoidal waveforms $v_{an}(t), v_{bn}(t), v_{cn}(t)$ separated by $120^\circ$ alongside their complex-plane phasor diagrams for (a) positive ($ABC$) phase sequence and (b) negative ($ACB$) phase sequence.
- [x] **Figure 7.2** (`assets/Figure-7.2.png`) — Circuit schematics and phasor constructions for (a) balanced Star ($Y$) connection illustrating $\mathbf{V}_{AB} = \mathbf{V}_{an} - \mathbf{V}_{bn} = \sqrt{3}\,\mathbf{V}_{an}\angle +30^\circ$, and (b) balanced Delta ($\Delta$) connection illustrating $\mathbf{I}_A = \mathbf{I}_{AB} - \mathbf{I}_{CA} = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ$.
- [x] **Figure 7.3** (`assets/Figure-7.3.png`) — Two-wattmeter power measurement in a three-phase three-wire circuit: (a) connection diagram with common potential reference on line $C$, and (b) phasor diagram showing the $30^\circ \mp \theta$ angles between line voltages $\mathbf{V}_{AC}, \mathbf{V}_{BC}$ and line currents $\mathbf{I}_A, \mathbf{I}_B$.
- [x] **Figure 7.4** (`assets/Figure-7.4.png`) — Balanced three-phase $Y\\text{-}Y$ and $Y\\text{-}\\Delta$ circuits alongside the single-phase per-phase equivalent circuit.
- [x] **Figure 7.5** (`assets/Figure-7.5.png`) — Unbalanced three-phase three-wire star-connected load without neutral showing floating star point $N'$ and neutral-shift voltage phasor $\\mathbf{V}_{N'N}$.
- [x] **Figure 7.6** (`assets/Figure-7.6.png`) — Three-wattmeter power measurement circuit for a three-phase four-wire (balanced or unbalanced) load with neutral return.
- [x] **Figure 7.7** (`assets/Figure-7.7.png`) — Single-wattmeter reactive power measurement connection in a balanced three-phase three-wire circuit ($Q = \\sqrt{3}\\,W$).
- [x] **Figure 7.8** (`assets/Figure-7.8.png`) — Varley's two-lamp and inductor/capacitor phase-sequence indicator circuit showing unequal lamp brightness for $ABC$ versus $ACB$ sequence.
- [x] **Figure 7.9** (`assets/Figure-7.9.png`) — Instantaneous power waveforms $p_a(t), p_b(t), p_c(t)$ in a balanced three-phase load summing to constant total power $p(t) = 3V_p I_p \\cos\\phi$.
- [x] **Figure 7.10** (`assets/Figure-7.10.png`) — Symmetrical components phasor decomposition of an unbalanced three-phase set into positive-sequence ($ABC$), negative-sequence ($ACB$), and zero-sequence ($0$) triplets.

## [8. Network Topology](./08-Network-Topology.md) (8 figures)

- [x] **Figure 8.1** (`assets/Figure-8.1.png`) — (a) An electrical network and its corresponding oriented linear graph ($N = 4, B = 6$), and (b) Kuratowski's two fundamental non-planar graphs: the complete graph $K_5$ and the bipartite graph $K_{3,3}$.
- [x] **Figure 8.2** (`assets/Figure-8.2.png`) — Decomposition of a 4-node, 6-branch oriented graph into a chosen spanning tree $\mathcal{T}$ ($N - 1 = 3$ solid twigs) and its complementary cotree $\overline{\mathcal{T}}$ ($B - N + 1 = 3$ dashed links).
- [x] **Figure 8.3** (`assets/Figure-8.3.png`) — Construction of (a) a fundamental loop (tie-set) defined by a single link plus twigs, and (b) a fundamental cut-set defined by cutting a single twig plus bridging links.
- [x] **Figure 8.4** (`assets/Figure-8.4.png`) — Oriented network graph partitioned into tree twigs (solid) and cotree links (dashed) illustrating fundamental tie-set loop currents and fundamental cut-set node-pair voltages.
- [x] **Figure 8.5** (`assets/Figure-8.5.png`) — Graphical construction of a dual graph from a planar network graph by placing vertices inside each mesh and an outer reference vertex, then drawing dual branches across each original edge.
- [x] **Figure 8.6** (`assets/Figure-8.6.png`) — Comparison of planar graphs versus Kuratowski's fundamental non-planar graphs $K_5$ (complete 5-vertex graph) and $K_{3,3}$ (utility graph).
- [x] **Figure 8.7** (`assets/Figure-8.7.png`) — Complete enumeration of all spanning trees of a 4-node connected graph alongside its cotree links.
- [x] **Figure 8.8** (`assets/Figure-8.8.png`) — Oriented network graph with labeled nodes and branches alongside its complete node-branch incidence matrix $\\mathbf{A}$ and reduced incidence matrix $\\mathbf{A}_r$.

## [9. Transient Analysis](./09-Transient-Analysis.md) (11 figures)

- [x] **Figure 9.1** (`assets/Figure-9.1.png`) — First-order exponential transient waveforms showing (a) charging response $1 - e^{-t/\tau}$ with initial tangent intersecting steady state at $t = \tau$, and (b) source-free decay response $e^{-t/\tau}$ highlighting values at $1\tau, 2\tau, 3\tau, 4\tau,$ and $5\tau$.
- [x] **Figure 9.2** (`assets/Figure-9.2.png`) — Step response $v_C(t)/V_s$ of a second-order $R\text{-}L\text{-}C$ circuit comparing overdamped ($\zeta > 1$), critically damped ($\zeta = 1$), underdamped ($0 < \zeta < 1$, showing peak overshoot $M_p$, peak time $t_p$, and settling envelope $e^{-\zeta\omega_n t}$), and undamped lossless ($\zeta = 0$) regimes.
- [x] **Figure 9.3** (`assets/Figure-9.3.png`) — Effect of switching phase angle $\psi$ in an inductive $R\text{-}L$ AC circuit showing (a) transient-free immediate steady-state response when $\psi = \theta$, and (b) worst-case asymmetrical DC offset reaching nearly $2 I_m$ peak current when $\psi - \theta = -\pi/2$.
- [x] **Figure 9.4** (`assets/Figure-9.4.png`) — First-order $R\text{-}C$ circuit responses to singularity and pulse excitations: (a) unit impulse response $h(t) = \frac{1}{\tau}e^{-t/\tau}u(t)$, (b) unit step response $s(t) = (1 - e^{-t/\tau})u(t)$, (c) unit ramp response showing steady-state lag $\tau$, and (d) rectangular pulse response $V_0[s(t) - s(t - T_p)]$.
- [x] **Figure 9.5** (`assets/Figure-9.5.png`) — Initial ($t = 0^+$) and steady-state ($t \\to \\infty$) equivalent models of inductors and capacitors showing short/open replacements and initial-condition sources $i_L(0^-), v_C(0^-)$.
- [x] **Figure 9.6** (`assets/Figure-9.6.png`) — Parallel $R\\text{-}L\\text{-}C$ second-order transient circuit compared with its dual series $R\\text{-}L\\text{-}C$ circuit, highlighting characteristic root damping $\\alpha = 1/(2RC)$.
- [x] **Figure 9.7** (`assets/Figure-9.7.png`) — Undamped (lossless) $L\\text{-}C$ tank circuit exhibiting sustained sinusoidal oscillation where $v_C(t)$ and $i_L(t)$ exchange energy $90^\\circ$ out of phase.
- [x] **Figure 9.8** (`assets/Figure-9.8.png`) — Multi-stage switched $RL$/$RC$ circuit switching at $t = 0$ and $t = T_1$ alongside its continuous piecewise exponential response.
- [x] **Figure 9.9** (`assets/Figure-9.9.png`) — First-order $RC$/$RL$ impulse $h(t)$, step $s(t)$, and ramp $r(t)$ response waveforms illustrating $h(t) = ds(t)/dt$ and $s(t) = dr(t)/dt$.
- [x] **Figure 9.10** (`assets/Figure-9.10.png`) — State-variable block diagram ($\\dot{\\mathbf{x}} = \\mathbf{A}\\mathbf{x} + \\mathbf{B}\\mathbf{u}$) for a second-order $R\\text{-}L\\text{-}C$ circuit using inductor current $i_L$ and capacitor voltage $v_C$ as state variables.
- [x] **Figure 9.11** (`assets/Figure-9.11.png`) — Underdamped second-order step response annotated with delay time $t_d$, rise time $t_r$, peak time $t_p$, maximum overshoot $\\%M_p$, and settling time $t_s$.

## [10. Application of Laplace Transform in Network Analysis](./10-Application-of-Laplace-Transform-in-Network-Analysis.md) (7 figures)

- [x] **Figure 10.1** (`assets/Figure-10.1.png`) — Time-domain elements and their exact* $s$*-domain series (Thévenin) and parallel (Norton) equivalent circuits incorporating initial inductor current* $i_L(0^-)$ *and initial capacitor voltage* $v_C(0^-)$*.
- [x] **Figure 10.2** (`assets/Figure-10.2.png`) — Complete* $s$*-domain network analysis workflow converting a switched time-domain* $R\text{-}L\text{-}C$ *circuit with initial stored energy into an algebraic* $s$*-domain circuit, solving via nodal/mesh equations, and inverting back to* $y(t)$*.
- [x] **Figure 10.3** (`assets/Figure-10.3.png`) — Transformed $s$-domain Thévenin ($V_{th}(s), Z_{th}(s)$) and Norton ($I_N(s), Y_N(s)$) equivalent circuits incorporating initial-condition sources.
- [x] **Figure 10.4** (`assets/Figure-10.4.png`) — $s$-domain equivalent circuit of mutually coupled coils ($sL_1, sL_2, sM$) including initial-current sources and coupled dependent voltage sources.
- [x] **Figure 10.5** (`assets/Figure-10.5.png`) — Region of Convergence (ROC) half-planes and vertical strips in the complex $s$-plane for right-sided (causal), left-sided (anti-causal), and two-sided signals.
- [x] **Figure 10.6** (`assets/Figure-10.6.png`) — Multi-stage switching in the $s$-domain using delayed step excitations $u(t - T)$ and time-shift factors $e^{-sT}$.
- [x] **Figure 10.7** (`assets/Figure-10.7.png`) — Periodic waveform $f(t) = f(t + T)$ decomposed into its first-period window $f_1(t)$ and time-shifted replicas for deriving $\\mathcal{L}\\{f(t)\\} = F_1(s)/(1 - e^{-sT})$.

## [11. Network Functions](./11-Network-Functions.md) (10 figures)

- [x] **Figure 11.1** (`assets/Figure-11.1.png`) — Complex* $s$*-plane pole-zero plot showing conjugate poles (`×`), zeros (`○`), and the correspondence between pole locations in the left-half plane (LHP), on the* $j\omega$*-axis, and in the right-half plane (RHP) and their natural time-domain waveforms* $h(t)$*.
- [x] **Figure 11.2** (`assets/Figure-11.2.png`) — Graphical* $s$*-plane vector evaluation of frequency response* $H(j\omega)$ *showing zero vectors* $M_{zi}\angle\theta_{zi}$ *and pole vectors* $N_{pk}\angle\phi_{pk}$ *drawn to test frequency* $s = j\omega$ *on the imaginary axis.
- [x] **Figure 11.3** (`assets/Figure-11.3.png`) — Graphical convolution procedure* $y(t) = \int_0^t x(\tau) h(t - \tau)\, d\tau$ *illustrating reflection* $h(-\tau)$*, shifting by* $t$*, and piecewise overlap integration intervals.
- [x] **Figure 11.4** (`assets/Figure-11.4.png`) — One-port driving-point network ($Z(s) = V(s)/I(s)$) and two-port transfer network ($H(s) = Y(s)/X(s)$) alongside a ladder network structure.
- [x] **Figure 11.5** (`assets/Figure-11.5.png`) — First-order and lattice all-pass network topologies with symmetrical LHP pole ($-\\alpha$) and RHP zero ($+\\alpha$), showing constant $|H(j\\omega)|$ and lagging phase.
- [x] **Figure 11.6** (`assets/Figure-11.6.png`) — Comparison of minimum-phase (LHP zero) and non-minimum-phase (RHP zero) pole-zero plots having identical $|H(j\\omega)|$ but distinct phase lag $\\angle H(j\\omega)$.
- [x] **Figure 11.7** (`assets/Figure-11.7.png`) — Routh-Hurwitz $s$-plane root distribution (LHP, RHP, and symmetric $j\\omega$-axis roots) corresponding to sign changes and all-zero rows in the Routh array.
- [x] **Figure 11.8** (`assets/Figure-11.8.png`) — Phase delay $\\tau_p(\\omega) = -\\phi(\\omega)/\\omega$ and group delay $\\tau_g(\\omega) = -d\\phi(\\omega)/d\\omega$ plotted alongside the phase response $\\phi(\\omega)$.
- [x] **Figure 11.9** (`assets/Figure-11.9.png`) — Zero-transmission mechanism in a parallel-path or bridged-T network where opposing signal paths cancel at a finite transmission zero $s = z_k$.
- [x] **Figure 11.10** (`assets/Figure-11.10.png`) — Dominant-pole approximation in the $s$-plane contrasting slow poles near the $j\\omega$-axis (which govern settling) against fast far-left poles.

## [12. Two-Port Networks](./12-Two-Port-Networks.md) (11 figures)

- [x] **Figure 12.1** (`assets/Figure-12.1.png`) — Standard two-port network reference polarities showing port voltages ($V_1, V_2$) and inward-directed port currents ($I_1, I_2$) for $Z, Y, h, g$ formulations versus outward output current ($-I_2$) for $ABCD$ transmission formulations.
- [x] **Figure 12.2** (`assets/Figure-12.2.png`) — Two-port equivalent circuits: (a) reciprocal T-equivalent from $Z$-parameters, (b) reciprocal $\Pi$-equivalent from $Y$-parameters, and (c) general non-reciprocal hybrid ($h$-parameter) controlled-source equivalent circuit.
- [x] **Figure 12.3** (`assets/Figure-12.3.png`) — Five canonical two-port interconnections and their corresponding matrix algebra rules: (a) Series ($\mathbf{Z}_a + \mathbf{Z}_b$), (b) Parallel ($\mathbf{Y}_a + \mathbf{Y}_b$), (c) Cascade ($\mathbf{T}_a \mathbf{T}_b$), (d) Series-Parallel ($\mathbf{h}_a + \mathbf{h}_b$), and (e) Parallel-Series ($\mathbf{g}_a + \mathbf{g}_b$).
- [x] **Figure 12.4** (`assets/Figure-12.4.png`) — Special two-port topologies: (a) symmetrical lattice network ($Z_0 = \sqrt{Z_a Z_b}$), (b) bridged-T network, and (c) inductorless twin-T RC notch network producing a transmission zero at $\omega_0 = 1/(RC)$.
- [x] **Figure 12.5** (`assets/Figure-12.5.png`) — Reciprocal two-port T-equivalent ($Z_1, Z_2, Z_3$) and $\\Pi$-equivalent ($Y_A, Y_B, Y_C$) networks with parameter conversion formulas.
- [x] **Figure 12.6** (`assets/Figure-12.6.png`) — Terminated two-port network driven by source $(V_s, Z_s)$ at port 1 and loaded by $Z_L$ at port 2, illustrating $Z_{in}$ and $Z_{out}$.
- [x] **Figure 12.7** (`assets/Figure-12.7.png`) — Circuit symbols and terminal equations for an ideal transformer, gyrator ($v_1 = -g i_2, v_2 = g i_1$), and negative impedance converter (NIC).
- [x] **Figure 12.8** (`assets/Figure-12.8.png`) — Brune validity test for series and parallel two-port interconnections showing valid loop-current balance versus internal port-shorting failure.
- [x] **Figure 12.9** (`assets/Figure-12.9.png`) — Thévenin equivalent circuit ($V_{th2}, Z_{out}$) seen looking back into output port 2 of a two-port network driven by source $(V_s, Z_s)$ at port 1.
- [x] **Figure 12.10** (`assets/Figure-12.10.png`) — Active two-port small-signal hybrid-$h$ dependent-source model representing a transistor or amplifier stage with input impedance $h_{11}$, reverse feedback $h_{12}v_2$, forward gain $h_{21}i_1$, and output admittance $h_{22}$.
- [x] **Figure 12.11** (`assets/Figure-12.11.png`) — Open-circuit ($I_2 = 0, I_1 = 0$) and short-circuit ($V_2 = 0, V_1 = 0$) port test configurations used to measure $Z$-parameters and $Y$-parameters.

## [13. Fourier Analysis](./13-Fourier-Analysis.md) (9 figures)

- [x] **Figure 13.1** (`assets/Figure-13.1.png`) — Canonical periodic waveform symmetries illustrating (a) even symmetry ($b_n = 0$), (b) odd symmetry ($a_0 = a_n = 0$), (c) half-wave symmetry (odd harmonics only), and (d) odd quarter-wave symmetry.
- [x] **Figure 13.2** (`assets/Figure-13.2.png`) — (a) Periodic rectangular pulse train of width $\tau$ and period $T$, and (b) its double-sided discrete amplitude line spectrum $|c_n| = \frac{V_m\tau}{T}|\operatorname{sinc}(n\tau/T)|$ showing spectral line spacing $\omega_0 = 2\pi/T$ and first envelope null at $\omega = 2\pi/\tau$.
- [x] **Figure 13.3** (`assets/Figure-13.3.png`) — Fundamental Fourier transform pairs illustrating time-bandwidth duality: (a) rectangular time pulse $\Pi(t/\tau) \leftrightarrow \tau\,\operatorname{sinc}(\omega\tau/2\pi)$, and (b) causal exponential $e^{-at}u(t) \leftrightarrow (a + j\omega)^{-1}$.
- [x] **Figure 13.4** (`assets/Figure-13.4.png`) — Fourier series partial-sum approximation of a square wave illustrating the Gibbs phenomenon (~9% overshoot near jump discontinuities as harmonic count $N$ increases).
- [x] **Figure 13.5** (`assets/Figure-13.5.png`) — Linear $R\\text{-}C$ / $R\\text{-}L\\text{-}C$ circuit excited by a periodic non-sinusoidal waveform, solved harmonic-by-harmonic via phasor transfer function $H(jn\\omega_0)$.
- [x] **Figure 13.6** (`assets/Figure-13.6.png`) — Total harmonic distortion (THD) waveform synthesis comparing a pure fundamental sinusoid against a distorted waveform containing 3rd and 5th harmonics.
- [x] **Figure 13.7** (`assets/Figure-13.7.png`) — Standard Fourier transform pairs: rectangular pulse $\\leftrightarrow \\text{sinc}$, decaying exponential $\\leftrightarrow$ Lorentzian, unit impulse $\\leftrightarrow$ constant, and cosine $\\leftrightarrow$ impulse pair.
- [x] **Figure 13.8** (`assets/Figure-13.8.png`) — Harmonic power and distortion factor representation for a non-sinusoidal periodic current driving a linear AC load.
- [x] **Figure 13.9** (`assets/Figure-13.9.png`) — Transition from discrete Fourier series line spectra ($\\Delta\\omega = 2\\pi/T$) to a continuous Fourier transform spectral envelope as period $T \\to \\infty$.

## [14. Filters and Attenuators](./14-Filters-and-Attenuators.md) (13 figures)

- [x] **Figure 14.1** (`assets/Figure-14.1.png`) — Ideal brick-wall versus practical realizable magnitude attenuation responses for (a) low-pass, (b) high-pass, (c) band-pass, and (d) band-stop filters showing pass-band, transition-band, and stop-band boundaries.
- [x] **Figure 14.2** (`assets/Figure-14.2.png`) — Symmetrical prototype filter building blocks: (a) T-section ($Z_1/2, Z_2, Z_1/2$) and (b) $\Pi$-section ($2Z_2, Z_1, 2Z_2$) with their characteristic impedances $Z_{0T}$ and $Z_{0\Pi}$.
- [x] **Figure 14.3** (`assets/Figure-14.3.png`) — (a) Series $m$-derived low-pass T-section and attenuation profile showing the sharp notch at $f_\infty = f_c/\sqrt{1-m^2}$ compared against a constant-$k$ section, and (b) normalized image impedance $Z_{I\Pi,m}(f)/R_0$ demonstrating maximally flat impedance matching for $m = 0.6$.
- [x] **Figure 14.4** (`assets/Figure-14.4.png`) — Comparison of 4th-order low-pass filter magnitude responses $|H(j\omega)|$ for Butterworth (maximally flat), Chebyshev Type I (pass-band equiripple, steeper roll-off), Elliptic (pass-band and stop-band equiripple, steepest cutoff), and Bessel (linear phase).
- [x] **Figure 14.5** (`assets/Figure-14.5.png`) — Standard resistive attenuator topologies for characteristic resistance $R_0$: (a) symmetrical T-pad, (b) symmetrical $\Pi$-pad, (c) symmetrical lattice pad, (d) bridged-T pad, and (e) asymmetrical L-pad.
- [x] **Figure 14.6** (`assets/Figure-14.6.png`) — Constant-$k$ T and $\\Pi$ filter sections for low-pass, high-pass, band-pass, and band-stop configurations.
- [x] **Figure 14.7** (`assets/Figure-14.7.png`) — $m$-derived T and $\\Pi$ low-pass and high-pass filter sections showing the resonant shunt/series branch that produces infinite attenuation at $f_\\infty$.
- [x] **Figure 14.8** (`assets/Figure-14.8.png`) — Composite filter cascade combining a constant-$k$ prototype section, an $m$-derived sharp-cutoff section, and terminating $m = 0.6$ half-sections.
- [x] **Figure 14.9** (`assets/Figure-14.9.png`) — Constant-resistance bridged-T and lattice attenuation/phase equalizer networks with $Z_1 Z_2 = R_0^2$.
- [x] **Figure 14.10** (`assets/Figure-14.10.png`) — Frequency transformation mappings converting a normalized low-pass prototype ($\\omega_c = 1$) into high-pass, band-pass, and band-stop filters.
- [x] **Figure 14.11** (`assets/Figure-14.11.png`) — Frequency variation of characteristic impedance $Z_0(\\omega)$ (real vs. imaginary) and propagation constants $\\alpha(\\omega), \\beta(\\omega)$ across passband and stopband.
- [x] **Figure 14.12** (`assets/Figure-14.12.png`) — Stepped and switched variable attenuator ladder allowing discrete dB attenuation selection while preserving constant characteristic impedance $R_0$.
- [x] **Figure 14.13** (`assets/Figure-14.13.png`) — Comparison of Butterworth (maximally flat), Chebyshev (equiripple passband), Elliptic (equiripple passband and stopband), and Bessel (flat group delay) filter responses.

## [15. Network Synthesis](./15-Network-Synthesis.md) (10 figures)

- [x] **Figure 15.1** (`assets/Figure-15.1.png`) — Four canonical lossless $LC$ synthesis topologies for the same driving-point impedance $Z_{LC}(s)$: (a) Foster I (series tanks), (b) Foster II (parallel series-branches), (c) Cauer I (low-pass ladder), and (d) Cauer II (high-pass ladder).
- [x] **Figure 15.2** (`assets/Figure-15.2.png`) — Four canonical $RC$ impedance synthesis networks for $Z_{RC}(s)$: (a) Foster I, (b) Foster II, (c) Cauer I ($R$-series / $C$-shunt ladder), and (d) Cauer II ($C$-series / $R$-shunt ladder).
- [x] **Figure 15.3** (`assets/Figure-15.3.png`) — Inductorless active $RC$ synthesis building blocks: (a) Antoniou two-op-amp gyrator simulating a grounded inductor $L_{\text{eq}} = \frac{R_1 R_3 R_4}{R_2} C$, and (b) Sallen-Key second-order low-pass active filter topology.
- [x] **Figure 15.4** (`assets/Figure-15.4.png`) — $RL$ impedance / $RC$ admittance synthesis networks in Foster I, Foster II, Cauer I, and Cauer II canonical ladder forms.
- [x] **Figure 15.5** (`assets/Figure-15.5.png`) — Brune synthesis cycle extracting a series inductance, perfectly coupled transformer, and shunt capacitance from a minimum PR function, alongside Bott-Duffin transformerless synthesis.
- [x] **Figure 15.6** (`assets/Figure-15.6.png`) — Zero-producing ladder sections (parallel $L\\text{-}C$ tank in series arm and series $L\\text{-}C$ trap in shunt arm) realizing finite transmission zeros.
- [x] **Figure 15.7** (`assets/Figure-15.7.png`) — Pole-zero interlacing patterns and reactance/impedance curves for $LC$ ($j\\omega$-axis poles/zeros) versus $RC$ and $RL$ (negative real $\\sigma$-axis poles/zeros) driving-point functions.
- [x] **Figure 15.8** (`assets/Figure-15.8.png`) — Duality between $RL$ impedance ($Z_{RL}$) and $RC$ admittance ($Y_{RC}$) synthesis in Foster and Cauer canonical structures.
- [x] **Figure 15.9** (`assets/Figure-15.9.png`) — Doubly terminated lossless $LC$ ladder network ($R_s$–$LC$ ladder–$R_L$) realizing Butterworth or Chebyshev low-pass transfer functions.
- [x] **Figure 15.10** (`assets/Figure-15.10.png`) — Hurwitz polynomial $s$-plane root distribution showing strict LHP roots versus simple $j\\omega$-axis roots tested via continued-fraction quotient positivity.
