# EC Concepts

## Analog Electronics

### [[01-Diode-Fundamentals-for-Circuit-Analysis|1. Diode Fundamentals for Circuit Analysis]]

- 1.1 PN junction diode I-V characteristic (forward, reverse, breakdown)
- 1.2 Diode equation and ideality factor use
- 1.3 Forward and reverse bias regions
- 1.4 Cut-in (threshold) voltage
- 1.5 Reverse saturation current
- 1.6 Temperature dependence of the diode (voltage drop and leakage)
- 1.7 Static (DC) resistance vs dynamic (AC) resistance
- 1.8 Ideal diode model
- 1.9 Constant-voltage-drop model
- 1.10 Piecewise-linear model
- 1.11 Small-signal (dynamic) resistance model
- 1.12 Method of assumed states for solving diode circuits
- 1.13 Load-line analysis and Q-point
- 1.14 Diodes in series and parallel
- 1.15 Multiple-diode networks (finding which diodes conduct)
- 1.16 Diode logic gates (AND, OR)
- 1.17 Diode capacitances (junction and diffusion)

### [[02-Special-Purpose-Diodes|2. Special-Purpose Diodes]]

- 2.1 Schottky diode (metal-semiconductor junction): low forward drop, fast switching
- 2.2 LED: operation, forward voltage, current-limiting resistor
- 2.3 Photodiode: photoconductive and photovoltaic modes
- 2.4 Solar cell
- 2.5 Varactor diode (voltage-variable capacitance)
- 2.6 Tunnel diode (negative resistance)
- 2.7 PIN diode
- 2.8 Comparison of diode types and typical forward drops
- 2.9 Selection of a diode by application

### [[03-Rectifiers|3. Rectifiers]]

- 3.1 Half-wave rectifier
- 3.2 Full-wave center-tap rectifier
- 3.3 Full-wave bridge rectifier
- 3.4 Average (DC) value of output
- 3.5 RMS value of output
- 3.6 Form factor
- 3.7 Ripple factor
- 3.8 Rectification efficiency
- 3.9 Peak inverse voltage (PIV)
- 3.10 Transformer utilization factor
- 3.11 Effect of diode forward drop on rectifier output
- 3.12 Effect of transformer and diode resistance on rectifier output
- 3.13 Rectifier with resistive load
- 3.14 Rectifier with inductive load
- 3.15 Comparison of the three rectifier types

### [[04-Rectifier-Filters|4. Rectifier Filters]]

- 4.1 Capacitor filter
- 4.2 Ripple voltage in a capacitor filter
- 4.3 Conduction angle
- 4.4 Peak (surge) diode current
- 4.5 Effect of load current and capacitance on ripple
- 4.6 Half-wave vs full-wave ripple comparison
- 4.7 Inductor filter
- 4.8 LC filter
- 4.9 RC filter ($\pi$ filter)
- 4.10 Voltage doubler (half-wave, full-wave)
- 4.11 Voltage tripler and multiplier circuits

### [[05-Clipper-Circuits|5. Clipper Circuits]]

- 5.1 Series positive and negative clippers
- 5.2 Shunt positive and negative clippers
- 5.3 Biased clippers (positive, negative, combinational)
- 5.4 Double-ended (two-level) clippers
- 5.5 Clippers with Zener diodes
- 5.6 Clippers with two or more diodes
- 5.7 Effect of diode forward drop on clipping levels
- 5.8 Transfer characteristic ($V_{\text{out}}$ vs $V_{\text{in}}$) method
- 5.9 Output waveform sketching
- 5.10 Clipper with non-sinusoidal inputs (square, triangular)

### [[06-Clamper-Circuits|6. Clamper Circuits]]

- 6.1 Positive clampers
- 6.2 Negative clampers
- 6.3 Biased clampers
- 6.4 Role of the RC time constant
- 6.5 Capacitor charging and discharging behavior in clampers
- 6.6 Effect of diode forward drop on the clamped level
- 6.7 Clampers with Zener diodes
- 6.8 Clamper with non-sinusoidal inputs
- 6.9 Output waveform sketching
- 6.10 Clipper vs clamper comparison

### [[07-Zener-Diode-Circuits|7. Zener Diode Circuits]]

- 7.1 Zener breakdown vs avalanche breakdown
- 7.2 Zener I-V characteristic
- 7.3 Zener voltage regulator
- 7.4 Line regulation
- 7.5 Load regulation
- 7.6 Minimum and maximum Zener current limits
- 7.7 Worst-case design (input and load extremes)
- 7.8 Power dissipation in the Zener
- 7.9 Zener temperature coefficient
- 7.10 Zener as a reference element
- 7.11 Zener in clipping and protection circuits

### [[08-Diode-Switching-Behavior-and-Applications|8. Diode Switching Behavior and Applications]]

- 8.1 Diode switching transient (turn-on and turn-off)
- 8.2 Reverse recovery time and storage time
- 8.3 Effect of reverse recovery on rectifiers at high frequency
- 8.4 Schottky advantage in switching
- 8.5 Diode as a switch
- 8.6 Diode OR-ing of power sources
- 8.7 Reverse-polarity protection
- 8.8 Freewheeling (flyback) diode across inductive loads
- 8.9 Diode voltage limiter and surge protection
- 8.10 Peak detector (diode and capacitor)
- 8.11 Envelope (AM) detector
- 8.12 Diode as a temperature sensor

### [[09-BJT-Device-Operation-and-Models|9. BJT Device Operation and Models]]

- 9.1 BJT physical structure and NPN/PNP types
- 9.2 BJT modes of operation (cutoff, active, saturation, reverse active)
- 9.3 Current components in a BJT and $\alpha$/$\beta$ relationships
- 9.4 Input and output characteristics (CE, CB, CC configurations)
- 9.5 Early effect and base-width modulation
- 9.6 BJT large-signal models and DC equivalent circuits
- 9.7 BJT small-signal hybrid-$\pi$ and T models
- 9.8 h-parameter model of BJT

### [[10-MOSFET-and-JFET-Device-Operation-and-Models|10. MOSFET and JFET Device Operation and Models]]

- 10.1 MOSFET physical structure (enhancement and depletion types, NMOS/PMOS)
- 10.2 MOSFET regions of operation (cutoff, triode/linear, saturation)
- 10.3 Drain current equations and transconductance parameter
- 10.4 Channel-length modulation and output resistance
- 10.5 Body effect (threshold voltage variation)
- 10.6 MOSFET small-signal models (hybrid-$\pi$ and T models)
- 10.7 JFET structure, pinch-off voltage, and I-V characteristics
- 10.8 Comparison of BJT, MOSFET, and JFET characteristics

### [[11-BJT-DC-Biasing-and-Thermal-Stability|11. BJT DC Biasing and Thermal Stability]]

- 11.1 Need for biasing and operating point (Q-point)
- 11.2 Fixed-bias (base-bias) circuit
- 11.3 Emitter-stabilized bias (emitter-bias) circuit
- 11.4 Voltage-divider bias (self-bias) circuit: exact and approximate analysis
- 11.5 Collector-to-base feedback bias circuit
- 11.6 Collector-emitter feedback bias circuit
- 11.7 DC load line and Q-point selection for maximum symmetric swing
- 11.8 Bias stability definitions: $S(I_{CO})$, $S(V_{BE})$, $S(\beta)$
- 11.9 Stability factor derivation for various bias circuits
- 11.10 Thermal runaway concept and thermal resistance
- 11.11 Condition to prevent thermal runaway
- 11.12 Diode, thermistor, and sensistor bias compensation networks
- 11.13 Comparison of BJT bias topologies

### [[12-MOSFET-and-JFET-DC-Biasing|12. MOSFET and JFET DC Biasing]]

- 12.1 Need for FET biasing and saturation-region requirement
- 12.2 Fixed-bias circuit for JFET/depletion MOSFET
- 12.3 Self-bias circuit for JFET/depletion MOSFET
- 12.4 Voltage-divider bias for JFET and MOSFET
- 12.5 Drain-feedback bias for enhancement MOSFET
- 12.6 Biased with constant-current source
- 12.7 Graphical solution using Shockley's equation / transfer characteristic
- 12.8 Mathematical solution of Q-point
- 12.9 DC load line for FET circuits
- 12.10 Biasing PMOS and PNP transistors

### [[13-BJT-Single-Stage-Amplifiers|13. BJT Single-Stage Amplifiers]]

- 13.1 Amplifier fundamentals: AC equivalent circuit construction
- 13.2 Role of coupling and bypass capacitors
- 13.3 Common Emitter (CE) amplifier with unbypassed emitter resistor
- 13.4 Common Emitter (CE) amplifier with bypassed emitter resistor
- 13.5 Common Collector (CC) amplifier (Emitter Follower)
- 13.6 Common Base (CB) amplifier
- 13.7 Derivation of input resistance $R_{\text{in}}$, output resistance $R_{\text{out}}$, voltage gain $A_v$, and current gain $A_i$ for CE, CC, CB
- 13.8 Loaded voltage gain vs open-circuit voltage gain
- 13.9 AC load line and maximum unclipped output signal swing
- 13.10 Comparison table of CE, CC, and CB characteristics

### [[14-MOSFET-Single-Stage-Amplifiers|14. MOSFET Single-Stage Amplifiers]]

- 14.1 Common Source (CS) amplifier with resistive load
- 14.2 Common Source (CS) amplifier with source degeneration resistor
- 14.3 Common Drain (CD) amplifier (Source Follower)
- 14.4 Common Gate (CG) amplifier
- 14.5 Derivation of $R_{\text{in}}$, $R_{\text{out}}$, $A_v$ for CS, CD, CG configurations
- 14.6 Effect of channel-length modulation $r_o$ on gain
- 14.7 Comparison of CS, CD, CG configurations
- 14.8 Comparison between BJT single-stage and MOSFET single-stage amplifiers

### [[15-Multistage-Amplifiers-and-Coupling-Schemes|15. Multistage Amplifiers and Coupling Schemes]]

- 15.1 Need for multistage amplification
- 15.2 Cascading of amplifier stages
- 15.3 Loading effect between cascaded stages
- 15.4 Overall voltage gain, current gain, input impedance, output impedance
- 15.5 RC-coupled amplifier: circuit, operation, frequency response, advantages, disadvantages
- 15.6 Transformer-coupled amplifier: circuit, impedance matching, efficiency, frequency response
- 15.7 Direct-coupled amplifier: circuit, DC drift problem, application in ICs
- 15.8 Cascode configuration (CE-CB / CS-CG): high bandwidth, reduced Miller effect, high $R_{\text{out}}$
- 15.9 Darlington pair (CC-CC): extremely high current gain and input resistance, $V_{BE}$ penalty
- 15.10 Sziklai pair (compound PNP-NPN transistor)
- 15.11 Comparison of coupling methods

### [[16-Amplifier-Frequency-Response|16. Amplifier Frequency Response]]

- 16.1 General frequency response curve (Bode plot) of an AC amplifier
- 16.2 Low cutoff frequency $f_L$, high cutoff frequency $f_H$, and bandwidth $\text{BW} = f_H - f_L$
- 16.3 Gain-bandwidth product (GBW)
- 16.4 Decibel scale for gain (dB voltage gain and dB power gain)
- 16.5 Low-frequency response: effect of coupling capacitors ($C_{C1}$, $C_{C2}$) and bypass capacitor ($C_E$ / $C_S$)
- 16.6 Dominant low-frequency pole determination
- 16.7 High-frequency response: internal transistor parasitic capacitances ($C_{be}$, $C_{bc}$ for BJT; $C_{gs}$, $C_{gd}$ for MOSFET) and stray wiring capacitance
- 16.8 Miller's Theorem and Miller multiplication of feedback capacitance
- 16.9 High-frequency equivalent circuit analysis
- 16.10 Transition frequency $f_T$ (unity-gain bandwidth) of BJT and MOSFET
- 16.11 Multistage frequency response: bandwidth shrinkage in cascaded identical stages

### [[17-Feedback-Amplifiers|17. Feedback Amplifiers]]

- 17.1 Concept of feedback in amplifiers: positive vs negative feedback
- 17.2 General feedback equation: $A_f = \frac{A}{1 + A\beta}$
- 17.3 Desensitivity factor $(1 + A\beta)$ and loop gain
- 17.4 Advantages of negative feedback: gain stabilization, bandwidth extension, distortion reduction, noise reduction, control of $R_{\text{in}}$ and $R_{\text{out}}$
- 17.5 Gain-bandwidth trade-off with negative feedback
- 17.6 Four basic feedback topologies: Voltage-series (series-shunt), Voltage-shunt (shunt-shunt), Current-series (series-series), Current-shunt (shunt-series)
- 17.7 Effect of each feedback topology on input and output resistances
- 17.8 Analysis of practical discrete feedback amplifier circuits
- 17.9 Nyquist stability criterion and Bode plots for feedback amplifiers
- 17.10 Phase margin and gain margin definitions and design for stability

### [[18-Power-Amplifiers-Large-Signal-Amplifiers|18. Power Amplifiers (Large-Signal Amplifiers)]]

- 18.1 Small-signal vs large-signal amplifier differences
- 18.2 Classification of power amplifiers by conduction angle: Class A ($360^\circ$), Class B ($180^\circ$), Class AB ($180^\circ$–$360^\circ$), Class C ($<180^\circ$), Class D (switching)
- 18.3 Class A series-fed amplifier: circuit, power dissipation, maximum theoretical efficiency (25%)
- 18.4 Class A transformer-coupled amplifier: maximum theoretical efficiency (50%)
- 18.5 Class B push-pull amplifier: transformer-coupled and complementary-symmetry configurations
- 18.6 Crossover distortion in Class B and its elimination in Class AB
- 18.7 Efficiency and power dissipation calculations for Class B/AB (maximum theoretical efficiency 78.5%)
- 18.8 Class C tuned amplifier: operation, resonant load, high efficiency ($>80\%$)
- 18.9 Class D switching amplifier basic concept
- 18.10 Harmonic distortion (total harmonic distortion THD) and power dissipation in output transistors
- 18.11 Heat sinks, thermal resistance derivation, and transistor power rating

### [[19-Differential-Amplifiers|19. Differential Amplifiers]]

- 19.1 Need for differential amplification and rejection of common-mode noise
- 19.2 Basic BJT differential pair topology
- 19.3 Differential-mode operation and differential voltage gain $A_d$
- 19.4 Common-mode operation and common-mode voltage gain $A_{cm}$
- 19.5 Common-Mode Rejection Ratio (CMRR) definition and dB conversion
- 19.6 Techniques to improve CMRR: constant-current source biasing (tail current)
- 19.7 MOSFET differential pair: DC transfer characteristics, small-signal $A_d$, $A_{cm}$, and CMRR
- 19.8 Differential input impedance and common-mode input impedance
- 19.9 Differential pair with active load (current mirror load) for high gain and single-ended output
- 19.10 Non-ideal characteristics: DC offset voltage, input bias current, input offset current

### [[20-IC-Biasing-Current-Mirrors-and-Active-Loads|20. IC Biasing, Current Mirrors, and Active Loads]]

- 20.1 IC design constraints: preference for transistors over resistors and capacitors
- 20.2 Basic BJT current mirror: operation, current transfer ratio, base-current error
- 20.3 Widlar current source for low reference currents
- 20.4 Wilson current mirror: high output resistance and reduced base-current error
- 20.5 Cascode current mirror
- 20.6 Basic MOSFET current mirror and transfer ratio $W/L$ scaling
- 20.7 MOSFET cascode current mirror and Wilson current mirror
- 20.8 Active loads in IC amplifiers: enhancement load, depletion load, and current-source load
- 20.9 Voltage gain of CS/CE amplifiers with active load: $A_v = -g_m (r_{o1} \parallel r_{o2})$
- 20.10 Constant-current source steering networks in analog ICs

### [[21-Sinusoidal-Oscillators|21. Sinusoidal Oscillators]]

- 21.1 Oscillator principle: positive feedback and conversion of DC to AC
- 21.2 Barkhausen criterion for sustained oscillations: $|A\beta| = 1$ and phase shift $= 0^\circ$ (or $360^\circ$)
- 21.3 Mechanism of oscillation buildup and amplitude stabilization
- 21.4 RC Phase-Shift Oscillator: circuit using BJT/FET/Op-Amp, frequency derivation $f = \frac{1}{2\pi RC\sqrt{6}}$, gain requirement
- 21.5 Wien Bridge Oscillator: circuit, frequency derivation $f = \frac{1}{2\pi RC}$, lead-lag network, gain requirement $A \ge 3$
- 21.6 LC Oscillators: general tank circuit resonant frequency $f = \frac{1}{2\pi\sqrt{LC}}$
- 21.7 Hartley Oscillator: circuit using inductive voltage divider, frequency formula, feedback ratio
- 21.8 Colpitts Oscillator: circuit using capacitive voltage divider, frequency formula, feedback ratio
- 21.9 Clapp Oscillator: series-tuned modification for enhanced frequency stability
- 21.10 Crystal Oscillator: piezoelectric effect, quartz crystal equivalent circuit, series and parallel resonance frequencies, extremely high Q-factor, frequency stability
- 21.11 Comparison of oscillator topologies (RC vs LC vs Crystal)

### [[22-Tuned-Amplifiers|22. Tuned Amplifiers]]

- 22.1 Need for tuned amplifiers in RF circuits and selectivity requirements
- 22.2 Parallel resonant LC circuit characteristics: resonant frequency, Q-factor, bandwidth, impedance at resonance
- 22.3 Single-tuned amplifier: circuit, equivalent model, frequency response, gain-bandwidth product
- 22.4 Double-tuned amplifier: circuit, critical coupling, loose coupling, over-coupling, gain-bandwidth improvement
- 22.5 Stagger-tuned amplifier: concept, passband flattening, bandwidth extension
- 22.6 Instability in tuned amplifiers due to reverse feedback capacitance ($C_{bc}$ / $C_{gd}$)
- 22.7 Neutralization techniques: Hazeltine neutralization and Rice neutralization
- 22.8 Synchronously tuned cascaded stages

### [[23-Operational-Amplifier-Fundamentals-and-Linear-IC-Applications|23. Operational Amplifier Fundamentals and Linear IC Applications]]

- 23.1 Ideal Op-Amp properties: infinite gain, infinite $R_{\text{in}}$, zero $R_{\text{out}}$, infinite BW, zero offset, infinite CMRR, infinite slew rate
- 23.2 Practical Op-Amp (e.g., LM741) internal block diagram: differential stage, gain stage, level translator, output stage
- 23.3 Concept of Virtual Ground and Virtual Short under negative feedback
- 23.4 Inverting amplifier: derivation of gain $A_v = -\frac{R_f}{R_{\text{in}}}$, input impedance
- 23.5 Non-inverting amplifier: derivation of gain $A_v = 1 + \frac{R_f}{R_1}$, voltage follower (unity-gain buffer)
- 23.6 Summing amplifier (inverting and non-inverting configurations)
- 23.7 Difference amplifier (subtractor) and balanced bridge amplifier
- 23.8 Instrumentation amplifier: three-Op-Amp topology, derivation of gain, high CMRR, high $R_{\text{in}}$, gain control via single resistor
- 23.9 Op-Amp Integrator: ideal circuit, transfer function, practical integrator with parallel resistor, frequency response, drift problem
- 23.10 Op-Amp Differentiator: ideal circuit, transfer function, practical differentiator with series resistor/capacitor, high-frequency noise issue
- 23.11 Voltage-to-Current converter (floating load and grounded load / Howland current pump)
- 23.12 Current-to-Voltage converter (transimpedance amplifier)
- 23.13 Active filters: 1st and 2nd order Low-Pass (LPF), High-Pass (HPF), Band-Pass (BPF), and Band-Reject (BRF) Butterworth filter design

### [[24-Nonlinear-Op-Amp-Circuits-Comparators-and-Waveform-Generators|24. Non-Linear Op-Amp Circuits and Specialized ICs]]

- 24.1 Op-Amp Comparator: open-loop operation, zero-crossing detector, non-zero threshold detector
- 24.2 Schmitt Trigger (Inverting and Non-Inverting): positive feedback, upper threshold voltage $V_{UT}$, lower threshold voltage $V_{LT}$, hysteresis loop, noise immunity
- 24.3 Precision Rectifiers: half-wave and full-wave precision rectifiers (active rectifiers for low-voltage signal processing)
- 24.4 Peak Detector, Sample-and-Hold circuit
- 24.5 Logarithmic amplifier (using diode/transistor in feedback loop) and Anti-logarithmic amplifier
- 24.6 Analog Multiplier and its applications (frequency doubling, division, square root)
- 24.7 Astable Multivibrator (square wave generator) using Op-Amp
- 24.8 Monostable Multivibrator (one-shot pulse generator) using Op-Amp
- 24.9 Triangular wave generator and Sawtooth wave generator
- 24.10 555 Timer IC: internal architecture, pin functions, Astable multivibrator operation and frequency formula, Monostable multivibrator operation and pulse width formula, duty cycle adjustment
- 24.11 Phase-Locked Loop (PLL 565 IC): functional block diagram (Phase Detector, Low-Pass Filter, VCO), lock range, capture range, applications (FM demodulation, frequency synthesis)
- 24.12 Voltage Regulators: linear voltage regulator ICs (78xx, 79xx series, LM317 adjustable regulator), switched-mode power supply (SMPS) basic principles
