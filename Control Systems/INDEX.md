# EC Concepts

## Control Systems

### [[01-Introduction-to-Control-Systems|Chapter 1: Introduction to Control Systems]]

- [[01-Introduction-to-Control-Systems#1.1 Fundamental Concepts and Motivation|1.1 Fundamental Concepts and Motivation]]
  - 1.1.1 Definition of a system, plant, process, and control system
  - 1.1.2 Input (reference/command), output (controlled variable), disturbance, and error
  - 1.1.3 Everyday physical examples of automatic control
  - 1.1.4 Historical evolution from classical to modern control theory
- [[01-Introduction-to-Control-Systems#1.2 Open-Loop and Closed-Loop Control Systems|1.2 Open-Loop and Closed-Loop Control Systems]]
  - 1.2.1 Open-loop control architecture, advantages, and limitations
  - 1.2.2 Closed-loop (feedback) control architecture and core components
  - 1.2.3 Positive feedback vs. negative feedback
  - 1.2.4 Detailed comparison of open-loop and closed-loop systems
- [[01-Introduction-to-Control-Systems#1.3 Effects of Feedback|1.3 Effects of Feedback]]
  - 1.3.1 Effect of feedback on overall system gain
  - 1.3.2 Sensitivity of closed-loop transfer function to forward-path and feedback-path parameter variations
  - 1.3.3 Effect of feedback on external disturbances and sensor noise
  - 1.3.4 Effect of feedback on transient response, time constant, and bandwidth
  - 1.3.5 Effect of feedback on stability and nonlinearity
- [[01-Introduction-to-Control-Systems#1.4 Classification of Control Systems|1.4 Classification of Control Systems]]
  - 1.4.1 Linear vs. nonlinear systems and principle of superposition
  - 1.4.2 Time-invariant vs. time-varying systems
  - 1.4.3 Continuous-time vs. discrete-time (sampled-data) systems
  - 1.4.4 SISO vs. MIMO systems
  - 1.4.5 Deterministic vs. stochastic, causal vs. non-causal, lumped vs. distributed systems
  - 1.4.6 Regulators vs. servomechanisms (tracking systems)
- [[01-Introduction-to-Control-Systems#1.5 Control System Design Objectives and Performance Trade-Offs|1.5 Control System Design Objectives and Performance Trade-Offs]]
  - 1.5.1 Transient response, steady-state accuracy, and stability
  - 1.5.2 Robustness, actuator saturation, and sensor noise trade-offs

### [[02-Mathematical-Modeling-of-Physical-Systems|Chapter 2: Mathematical Modeling of Physical Systems]]

- [[02-Mathematical-Modeling-of-Physical-Systems#2.1 Transfer Function Representation|2.1 Transfer Function Representation]]
  - 2.1.1 Differential equation formulation of LTI physical systems
  - 2.1.2 Definition and derivation of transfer function via Laplace transform
  - 2.1.3 Impulse response and convolution integral relation to transfer function
  - 2.1.4 Poles, zeros, characteristic equation, and order of a system
  - 2.1.5 Properties and limitations of transfer function representation
- [[02-Mathematical-Modeling-of-Physical-Systems#2.2 Mechanical Systems|2.2 Mechanical Systems]]
  - 2.2.1 Translational mechanical elements: mass, spring, viscous damper
  - 2.2.2 D'Alembert's principle and free-body equations for translational systems
  - 2.2.3 Rotational mechanical elements: moment of inertia, torsional spring, torsional damper
  - 2.2.4 Torque-balance equations for rotational systems
  - 2.2.5 Gear trains, lever arms, and reflected inertia and damping
- [[02-Mathematical-Modeling-of-Physical-Systems#2.3 Electrical Systems and Electromechanical Analogies|2.3 Electrical Systems and Electromechanical Analogies]]
  - 2.3.1 Transfer functions of passive RLC networks and active op-amp networks
  - 2.3.2 Force-voltage (loop/mesh) analogy
  - 2.3.3 Force-current (nodal) analogy
  - 2.3.4 Torque-voltage and torque-current analogies for rotational systems
  - 2.3.5 Constructing analogous circuits systematically from mechanical schematics
- [[02-Mathematical-Modeling-of-Physical-Systems#2.4 Electromechanical Control Components|2.4 Electromechanical Control Components]]
  - 2.4.1 Armature-controlled DC servomotor: circuit, torque, back-EMF, and transfer function
  - 2.4.2 Field-controlled DC servomotor: model, transfer function, and comparison with armature control
  - 2.4.3 Two-phase AC servomotor: torque-speed characteristics and linearized transfer function
  - 2.4.4 Tachogenerators (rate feedback sensors)
  - 2.4.5 Potentiometers as linear and rotary position error detectors
  - 2.4.6 Synchros (transmitter and control transformer) as angular error detectors
  - 2.4.7 Stepper motors and servo amplifiers overview
- [[02-Mathematical-Modeling-of-Physical-Systems#2.5 Fluid, Thermal, and Nonlinear System Linearization|2.5 Fluid, Thermal, and Nonlinear System Linearization]]
  - 2.5.1 Liquid-level (hydraulic) and thermal RC-analog system models
  - 2.5.2 Nonlinearity in real physical systems and operating (equilibrium) points
  - 2.5.3 Taylor series expansion and small-signal linearization for single- and multi-variable functions

### [[03-Block-Diagram-Reduction-and-Signal-Flow-Graphs|Chapter 3: Block Diagram Reduction and Signal Flow Graphs]]

- [[03-Block-Diagram-Reduction-and-Signal-Flow-Graphs#3.1 Block Diagram Fundamentals|3.1 Block Diagram Fundamentals]]
  - 3.1.1 Functional blocks, summing points, and take-off (branch) points
  - 3.1.2 Canonical form of a closed-loop feedback control system
  - 3.1.3 Closed-loop transfer function, error ratio, and primary feedback ratio
  - 3.1.4 Loading effects and conditions for non-interacting cascaded blocks
- [[03-Block-Diagram-Reduction-and-Signal-Flow-Graphs#3.2 Block Diagram Algebra and Reduction Rules|3.2 Block Diagram Algebra and Reduction Rules]]
  - 3.2.1 Cascaded (series) and parallel block combinations
  - 3.2.2 Eliminating a feedback loop (negative and positive feedback)
  - 3.2.3 Moving a summing point ahead of and behind a block
  - 3.2.4 Moving a take-off point ahead of and behind a block
  - 3.2.5 Splitting, combining, and interchanging summing points
  - 3.2.6 Systematic procedure for multi-loop block diagram reduction
  - 3.2.7 Superposition for multiple-input systems (reference and disturbance inputs)
- [[03-Block-Diagram-Reduction-and-Signal-Flow-Graphs#3.3 Signal Flow Graphs (SFG)|3.3 Signal Flow Graphs (SFG)]]
  - 3.3.1 Signal flow graph definition and relation to linear algebraic equations
  - 3.3.2 SFG terminology: input (source) node, output (sink) node, mixed node, branch transmittance
  - 3.3.3 Forward path, path gain, feedback loop, self-loop, and loop gain
  - 3.3.4 Non-touching loops and $m$-th order non-touching loop combinations
  - 3.3.5 Properties of signal flow graphs and equivalent branch transformations
- [[03-Block-Diagram-Reduction-and-Signal-Flow-Graphs#3.4 Mason's Gain Formula|3.4 Mason's Gain Formula]]
  - 3.4.1 Statement and structural meaning of Mason's gain formula
  - 3.4.2 Graph determinant ($\Delta$) and forward-path cofactors ($\Delta_k$)
  - 3.4.3 Handling self-loops and multi-input / multi-output SFGs
  - 3.4.4 Direct conversion from block diagrams and differential equations to SFGs
  - 3.4.5 Comparison of block diagram reduction vs. signal flow graph methods

### [[04-Time-Domain-Analysis-of-Control-Systems|Chapter 4: Time-Domain Analysis of Control Systems]]

- [[04-Time-Domain-Analysis-of-Control-Systems#4.1 Standard Test Signals and Response Decomposition|4.1 Standard Test Signals and Response Decomposition]]
  - 4.1.1 Unit impulse, unit step, unit ramp, and unit parabolic inputs
  - 4.1.2 Physical rationale for choosing test signals
  - 4.1.3 Transient response vs. steady-state response
  - 4.1.4 Natural response vs. forced response and pole-location intuition
- [[04-Time-Domain-Analysis-of-Control-Systems#4.2 Time Response of First-Order Systems|4.2 Time Response of First-Order Systems]]
  - 4.2.1 Standard first-order transfer function and time constant ($\tau$)
  - 4.2.2 Unit impulse response of a first-order system
  - 4.2.3 Unit step response: initial slope, $63.2\%$ point, and settling behavior
  - 4.2.4 Unit ramp response and steady-state tracking lag
  - 4.2.5 Relationship between impulse, step, and ramp responses of LTI systems
- [[04-Time-Domain-Analysis-of-Control-Systems#4.3 Time Response of Second-Order Systems|4.3 Time Response of Second-Order Systems]]
  - 4.3.1 Standard prototype second-order transfer function ($\omega_n$ and $\zeta$)
  - 4.3.2 Physical meaning of damping ratio ($\zeta$) and natural frequency ($\omega_n$)
  - 4.3.3 Classification of pole locations and step responses: undamped ($\zeta = 0$), underdamped ($0 < \zeta < 1$), critically damped ($\zeta = 1$), overdamped ($\zeta > 1$), and negatively damped ($\zeta < 0$)
  - 4.3.4 Complete derivation of underdamped unit step response and damped frequency ($\omega_d$)
  - 4.3.5 Unit impulse response of an underdamped second-order system
  - 4.3.6 Constant-$\sigma$, constant-$\omega_d$, constant-$\omega_n$, and constant-$\zeta$ loci in the $s$-plane
- [[04-Time-Domain-Analysis-of-Control-Systems#4.4 Transient Response Specifications|4.4 Transient Response Specifications]]
  - 4.4.1 Delay time ($t_d$)
  - 4.4.2 Rise time ($t_r$): derivation for underdamped ($0\text{–}100\%$) vs. overdamped ($10\text{–}90\%$) systems
  - 4.4.3 Peak time ($t_p$) and derivation from first derivative
  - 4.4.4 Maximum percent overshoot ($\%M_p$) and exact dependence on $\zeta$
  - 4.4.5 Settling time ($t_s$): envelope derivation for $2\%$ and $5\%$ tolerance bands
  - 4.4.6 Relationship between pole coordinates ($\sigma, \omega_d, \theta$) and transient specs
- [[04-Time-Domain-Analysis-of-Control-Systems#4.5 Higher-Order Systems and Effect of Additional Poles and Zeros|4.5 Higher-Order Systems and Effect of Additional Poles and Zeros]]
  - 4.5.1 Partial-fraction expansion of higher-order step response
  - 4.5.2 Dominant closed-loop pole approximation and validity criteria
  - 4.5.3 Effect of adding a closed-loop pole (sluggishness, reduced overshoot)
  - 4.5.4 Effect of adding a left-half-plane closed-loop zero (faster rise, increased overshoot)
  - 4.5.5 Effect of adding a right-half-plane (non-minimum-phase) zero (initial undershoot / inverse response)
- [[04-Time-Domain-Analysis-of-Control-Systems#4.6 Basic Feedback Modifications for Improved Transient Performance|4.6 Basic Feedback Modifications for Improved Transient Performance]]
  - 4.6.1 Derivative output (tachometer) feedback and damping enhancement
  - 4.6.2 Proportional-plus-derivative (PD) error control and zero insertion

### [[05-Steady-State-Error-and-Static-Error-Constants|Chapter 5: Steady-State Error and Static Error Constants]]

- [[05-Steady-State-Error-and-Static-Error-Constants#5.1 Concept and Formulation of Steady-State Error|5.1 Concept and Formulation of Steady-State Error]]
  - 5.1.1 Definition of actuating error $E(s)$ in unity-feedback systems
  - 5.1.2 Application and strict validity conditions of the Final Value Theorem
  - 5.1.3 Dependence of steady-state error on input polynomial degree and open-loop integrators
- [[05-Steady-State-Error-and-Static-Error-Constants#5.2 System Type and Static Error Constants|5.2 System Type and Static Error Constants]]
  - 5.2.1 Definition of System Type ($N = 0, 1, 2, \dots$) from open-loop poles at origin
  - 5.2.2 Static position error constant ($K_p$) and step steady-state error
  - 5.2.3 Static velocity error constant ($K_v$) and ramp steady-state error
  - 5.2.4 Static acceleration error constant ($K_a$) and parabolic steady-state error
  - 5.2.5 Complete steady-state error summary table across system types and test inputs
  - 5.2.6 Trade-off between raising system type for accuracy vs. degrading stability
- [[05-Steady-State-Error-and-Static-Error-Constants#5.3 Generalized Error Series and Dynamic Error Coefficients|5.3 Generalized Error Series and Dynamic Error Coefficients]]
  - 5.3.1 Limitations of static error constants for arbitrary time-varying inputs
  - 5.3.2 Taylor expansion of $E(s)/R(s)$ and derivation of dynamic error coefficients ($C_0, C_1, C_2, \dots$)
  - 5.3.3 Steady-state error expression for general polynomial inputs
- [[05-Steady-State-Error-and-Static-Error-Constants#5.4 Non-Unity Feedback Systems|5.4 Non-Unity Feedback Systems]]
  - 5.4.1 Actuating signal $E_a(s) = R(s) - H(s)C(s)$ vs. true tracking error $E(s) = R(s) - C(s)$
  - 5.4.2 Equivalent unity-feedback transformation $G_{\text{eq}}(s)$
  - 5.4.3 Effect of non-unit DC gain $H(0) \ne 1$ on steady-state offset
- [[05-Steady-State-Error-and-Static-Error-Constants#5.5 Steady-State Error Due to Disturbances and Performance Indices|5.5 Steady-State Error Due to Disturbances and Performance Indices]]
  - 5.5.1 Disturbance rejection steady-state error as a function of controller gain and integrators ahead of disturbance
  - 5.5.2 Integral performance indices: ISE, IAE, ITAE, and ITSE

### [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion|Chapter 6: Stability Analysis and Routh-Hurwitz Criterion]]

- [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion#6.1 Concept and Definitions of Stability|6.1 Concept and Definitions of Stability]]
  - 6.1.1 Physical intuition of stable, unstable, and marginally stable equilibria
  - 6.1.2 Bounded-Input Bounded-Output (BIBO) stability and absolute integrability of $h(t)$
  - 6.1.3 Asymptotic (zero-input / internal) stability and relation to BIBO stability
  - 6.1.4 Pole-location taxonomy in the $s$-plane: open LHP, simple $j\omega$-axis poles, repeated $j\omega$-axis poles, and RHP poles
  - 6.1.5 Absolute stability vs. relative stability
- [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion#6.2 Necessary Conditions for Stability (Hurwitz Polynomials)|6.2 Necessary Conditions for Stability (Hurwitz Polynomials)]]
  - 6.2.1 Characteristic polynomial $P(s) = a_n s^n + a_{n-1} s^{n-1} + \dots + a_0$
  - 6.2.2 Necessary conditions: all coefficients present and sharing the same sign
  - 6.2.3 Why necessary conditions are sufficient only for order $n \le 2$ (counterexample at $n \ge 3$)
  - 6.2.4 Hurwitz determinant formulation overview
- [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion#6.3 The Routh-Hurwitz Stability Criterion|6.3 The Routh-Hurwitz Stability Criterion]]
  - 6.3.1 Construction of the Routh array from polynomial coefficients
  - 6.3.2 Statement of Routh's criterion: sign changes in the first column equal the number of RHP roots
  - 6.3.3 Row-scaling invariance (multiplying/dividing any row by a positive constant)
- [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion#6.4 Special Cases in the Routh Array|6.4 Special Cases in the Routh Array]]
  - 6.4.1 Special Case 1: Zero in the first column with at least one nonzero element in the same row
  - 6.4.2 Epsilon ($\epsilon \to 0^+$) method and reverse-polynomial ($s \to 1/z$) method
  - 6.4.3 Special Case 2: Entire row of zeros (row of premature termination)
  - 6.4.4 Auxiliary polynomial $A(s)$, even-polynomial root symmetry (imaginary pairs, real opposite pairs, quadrantal symmetry), and derivative replacement
  - 6.4.5 Interpreting total LHP, RHP, and $j\omega$-axis root counts across both above and below the auxiliary row
- [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion#6.5 Applications of Routh-Hurwitz in Control Design|6.5 Applications of Routh-Hurwitz in Control Design]]
  - 6.5.1 Determining the range of loop gain $K$ (or design parameters) for closed-loop stability
  - 6.5.2 Finding marginal gain $K_{\text{cr}}$ and sustained oscillation frequency $\omega_{\text{osc}}$
  - 6.5.3 Relative stability analysis via leftward axis shift ($s = z - \sigma$)

### [[07-Root-Locus-Techniques|Chapter 7: Root Locus Techniques]]

- [[07-Root-Locus-Techniques#7.1 Motivation and Mathematical Foundation|7.1 Motivation and Mathematical Foundation]]
  - 7.1.1 Geometric intuition: tracking closed-loop poles as gain $K$ varies from $0$ to $\infty$
  - 7.1.2 Characteristic equation in Evans form: $1 + K \frac{N(s)}{D(s)} = 0$
  - 7.1.3 Magnitude condition $|K G(s) H(s)| = 1$ and angle condition $\angle G(s) H(s) = \pm (2q + 1)180^\circ$
  - 7.1.4 Graphical interpretation of pole and zero vectors from a test point $s_0$
- [[07-Root-Locus-Techniques#7.2 Complete Rules for Constructing the Root Locus ($K \ge 0$)|7.2 Complete Rules for Constructing the Root Locus ($K \ge 0$)]]
  - 7.2.1 Number of branches ($n$) and symmetry about the real axis
  - 7.2.2 Starting points ($K = 0$ at open-loop poles) and ending points ($K \to \infty$ at finite open-loop zeros and zeros at infinity)
  - 7.2.3 Real-axis root locus segments (odd count of poles + zeros to the right)
  - 7.2.4 Asymptotes of branches going to infinity: number ($n - m$), angles $\theta_a = \frac{(2q+1)180^\circ}{n-m}$, and centroid $\sigma_a$
  - 7.2.5 Breakaway and break-in points: derivation via $\frac{dK}{ds} = 0$ and validation via angle condition
  - 7.2.6 Imaginary-axis ($j\omega$) crossings via Routh-Hurwitz array or $s = j\omega$ substitution
  - 7.2.7 Angles of departure from complex poles and angles of arrival at complex zeros
  - 7.2.8 Exact gain calibration $K$ at any point on the locus using the magnitude condition
  - 7.2.9 Summary checklist of all root locus construction rules
- [[07-Root-Locus-Techniques#7.3 Special Root Locus Geometries and Extensions|7.3 Special Root Locus Geometries and Extensions]]
  - 7.3.1 Complementary (inverse) root locus for negative gain ($K < 0$, angle condition $360^\circ q$)
  - 7.3.2 Circular and elliptical root locus configurations (two poles and one zero)
  - 7.3.3 Root contours for varying a non-gain parameter ($\alpha, \tau, a$) by rewriting into Evans form
  - 7.3.4 Root locus of systems with transport lag ($e^{-sT}$)
- [[07-Root-Locus-Techniques#7.4 Effect of Adding Open-Loop Poles and Zeros|7.4 Effect of Adding Open-Loop Poles and Zeros]]
  - 7.4.1 Effect of adding an open-loop pole (shifts centroid right, reduces stability margin, slows settling)
  - 7.4.2 Effect of adding an open-loop zero (shifts centroid left, increases stability margin, speeds transient response)
  - 7.4.3 Using root locus for transient design ($\zeta$ rays, constant-$\sigma$ lines, and closed-loop pole placement)

### [[08-Frequency-Domain-Analysis-and-Bode-Plots|Chapter 8: Frequency-Domain Analysis and Bode Plots]]

- [[08-Frequency-Domain-Analysis-and-Bode-Plots#8.1 Frequency Response Fundamentals|8.1 Frequency Response Fundamentals]]
  - 8.1.1 Steady-state sinusoidal response theorem for stable LTI systems
  - 8.1.2 Magnitude $|G(j\omega)|$ and phase $\angle G(j\omega)$ as vector products from poles and zeros
  - 8.1.3 Advantages of frequency-domain methods (experimental identification, noise filtering, delay handling)
- [[08-Frequency-Domain-Analysis-and-Bode-Plots#8.2 Closed-Loop Frequency-Domain Specifications and Time-Domain Correlations|8.2 Closed-Loop Frequency-Domain Specifications and Time-Domain Correlations]]
  - 8.2.1 Resonant peak ($M_r$) and resonant frequency ($\omega_r$) derivation for second-order prototype
  - 8.2.2 Condition for resonance ($\zeta < 1/\sqrt{2} \approx 0.707$) and relation between $M_r$ and $\%M_p$
  - 8.2.3 $-3\text{ dB}$ closed-loop bandwidth ($\omega_{\text{BW}}$) and inverse trade-off with rise time and noise
  - 8.2.4 Cutoff rate and high-frequency roll-off
- [[08-Frequency-Domain-Analysis-and-Bode-Plots#8.3 Bode Plot Foundations and Standard Time-Constant Form|8.3 Bode Plot Foundations and Standard Time-Constant Form]]
  - 8.3.1 Decibel magnitude scale ($20\log_{10}|G(j\omega)|$), logarithmic frequency axis, octaves, and decades
  - 8.3.2 Converting $G(s)H(s)$ into Bode time-constant standard form
  - 8.3.3 Superposition of individual factor magnitude and phase curves
- [[08-Frequency-Domain-Analysis-and-Bode-Plots#8.4 Elementary Bode Factors (Asymptotic and Exact Curves)|8.4 Elementary Bode Factors (Asymptotic and Exact Curves)]]
  - 8.4.1 Constant gain factor $K$
  - 8.4.2 Integral ($1/(j\omega)^N$) and derivative ($(j\omega)^N$) factors at the origin
  - 8.4.3 First-order pole $(1 + j\omega T)^{-1}$ and first-order zero $(1 + j\omega T)$: corner frequency, slope $\pm 20\text{ dB/dec}$, maximum $\pm 3\text{ dB}$ error, and phase asymptote ($0.1\omega_c$ to $10\omega_c$)
  - 8.4.4 Quadratic complex-conjugate poles and zeros: resonant peaking vs. $\zeta$ and sharp phase transition
  - 8.4.5 Transport lag (pure dead time) $e^{-j\omega T}$: flat $0\text{ dB}$ magnitude and linear phase lag $-\omega T$
- [[08-Frequency-Domain-Analysis-and-Bode-Plots#8.5 System Classification and Analysis from Bode Plots|8.5 System Classification and Analysis from Bode Plots]]
  - 8.5.1 Minimum-phase, non-minimum-phase (RHP zeros/poles or delay), and all-pass transfer functions
  - 8.5.2 Bode's gain-phase relationship for minimum-phase systems
  - 8.5.3 Determining system type and static error constants ($K_p, K_v, K_a$) directly from low-frequency asymptotes
  - 8.5.4 Reading gain crossover frequency ($\omega_{gc}$), phase crossover frequency ($\omega_{pc}$), Gain Margin (GM), and Phase Margin (PM) from Bode plots
  - 8.5.5 Inferring transfer functions from experimental Bode magnitude plots

### [[09-Polar-Plots-and-Nyquist-Stability-Criterion|Chapter 9: Polar Plots and Nyquist Stability Criterion]]

- [[09-Polar-Plots-and-Nyquist-Stability-Criterion#9.1 Polar Plots (Frequency-Response Locus)|9.1 Polar Plots (Frequency-Response Locus)]]
  - 9.1.1 Construction of polar plots $G(j\omega)$ in the complex plane as $\omega: 0^+ \to \infty$
  - 9.1.2 Start point ($\omega \to 0^+$) governed by System Type and end point ($\omega \to \infty$) governed by relative degree $(n - m)$
  - 9.1.3 Polar plot archetypes for Type 0, Type 1, Type 2, and Type 3 systems
  - 9.1.4 Real-axis and imaginary-axis crossings and effect of adding poles, zeros, and transport lag
  - 9.1.5 Inverse polar plot ($1/G(j\omega)$) overview
- [[09-Polar-Plots-and-Nyquist-Stability-Criterion#9.2 Complex-Variable Foundations for Nyquist Theory|9.2 Complex-Variable Foundations for Nyquist Theory]]
  - 9.2.1 Conformal mapping from the $s$-plane to the $F(s) = 1 + G(s)H(s)$ plane
  - 9.2.2 Cauchy's Principle of Argument: encirclements of the origin ($N = P - Z$)
  - 9.2.3 Shifting the critical point from the origin of $1 + G(s)H(s)$ to $-1 + j0$ of $G(s)H(s)$
- [[09-Polar-Plots-and-Nyquist-Stability-Criterion#9.3 The Nyquist Stability Criterion|9.3 The Nyquist Stability Criterion]]
  - 9.3.1 Construction of the standard clockwise Nyquist contour enclosing the entire open RHP
  - 9.3.2 Indenting the Nyquist contour around poles on the $j\omega$-axis and at the origin (infinitesimal semicircle mapping to infinite arc)
  - 9.3.3 Mapping each segment of the Nyquist contour: $+j\omega$ axis, infinite semicircle, $-j\omega$ mirror image, and indentations
  - 9.3.4 Exact stability criterion $N = P - Z$ (where $N$ = CCW encirclements of $-1 + j0$, or $-N_{\text{CW}}$, $P$ = RHP open-loop poles, $Z$ = RHP closed-loop poles)
  - 9.3.5 Special case for open-loop stable systems ($P = 0$) vs. open-loop unstable systems ($P > 0$)
  - 9.3.6 Conditionally stable systems (multiple crossings of the negative real axis)
  - 9.3.7 Nyquist stability of systems with pure time delay ($e^{-sT}$)
- [[09-Polar-Plots-and-Nyquist-Stability-Criterion#9.4 Relative Stability Margins and Closed-Loop Frequency Charts|9.4 Relative Stability Margins and Closed-Loop Frequency Charts]]
  - 9.4.1 Geometric interpretation of Gain Margin (GM) and Phase Margin (PM) on the Nyquist plot
  - 9.4.2 Analytical correlation between Phase Margin and damping ratio ($\text{PM} \approx 100\zeta$ for $\zeta \le 0.6$)
  - 9.4.3 Constant-magnitude ($M$) circles and constant-phase ($N$) circles in the $G(j\omega)$ plane
  - 9.4.4 Nichols chart (log-magnitude vs. phase) and closed-loop frequency response extraction

### [[10-Compensators-and-Controller-Design|Chapter 10: Compensators and Controller Design]]

- [[10-Compensators-and-Controller-Design#10.1 Fundamentals of Compensation|10.1 Fundamentals of Compensation]]
  - 10.1.1 Why simple gain adjustment cannot simultaneously meet transient, steady-state, and stability specs
  - 10.1.2 Compensation configurations: cascade (series), feedback (parallel), and feedforward compensation
  - 10.1.3 Trade-off between speed/bandwidth, steady-state error, and high-frequency noise amplification
- [[10-Compensators-and-Controller-Design#10.2 Phase-Lead Compensator|10.2 Phase-Lead Compensator]]
  - 10.2.1 Passive RC network and active op-amp realization
  - 10.2.2 Transfer function $G_c(s) = \alpha \frac{1 + s\tau}{1 + s\alpha\tau}$ ($0 < \alpha < 1$) and pole-zero geometry
  - 10.2.3 Derivation of maximum phase lead $\phi_m = \arcsin\left(\frac{1-\alpha}{1+\alpha}\right)$ and frequency $\omega_m = \frac{1}{\tau\sqrt{\alpha}}$
  - 10.2.4 Bode magnitude/phase characteristics and high-frequency gain boost
  - 10.2.5 Root-locus and frequency-domain design procedure, advantages, and noise limitations
- [[10-Compensators-and-Controller-Design#10.3 Phase-Lag Compensator|10.3 Phase-Lag Compensator]]
  - 10.3.1 Passive RC network and active op-amp realization
  - 10.3.2 Transfer function $G_c(s) = \frac{1 + s\tau}{1 + s\beta\tau}$ ($\beta > 1$) and pole-zero placement near origin
  - 10.3.3 Attenuation at high frequency ($-20\log_{10}\beta$) while preserving low-frequency gain
  - 10.3.4 Root-locus and Bode design procedure, improved steady-state accuracy, and bandwidth reduction
- [[10-Compensators-and-Controller-Design#10.4 Phase Lag-Lead Compensator|10.4 Phase Lag-Lead Compensator]]
  - 10.4.1 Circuit realization and transfer function combining lag and lead sections
  - 10.4.2 Simultaneous improvement of steady-state accuracy and transient speed/phase margin
  - 10.4.3 Summary comparison table of Lead, Lag, and Lag-Lead compensators
- [[10-Compensators-and-Controller-Design#10.5 Industrial Controllers (P, PI, PD, and PID)|10.5 Industrial Controllers (P, PI, PD, and PID)]]
  - 10.5.1 Proportional (P) control: gain, offset, and stability limits
  - 10.5.2 Integral (I) and Proportional-Integral (PI) control: zero steady-state step error vs. phase lag
  - 10.5.3 Derivative (D) and Proportional-Derivative (PD) control: anticipatory damping vs. high-frequency noise
  - 10.5.4 Proportional-Integral-Derivative (PID) control law in ideal and practical filtered form
  - 10.5.5 Practical PID issues: integrator windup (anti-windup) and derivative kick
  - 10.5.6 Ziegler-Nichols tuning principles: open-loop reaction-curve method and closed-loop ultimate-gain method

### [[11-State-Space-Modeling-and-Canonical-Realizations|Chapter 11: State-Space Modeling and Canonical Realizations]]

- [[11-State-Space-Modeling-and-Canonical-Realizations#11.1 Introduction to Modern State-Space Representation|11.1 Introduction to Modern State-Space Representation]]
  - 11.1.1 Limitations of classical transfer functions (SISO, zero initial conditions, hidden internal modes)
  - 11.1.2 Definitions of state, state variables, state vector, and state space
  - 11.1.3 General LTI state equation $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$ and output equation $\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{u}$
  - 11.1.4 Physical state-variable selection from independent energy-storage elements ($v_C, i_L, x, \dot{x}$)
- [[11-State-Space-Modeling-and-Canonical-Realizations#11.2 State-Space Modeling of Physical Systems|11.2 State-Space Modeling of Physical Systems]]
  - 11.2.1 Systematic state-space formulation for electrical networks
  - 11.2.2 Systematic state-space formulation for translational and rotational mechanical systems
  - 11.2.3 State-space representation of electromechanical systems (DC motor)
- [[11-State-Space-Modeling-and-Canonical-Realizations#11.3 Transfer Function and State-Space Conversions|11.3 Transfer Function and State-Space Conversions]]
  - 11.3.1 Deriving transfer function matrix $\mathbf{G}(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}$ from state space
  - 11.3.2 Characteristic polynomial $\det(s\mathbf{I} - \mathbf{A}) = 0$ and eigenvalues of $\mathbf{A}$ as system poles
  - 11.3.3 Non-uniqueness of state-space realizations for a given transfer function
- [[11-State-Space-Modeling-and-Canonical-Realizations#11.4 Canonical Realizations from Transfer Functions|11.4 Canonical Realizations from Transfer Functions]]
  - 11.4.1 Controllable Canonical Form (Phase-Variable Form) with and without numerator zeros
  - 11.4.2 Observable Canonical Form (Dual Phase-Variable Form)
  - 11.4.3 Diagonal (Parallel / Modal) Canonical Form for distinct poles
  - 11.4.4 Jordan Canonical Form for repeated poles
  - 11.4.5 Cascade (series) decomposition and state-diagram (integrator-SFG) realization
- [[11-State-Space-Modeling-and-Canonical-Realizations#11.5 Similarity Transformations|11.5 Similarity Transformations]]
  - 11.5.1 Linear state transformation $\mathbf{x} = \mathbf{P}\mathbf{z}$ and transformed matrices $(\bar{\mathbf{A}}, \bar{\mathbf{B}}, \bar{\mathbf{C}}, \bar{\mathbf{D}})$
  - 11.5.2 Invariance of eigenvalues, trace, determinant, characteristic polynomial, and transfer function
  - 11.5.3 Diagonalization via modal eigenvector matrix and decoupling of system modes

### [[12-State-Space-Analysis-Solution-Controllability-and-Observability|Chapter 12: State-Space Analysis: Solution, Controllability, and Observability]]

- [[12-State-Space-Analysis-Solution-Controllability-and-Observability#12.1 Solution of LTI State Equations|12.1 Solution of LTI State Equations]]
  - 12.1.1 Homogeneous (zero-input) state equation and matrix exponential $e^{\mathbf{A}t}$
  - 12.1.2 Non-homogeneous (forced) state equation: zero-input response + zero-state convolution integral
  - 12.1.3 Complete output response $\mathbf{y}(t)$ in time and Laplace domains
- [[12-State-Space-Analysis-Solution-Controllability-and-Observability#12.2 The State Transition Matrix (STM)|12.2 The State Transition Matrix (STM)]]
  - 12.2.1 Definition $\mathbf{\Phi}(t) = e^{\mathbf{A}t}$ and physical meaning of state propagation
  - 12.2.2 Fundamental properties of $\mathbf{\Phi}(t)$: identity at $t=0$, inverse, semigroup/composition, derivative
  - 12.2.3 Method 1: Laplace transform method $\mathbf{\Phi}(t) = \mathcal{L}^{-1}\{(s\mathbf{I}-\mathbf{A})^{-1}\}$
  - 12.2.4 Method 2: Cayley-Hamilton theorem method
  - 12.2.5 Method 3: Diagonalization (modal) and Jordan-block method
  - 12.2.6 Method 4: Sylvester's interpolation formula
  - 12.2.7 Internal (Lyapunov/eigenvalue) stability vs. BIBO stability in state space
- [[12-State-Space-Analysis-Solution-Controllability-and-Observability#12.3 Controllability|12.3 Controllability]]
  - 12.3.1 Physical definition and geometric intuition of complete state controllability
  - 12.3.2 Kalman's controllability matrix $\mathbf{Q}_c = [\mathbf{B} \;\; \mathbf{A}\mathbf{B} \;\; \dots \;\; \mathbf{A}^{n-1}\mathbf{B}]$ and rank condition
  - 12.3.3 Gilbert's (modal / diagonal-form) test and Popov-Belevitch-Hautus (PBH) test
  - 12.3.4 Output controllability vs. state controllability
- [[12-State-Space-Analysis-Solution-Controllability-and-Observability#12.4 Observability|12.4 Observability]]
  - 12.4.1 Physical definition and geometric intuition of complete state observability
  - 12.4.2 Kalman's observability matrix $\mathbf{Q}_o$ and rank condition
  - 12.4.3 Gilbert's modal test and PBH observability test
  - 12.4.4 Kalman's Principle of Duality between controllability and observability
- [[12-State-Space-Analysis-Solution-Controllability-and-Observability#12.5 Minimal Realizations and Pole-Zero Cancellation|12.5 Minimal Realizations and Pole-Zero Cancellation]]
  - 12.5.1 Kalman canonical decomposition into four subspaces (controllable/observable quadrants)
  - 12.5.2 Relationship between pole-zero cancellation in $G(s)$ and loss of controllability or observability
  - 12.5.3 Stabilizability and detectability for hidden modes

### [[13-State-Feedback-Design-and-Observers|Chapter 13: State-Feedback Design and Observers]]

- [[13-State-Feedback-Design-and-Observers#13.1 Full-State Feedback Control and Pole Placement|13.1 Full-State Feedback Control and Pole Placement]]
  - 13.1.1 State-feedback control law $\mathbf{u} = -\mathbf{K}\mathbf{x} + r$ and closed-loop matrix $(\mathbf{A} - \mathbf{B}\mathbf{K})$
  - 13.1.2 Necessary and sufficient condition for arbitrary pole placement (complete state controllability)
  - 13.1.3 Method 1: Transformation to Controllable Canonical Form
  - 13.1.4 Method 2: Direct characteristic-polynomial coefficient matching
  - 13.1.5 Method 3: Ackermann's formula derivation and applicability
  - 13.1.6 Steady-state reference tracking: input scaling pre-compensator ($N_{\text{bar}}$) and integral state augmentation
- [[13-State-Feedback-Design-and-Observers#13.2 State Observers (Estimators)|13.2 State Observers (Estimators)]]
  - 13.2.1 Practical need for observers when internal states are unmeasurable
  - 13.2.2 Open-loop estimator limitations vs. closed-loop Luenberger observer
  - 13.2.3 Full-order Luenberger observer dynamics and estimation-error matrix $(\mathbf{A} - \mathbf{L}\mathbf{C})$
  - 13.2.4 Necessary and sufficient condition for arbitrary observer pole placement (complete observability)
  - 13.2.5 Observer gain $\mathbf{L}$ design via duality and Ackermann's observer formula
  - 13.2.6 Practical guideline for placing observer poles faster than controller poles (noise trade-off)
  - 13.2.7 Reduced-order (minimum-order) Luenberger observer concept
- [[13-State-Feedback-Design-and-Observers#13.3 Combined Observer-Controller and the Separation Principle|13.3 Combined Observer-Controller and the Separation Principle]]
  - 13.3.1 Feeding estimated states $\hat{\mathbf{x}}$ into the state-feedback law $\mathbf{u} = -\mathbf{K}\hat{\mathbf{x}}$
  - 13.3.2 Composite $2n$-order closed-loop system matrix in $(\mathbf{x}, \mathbf{e})$ coordinates
  - 13.3.3 Proof of the Separation Principle: independent eigenvalues of $(\mathbf{A}-\mathbf{B}\mathbf{K})$ and $(\mathbf{A}-\mathbf{L}\mathbf{C})$
  - 13.3.4 Equivalent dynamic output-feedback compensator transfer function
  - 13.3.5 Overview of Linear Quadratic Regulator (LQR) optimal state feedback

### [[14-Digital-Control-Systems-and-Nonlinear-Control-Fundamentals|Chapter 14: Digital Control Systems and Nonlinear Control Fundamentals]]

- [[14-Digital-Control-Systems-and-Nonlinear-Control-Fundamentals#14.1 Architecture of Digital (Sampled-Data) Control Systems|14.1 Architecture of Digital (Sampled-Data) Control Systems]]
  - 14.1.1 Block diagram of a computer-controlled feedback loop (ADC, digital controller, DAC/hold, plant)
  - 14.1.2 Ideal impulse sampling and Shannon-Nyquist sampling considerations in control
  - 14.1.3 Zero-Order Hold (ZOH): time-domain staircase reconstruction, transfer function $G_{\text{ZOH}}(s) = \frac{1 - e^{-sT}}{s}$, and phase-lag impact
- [[14-Digital-Control-Systems-and-Nonlinear-Control-Fundamentals#14.2 Pulse Transfer Function and Discrete Closed-Loop Analysis|14.2 Pulse Transfer Function and Discrete Closed-Loop Analysis]]
  - 14.2.1 Pulse transfer function $G(z)$ of a ZOH-cascaded continuous plant: $(1 - z^{-1})\mathcal{Z}\{G(s)/s\}$
  - 14.2.2 Cascaded elements with and without intervening samplers ($G_1(z)G_2(z)$ vs. $\overline{G_1 G_2}(z)$)
  - 14.2.3 Closed-loop pulse transfer function and discrete steady-state error constants ($K_p, K_v, K_a$)
  - 14.2.4 Discrete-time state-space model ($\mathbf{x}[k+1] = \mathbf{G}\mathbf{x}[k] + \mathbf{H}\mathbf{u}[k]$) from continuous state space
- [[14-Digital-Control-Systems-and-Nonlinear-Control-Fundamentals#14.3 Mapping Between $s$-Plane and $z$-Plane and Discrete Stability|14.3 Mapping Between $s$-Plane and $z$-Plane and Discrete Stability]]
  - 14.3.1 Mapping $z = e^{sT}$: primary strip, LHP to unit disk $|z| < 1$, $j\omega$-axis to unit circle
  - 14.3.2 Constant-$\sigma$ circles, constant-$\omega_d$ rays, and constant-$\zeta$ logarithmic spirals in the $z$-plane
  - 14.3.3 Bilinear ($w$-plane / Tustin) transformation and Routh-Hurwitz stability test in $w$-domain
  - 14.3.4 Jury stability criterion: necessary conditions and Jury table construction
- [[14-Digital-Control-Systems-and-Nonlinear-Control-Fundamentals#14.4 Fundamentals of Nonlinear Control Systems|14.4 Fundamentals of Nonlinear Control Systems]]
  - 14.4.1 Distinct phenomena in nonlinear systems: multiple equilibria, limit cycles, jump resonance, subharmonics, and initial-condition-dependent stability
  - 14.4.2 Common physical nonlinearities: saturation, dead-zone, backlash, hysteresis, and ideal/hysteretic relay
  - 14.4.3 Phase-plane intuition: state trajectories, singular points (node, focus, center, saddle), and limit cycles
  - 14.4.4 Describing function method: harmonic-balance principle, $N(X)$, and predicting limit cycles via $-1/N(X)$ intersection with $G(j\omega)$
  - 14.4.5 Lyapunov's Direct (Second) Method: energy-like Lyapunov functions $V(\mathbf{x})$ and stability theorems
