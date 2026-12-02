# EC Concepts

## Signals and Systems

### [[01-Signals|Chapter 1: Signals]]

- 1.1 Introduction
- 1.2 Representation of Discrete-time Signals
  - 1.2.1 Graphical Representation
  - 1.2.2 Functional Representation
  - 1.2.3 Tabular Representation
  - 1.2.4 Sequence Representation
- 1.3 Elementary Signals
  - 1.3.1 Unit Step Function
  - 1.3.2 Unit Ramp Function
  - 1.3.3 Unit Parabolic Function
  - 1.3.4 Unit Impulse Function
  - 1.3.5 Sinusoidal Signal
  - 1.3.6 Real Exponential Signal
  - 1.3.7 Complex Exponential Signal
  - 1.3.8 Rectangular Pulse Function
  - 1.3.9 Triangular Pulse Function
  - 1.3.10 Signum Function
  - 1.3.11 Sinc Function
  - 1.3.12 Gaussian Function
- 1.4 Basic Operations on Signals
  - 1.4.1 Time Shifting
  - 1.4.2 Time Reversal
  - 1.4.3 Amplitude Scaling
  - 1.4.4 Time Scaling
  - 1.4.5 Signal Addition
  - 1.4.6 Signal Multiplication
- 1.5 Classification of Signals
  - 1.5.1 Deterministic and Random Signals
  - 1.5.2 Periodic and Non-periodic Signals
  - 1.5.3 Energy and Power Signals
  - 1.5.4 Causal and Non-causal Signals
  - 1.5.5 Even and Odd Signals

### [[02-Systems|Chapter 2: Systems]]

- 2.1 Introduction
- 2.2 Classification of Systems
  - 2.2.1 Lumped Parameter and Distributed Parameter Systems
  - 2.2.2 Static and Dynamic Systems
  - 2.2.3 Causal and Non-causal Systems
  - 2.2.4 Linear and Non-linear Systems
  - 2.2.5 Time-invariant and Time-varying Systems
  - 2.2.6 Stable and Unstable Systems
  - 2.2.7 Invertible and Non-invertible Systems
  - 2.2.8 FIR and IIR Systems

### [[03-Signal-Analysis|Chapter 3: Signal Analysis]]

- 3.1 Introduction
- 3.2 Analogy between Vectors and Signals
- 3.3 Graphical Evaluation of a Component of One Function in the Other
- 3.4 Orthogonal Vector Space
- 3.5 Orthogonal Signal Space
  - 3.5.1 Approximation of a Function by a Set of Mutually Orthogonal Functions
  - 3.5.2 Evaluation of Mean Square Error
  - 3.5.3 Representation of a Function by a Closed or a Complete Set of Mutually Orthogonal Functions
- 3.6 Orthogonality in Complex Functions

### [[04-Fourier-Series|Chapter 4: Fourier Series Representation of Periodic Signals]]

- 4.1 Introduction
- 4.2 Representation of Fourier Series
- 4.3 Existence of Fourier Series
- 4.4 Trigonometric Form of Fourier Series
  - 4.4.1 Evaluation of Fourier Coefficients of the Trigonometric Fourier Series
- 4.5 Cosine Representation (Alternate Form of the Trigonometric Representation)
- 4.6 Wave Symmetry
  - 4.6.1 Even or Mirror Symmetry
  - 4.6.2 Odd or Rotation Symmetry
  - 4.6.3 Half Wave Symmetry
  - 4.6.4 Quarter Wave Symmetry
- 4.7 Exponential Fourier Series
  - 4.7.1 Determination of the Coefficients of Exponential Fourier Series
  - 4.7.2 Trigonometric Fourier Series from Exponential Fourier Series
  - 4.7.3 Exponential Fourier Series from Trigonometric Fourier Series
  - 4.7.4 Cosine Fourier Series from Exponential Fourier Series
- 4.8 Fourier Spectrum
- 4.9 Power Representation Using the Fourier Series
- 4.10 Gibbs Phenomenon
- 4.11 Properties of Continuous-Time Fourier Series
  - 4.11.1 Linearity Property
  - 4.11.2 Time Shifting Property
  - 4.11.3 Time Reversal Property
  - 4.11.4 Time Scaling Property
  - 4.11.5 Time Differentiation Property
  - 4.11.6 Time Integration Property
  - 4.11.7 Convolution Theorem or Property
  - 4.11.8 Modulation or Multiplication Property
  - 4.11.9 Conjugation and Conjugate Symmetry Property
  - 4.11.10 Parseval's Relation or Theorem or Property

### [[05-Fourier-Transforms|Chapter 5: Fourier Transforms]]

- 5.1 Introduction
- 5.2 Fourier Transform Representation of Non-periodic Functions
  - 5.2.1 Derivation of the Fourier Transform of a Non-periodic Signal from the Fourier Series of a Periodic Signal
- 5.3 Magnitude and Phase Representation of Fourier Transform
- 5.4 Existence of Fourier Transforms
- 5.5 Fourier Transforms of Standard Signals
  - 5.5.1 Impulse Function δ(t)
  - 5.5.2 Single-sided Real Exponential Function e^(-at) u(t)
  - 5.5.3 Double-sided Real Exponential Function e^(-a|t|)
  - 5.5.4 Complex Exponential Function e^(jω0t)
  - 5.5.5 Constant Amplitude (1)
  - 5.5.6 Signum Function sgn(t)
  - 5.5.7 Unit Step Function u(t)
  - 5.5.8 Rectangular Pulse (Gate pulse) Π(t/τ) or rect(t/τ)
  - 5.5.9 Triangular Pulse Δ(t/τ)
  - 5.5.10 Cosine Wave cos ω0t
  - 5.5.11 Sine Wave sin ω0t
- 5.6 Properties of Continuous Time Fourier Transform
  - 5.6.1 Linearity Property
  - 5.6.2 Time Shifting Property
  - 5.6.3 Frequency Shifting Property (Multiplication by an Exponential)
  - 5.6.4 Time Reversal Property
  - 5.6.5 Time Scaling Property
  - 5.6.6 Differentiation in Time Domain Property
  - 5.6.7 Differentiation in Frequency Domain Property
  - 5.6.8 Time Integration Property
  - 5.6.9 Convolution Property or Theorem
  - 5.6.10 Multiplication Property or Theorem
  - 5.6.11 Duality (Symmetry) Property
  - 5.6.12 Modulation Property
  - 5.6.13 Conjugation Property
  - 5.6.14 Autocorrelation Property
  - 5.6.15 Parseval's Relation or Theorem or Property
  - 5.6.16 Area under the Curve
  - 5.6.17 Fourier Transform of Complex and Real Functions
- 5.7 Fourier Transform of a Periodic Signal
- 5.8 System Analysis with Fourier Transform
- 5.9 Introduction to Hilbert Transform

### [[06-Signal-Transmission-Through-Linear-Systems|Chapter 6: Signal Transmission through Linear Systems]]

- 6.1 Introduction
- 6.2 Systems
- 6.3 Properties of Linear Time Invariant Systems
  - 6.3.1 The Commutative Property
  - 6.3.2 The Distributive Property
  - 6.3.3 The Associative Property
  - 6.3.4 Systems with and without Memory
  - 6.3.5 Causality
  - 6.3.6 Stability
  - 6.3.7 Invertibility
  - 6.3.8 The Unit Step Response
- 6.4 Transfer Function of an LTI System
- 6.5 Filter Characteristics of Linear Systems
- 6.6 Distortionless Transmission through a System
- 6.7 Signal Bandwidth
- 6.8 System Bandwidth
- 6.9 Ideal Filter Characteristics
- 6.10 Causality and Paley-Wiener Criterion for Physical Realization
- 6.11 Relationship between Bandwidth and Rise Time

### [[07-Convolution-and-Correlation|Chapter 7: Convolution and Correlation of Signals]]

- 7.1 Introduction
- 7.2 Concept of Convolution
- 7.3 Properties of Convolution
- 7.4 Convolution Theorems
  - 7.4.1 Time Convolution Theorem
  - 7.4.2 Frequency Convolution Theorem
- 7.5 Graphical Procedure to Perform Convolution
- 7.6 Signal Comparison: Correlation of Functions
  - 7.6.1 Cross Correlation
  - 7.6.2 Autocorrelation
- 7.7 Energy Density Spectrum
- 7.8 Power Density Spectrum
- 7.9 Relation between Autocorrelation Function and Energy/Power Spectral Density Function
  - 7.9.1 Relation between ESD and Autocorrelation Function R(τ)
  - 7.9.2 Relation between Autocorrelation Function R(τ) and Power Spectral Density (PSD)
- 7.10 Relation between Convolution and Correlation
- 7.11 Detection of Periodic Signals in the Presence of Noise by Correlation
  - 7.11.1 Detection by Autocorrelation
  - 7.11.2 Detection by Cross Correlation
- 7.12 Extraction of a Signal from Noise by Filtering

### [[08-Sampling|Chapter 8: Sampling]]

- 8.1 Introduction
- 8.2 Sampling
- 8.3 Sampling Theorem
- 8.4 Nyquist Rate of Sampling
- 8.5 Effects of Under-Sampling: Aliasing
- 8.6 Anti-Aliasing Filter
- 8.7 Sampling Techniques
  - 8.7.1 Ideal or Impulse Sampling
  - 8.7.2 Natural Sampling
  - 8.7.3 Flat Top Sampling
- 8.8 Data Reconstruction
  - 8.8.1 Ideal Reconstruction Filter
  - 8.8.2 Zero Order Hold
  - 8.8.3 Transfer Function of a Zero Order Hold
- 8.9 Sampling of Band Pass Signals

### [[09-Laplace-Transforms|Chapter 9: Laplace Transforms]]

- 9.1 Introduction
- 9.2 Region of Convergence
- 9.3 Existence of Laplace Transform
- 9.4 Advantages and Limitations of Laplace Transform
- 9.5 Relation between Fourier Transform and Laplace Transform
- 9.6 One-sided (Unilateral) Laplace Transform of Some Commonly Used Signals
  - 9.6.1 Impulse Function
  - 9.6.2 Step Function
  - 9.6.3 Ramp Function
  - 9.6.4 Parabolic Function
  - 9.6.5 Real Exponential Function
  - 9.6.6 Complex Exponential Function
  - 9.6.7 Sine and Cosine Functions
  - 9.6.8 Hyperbolic Sine and Cosine Functions
  - 9.6.9 Damped Sine and Cosine Functions
  - 9.6.10 Damped Hyperbolic Sine and Cosine Functions
- 9.7 Properties and Theorems of Laplace Transform
  - 9.7.1 Linearity Property
  - 9.7.2 Time Shift Property
  - 9.7.3 Time Scaling Property
  - 9.7.4 Time Reversal Property
  - 9.7.5 Transform of Derivatives Property
  - 9.7.6 Transform of Integrals Property
  - 9.7.7 Differentiation in s-domain Property
  - 9.7.8 Frequency Shift Property
  - 9.7.9 Time Convolution Property
  - 9.7.10 Multiplication or Modulation or Convolution in s-domain Property
  - 9.7.11 Conjugation and Conjugate Symmetry Property
  - 9.7.12 Parseval's Relation or Theorem or Property
  - 9.7.13 Initial Value Theorem
  - 9.7.14 Final Value Theorem
  - 9.7.15 Time Periodicity Property (Laplace Transform of Periodic Functions)
- 9.8 Inversion of Unilateral Laplace Transform
  - 9.8.1 Distinct Poles
  - 9.8.2 Multiple Poles
  - 9.8.3 Complex Roots
- 9.9 Inversion of Bilateral Laplace Transform
- 9.10 ROCs for Various Classes of Signals
  - 9.10.1 Right-sided Signals
  - 9.10.2 Left-sided Signals
  - 9.10.3 Two-sided Signals
  - 9.10.4 Finite Duration Signals
  - 9.10.5 Properties of ROC
- 9.11 Solution of Differential Equations Using Laplace Transform
- 9.12 Waveform Synthesis
- 9.13 Circuit Analysis Using Laplace Transforms
  - 9.13.1 Step and Impulse Responses of Series R-L Circuit
  - 9.13.2 Step and Impulse Responses of Series R-C Circuit
  - 9.13.3 Step Response of Series R-L-C Circuit

### [[10-Z-Transforms|Chapter 10: Z-Transforms]]

- 10.1 Introduction
- 10.2 Relation between Discrete Time Fourier Transform (DTFT) and Z-Transform
- 10.3 Z-Transforms of Some Common Sequences
  - 10.3.1 The Unit-sample Sequence (The Unit-impulse Sequence)
  - 10.3.2 The Unit-step Sequence
  - 10.3.3 The Unit-ramp Sequence
  - 10.3.4 The Exponential Sequence
  - 10.3.5 The Sinusoidal Sequence
  - 10.3.6 The Cosinusoidal Sequence
- 10.4 Z-Transform and ROC of Finite Duration Sequences
- 10.5 Properties of ROC
- 10.6 Properties of Z-Transform
  - 10.6.1 Linearity Property
  - 10.6.2 Time Shifting Property
  - 10.6.3 Multiplication by an Exponential Sequence Property
  - 10.6.4 Time Reversal Property
  - 10.6.5 Time Expansion Property
  - 10.6.6 Multiplication by n or Differentiation in z-domain Property
  - 10.6.7 Conjugation Property
  - 10.6.8 Convolution Property
  - 10.6.9 The Multiplication Property or Complex Convolution Property
  - 10.6.10 Correlation Property
  - 10.6.11 Accumulation Property
  - 10.6.12 Parseval's Theorem or Relation or Property
  - 10.6.13 Initial Value Theorem
  - 10.6.14 Final Value Theorem
- 10.7 Inverse Z-Transform
  - 10.7.1 Long Division Method
  - 10.7.2 Partial Fraction Expansion Method
  - 10.7.3 Residue Method
  - 10.7.4 Convolution Method
- 10.8 Transform Analysis of LTI Systems
  - 10.8.1 System Function and Impulse Response
  - 10.8.2 Relationship between Transfer Function and Difference Equation
- 10.9 Stability and Causality
- 10.10 Solution of Difference Equations Using Z-Transforms

### [[11-System-Realization|Chapter 11: System Realization]]

- 11.1 Introduction
- 11.2 Realization of Continuous-Time Systems
  - 11.2.1 Realization of Systems in Direct Form-I
  - 11.2.2 Realization of Systems in Direct Form-II
  - 11.2.3 Realization of Systems in Cascade Form
  - 11.2.4 Realization of Systems in Parallel Form

### [[12-Discrete-Time-Fourier-Transform|Chapter 12: Discrete-Time Fourier Transform]]

- 12.1 Introduction
- 12.2 Discrete-time Fourier Transform (DTFT)
- 12.3 Existence of DTFT
- 12.4 Relation between Z-transform and Fourier Transform
- 12.5 Inverse Discrete-time Fourier Transform
- 12.6 Properties of Discrete-time Fourier Transform
  - 12.6.1 Linearity Property
  - 12.6.2 Periodicity Property
  - 12.6.3 Time Shifting Property
  - 12.6.4 Frequency Shifting Property
  - 12.6.5 Time Reversal Property
  - 12.6.6 Differentiation in the Frequency Domain Property
  - 12.6.7 Time Convolution Property
  - 12.6.8 Frequency Convolution Property
  - 12.6.9 The Correlation Theorem
  - 12.6.10 The Modulation Theorem
  - 12.6.11 Parseval's Theorem
  - 12.6.12 Symmetry Properties
- 12.7 Transfer Function
- 12.8 Frequency Response of Discrete-time Systems

<!-- Subjects will be added one by one -->
