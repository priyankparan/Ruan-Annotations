---
subject: "Network Theory"
topic: 11
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[10-Application-of-Laplace-Transform-in-Network-Analysis|← Previous]] | [[12-Two-Port-Networks|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 11. Network Functions

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Network Functions))
    Complex Frequency s
      sigma Neper Frequency and omega Radian Frequency
      Damped Exponentially Varying Sinusoid
      Generalized Impedance Zs and Admittance Ys
    Driving-Point and Transfer Functions
      One-Port and Two-Port Variables
      Z11 Y11 Z21 Y21 G21 alpha21
      Ladder Network Continued Fraction
      General Mesh and Nodal Determinants
    Poles and Zeros
      s-Plane Pole-Zero Map
      Restrictions on Driving-Point vs Transfer Functions
      Transmission Zeros and Gain Constant K
    Time-Domain Behavior from s-Plane
      Natural Modes and Pole Geometry
      Stability Regions LHP jw RHP
      Impulse and Step Residues
      Dominant Pole Approximation
    Frequency Response from s-Plane
      Vector Magnitude and Phase Construction
      Group and Phase Delay
      Minimum-Phase vs Non-Minimum-Phase
      All-Pass Networks
    Stability Criteria and Convolution
      BIBO Stability
      Hurwitz Polynomials and Continued Fraction Test
      Routh-Hurwitz Tabular Criterion
      Time-Domain Convolution Integral

```

## 11.1 Concept of Complex Frequency

### 11.1.1 Complex frequency s = sigma + j omega

To unify DC signals, growing/decaying exponentials, pure sinusoids, and exponentially damped sinusoids into a single mathematical representation, circuit theory defines the **complex frequency** $s$:

$$
s = \sigma + j\omega
$$

Consider a generalized complex exponential excitation $v(t) = V_m e^{s t} = V_m e^{(\sigma + j\omega)t}$. Taking the real part via Euler's identity $e^{j\omega t} = \cos(\omega t) + j\sin(\omega t)$ gives:

$$
v(t) = \operatorname{Re}\left\{V_m e^{\sigma t} e^{j(\omega t + \theta)}\right\} = V_m e^{\sigma t}\cos(\omega t + \theta)
$$

Thus, $s = \sigma + j\omega$ encapsulates **all** classical signal waveforms as special cases:

* **Pure DC (**$\sigma = 0,\ \omega = 0 \implies s = 0$**):** $v(t) = V_m\cos\theta = \text{constant}$.

* **Pure Exponential (**$\sigma \ne 0,\ \omega = 0 \implies s = \sigma$**):** Decaying exponential ($e^{-\vert{}\sigma\vert{} t}$) for $\sigma < 0$; growing exponential ($e^{+\sigma t}$) for $\sigma > 0$.

* **Pure Sinusoid (**$\sigma = 0,\ \omega \ne 0 \implies s = j\omega$**):** Undamped steady-state AC sinusoid $V_m \cos(\omega t + \theta)$.

* **Exponentially Damped Sinusoid (**$\sigma < 0,\ \omega \ne 0$**):** Decaying oscillatory transient $V_m e^{-\vert{}\sigma\vert{} t}\cos(\omega t + \theta)$.

### 11.1.2 Physical meaning of sigma and omega

* **Real Part (**$\sigma$**, Neper Frequency, measured in** $\text{Np/s}$ **or** $\text{s}^{-1}$**):** Governs the **rate of exponential envelope decay or growth** ($e^{\sigma t}$). Negative $\sigma < 0$ corresponds to energy dissipation (damping); positive $\sigma > 0$ corresponds to unstable exponential growth.

* **Imaginary Part (**$\omega$**, Radian / Angular Frequency, measured in** $\text{rad/s}$**):** Governs the **rate of sinusoidal oscillation** ($\cos\omega t$).

### 11.1.3 Generalized impedance and admittance

Applying an exponential current $i(t) = I_m e^{s t}$ to relaxed linear passive elements ($v_R = R i$, $v_L = L\frac{di}{dt} = s L I_m e^{st}$, $v_C = \frac{1}{C}\int i\, dt = \frac{1}{sC} I_m e^{st}$) defines the **generalized** $s$**-domain impedance** $Z(s) = V(s)/I(s)$ and **generalized admittance** $Y(s) = 1/Z(s)$:

$$
Z_R(s) = R, \quad Z_L(s) = sL, \quad Z_C(s) = \frac{1}{sC} \qquad \Longleftrightarrow \qquad Y_R(s) = G, \quad Y_L(s) = \frac{1}{sL}, \quad Y_C(s) = sC
$$

## 11.2 Network Functions

A **network function** $H(s)$ is defined as the ratio of the Laplace transform of an output response variable $Y(s)$ to the Laplace transform of a single input excitation variable $X(s)$ when **all initial energy-storage conditions are zero** (relaxed network, $i_L(0^-) = 0,\ v_C(0^-) = 0$) and all other independent sources are deactivated:

$$
H(s) = \left.\frac{Y(s)}{X(s)}\right\vert{}_{\text{all initial conditions } = 0}
$$

### 11.2.1 Driving-point impedance and admittance

When both the excitation and response are measured at the **exact same port** (a **one-port** network, Port 1):

1. **Driving-Point Impedance (**$Z_{11}(s)$ **or** $Z_{\text{in}}(s)$**):** Ratio of port voltage to port current at the same port:
   

   $$
   Z_{11}(s) = \frac{V_1(s)}{I_1(s)} \quad (\Omega)
   $$

2. **Driving-Point Admittance (**$Y_{11}(s)$ **or** $Y_{\text{in}}(s)$**):** Ratio of port current to port voltage at the same port:
   

   $$
   Y_{11}(s) = \frac{I_1(s)}{V_1(s)} = \frac{1}{Z_{11}(s)} \quad (\text{S})
   $$

### 11.2.2 Transfer functions: voltage, current, impedance, admittance

When the excitation is applied at **Port 1 (input)** and the response is measured at a **different port, Port 2 (output)**, four distinct **transfer functions** exist:

| Transfer Function Name | Symbol | Mathematical Definition | Units | 
| ----- | ----- | ----- | ----- | 
| **Voltage Transfer Ratio (Voltage Gain)** | $G_{21}(s)$ or $H_v(s)$ | $\dfrac{V_2(s)}{V_1(s)}$ | Dimensionless ($\text{V/V}$) | 
| **Current Transfer Ratio (Current Gain)** | $\alpha_{21}(s)$ or $H_i(s)$ | $\dfrac{I_2(s)}{I_1(s)}$ | Dimensionless ($\text{A/A}$) | 
| **Transfer Impedance** | $Z_{21}(s)$ | $\dfrac{V_2(s)}{I_1(s)}$ | Ohms ($\Omega$) | 
| **Transfer Admittance** | $Y_{21}(s)$ | $\dfrac{I_2(s)}{V_1(s)}$ | Siemens ($\text{S}$) | 

*(Warning: Unlike driving-point functions where* $Y_{11}(s) = 1/Z_{11}(s)$*, for transfer functions* $Y_{21}(s) \ne 1 / Z_{21}(s)$ *in general because* $Z_{21}$ *and* $Y_{21}$ *are defined under different port termination conditions!)*

### 11.2.3 Ports and port variables

A **port** is a pair of terminals $(a, a')$ satisfying the **port condition**: the instantaneous current $i_1(t)$ entering terminal $a$ must equal the instantaneous current $i_1(t)$ leaving terminal $a'$ at every instant $t$.

### 11.2.4 Network function of a one-port and two-port

In any lumped, linear, time-invariant (LTI) network, every driving-point or transfer function is a **real rational function of** $s$ (a ratio of two polynomials with real coefficients $a_m, b_n \in \mathbb{R}$):

$$
H(s) = \frac{N(s)}{D(s)} = \frac{a_m s^m + a_{m-1} s^{m-1} + \dots + a_1 s + a_0}{b_n s^n + b_{n-1} s^{n-1} + \dots + b_1 s + b_0} = K \frac{(s - z_1)(s - z_2)\cdots(s - z_m)}{(s - p_1)(s - p_2)\cdots(s - p_n)}
$$

where $K = a_m / b_n$ is the **scale factor (gain constant)**.


![Figure 11.4](./assets/Figure-11.4.png)
> *Figure 11.4: One-port driving-point network ($Z(s) = V(s)/I(s)$) and two-port transfer network ($H(s) = Y(s)/X(s)$) alongside a ladder network structure.*

### 11.2.5 Calculation of network functions for ladder networks

For a passive **ladder network** (alternating series impedances $Z_1, Z_3, \dots$ and shunt admittances $Y_2, Y_4, \dots$), two fast methods avoid simultaneous equations:

1. **Continued-Fraction Expansion (Driving-Point** $Z_{\text{in}}(s)$**):** Work backward from the load end toward the input port:
   

   $$
   Z_{\text{in}}(s) = Z_1(s) + \cfrac{1}{Y_2(s) + \cfrac{1}{Z_3(s) + \cfrac{1}{Y_4(s) + \dots}}}
   $$

2. **Unit-Output Reverse-Ladder Method (Transfer Function** $H(s)$**):** Assume the output variable equals $1$ (e.g., $V_2(s) = 1\text{ V}$ or $I_2(s) = 1\text{ A}$), work backward step-by-step from output to input using Ohm's law, KCL, and KVL to find the required input $V_1(s)$ or $I_1(s)$, and take the reciprocal $H(s) = 1 / X_1(s)$.

### 11.2.6 Calculation for general networks

Using $s$-domain mesh analysis $\mathbf{Z}_{\text{mesh}}(s)\,\mathbf{I}(s) = \mathbf{V}_s(s)$ or nodal analysis $\mathbf{Y}_{\text{node}}(s)\,\mathbf{V}(s) = \mathbf{I}_s(s)$ via **Cramer's Rule**:

* Driving-point impedance at mesh 1: $Z_{11}(s) = \frac{\Delta_Z(s)}{\Delta_{Z,11}(s)}$.

* Driving-point admittance at node 1: $Y_{11}(s) = \frac{\Delta_Y(s)}{\Delta_{Y,11}(s)}$.

* Transfer impedance from mesh 1 to mesh 2: $Z_{21}(s) = \frac{\Delta_{Z,12}(s)}{\Delta_Z(s)}$ (where $\Delta_{12}$ is the $(1,2)$ cofactor).

## 11.3 Poles and Zeros

### 11.3.1 Definition of poles and zeros

Given $H(s) = \frac{N(s)}{D(s)} = K \frac{\prod_{i=1}^m (s - z_i)}{\prod_{k=1}^n (s - p_k)}$ in lowest terms (common factors canceled):

* **Finite Zeros (**$z_1, z_2, \dots, z_m$**):** The roots of the numerator polynomial $N(s) = 0$, where $H(z_i) = 0$ (blocking signal transmission).

* **Finite Poles (**$p_1, p_2, \dots, p_n$**):** The roots of the denominator polynomial $D(s) = 0$, where $\lim_{s \to p_k} \vert{}H(s)\vert{} = \infty$ (governing the natural frequencies/modes of the network).

* **Poles or Zeros at Infinity (**$s = \infty$**):** If $n > m$, $H(s) \sim K s^{-(n-m)} \to 0$ as $s \to \infty$, giving a **zero at infinity of multiplicity** $(n - m)$; if $m > n$, $H(s)$ has a **pole at infinity of multiplicity** $(m - n)$. Thus, the **total number of poles always equals the total number of zeros** (counting those at infinity).

### 11.3.2 Pole-zero plot in the s-plane

A **pole-zero diagram** plots the locations of all finite poles (marked with crosses `×`) and finite zeros (marked with small circles `○`) in the complex $s$-plane ($\text{Re}\{s\} = \sigma$ horizontal, $\text{Im}\{s\} = \omega$ vertical). Because $N(s)$ and $D(s)$ have **real coefficients**, any complex poles or zeros **must occur in complex-conjugate pairs** ($\sigma_0 \pm j\omega_0$), making every pole-zero plot symmetric about the real $\sigma$-axis.

![Figure 11.1](./assets/Figure-11.1.png)
> *Figure 11.1: Complex* $s$*-plane pole-zero plot showing conjugate poles (`×`), zeros (`○`), and the correspondence between pole locations in the left-half plane (LHP), on the* $j\omega$*-axis, and in the right-half plane (RHP) and their natural time-domain waveforms* $h(t)$*.*

### 11.3.3 Restrictions on pole and zero locations

| Property | Passive Driving-Point Immittance ($Z_{11}(s)$ or $Y_{11}(s)$) | General Transfer Function ($G_{21}, Z_{21}, Y_{21}$) | 
| ----- | ----- | ----- | 
| **Polynomial Coefficients** | All real and **positive** (no missing powers unless purely lossless $LC$) | All real (numerator coefficients may be negative or zero) | 
| **Pole Locations** | Strictly in **LHP** ($\sigma < 0$) or simple on $j\omega$**-axis** ($\sigma = 0$); **NO RHP poles** | Strictly in **LHP** ($\sigma < 0$) or simple on $j\omega$**-axis** (for passive/stable networks) | 
| **Zero Locations** | Strictly in **LHP** ($\sigma < 0$) or simple on $j\omega$**-axis** (because $Y_{11} = 1/Z_{11}$ is also a passive DP function!) | **Anywhere in the** $s$**-plane** (LHP, $j\omega$-axis, **or RHP**!) | 
| **Degree Difference (**$\vert{}m - n\vert{}$**)** | $\vert{}m - n\vert{} \le 1$ (differ by at most $1$) | $m \le n$ for physically realizable proper transfer functions | 
| $j\omega$**-Axis Poles/Zeros** | Must be **simple** (multiplicity $1$) with **real positive residues** | Poles on $j\omega$-axis must be simple; zeros may have any multiplicity | 

### 11.3.4 Poles and zeros of driving-point functions

Because the reciprocal of a passive driving-point impedance $Z(s)$ is a passive driving-point admittance $Y(s) = 1/Z(s)$, **both poles and zeros** of any passive driving-point function are confined to the left-half plane and imaginary axis ($\text{Re}\{s\} \le 0$), and the degrees of $N(s)$ and $D(s)$ can differ by at most one ($\vert{}m - n\vert{} \le 1$).

### 11.3.5 Poles and zeros of transfer functions

Unlike driving-point functions, transfer functions can have zeros in the **right-half** $s$**-plane** (e.g., in lattice networks, bridged-T networks, and active op-amp all-pass filters) and can have $m \ll n$ (many zeros at infinity, as in multi-stage low-pass filters).

### 11.3.6 Zero transmission

A **transmission zero** $s = z_i$ is a zero of a transfer function ($H(z_i) = 0$) where the output vanishes identically despite a non-zero input $e^{z_i t}$—physically caused either by a **shunt branch becoming a short circuit** ($Y_{\text{shunt}}(z_i) = \infty$), a **series branch becoming an open circuit** ($Z_{\text{series}}(z_i) = \infty$), or **parallel signal paths canceling destructively** (twin-T / bridge notch).


![Figure 11.9](./assets/Figure-11.9.png)
> *Figure 11.9: Zero-transmission mechanism in a parallel-path or bridged-T network where opposing signal paths cancel at a finite transmission zero $s = z_k$.*

### 11.3.7 Scale factor and gain constant

The pole-zero plot specifies $H(s)$ up to the single multiplicative **scale factor** $K$, which is determined by evaluating $H(s)$ at one convenient reference frequency—typically DC ($H(0)$ for low-pass) or $s \to \infty$ ($H(\infty)$ for high-pass).

## 11.4 Time-Domain Behavior from Pole-Zero Plot

Because the unit impulse response $h(t) = \mathcal{L}^{-1}\{H(s)\}$ is expanded into partial fractions over the poles $p_1, \dots, p_n$ of $H(s)$, the **pole locations directly dictate the natural time-domain waveforms** while the **zero locations control the relative amplitudes (residues)** of those waveforms.

### 11.4.1 Natural response and pole location

* **Simple Real Pole at** $s = -\alpha$ **(**$\alpha > 0$**, LHP):** Contributes a monotonically decaying exponential $K_1 e^{-\alpha t} u(t)$ (faster decay as the pole moves farther left).

* **Simple Real Pole at Origin (**$s = 0$**):** Contributes a constant step term $K_0 u(t)$.

* **Complex-Conjugate LHP Pole Pair at** $s = -\alpha \pm j\omega_d$ **(**$\alpha > 0$**):** Contributes an exponentially damped sinusoid $2\vert{}K\vert{} e^{-\alpha t}\cos(\omega_d t + \theta) u(t)$, where horizontal distance $\alpha$ sets decay rate and vertical distance $\omega_d$ sets oscillation frequency.

* **Simple Imaginary-Axis Pole Pair at** $s = \pm j\omega_0$**:** Contributes a sustained, undamped oscillation $A\cos(\omega_0 t + \theta) u(t)$.

* **Repeated Imaginary-Axis Poles at** $s = \pm j\omega_0$ **(multiplicity** $2$**):** Contributes a linearly growing unbounded oscillation $A t\cos(\omega_0 t + \theta) u(t)$ (**unstable**).

* **Right-Half-Plane (RHP) Poles (**$\sigma > 0$**):** Contribute exponentially growing terms $e^{+\sigma t}$ or $e^{+\sigma t}\cos(\omega_d t + \theta)$ (**unstable**).

### 11.4.2 Stability and pole location

1. **Asymptotically Stable System:** All poles of $H(s)$ lie **strictly inside the open left-half** $s$**-plane** ($\text{Re}\{p_k\} < 0$ for all $k$), so every natural mode decays exponentially to zero as $t \to \infty$.

2. **Marginally Stable System:** No poles in the RHP, and at least one **non-repeated (simple)** pole lies directly on the $j\omega$-axis ($\text{Re}\{p_k\} = 0$), yielding bounded sustained oscillation (e.g., an ideal LC tank or sinusoidal oscillator).

3. **Unstable System:** At least one pole lies in the **open right-half** $s$**-plane** ($\text{Re}\{p_k\} > 0$) OR at least one **repeated pole** lies on the $j\omega$-axis.

### 11.4.3 Impulse response from pole-zero plot

For simple poles, each residue $K_k = \left[(s - p_k)H(s)\right]_{s = p_k}$ equals the scale factor $K$ multiplied by the product of complex vectors from every zero to pole $p_k$, divided by the product of complex vectors from all other poles to pole $p_k$:

$$
K_k = K \frac{\prod_{i=1}^{m} (p_k - z_i)}{\prod_{\substack{j=1 \\ j \ne k}}^{n} (p_k - p_j)}
$$

Notice that moving a zero $z_i$ very close to a pole $p_k$ shrinks $(p_k - z_i) \to 0$, nearly canceling the residue $K_k$ of that natural mode!

### 11.4.4 Step response from pole-zero plot

The step response $S(s) = H(s)/s$ simply adds one extra pole at the origin ($s = 0$) to the pole-zero map of $H(s)$, whose residue $H(0)$ sets the final DC steady-state value $s(\infty) = H(0)$.

### 11.4.5 Effect of dominant poles

When a system has multiple LHP poles, the pole(s) closest to the $j\omega$-axis (smallest $\vert{}\sigma_k\vert{}$, longest time constant $\tau_k = 1/\vert{}\sigma_k\vert{}$) decay most slowly and govern the long-term transient settling behavior. If all other poles lie at least $5\times$ **farther to the left** ($\vert{}\sigma_{\text{far}}\vert{} \ge 5\vert{}\sigma_{\text{dom}}\vert{}$), the far poles decay rapidly and the higher-order system is accurately approximated by its **dominant first- or second-order pole pair** (preserving DC gain $H(0)$).


![Figure 11.10](./assets/Figure-11.10.png)
> *Figure 11.10: Dominant-pole approximation in the $s$-plane contrasting slow poles near the $j\\omega$-axis (which govern settling) against fast far-left poles.*

## 11.5 Frequency Response from Pole-Zero Plot

### 11.5.1 Magnitude and phase from the s-plane

To evaluate the sinusoidal steady-state frequency response $H(j\omega)$ at any test frequency $\omega$ on the imaginary axis ($s = j\omega$), write each factor in polar vector form:

$$
j\omega - z_i = M_{zi} e^{j\theta_{zi}}, \qquad j\omega - p_k = N_{pk} e^{j\phi_{pk}}
$$

where $M_{zi} = \vert{}j\omega - z_i\vert{}$ is the geometric vector length from zero $z_i$ to the test point $j\omega$ on the imaginary axis, $\theta_{zi}$ is its angle measured counter-clockwise from the positive real axis, $N_{pk} = \vert{}j\omega - p_k\vert{}$ is the vector length from pole $p_k$ to $j\omega$, and $\phi_{pk}$ is its angle. Substituting into $H(j\omega)$ yields:

$$
\vert{}H(j\omega)\vert{} = \vert{}K\vert{} \frac{\prod_{i=1}^{m} M_{zi}}{\prod_{k=1}^{n} N_{pk}} = \vert{}K\vert{} \frac{\text{Product of vector lengths from all zeros to } j\omega}{\text{Product of vector lengths from all poles to } j\omega}
$$

$$
\angle H(j\omega) = \angle K + \sum_{i=1}^{m} \theta_{zi} - \sum_{k=1}^{n} \phi_{pk} = \angle K + \sum (\text{Zero vector angles}) - \sum (\text{Pole vector angles})
$$

### 11.5.2 Graphical evaluation of frequency response

Sweeping the test point $s = j\omega$ upward along the imaginary axis provides immediate geometric intuition:

* When $j\omega$ passes close to a **pole** $p_k$, the denominator vector length $N_{pk}$ shrinks to a sharp minimum, creating a **resonant peak** in $\vert{}H(j\omega)\vert{}$ and a rapid $-90^\circ$ **to** $-180^\circ$ **phase drop** as $\phi_{pk}$ sweeps upward.

* When $j\omega$ passes close to a **zero** $z_i$, the numerator vector length $M_{zi}$ shrinks toward zero, creating a **notch / dip** in $\vert{}H(j\omega)\vert{}$ and a **phase rise**.

![Figure 11.2](./assets/Figure-11.2.png)
> *Figure 11.2: Graphical* $s$*-plane vector evaluation of frequency response* $H(j\omega)$ *showing zero vectors* $M_{zi}\angle\theta_{zi}$ *and pole vectors* $N_{pk}\angle\phi_{pk}$ *drawn to test frequency* $s = j\omega$ *on the imaginary axis.*

### 11.5.3 Phase response and delay

For a transfer function with phase response $\phi(\omega) = \angle H(j\omega)$ (in radians):

1. **Phase Delay (**$\tau_p(\omega)$**):** Time delay experienced by a single sinusoidal carrier wave at frequency $\omega$:
   

   $$
   \tau_p(\omega) = -\frac{\phi(\omega)}{\omega}
   $$

2. **Group Delay (**$\tau_g(\omega)$**):** Time delay experienced by the modulation envelope (information packet) centered around frequency $\omega$:
   

   $$
   \tau_g(\omega) = -\frac{d\phi(\omega)}{d\omega}
   $$

   
   For distortionless signal transmission without phase dispersion, $\phi(\omega)$ must be strictly **linear with frequency** ($\phi(\omega) = -\omega t_d$), giving constant group delay $\tau_g(\omega) = t_d$.


![Figure 11.8](./assets/Figure-11.8.png)
> *Figure 11.8: Phase delay $\\tau_p(\\omega) = -\\phi(\\omega)/\\omega$ and group delay $\\tau_g(\\omega) = -d\\phi(\\omega)/d\\omega$ plotted alongside the phase response $\\phi(\\omega)$.*

### 11.5.4 Minimum-phase and non-minimum-phase functions

Consider two stable transfer functions $H_{\min}(s)$ and $H_{\text{non-min}}(s)$ having the **exact same poles** and **identical magnitude response** $\vert{}H_{\min}(j\omega)\vert{} = \vert{}H_{\text{non-min}}(j\omega)\vert{}$, obtained by reflecting a left-half-plane zero at $s = -z_0$ ($\text{Re}\{z_0\} > 0$) across the imaginary axis to its mirror-image right-half-plane location $s = +z_0^*$:

* **Minimum-Phase Transfer Function:** Has **all poles and all zeros strictly in the left-half** $s$**-plane** ($\text{Re}\{s\} \le 0$). For a given magnitude response $\vert{}H(j\omega)\vert{}$, it exhibits the **smallest possible net phase lag** and **minimum group delay** across all frequencies.

* **Non-Minimum-Phase Transfer Function:** Possesses one or more **zeros in the right-half** $s$**-plane** ($\text{Re}\{z_i\} > 0$), exhibiting excess phase lag (and initial undershoot in its step response) while maintaining the identical magnitude spectrum $\vert{}j\omega - z_0^*\vert{} = \vert{}j\omega + z_0\vert{}$.


![Figure 11.6](./assets/Figure-11.6.png)
> *Figure 11.6: Comparison of minimum-phase (LHP zero) and non-minimum-phase (RHP zero) pole-zero plots having identical $|H(j\\omega)|$ but distinct phase lag $\\angle H(j\\omega)$.*

### 11.5.5 All-pass functions

An **all-pass network** passes all frequencies with **completely flat unit magnitude** ($\vert{}H_{\text{AP}}(j\omega)\vert{} = 1$ for all $\omega \in [0, \infty)$) while introducing frequency-dependent phase shift (used for phase equalization and delay lines). Every pole at $s = -p_k$ in the LHP is paired with a symmetric mirror-image zero at $s = +p_k^*$ in the RHP:

$$
H_{\text{AP}}(s) = \pm \prod_{k} \frac{s - p_k^*}{s + p_k} \qquad \text{(e.g., first-order: } H_{\text{AP}}(s) = \frac{s - a}{s + a},\ \ \vert{}H_{\text{AP}}(j\omega)\vert{} = \frac{\sqrt{\omega^2 + a^2}}{\sqrt{\omega^2 + a^2}} = 1,\ \ \phi(\omega) = -2\arctan\frac{\omega}{a}\text{)}
$$


![Figure 11.5](./assets/Figure-11.5.png)
> *Figure 11.5: First-order and lattice all-pass network topologies with symmetrical LHP pole ($-\\alpha$) and RHP zero ($+\\alpha$), showing constant $|H(j\\omega)|$ and lagging phase.*

## 11.6 Stability of Active and Passive Networks

While passive $R\text{-}L\text{-}C$ networks cannot generate energy and are inherently stable, active networks containing dependent sources, operational amplifiers, or feedback loops can inject net energy and become unstable.

### 11.6.1 Concept of stability

A system is **internally (asymptotically) stable** if its zero-input response decays to zero from any finite initial state ($\lim_{t \to \infty} y_{\text{ZIR}}(t) = 0$), which holds if and only if all poles of the system lie in the open left-half $s$-plane.

### 11.6.2 BIBO stability

A relaxed LTI system is **Bounded-Input, Bounded-Output (BIBO) stable** if **every bounded input** ($\vert{}x(t)\vert{} \le M_x < \infty$ for all $t$) produces a **bounded output** ($\vert{}y(t)\vert{} \le M_y < \infty$ for all $t$).

* **Necessary & Sufficient Time-Domain Condition:** The unit impulse response $h(t)$ must be **absolutely integrable**:
  

  $$
  \int_{-\infty}^{\infty} \vert{}h(t)\vert{}\, dt < \infty
  $$

* **Necessary & Sufficient** $s$**-Domain Condition:** All poles of the transfer function $H(s)$ must lie **strictly in the open left-half** $s$**-plane** ($\text{Re}\{p_k\} < 0$). *(Note: A marginally stable system with* $H(s) = \frac{1}{s^2 + \omega_0^2}$ *is **NOT BIBO stable**, because applying the bounded resonant input* $x(t) = \sin(\omega_0 t)u(t)$ *produces an unbounded output* $y(t) \propto t\cos(\omega_0 t) \to \infty$*!)*

### 11.6.3 Hurwitz polynomials

A real polynomial $P(s) = a_n s^n + a_{n-1} s^{n-1} + \dots + a_1 s + a_0$ ($a_n > 0$) is a **strictly Hurwitz polynomial** if and only if **all of its roots lie strictly in the open left-half** $s$**-plane** ($\text{Re}\{s_k\} < 0$).

**Necessary Conditions for** $P(s)$ **to be Hurwitz (Visual Inspection Check):**

1. All coefficients $a_0, a_1, \dots, a_n$ must be **present (nonzero)**—unless *all* even powers or *all* odd powers are absent (purely even or purely odd polynomial, which has roots symmetric about the origin, e.g., on the $j\omega$-axis).

2. All present coefficients must have the **exact same algebraic sign** (all positive if $a_n > 0$).

*(Warning: Having all positive coefficients is necessary, and sufficient for degrees* $n = 1$ *and* $n = 2$*, but **NOT sufficient** for* $n \ge 3$*! For example,* $s^3 + s^2 + 2s + 8 = (s + 2)(s^2 - s + 4)$ *has all positive coefficients yet possesses unstable RHP roots at* $s = +0.5 \pm j\sqrt{15}/2$*.)*

### 11.6.4 Routh-Hurwitz criterion

Developed independently by Edward Routh (1877) and Adolf Hurwitz (1895), the **Routh-Hurwitz criterion** determines the **exact number of roots** of $P(s) = a_n s^n + a_{n-1} s^{n-1} + \dots + a_0 = 0$ lying in the open right-half $s$-plane **without factoring the polynomial**:

1. **Construct the Routh Array:** Arrange the coefficients into $(n + 1)$ rows labeled $s^n, s^{n-1}, \dots, s^0$, placing alternating coefficients in the first two rows and computing subsequent rows via cross-multiplication determinants:
   

   $$
   \begin{array}{c\|cccc} s^n & a_n & a_{n-2} & a_{n-4} & \cdots \\ s^{n-1} & a_{n-1} & a_{n-3} & a_{n-5} & \cdots \\ s^{n-2} & b_1 & b_2 & b_3 & \cdots \\ s^{n-3} & c_1 & c_2 & c_3 & \cdots \\ \vdots & \vdots & \vdots & & \\ s^0 & h_1 & & & \end{array}
   $$

   
   where:
   

   $$
   b_1 = \frac{a_{n-1}a_{n-2} - a_n a_{n-3}}{a_{n-1}}, \qquad b_2 = \frac{a_{n-1}a_{n-4} - a_n a_{n-5}}{a_{n-1}}, \qquad c_1 = \frac{b_1 a_{n-3} - a_{n-1} b_2}{b_1}, \dots
   $$

2. **Routh Stability Theorem:** $P(s)$ has all roots strictly in the open left-half plane (BIBO stable) **if and only if every element in the first column of the Routh array is strictly positive** ($a_n, a_{n-1}, b_1, c_1, \dots, h_1 > 0$). If sign changes occur in the first column, the **number of RHP roots equals the exact number of sign changes** down the first column.

3. **Special Cases in the Routh Array:**

   * **Zero in First Column Only (**$b_1 = 0$**, non-zero elements in rest of row):** Replace $0$ by a small positive number $\epsilon \to 0^+$, complete the array, and take the limit $\epsilon \to 0^+$ to count sign changes.

   * **Entire Row of Zeros (Auxiliary Polynomial):** Indicates symmetric roots about the origin (such as imaginary-axis conjugate pairs $\pm j\omega_0$). Form the **auxiliary polynomial** $A(s)$ from the row immediately *above* the zero row (using descending powers of $s^2$), differentiate $\frac{dA(s)}{ds}$, and replace the zero row with the coefficients of $A'(s)$ to continue; the roots of $A(s) = 0$ give the exact imaginary-axis oscillation frequencies!


![Figure 11.7](./assets/Figure-11.7.png)
> *Figure 11.7: Routh-Hurwitz $s$-plane root distribution (LHP, RHP, and symmetric $j\\omega$-axis roots) corresponding to sign changes and all-zero rows in the Routh array.*

### 11.6.5 Continued fraction test for Hurwitz polynomials

Decompose $P(s) = M(s) + N(s)$ into its **even part** $M(s)$ (sum of all even powers of $s$) and **odd part** $N(s)$ (sum of all odd powers of $s$). Perform a **continued-fraction expansion** (repeated polynomial division) of $\frac{M(s)}{N(s)}$ (if $n$ is even) or $\frac{N(s)}{M(s)}$ (if $n$ is odd):

$$
\frac{M(s)}{N(s)} = q_1 s + \cfrac{1}{q_2 s + \cfrac{1}{q_3 s + \dots + \cfrac{1}{q_n s}}}
$$

* **Hurwitz Criterion:** $P(s)$ is strictly Hurwitz **if and only if all** $n$ **quotients** $q_1, q_2, \dots, q_n$ **exist and are strictly positive** ($q_k > 0$). *(If the continued fraction terminates prematurely with a zero remainder, the last divisor is a common even/odd factor* $W(s)$ *representing symmetric roots on the* $j\omega$*-axis or symmetric LHP/RHP pairs.)*

## 11.7 Convolution and Network Response

### 11.7.1 Impulse response and transfer function

For any relaxed LTI network, the transfer function $H(s)$ and the unit impulse response $h(t)$ form an exact **Laplace transform pair**:

$$
H(s) = \mathcal{L}\{h(t)\} = \int_{0^-}^{\infty} h(t)\, e^{-s t}\, dt \qquad \Longleftrightarrow \qquad h(t) = \mathcal{L}^{-1}\{H(s)\}
$$

### 11.7.2 Convolution in time domain

By the convolution theorem ($Y(s) = H(s)X(s) \iff y(t) = h(t) * x(t)$), the zero-state output $y(t)$ for any causal input $x(t)$ ($t \ge 0$) is computed in the time domain by **flip-and-slide integration**:

$$
y(t) = \int_{0}^{t} h(\tau)\, x(t - \tau)\, d\tau = \int_{0}^{t} x(\tau)\, h(t - \tau)\, d\tau
$$

**Graphical Convolution Procedure:**

1. Plot $h(\tau)$ and $x(\tau)$ against dummy variable $\tau$.

2. **Reflect (flip)** $h(\tau)$ across the vertical axis to get $h(-\tau)$, and **shift** by $t$ to get $h(t - \tau)$ (whose leading edge sits at $\tau = t$).

3. Slide $t$ across distinct overlap intervals $(-\infty, \infty)$, multiplying $x(\tau) h(t - \tau)$ and integrating over the active overlap limits for each interval.

![Figure 11.3](./assets/Figure-11.3.png)
> *Figure 11.3: Graphical convolution procedure* $y(t) = \int_0^t x(\tau) h(t - \tau)\, d\tau$ *illustrating reflection* $h(-\tau)$*, shifting by* $t$*, and piecewise overlap integration intervals.*

### 11.7.3 Response of networks to arbitrary inputs

Convolution applies even when an input waveform $x(t)$ is given purely graphically or numerically without a closed-form Laplace transform, and directly underpins discrete-time digital signal processing and SPICE transient impulse-response simulation.

[[INDEX|← Syllabus]] | [[10-Application-of-Laplace-Transform-in-Network-Analysis|← Previous]] | [[12-Two-Port-Networks|Next →]]