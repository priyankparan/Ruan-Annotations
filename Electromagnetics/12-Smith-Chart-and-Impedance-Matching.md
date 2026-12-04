---
subject: "Electromagnetics and Antenna Theory"
topic: 12
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[11-Transmission-Lines|← Previous]] | [[13-Waveguides-and-Resonators|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 12. Smith Chart and Impedance Matching

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Smith Chart and Impedance Matching))
    Smith Chart Fundamentals
      Reflection Coefficient Mapping
      Constant-Resistance and Constant-Reactance Circles
      Normalized Impedance and Admittance
      Wavelengths Toward Generator and Load
      Constant-VSWR Circles and ZY Immittance Chart
    Impedance Matching Principles
      Maximum Power Transfer and Minimum Loss
      Matching Topologies and Bandwidth
    Quarter-Wave Transformers
      Resistive and Complex Load Matching
      Binomial and Chebyshev Multi-Section Transformers
    Transmission-Line Stub Matching
      Single-Stub Shunt and Series
      Double-Stub and Triple-Stub Tuners
    Lumped-Element and Tapered Matching
      L-Section Pi and Tee Networks
      Exponential Linear and Klopfenstein Tapers
    Microwave Network Parameters
      Scattering S-Parameters
      ABCD Chain Matrix Parameters
      Conversions Between S and Z Parameters
```

---

## 12.1 Smith Chart

Introduced by Phillip H. Smith in 1939, the **Smith chart** is a graphical polar-coordinate conformal map that transforms the entire right-half complex normalized impedance plane ($\operatorname{Re}\{z\} \ge 0$) into the interior of a unit circle ($|\Gamma| \le 1$) in the complex reflection coefficient plane. It converts cumbersome complex hyperbolic/trigonometric transmission-line algebra into intuitive geometric rotations and circle intersections.

### 12.1.1 Construction from reflection coefficient

For a lossless transmission line of characteristic impedance $Z_0$ terminated in a load impedance $Z_L = R_L + j X_L$, define the **normalized load impedance** $z_L$:

$$z_L \triangleq \frac{Z_L}{Z_0} = \frac{R_L}{Z_0} + j\frac{X_L}{Z_0} = r + jx$$

where $r \ge 0$ (for passive loads) is the normalized resistance and $x \in (-\infty, \infty)$ is the normalized reactance. Expressing the complex voltage reflection coefficient $\Gamma = \Gamma_r + j\Gamma_i$ in terms of $z = r + jx$:

$$\Gamma = \Gamma_r + j\Gamma_i = \frac{z - 1}{z + 1} \qquad \Longleftrightarrow \qquad z = r + jx = \frac{1 + \Gamma}{1 - \Gamma} = \frac{(1 + \Gamma_r) + j\Gamma_i}{(1 - \Gamma_r) - j\Gamma_i}$$

Multiplying numerator and denominator by the complex conjugate $(1 - \Gamma_r) + j\Gamma_i$ separates $z$ into its real and imaginary parts:

$$r = \frac{1 - \Gamma_r^2 - \Gamma_i^2}{(1 - \Gamma_r)^2 + \Gamma_i^2}, \qquad x = \frac{2\Gamma_i}{(1 - \Gamma_r)^2 + \Gamma_i^2}$$

### 12.1.2 Constant-resistance and constant-reactance circles

Rearranging the expressions for $r$ and $x$ by completing the square in $(\Gamma_r, \Gamma_i)$ yields two orthogonal families of circles:

1. **Constant-Resistance ($r$) Circles:**
   $$\left(\Gamma_r - \frac{r}{r + 1}\right)^2 + \Gamma_i^2 = \left(\frac{1}{r + 1}\right)^2$$
   * **Center:** $\left(\dfrac{r}{r + 1},\ 0\right)$ on the horizontal real axis.
   * **Radius:** $\dfrac{1}{r + 1}$.
   * **Key Geometric Properties:**
     * All constant-$r$ circles pass through the right-hand open-circuit point $(\Gamma_r, \Gamma_i) = (1, 0)$.
     * The $r = 0$ circle has center $(0, 0)$ and radius $1$, forming the **outer rim** of the passive Smith chart ($|\Gamma| = 1$).
     * The $r = 1$ (**unit resistance**) circle has center $(1/2, 0)$ and radius $1/2$, passing directly through the chart center $(0, 0)$ ($z = 1 + j0$, matched load).
     * As $r \to \infty$, the circle shrinks to the single point $(1, 0)$ (open circuit).

2. **Constant-Reactance ($x$) Circles (Arcs):**
   $$(\Gamma_r - 1)^2 + \left(\Gamma_i - \frac{1}{x}\right)^2 = \left(\frac{1}{x}\right)^2$$
   * **Center:** $\left(1,\ \dfrac{1}{x}\right)$ along the vertical line $\Gamma_r = 1$.
   * **Radius:** $\dfrac{1}{|x|}$.
   * **Key Geometric Properties:**
     * All constant-$x$ arcs pass through $(1, 0)$ and terminate perpendicularly on the $r = 0$ unit circle.
     * **Upper half-chart ($\Gamma_i > 0$, $x > 0$):** Inductive reactances ($+jX$).
     * **Lower half-chart ($\Gamma_i < 0$, $x < 0$):** Capacitive reactances ($-jX$).
     * **Horizontal diameter ($\Gamma_i = 0$, $x = 0$):** Purely resistive axis ($r \in [0, \infty)$), with $(\Gamma_r, \Gamma_i) = (-1, 0)$ representing the short circuit ($z = 0$) and $(+1, 0)$ representing the open circuit ($z \to \infty$).

> [!important] Key Fact
> **Conformal Orthogonality:** Because $\Gamma(z) = (z - 1)/(z + 1)$ is an analytic bilinear (Möbius) transformation, angles are preserved everywhere: every constant-$r$ circle intersects every constant-$x$ arc at an **exact $90^\circ$ right angle**!

![Figure 12.1](./assets/Figure-12.1.png)
> *Figure 12.1: Conformal mapping from the right-half normalized impedance plane $z = r + jx$ ($\operatorname{Re}\{z\} \ge 0$) onto the unit-disk complex reflection coefficient plane $\Gamma = \Gamma_r + j\Gamma_i$ ($|\Gamma| \le 1$), highlighting orthogonal constant-resistance circles ($r = 0, 0.5, 1, 2$) and constant-reactance arcs ($x = 0, \pm 0.5, \pm 1, \pm 2$).*

### 12.1.3 Normalized impedance and admittance

* **Normalized Impedance:** $z = \dfrac{Z}{Z_0} = r + jx$.
* **Normalized Admittance:** $y = \dfrac{Y}{Y_0} = Z_0 Y = \dfrac{1}{z} = g + jb$, where $g = G/Y_0 \ge 0$ is normalized conductance and $b = B/Y_0$ is normalized susceptance.

### 12.1.4 Wavelengths toward generator and load

Along a lossless line, the reflection coefficient at electrical distance $d/\lambda$ from the load is $\Gamma(d) = |\Gamma_L| e^{j(\theta_\Gamma - 4\pi d/\lambda)}$:

1. **Wavelengths Toward Generator (WTG — Clockwise):** Increasing $d$ (moving from load toward generator) subtracts phase $2\beta d = \frac{4\pi d}{\lambda}$, rotating the point **clockwise** along a circle of constant radius $|\Gamma|$ centered at $(0, 0)$. One complete $360^\circ$ revolution equals **$0.50\lambda$** ($\lambda/2$), and a $180^\circ$ half-turn equals **$0.25\lambda$** ($\lambda/4$).
2. **Wavelengths Toward Load (WTL — Counter-Clockwise):** Moving from generator toward load adds phase $+2\beta d$, rotating the point **counter-clockwise** along the same constant-$|\Gamma|$ circle.

### 12.1.5 Constant-VSWR circles

A circle centered at the Smith chart origin $(0, 0)$ with radius $R_\Gamma = |\Gamma_L|$ is a **constant-VSWR circle**:

1. **Right Real-Axis Intersection ($\Gamma_r = +|\Gamma_L|$, $x = 0$):**
   $$r_{\max} = \frac{1 + |\Gamma_L|}{1 - |\Gamma_L|} = \text{VSWR} \qquad (\text{location of } V_{\max},\ I_{\min},\ Z_{\max} = Z_0 \cdot \text{VSWR})$$
2. **Left Real-Axis Intersection ($\Gamma_r = -|\Gamma_L|$, $x = 0$):**
   $$r_{\min} = \frac{1 - |\Gamma_L|}{1 + |\Gamma_L|} = \frac{1}{\text{VSWR}} \qquad (\text{location of } V_{\min},\ I_{\max},\ Z_{\min} = Z_0 / \text{VSWR})$$

### 12.1.6 Impedance to admittance conversion

From $y = \frac{1}{z} = \frac{1 - \Gamma}{1 + \Gamma}$, the reflection coefficient evaluated at $y$ is simply the negative of $\Gamma(z)$:

$$\Gamma(y) = -\Gamma(z) = \Gamma(z)\,e^{\pm j\pi}$$

Geometrically, **normalized admittance $y_L = 1/z_L$ lies diametrically opposite ($180^\circ$ rotation, or $\lambda/4$ shift along the constant-VSWR circle) from normalized impedance $z_L$**!

![Figure 12.2](./assets/Figure-12.2.png)
> *Figure 12.2: Smith chart navigation showing a constant-VSWR circle of radius $|\Gamma_L|$, outer Wavelengths Toward Generator (WTG, clockwise) and Wavelengths Toward Load (WTL, counter-clockwise) scales, $180^\circ$ ($\lambda/4$) diametral inversion between $z_L$ and $y_L = 1/z_L$, and real-axis intercepts $r_{\max} = \text{VSWR}$ and $r_{\min} = 1/\text{VSWR}$.*

### 12.1.7 Finding input impedance using the chart

1. Normalize the load impedance $z_L = Z_L / Z_0$ and plot point $P_1$ at the intersection of the $r_L$ circle and $x_L$ arc.
2. Draw a constant-VSWR circle centered at $(0, 0)$ passing through $P_1$, and read the initial WTG scale angle $\ell_1$ (in wavelengths) along the ray from $(0, 0)$ through $P_1$.
3. Advance **clockwise** around the constant-VSWR circle by $\Delta\ell = d/\lambda$ to reach $\ell_2 = (\ell_1 + d/\lambda) \pmod{0.50\lambda}$ at point $P_2$.
4. Read $z_{\text{in}}(d) = r_{\text{in}} + j x_{\text{in}}$ at $P_2$ and denormalize: $Z_{\text{in}}(d) = Z_0\,z_{\text{in}}(d)$.

### 12.1.8 Finding VSWR, reflection coefficient, and maxima

* **VSWR:** Read directly where the constant-VSWR circle crosses the positive real axis ($r \ge 1$).
* **Reflection Coefficient ($\Gamma_L = |\Gamma_L|\angle\theta_\Gamma$):** Magnitude $|\Gamma_L|$ is the radial distance from $(0, 0)$ to $z_L$ normalized to the unit-circle radius (or $\frac{\text{VSWR}-1}{\text{VSWR}+1}$); phase angle $\theta_\Gamma$ is read directly on the inner "Angle of Reflection Coefficient in Degrees" peripheral scale.
* **Distance to First $V_{\max}$ ($d_{\max}$):** Clockwise WTG arc distance from $z_L$ to the positive real axis ($r_{\max} = \text{VSWR}$).
* **Distance to First $V_{\min}$ ($d_{\min}$):** Clockwise WTG arc distance from $z_L$ to the negative real axis ($r_{\min} = 1/\text{VSWR}$).

### 12.1.9 Admittance Smith chart and ZY chart

If the Smith chart is used directly as an **admittance chart** ($y = g + jb$ plotted at $\Gamma(z)$ rather than $-\Gamma(z)$), the grid reflects horizontally ($\Gamma_r \to -\Gamma_r$, $\Gamma_i \to -\Gamma_i$):

* **Constant-$g$ circles:** Centers at $\left(-\frac{g}{g+1}, 0\right)$, radii $\frac{1}{g+1}$, all passing through $(-1, 0)$ (open circuit $y = 0$).
* **Constant-$b$ arcs:** Upper half-chart represents **capacitive susceptance ($+jb > 0$)**; lower half-chart represents **inductive susceptance ($-jb < 0$)**.
* **Immittance ($ZY$) Chart:** Superimposing both the red/solid $Z$-grid $(r, x)$ and the rotated blue/dashed $Y$-grid $(g, b)$ on the same unit disk allows alternating directly between **series elements** (moving along constant-$r$ circles) and **shunt elements** (moving along constant-$g$ circles) without performing $180^\circ$ rotations!

![Figure 12.3](./assets/Figure-12.3.png)
> *Figure 12.3: Combined immittance ($ZY$) Smith chart overlaying the solid impedance grid ($r, x$ circles) and rotated dashed admittance grid ($g, b$ circles), illustrating orthogonal trajectories for series reactance additions (along constant-$r$) and shunt susceptance additions (along constant-$g$).*

---


![Figure 12.10](./assets/Figure-12.10.png)
> *Figure 12.10: Beginner anatomy of a Smith Chart highlighting the five core landmarks before adding the full grid: matched center ($z = 1$), short circuit ($z = 0$), open circuit ($z = \infty$), upper inductive half ($+jx$), and lower capacitive half ($-jx$).*

## 12.2 Impedance Matching Principles

### 12.2.1 Need for impedance matching

An **impedance matching network** is a lossless reactive two-port network inserted between a load impedance $Z_L$ and a transmission line of characteristic impedance $Z_0$ so that the input impedance looking into the matching network equals $Z_0$ ($\Gamma_{\text{in}} = 0$, $\text{VSWR} = 1$ on the main feed line). Impedance matching is critical in RF and microwave systems for four reasons:

1. **Maximum Power Delivery:** Eliminates reflected power ($|\Gamma|^2 P_{\text{inc}}$) so 100% of incident wave power reaches the load.
2. **Minimum Feed-Line Attenuation:** High VSWR creates current antinodes that increase $I^2 R$ conductor and dielectric losses along long feed lines.
3. **Optimal Receiver Sensitivity (SNR):** Low-noise amplifiers (LNAs) and antennas require conjugate/characteristic matching to minimize noise figure and signal loss.
4. **High-Power Reliability & Source Stability:** Prevents high-voltage standing-wave peaks from causing dielectric breakdown/arcing and prevents reflected waves from pulling oscillator frequencies or damaging power amplifiers.

### 12.2.2 Matching network types

| Matching Technique | Circuit Elements | Tuning Degrees of Freedom | Typical Operating Bandwidth | Primary Application Domain |
| :--- | :--- | :--- | :--- | :--- |
| **Quarter-Wave Transformer** | Cascaded $\lambda/4$ transmission line section(s) | Characteristic impedance(s) $Z_1, Z_2, \dots$ | Narrow (single-section) to wide (multi-section) | PCB interconnects, antenna arrays, stepped coaxial lines |
| **Single-Stub Tuner** | Main line segment $d$ + 1 open/short stub $l$ | Position $d$ and stub length $l$ | Narrow | Microstrip circuits, adjustable waveguide/coax tuners |
| **Double / Triple-Stub Tuner** | Fixed-spacing shunt stubs ($l_1, l_2[, l_3]$) | Stub lengths $l_1, l_2[, l_3]$ at fixed locations | Narrow | Laboratory coaxial slotted-line/stub tuners |
| **Lumped $L$, $\Pi$, $\text{T}$ Networks** | Discrete inductors $L$ and capacitors $C$ | $2$ elements ($L$) or $3$ elements ($\Pi, \text{T}$ with $Q$ control) | Moderate / controllable via loaded $Q$ | RFICs, VHF/UHF amplifiers, transceiver front-ends |
| **Continuously Tapered Line** | Smoothly varying line width/impedance $Z(z)$ | Taper profile $Z(z)$ and physical length $L$ | Very wide (high-pass above cutoff) | Ultra-wideband (UWB) transitions, millimeter-wave feeds |

### 12.2.3 Bandwidth of matching

Because reactive elements ($j\omega L$, $\frac{1}{j\omega C}$) and transmission-line electrical lengths ($\beta l = \frac{2\pi f l}{v_p}$) vary with frequency $f$, exact matching ($\Gamma = 0$) generally occurs only at a discrete center frequency $f_0$. The **fractional matching bandwidth** is defined as:

$$\frac{\Delta f}{f_0} = \frac{f_2 - f_1}{f_0} \qquad \text{such that } |\Gamma(f)| \le \Gamma_m \ \big(\text{or } \text{VSWR}(f) \le S_m\big) \ \forall f \in [f_1, f_2]$$

> [!important] Key Fact
> **Bode-Fano Fundamental Limit:** For any reactive load (e.g., parallel $RC$ or series $RL$), the integral $\int_0^\infty \ln\frac{1}{|\Gamma(\omega)|}\,d\omega \le \frac{\pi}{R C}$ is bounded by a physical constant. Consequently, **one cannot simultaneously achieve both zero reflection ($|\Gamma| \to 0$) and infinite bandwidth**—achieving wider bandwidth requires accepting a nonzero passband reflection ripple $\Gamma_m > 0$!

---


![Figure 12.9](./assets/Figure-12.9.png)
> *Figure 12.9: Impedance matching concept showing maximum power transfer ($Z_{in} = Z_s^*$) via L-section, quarter-wave transformer, and single-stub matching.*

## 12.3 Quarter-Wave Transformer Matching

### 12.3.1 Design for resistive load

To match a purely resistive load $Z_L = R_L$ to a lossless feed line of characteristic impedance $Z_0$ at design frequency $f_0$, insert a quarter-wavelength transmission line section ($l = \lambda_0 / 4$, $\theta_0 = \beta_0 l = \pi/2$) of characteristic impedance $Z_1$:

$$Z_{\text{in}}(f_0) = \frac{Z_1^2}{R_L} = Z_0 \implies Z_1 = \sqrt{Z_0 R_L}$$

* **Off-Center Frequency Response ($\theta = \beta l = \frac{\pi}{2}\frac{f}{f_0}$):**
  At an arbitrary frequency $f$, $Z_{\text{in}}(\theta) = Z_1\frac{R_L + j Z_1 \tan\theta}{Z_1 + j R_L \tan\theta}$, yielding input reflection magnitude:
  $$|\Gamma(\theta)| = \left|\frac{Z_{\text{in}}(\theta) - Z_0}{Z_{\text{in}}(\theta) + Z_0}\right| = \frac{|R_L - Z_0|}{\sqrt{(R_L + Z_0)^2 + 4 Z_0 R_L \cot^2\theta}} \approx \frac{|R_L - Z_0|}{2\sqrt{Z_0 R_L}}|\cos\theta| \quad (\text{near } \theta = \pi/2)$$
* **Fractional Bandwidth for Maximum Reflection $\Gamma_m$:**
  $$\frac{\Delta f}{f_0} = 2 - \frac{4}{\pi}\arccos\!\left[\frac{\Gamma_m}{\sqrt{1 - \Gamma_m^2}}\frac{2\sqrt{Z_0 R_L}}{|R_L - Z_0|}\right]$$

### 12.3.2 Design for complex load

A quarter-wave transformer requires a **purely real** load impedance. To match an arbitrary **complex load** $Z_L = R_L + j X_L$ using a single $\lambda/4$ section:

1. **Method 1 (Series Feed-Line Rotation):** Connect a section of the main transmission line ($Z_0$) of electrical length $d_1$ directly to $Z_L$ so that $Z_{\text{in}}(d_1) = R_{\text{in}}$ is purely real (corresponding to rotating $z_L$ clockwise on the Smith chart to either $r_{\max} = \text{VSWR}$ or $r_{\min} = 1/\text{VSWR}$). Then insert a $\lambda/4$ transformer of impedance $Z_1 = \sqrt{Z_0 R_{\text{in}}}$.
2. **Method 2 (Reactive Stub Cancellation):** Place a short shunt or series reactive stub directly at the load to cancel $jX_L$ (or $jB_L$), leaving a pure resistance $R'$, then match $R'$ to $Z_0$ via $Z_1 = \sqrt{Z_0 R'}$.

### 12.3.3 Multi-section transformers: binomial and Chebyshev

When a single $\lambda/4$ section provides insufficient bandwidth (especially for large impedance ratios $R_L / Z_0$), cascade **$N$ quarter-wave sections** ($l = \lambda_0 / 4$ each) with monotonically stepped characteristic impedances $Z_0, Z_1, Z_2, \dots, Z_N, Z_{N+1} = R_L$.

By the **theory of small reflections**, the partial reflection coefficient at junction $n$ is $\Gamma_n = \frac{Z_{n+1} - Z_n}{Z_{n+1} + Z_n} \approx \frac{1}{2}\ln\left(\frac{Z_{n+1}}{Z_n}\right)$. For a symmetric transformer ($\Gamma_n = \Gamma_{N-n}$), total input reflection is:

$$\Gamma(\theta) \approx \sum_{n=0}^{N} \Gamma_n e^{-j 2n\theta} = e^{-j N\theta}\Big[\Gamma_0 e^{jN\theta} + \Gamma_1 e^{j(N-2)\theta} + \cdots + \Gamma_N e^{-jN\theta}\Big]$$

1. **Binomial (Maximally Flat) Multi-Section Transformer:**
   * **Design Criterion:** Sets $\Gamma(\theta)$ and its first $N - 1$ derivatives with respect to $\theta$ equal to zero at center frequency $\theta = \pi/2$:
     $$\Gamma(\theta) = A\big(1 + e^{-j2\theta}\big)^N = 2^N A\,e^{-jN\theta}\cos^N\theta$$
   * **Junction Weights:** Expanding $(1 + e^{-j2\theta})^N$ via binomial coefficients $C_n^N = \dfrac{N!}{n!(N-n)!}$ gives:
     $$\Gamma_n = C_n^N A, \qquad A = 2^{-N}\frac{R_L - Z_0}{R_L + Z_0} \approx 2^{-(N+1)}\ln\!\left(\frac{R_L}{Z_0}\right) \implies \ln\!\left(\frac{Z_{n+1}}{Z_n}\right) \approx 2^{-N} C_n^N \ln\!\left(\frac{R_L}{Z_0}\right)$$
   * **Response:** Smooth, monotonic passband centered at $f_0$ with zero ripple, at the cost of narrower bandwidth than Chebyshev.

2. **Chebyshev (Equal-Ripple) Multi-Section Transformer:**
   * **Design Criterion:** Trades zero center-frequency reflection for **equal-ripple passband oscillation** bounded by $|\Gamma(\theta)| \le \Gamma_m$ over $\theta \in [\theta_m, \pi - \theta_m]$ by equating $\Gamma(\theta)$ to the $N$-th order Chebyshev polynomial $T_N(x)$:
     $$\Gamma(\theta) = A\,e^{-jN\theta}\,T_N(\sec\theta_m \cos\theta), \qquad A = \frac{R_L - Z_0}{R_L + Z_0}\frac{1}{T_N(\sec\theta_m)} \approx \frac{1}{2}\ln\!\left(\frac{R_L}{Z_0}\right)\frac{1}{T_N(\sec\theta_m)}$$
     where $T_1(x) = x$, $T_2(x) = 2x^2 - 1$, $T_3(x) = 4x^3 - 3x$, and $T_N(x) = 2x T_{N-1}(x) - T_{N-2}(x)$.
   * **Band-Edge Angle & Bandwidth:** Setting $\Gamma_m = |A|$ determines $\sec\theta_m = \cosh\!\left[\frac{1}{N}\operatorname{arcosh}\!\left(\frac{|\ln(R_L/Z_0)|}{2\Gamma_m}\right)\right]$, giving fractional bandwidth $\frac{\Delta f}{f_0} = 2 - \frac{4\theta_m}{\pi}$—significantly wider than a Binomial transformer of the same order $N$!

![Figure 12.4](./assets/Figure-12.4.png)
> *Figure 12.4: Quarter-wave impedance transformers: (a) single-section transformer ($Z_1 = \sqrt{Z_0 R_L}$) for resistive load, (b) series line-length shift $d_1$ plus $\lambda/4$ transformer for complex load $Z_L$, and (c) reflection magnitude $|\Gamma(f)|$ versus normalized frequency $f/f_0$ comparing single-section, Binomial (maximally flat), and Chebyshev (equal-ripple) multi-section designs.*

---

## 12.4 Stub Matching

**Stub matching** uses one or more short-circuited or open-circuited transmission line segments (**stubs**) of fixed characteristic impedance $Z_0$ connected in shunt or series to cancel reactive components without requiring non-standard line impedances.

### 12.4.1 Single-stub matching: shunt

In **single-shunt-stub tuning**, a main line section of length $d$ transforms normalized load admittance $y_L$ onto the unit conductance circle ($y(d) = 1 + j b$), and a shunt stub of length $l$ connected at distance $d$ supplies equal and opposite susceptance $b_s = -b$ so $y_{\text{total}} = (1 + jb) - jb = 1$:

1. **Analytical Distance $d$ from Load:** Setting $\operatorname{Re}\{Y_{\text{in}}(d)\} = Y_0 = 1/Z_0$ yields a quadratic equation in $t = \tan(\beta d)$:
   $$t = \begin{cases} \dfrac{X_L \pm \sqrt{R_L\big[(Z_0 - R_L)^2 + X_L^2\big]/Z_0}}{R_L - Z_0}, & R_L \ne Z_0 \\[10pt] -\dfrac{X_L}{2 Z_0}, & R_L = Z_0 \end{cases}$$
   giving two distinct physical positions $d/\lambda \in [0, 0.5)$:
   $$\frac{d}{\lambda} = \begin{cases} \dfrac{1}{2\pi}\arctan(t), & t \ge 0 \\[8pt] \dfrac{1}{2} + \dfrac{1}{2\pi}\arctan(t), & t < 0 \end{cases}$$
2. **Stub Susceptance $B$ and Stub Length $l$:** At each valid position $d$, the residual line susceptance is $B = \dfrac{R_L^2 t - (Z_0 - X_L t)(X_L + Z_0 t)}{Z_0\big[R_L^2 + (X_L + Z_0 t)^2\big]}$. Requiring stub susceptance $B_s = -B$ gives:
   * **Short-Circuited Shunt Stub ($Y_{\text{sc}} = -j Y_0 \cot(\beta l)$):** $\dfrac{l_{\text{sc}}}{\lambda} = \dfrac{1}{2\pi}\arctan\!\left(\dfrac{1}{B Z_0}\right)$ (add $1/2$ if negative).
   * **Open-Circuited Shunt Stub ($Y_{\text{oc}} = +j Y_0 \tan(\beta l)$):** $\dfrac{l_{\text{oc}}}{\lambda} = \dfrac{1}{2\pi}\arctan(-B Z_0)$ (add $1/2$ if negative).

### 12.4.2 Single-stub matching: series

In **single-series-stub tuning**, a main line section of length $d$ rotates normalized load impedance $z_L$ onto the **unit resistance circle** ($z(d) = 1 + j x$), and a series open- or short-circuited stub of length $l$ provides normalized reactance $x_s = -x$ so $z_{\text{total}} = (1 + jx) - jx = 1$.

* **Practical Topology Selection:** **Shunt stubs** are preferred in coaxial lines and rectangular waveguides (easier to fabricate without breaking the center conductor), whereas **series open-circuited stubs** are widely used in microstrip and coplanar circuits (avoiding through-substrate ground vias).

### 12.4.3 Double-stub matching

Because single-stub matching requires placing the stub at a load-dependent distance $d$, it is impractical for fixed laboratory tuners. A **double-stub tuner** places two shunt stubs at **fixed positions** separated by electrical spacing $d$ (typically $d = \lambda/8$ or $3\lambda/8$; $d = \lambda/2$ is avoided because stubs become degenerate):

1. Rotate the $g = 1$ unit conductance circle **counter-clockwise (toward the load)** by angle $2\beta d$ around the Smith chart center to form the **rotated conductance circle** (with center $\left(-\frac{1}{2}\cos(2\beta d),\ \frac{1}{2}\sin(2\beta d)\right)$ and radius $1/2$).
2. Transform $y_L$ across the initial line segment $d_0$ to the plane of Stub 1, giving $y_1 = g_1 + j b_1$.
3. Stub 1 adds pure susceptance $+j b_1'$ along the constant-$g_1$ circle to land on one of the two intersections with the **rotated $g = 1$ circle**.
4. Transforming across spacing $d$ (clockwise by $2\beta d$) carries that intersection onto the **$g = 1$ circle** at $y_2' = 1 + j b_2'$, and Stub 2 adds susceptance $b_2 = -b_2'$ to reach $(1, 0)$.

> [!warning] Common Pitfall
> **Double-Stub Forbidden Region:** Because constant-$g_1$ circles with $g_1 > g_{\max}$ never intersect the rotated $g = 1$ circle, a double-stub tuner **cannot match loads whose normalized conductance at Stub 1 exceeds**:
> $$g_1 > g_{\max} = \frac{1}{\sin^2(\beta d)}$$
> *(For standard $d = \lambda/8$ or $3\lambda/8$, $\sin^2(\pi/4) = 0.5 \implies g_{\max} = 2$.)*

### 12.4.4 Triple-stub matching (overview)

Adding a **third shunt stub** at a fixed spacing (e.g., $\lambda/4$ or $3\lambda/8$ ahead of the double-stub pair) allows the first stub to shift any load admittance *out* of the forbidden region ($g > g_{\max}$) of the remaining two-stub section—**completely eliminating the forbidden region** so that **100% of passive load impedances** on the Smith chart can be matched!

![Figure 12.5](./assets/Figure-12.5.png)
> *Figure 12.5: Transmission-line stub matching topologies: (a) single shunt stub at distance $d$ from load, (b) single series stub at distance $d$ from load, (c) fixed-spacing double-stub tuner showing spacing $d$, and (d) triple-stub tuner eliminating the double-stub forbidden conductance region.*

### 12.4.5 Design using Smith chart

| Step | Single-Shunt-Stub Smith Chart Procedure | Single-Series-Stub Smith Chart Procedure |
| :--- | :--- | :--- |
| **1. Plot Load** | Plot $z_L = Z_L / Z_0$, draw constant-VSWR circle, and invert $180^\circ$ ($\lambda/4$) to find $y_L = 1/z_L$. | Plot $z_L = Z_L / Z_0$ directly and draw the constant-VSWR circle. |
| **2. Rotate to Unity Circle** | Move **clockwise (WTG)** along the VSWR circle from $y_L$ to the two intersections with the **$g = 1$ circle**: $y(d) = 1 \pm j b$. Read distance $d/\lambda$. | Move **clockwise (WTG)** along the VSWR circle from $z_L$ to the two intersections with the **$r = 1$ circle**: $z(d) = 1 \pm j x$. Read distance $d/\lambda$. |
| **3. Cancel Susceptance / Reactance** | Select stub susceptance $b_s = \mp b$ on the outer $g = 0$ rim; measure clockwise WTG arc from short ($y \to \infty$, right) or open ($y = 0$, left) to $b_s$ to get stub length $l/\lambda$. | Select stub reactance $x_s = \mp x$ on the outer $r = 0$ rim; measure clockwise WTG arc from short ($z = 0$, left) or open ($z \to \infty$, right) to $x_s$ to get stub length $l/\lambda$. |

---

## 12.5 Lumped-Element Matching

At frequencies below a few gigahertz (and inside compact RFICs/PCBs where $\lambda/4$ stubs are physically too large), matching networks are built from discrete **lumped inductors ($L$) and capacitors ($C$)**.

### 12.5.1 L-section matching

An **L-section network** uses two reactive elements (one series $jX$, one shunt $jB$) to match a complex load $Z_L = R_L + j X_L$ to real impedance $Z_0$:

1. **Topology 1 — Load Inside $r = 1$ Circle ($R_L > Z_0$, or outside $g = 1$ circle):**
   Connect **shunt susceptance $jB$** directly across $Z_L$ first (stepping down the equivalent series resistance to $Z_0$), followed by **series reactance $jX$**:
   $$B = \frac{X_L \pm \sqrt{R_L / Z_0}\sqrt{R_L^2 + X_L^2 - Z_0 R_L}}{R_L^2 + X_L^2}, \qquad X = \frac{1}{B} + \frac{X_L Z_0}{R_L} - \frac{Z_0}{B R_L}$$
   * **Special Case — Purely Resistive Load ($R_L > Z_0$, $X_L = 0$):**
     $$Q = \sqrt{\frac{R_L}{Z_0} - 1}, \qquad B = \pm\frac{Q}{R_L}, \qquad X = \mp Q Z_0$$
2. **Topology 2 — Load Inside $g = 1$ Circle ($R_L < Z_0$, or outside $r = 1$ circle):**
   Connect **series reactance $jX$** in series with $Z_L$ first (stepping up the equivalent parallel resistance to $Z_0$), followed by **shunt susceptance $jB$**:
   $$X = \pm\sqrt{R_L(Z_0 - R_L)} - X_L, \qquad B = \pm\frac{\sqrt{(Z_0 - R_L)/R_L}}{Z_0}$$
   * **Special Case — Purely Resistive Load ($R_L < Z_0$, $X_L = 0$):**
     $$Q = \sqrt{\frac{Z_0}{R_L} - 1}, \qquad X = \pm Q R_L, \qquad B = \mp\frac{Q}{Z_0}$$

*(Notice that each topology offers **two conjugate solutions**: a **low-pass** configuration [series $L$, shunt $C$] that attenuates high-frequency harmonics, and a **high-pass** configuration [series $C$, shunt $L$] that blocks DC bias!)*

### 12.5.2 Pi and T matching networks

In a two-element L-network matching $R_1$ to $R_2$, the loaded quality factor $Q = \sqrt{\frac{\max(R_1, R_2)}{\min(R_1, R_2)} - 1}$ is fixed solely by the impedance ratio, leaving no control over bandwidth. Adding a third reactive element creates a **$\Pi$ (Pi)** or **$\text{T}$ (Tee)** network modeled as **two back-to-back L-sections** meeting at a fictitious **virtual intermediate resistance $R_v$**:

1. **$\Pi$ (Pi) Network (Shunt–Series–Shunt):**
   * Steps both $R_1$ and $R_2$ **down** to a smaller virtual resistance $R_v < \min(R_1, R_2)$.
   * Loaded $Q$ is set freely by choosing $R_v$: $Q = \sqrt{\dfrac{\max(R_1, R_2)}{R_v} - 1}$ (allowing higher $Q$ and narrower bandwidth than an L-section).
2. **$\text{T}$ (Tee) Network (Series–Shunt–Series):**
   * Steps both $R_1$ and $R_2$ **up** to a larger virtual resistance $R_v > \max(R_1, R_2)$.
   * Loaded $Q$ is set by $Q = \sqrt{\dfrac{R_v}{\min(R_1, R_2)} - 1}$.

### 12.5.3 Matching using Smith chart

On a **$ZY$ immittance Smith chart**, lumped-element additions follow four deterministic circular arcs (with angular frequency $\omega = 2\pi f$):

| Lumped Element Added | Smith Chart Grid Followed | Direction of Trajectory Toward Generator | Element Value Calculation |
| :--- | :--- | :--- | :--- |
| **Series Inductor ($+j\omega L$)** | Constant-$r$ circle | **Clockwise** (upward into $+jx$) | $L = \dfrac{Z_0\,\Delta x}{\omega}$ |
| **Series Capacitor ($-j/\omega C$)** | Constant-$r$ circle | **Counter-clockwise** (downward into $-jx$) | $C = \dfrac{1}{\omega Z_0\,|\Delta x|}$ |
| **Shunt Capacitor ($+j\omega C$)** | Constant-$g$ circle | **Clockwise** (upward into $+jb$) | $C = \dfrac{\Delta b}{\omega Z_0}$ |
| **Shunt Inductor ($-j/\omega L$)** | Constant-$g$ circle | **Counter-clockwise** (downward into $-jb$) | $L = \dfrac{Z_0}{\omega\,|\Delta b|}$ |

![Figure 12.6](./assets/Figure-12.6.png)
> *Figure 12.6: Lumped-element impedance matching networks: (a) two-element L-section networks for $R_L < Z_0$ and $R_L > Z_0$, (b) three-element $\Pi$ and $\text{T}$ networks using virtual resistance $R_v$ for independent $Q$ control, and (c) $ZY$ Smith chart trajectories illustrating series-element motion along constant-$r$ and shunt-element motion along constant-$g$.*

---

## 12.6 Tapered Lines

Instead of discrete quarter-wave steps, a **tapered transmission line** transitions smoothly and continuously from characteristic impedance $Z_0$ at $z = 0$ to $R_L$ at $z = L$ by gradually varying conductor width or spacing along $z \in [0, L]$.

Integrating incremental reflections $d\Gamma_0 = \frac{1}{2}\frac{d(\ln Z)}{dz}\,dz$ from $z = 0$ to $z = L$ gives the **small-reflection integral** for input reflection coefficient $\Gamma(\beta)$:

$$\Gamma(\beta) = \frac{1}{2} \int_0^L e^{-j 2\beta z} \frac{d}{dz}\ln\!\left(\frac{Z(z)}{Z_0}\right) dz$$

### 12.6.1 Exponential and linear tapers

1. **Exponential Taper:**
   * **Impedance Profile:** $Z(z) = Z_0\,e^{a z}$ ($0 \le z \le L$), where $a = \dfrac{1}{L}\ln\!\left(\dfrac{R_L}{Z_0}\right)$ gives constant logarithmic slope $\dfrac{d\ln Z}{dz} = a$.
   * **Input Reflection Response:**
     $$\Gamma(\beta) = \frac{1}{2}\ln\!\left(\frac{R_L}{Z_0}\right) e^{-j\beta L} \frac{\sin(\beta L)}{\beta L} \implies |\Gamma(\beta L)| = \frac{1}{2}\left|\ln\!\left(\frac{R_L}{Z_0}\right)\right|\left|\frac{\sin(\beta L)}{\beta L}\right|$$
   * **Characteristic:** High-pass matching behavior—reflection drops below $\sim 0.22\,|\Gamma(0)|$ for all electrical lengths $L > \lambda / 2$ ($\beta L > \pi$), with first null at $L = \lambda / 2$.

2. **Linear and Triangular Tapers:**
   * **Linear Taper:** $Z(z) = Z_0 + \left(\frac{R_L - Z_0}{L}\right)z$ varies characteristic impedance linearly with distance (simple to machine/layout, slightly higher low-frequency reflection than exponential).
   * **Triangular Taper:** Sets $\frac{d\ln Z}{dz}$ as a symmetric triangle peaking at $z = L/2$, yielding $|\Gamma(\beta L)| = \frac{1}{2}\left|\ln\!\left(\frac{R_L}{Z_0}\right)\right|\left[\frac{\sin(\beta L/2)}{\beta L/2}\right]^2$—achieving much faster sidelobe decay ($\propto (\beta L)^{-2}$) at the expense of doubling the first-null length to $L = \lambda$.

### 12.6.2 Klopfenstein taper

Obtained as the continuous $N \to \infty$ limit of a multi-section Chebyshev transformer, the **Klopfenstein taper** is mathematically **optimal**: for any specified maximum passband reflection ripple $\Gamma_m$, it achieves the **shortest possible physical length $L$** (and conversely, for a fixed length $L$, it yields the **lowest possible maximum passband reflection $\Gamma_m$**):

$$\ln Z(z) = \frac{1}{2}\ln(Z_0 R_L) + \frac{\Gamma_0}{\cosh A}\,A^2\,\phi\!\left(\frac{2z}{L} - 1,\ A\right), \qquad 0 \le z \le L$$

where $\Gamma_0 = \frac{1}{2}\ln\!\left(\frac{R_L}{Z_0}\right)$, $\cosh A = \dfrac{\Gamma_0}{\Gamma_m}$, and $\phi(x, A) \triangleq \int_0^x \frac{I_1\!\left(A\sqrt{1 - y^2}\right)}{A\sqrt{1 - y^2}}\,dy$ ($I_1$ is the modified Bessel function of the first kind of order $1$).

* **Passband Equal-Ripple Response ($\beta L \ge A$):**
  $$\Gamma(\beta) = \Gamma_0\,e^{-j\beta L}\frac{\cos\sqrt{(\beta L)^2 - A^2}}{\cosh A} \implies |\Gamma_{\max}| = \frac{\Gamma_0}{\cosh A} = \Gamma_m \quad \forall \beta L \ge A$$
  *(Note that the Klopfenstein profile exhibits small finite impedance steps at $z = 0$ and $z = L$ responsible for its optimal equal-ripple cutoff.)*

![Figure 12.7](./assets/Figure-12.7.png)
> *Figure 12.7: Continuously tapered transmission-line matching sections of length $L$ from $Z_0$ to $R_L$: (a) spatial impedance profiles $Z(z)/Z_0$ and (b) input reflection magnitude $|\Gamma|$ versus electrical length $\beta L$ comparing exponential, triangular, and optimal equal-ripple Klopfenstein tapers.*

---

## 12.7 Microwave Network Parameters

At microwave frequencies, low-frequency open-circuit ($Z$) and short-circuit ($Y$) measurements fail because parasitic lead inductances/capacitances prevent ideal opens/shorts and active devices (BJTs, FETs) oscillate under open/short terminations. Instead, microwave circuits are characterized using **Scattering ($S$) parameters** (defined via traveling power waves) and **ABCD parameters** (defined for cascaded networks).

### 12.7.1 S-parameters

For an $N$-port microwave network with reference port impedances $Z_{01}, Z_{02}, \dots, Z_{0N}$ (usually $Z_0 = 50\ \Omega$), define the **normalized incident wave** $a_n$ and **normalized reflected (emerging) wave** $b_n$ at port $n$:

$$a_n \triangleq \frac{V_n^+}{\sqrt{Z_{0n}}}, \qquad b_n \triangleq \frac{V_n^-}{\sqrt{Z_{0n}}} \qquad \left[\sqrt{\text{W}}\right]$$

For a two-port network ($N = 2$), the **Scattering Matrix $[S]$** relates emerging waves $[b]$ to incident waves $[a]$:

$$\begin{bmatrix} b_1 \\ b_2 \end{bmatrix} = \begin{bmatrix} S_{11} & S_{12} \\ S_{21} & S_{22} \end{bmatrix} \begin{bmatrix} a_1 \\ a_2 \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{aligned} b_1 &= S_{11} a_1 + S_{12} a_2 \\ b_2 &= S_{21} a_1 + S_{22} a_2 \end{aligned}$$

Each $S$-parameter is measured by driving one port while terminating **all other ports in matched loads** ($Z_{0k} = Z_0 \implies a_k = 0$):

* **$S_{11} = \left.\dfrac{b_1}{a_1}\right|_{a_2 = 0}$:** Input reflection coefficient at Port 1 with Port 2 matched ($\text{Return Loss} = -20\log_{10}|S_{11}|\ \text{dB}$).
* **$S_{21} = \left.\dfrac{b_2}{a_1}\right|_{a_2 = 0}$:** Forward transmission gain from Port 1 to Port 2 ($\text{Insertion Loss} = -20\log_{10}|S_{21}|\ \text{dB}$, $\text{Gain} = 20\log_{10}|S_{21}|\ \text{dB}$).
* **$S_{12} = \left.\dfrac{b_1}{a_2}\right|_{a_1 = 0}$:** Reverse transmission (isolation) from Port 2 to Port 1.
* **$S_{22} = \left.\dfrac{b_2}{a_2}\right|_{a_1 = 0}$:** Output reflection coefficient at Port 2 with Port 1 matched.

**Fundamental $[S]$-Matrix Properties:**
1. **Reciprocal Network:** $[S]^T = [S]$ ($S_{12} = S_{21}$).
2. **Symmetrical Network:** $S_{11} = S_{22}$ and $S_{12} = S_{21}$.
3. **Lossless Network (Unitary Matrix $[S]^\dagger [S] = [I]$):** Total emerging power equals total incident power, requiring:
   $$|S_{11}|^2 + |S_{21}|^2 = 1, \qquad |S_{12}|^2 + |S_{22}|^2 = 1, \qquad S_{11}^* S_{12} + S_{21}^* S_{22} = 0$$
4. **Input Reflection with Arbitrary Load $\Gamma_L$ at Port 2 ($a_2 = \Gamma_L b_2$):**
   $$\Gamma_{\text{in}} = \frac{b_1}{a_1} = S_{11} + \frac{S_{12} S_{21} \Gamma_L}{1 - S_{22} \Gamma_L}$$

### 12.7.2 ABCD parameters of transmission lines

For cascading two-port blocks in series, the **$ABCD$ (transmission/chain) matrix** relates total voltage and current at Port 1 $(V_1, I_1)$ to total voltage and **outward-flowing** current at Port 2 $(V_2, I_2)$:

$$\begin{bmatrix} V_1 \\ I_1 \end{bmatrix} = \begin{bmatrix} A & B \\ C & D \end{bmatrix} \begin{bmatrix} V_2 \\ I_2 \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{aligned} V_1 &= A V_2 + B I_2 \\ I_1 &= C V_2 + D I_2 \end{aligned}$$

* **Cascade Property:** Connecting two two-ports in cascade gives $[T_{\text{total}}] = [T_1][T_2]$ via direct matrix multiplication.
* **Network Properties:** Reciprocal $\iff AD - BC = 1$; Symmetrical $\iff A = D$; Lossless $\iff A, D$ purely real and $B, C$ purely imaginary.

| Two-Port Element | $ABCD$ Matrix $\begin{bmatrix} A & B \\ C & D \end{bmatrix}$ |
| :--- | :--- |
| **Lossless Transmission Line** ($Z_0$, electrical length $\theta = \beta l$) | $\begin{bmatrix} \cos(\beta l) & j Z_0 \sin(\beta l) \\ j Y_0 \sin(\beta l) & \cos(\beta l) \end{bmatrix}$ |
| **Lossy Transmission Line** ($Z_0$, propagation constant $\gamma$, length $l$) | $\begin{bmatrix} \cosh(\gamma l) & Z_0 \sinh(\gamma l) \\ Y_0 \sinh(\gamma l) & \cosh(\gamma l) \end{bmatrix}$ |
| **Series Impedance $Z$** | $\begin{bmatrix} 1 & Z \\ 0 & 1 \end{bmatrix}$ |
| **Shunt Admittance $Y$** | $\begin{bmatrix} 1 & 0 \\ Y & 1 \end{bmatrix}$ |
| **Ideal Transformer** (turns ratio $N : 1$) | $\begin{bmatrix} N & 0 \\ 0 & 1/N \end{bmatrix}$ |

![Figure 12.8](./assets/Figure-12.8.png)
> *Figure 12.8: Two-port microwave network models: (a) Scattering ($S$) parameter representation using incident waves ($a_1, a_2$) and reflected waves ($b_1, b_2$), and (b) $ABCD$ transmission-matrix convention showing cascaded two-port networks with port voltages $(V_1, V_2)$ and current directions $(I_1, I_2)$.*

### 12.7.3 Relation between S and Z parameters

For a two-port network with equal reference port impedances $Z_{01} = Z_{02} = Z_0$, total port voltages and inward port currents relate to traveling waves via $V_n = \sqrt{Z_0}(a_n + b_n)$ and $I_n = \frac{1}{\sqrt{Z_0}}(a_n - b_n)$. Defining the normalized impedance matrix $[z] = [Z] / Z_0$:

$$[S] = \big([z] - [I]\big)\big([z] + [I]\big)^{-1}, \qquad [z] = \frac{[Z]}{Z_0} = \big([I] + [S]\big)\big([I] - [S]\big)^{-1}$$

Expanding the $2 \times 2$ matrix inversions explicitly yields the exact two-port conversion formulas:

| Conversion Direction | Explicit Two-Port Formulas (with $z_{ij} = Z_{ij}/Z_0$) |
| :--- | :--- |
| **$[z] \longrightarrow [S]$** ($\Delta_z = (z_{11} + 1)(z_{22} + 1) - z_{12} z_{21}$) | $S_{11} = \dfrac{(z_{11} - 1)(z_{22} + 1) - z_{12} z_{21}}{\Delta_z}$, $\qquad S_{12} = \dfrac{2 z_{12}}{\Delta_z}$ <br> $S_{21} = \dfrac{2 z_{21}}{\Delta_z}$, $\qquad S_{22} = \dfrac{(z_{11} + 1)(z_{22} - 1) - z_{12} z_{21}}{\Delta_z}$ |
| **$[S] \longrightarrow [z]$** ($\Delta_S = (1 - S_{11})(1 - S_{22}) - S_{12} S_{21}$) | $z_{11} = \dfrac{(1 + S_{11})(1 - S_{22}) + S_{12} S_{21}}{\Delta_S}$, $\qquad z_{12} = \dfrac{2 S_{12}}{\Delta_S}$ <br> $z_{21} = \dfrac{2 S_{21}}{\Delta_S}$, $\qquad z_{22} = \dfrac{(1 - S_{11})(1 + S_{22}) + S_{12} S_{21}}{\Delta_S}$ |

---

[[INDEX|← Syllabus]] | [[11-Transmission-Lines|← Previous]] | [[13-Waveguides-and-Resonators|Next →]]