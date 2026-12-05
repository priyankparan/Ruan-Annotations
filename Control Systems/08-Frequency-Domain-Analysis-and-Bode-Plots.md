---
subject: "Control Systems"
topic: 8
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[07-Root-Locus-Techniques|← Previous]] | [[09-Polar-Plots-and-Nyquist-Stability-Criterion|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 8. Frequency-Domain Analysis and Bode Plots

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Frequency-Domain Analysis and Bode Plots))
    Frequency Response Fundamentals
      Steady-State Sinusoidal Theorem
      Magnitude and Phase from Poles and Zeros
      Advantages over Time Domain
    Closed-Loop Frequency Specs
      Resonant Peak M_r and Frequency omega_r
      Bandwidth and Rise-Time Trade-Off
      Cutoff Rate
    Bode Foundations
      Decibel Magnitude and Log Frequency
      Bode Time-Constant Form
      Factor Superposition
    Elementary Bode Factors
      Constant Gain K
      Origin Poles and Zeros
      First-Order Real Poles and Zeros
      Quadratic Complex Pairs
      Transport Lag Dead Time
    Classification and Stability Margins
      Minimum Non-Minimum and All-Pass
      Bode Gain-Phase Relation
      System Type and Error Constants
      Gain Margin and Phase Margin
      Experimental System Identification
```

---

## 8.1 Frequency Response Fundamentals

Imagine shining a flashlight through a colored glass prism at different wavelengths, or shaking a bridge smoothly at slowly increasing sinusoidal frequencies to see where it vibrates most violently. Instead of hitting a control system with a sudden step, **frequency-response analysis** excites a stable LTI system with pure sine waves across all frequencies $\omega \in (0, \infty)$ and records two curves: how much the sine wave is **amplified or attenuated** ($|G(j\omega)|$) and how much it is **shifted in phase** ($\angle G(j\omega)$).

### 8.1.1 Steady-state sinusoidal response theorem for stable LTI systems

Apply a sinusoidal input $r(t) = A\sin(\omega t)$ ($R(s) = \frac{A\omega}{s^2 + \omega^2}$) to a **stable** LTI system $G(s)$. Expanding $C(s) = G(s)\frac{A\omega}{(s - j\omega)(s + j\omega)}$ into partial fractions yields decaying transient terms from the poles of $G(s)$ (which vanish as $t \to \infty$) plus the forced sinusoidal terms from $\pm j\omega$:

$$C_{\text{ss}}(s) = \frac{A}{2j}\left[\frac{G(j\omega)}{s - j\omega} - \frac{G(-j\omega)}{s + j\omega}\right]$$

Writing $G(j\omega) = |G(j\omega)| e^{j\phi(\omega)}$ (so $G(-j\omega) = |G(j\omega)| e^{-j\phi(\omega)}$ for real systems) and taking the inverse Laplace transform:

$$c_{\text{ss}}(t) = A\, |G(j\omega)| \sin\bigl(\omega t + \phi(\omega)\bigr), \qquad \phi(\omega) = \angle G(j\omega)$$

> [!important] Key Fact
> **Sinusoidal Invariance:** A stable LTI system **never creates new frequencies**. A sinusoidal input at frequency $\omega$ produces a steady-state sinusoidal output at the **exact same frequency $\omega$**, scaled in amplitude by $|G(j\omega)|$ and shifted in phase by $\angle G(j\omega)$.

### 8.1.2 Magnitude $|G(j\omega)|$ and phase $\angle G(j\omega)$ as vector products from poles and zeros

Substituting $s = j\omega$ into the pole-zero form $G(s) = K \frac{\prod(s - z_i)}{\prod(s - p_j)}$ evaluates $G(s)$ strictly along the positive imaginary axis:

$$|G(j\omega)| = |K| \frac{\prod_{i=1}^{m} |j\omega - z_i|}{\prod_{j=1}^{n} |j\omega - p_j|}, \qquad \angle G(j\omega) = \angle K + \sum_{i=1}^{m} \angle(j\omega - z_i) - \sum_{j=1}^{n} \angle(j\omega - p_j)$$

### 8.1.3 Advantages of frequency-domain methods (experimental identification, noise filtering, delay handling)

1. **Direct Experimental Measurement:** Even if a plant's internal physics are unknown (a "black box" actuator or chemical process), sweeping a sinusoidal signal generator and measuring output amplitude/phase gives $G(j\omega)$ directly on a bench!
2. **Exact Pure Time-Delay Handling:** Transport lag $e^{-sT}$ is irrational in $s$ (impossible for Routh-Hurwitz and difficult for Root Locus), yet in the frequency domain it is trivially $|e^{-j\omega T}| = 1$ and $\angle e^{-j\omega T} = -\omega T$!
3. **Noise & Disturbance Shaping:** Frequency plots show immediately how the loop separates low-frequency tracking/disturbance bands from high-frequency sensor noise.

---

## 8.2 Closed-Loop Frequency-Domain Specifications and Time-Domain Correlations

For the prototype second-order closed-loop transfer function $T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$, substituting $s = j\omega$ and defining the normalized frequency $u = \omega / \omega_n$:

$$T(ju) = \frac{1}{(1 - u^2) + j(2\zeta u)} \implies M(u) = |T(ju)| = \frac{1}{\sqrt{(1 - u^2)^2 + (2\zeta u)^2}}, \qquad \phi(u) = -\tan^{-1}\left(\frac{2\zeta u}{1 - u^2}\right)$$

![Figure 8.1](./assets/Figure-8.1.png)
> *Figure 8.1: Closed-loop frequency response magnitude $|T(j\omega)|$ of the prototype second-order system for varying $\zeta$, showing DC gain $M_0 = 1$, resonant peak $M_r$ at $\omega_r$ (existing only for $\zeta < 0.707$), and $-3\text{ dB}$ closed-loop bandwidth $\omega_{\text{BW}}$.*

### 8.2.1 Resonant peak ($M_r$) and resonant frequency ($\omega_r$) derivation for second-order prototype

To find the maximum of $M(u)$, minimize the squared denominator $f(u) = (1 - u^2)^2 + 4\zeta^2 u^2$ by setting $\frac{df}{du} = 0$:

$$\frac{df}{du} = 2(1 - u^2)(-2u) + 8\zeta^2 u = 4u\bigl(u^2 - 1 + 2\zeta^2\bigr) = 0$$

Excluding $u = 0$, the positive real root yields the exact **resonant frequency ($\omega_r$)** and **resonant peak ($M_r$)**:

$$\omega_r = \omega_n \sqrt{1 - 2\zeta^2} \qquad \left(0 \le \zeta \le \frac{1}{\sqrt{2}}\right)$$

Substituting $u_r^2 = 1 - 2\zeta^2$ back into $M(u_r)$ gives $(1 - u_r^2)^2 + 4\zeta^2 u_r^2 = 4\zeta^4 + 4\zeta^2(1 - 2\zeta^2) = 4\zeta^2(1 - \zeta^2)$, so:

$$M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}} \qquad \left(0 < \zeta \le \frac{1}{\sqrt{2}}\right)$$

### 8.2.2 Condition for resonance ($\zeta < 1/\sqrt{2} \approx 0.707$) and relation between $M_r$ and $\%M_p$

* For $\zeta \ge \dfrac{1}{\sqrt{2}} \approx 0.707$, $1 - 2\zeta^2 \le 0$, so **no resonant peak exists** ($M(u)$ decreases monotonically from $M_r = M(0) = 1$ at $\omega_r = 0$).
* For $0 < \zeta < 0.707$, both $M_r$ (frequency-domain peak) and $\%M_p$ (time-domain overshoot) depend **solely on $\zeta$**—a larger resonant peak $M_r$ directly signals a more oscillatory, underdamped step response! Notice also the strict frequency ordering for underdamped resonant systems:
  $$\omega_r = \omega_n\sqrt{1 - 2\zeta^2} \;<\; \omega_d = \omega_n\sqrt{1 - \zeta^2} \;<\; \omega_n$$

### 8.2.3 $-3\text{ dB}$ closed-loop bandwidth ($\omega_{\text{BW}}$) and inverse trade-off with rise time and noise

The **closed-loop bandwidth ($\omega_{\text{BW}}$)** is the frequency at which $|T(j\omega)|$ drops to $\frac{1}{\sqrt{2}}$ ($-3\text{ dB}$) of its DC magnitude:

$$\frac{1}{\sqrt{(1 - u_{\text{BW}}^2)^2 + 4\zeta^2 u_{\text{BW}}^2}} = \frac{1}{\sqrt{2}} \implies (1 - u_{\text{BW}}^2)^2 + 4\zeta^2 u_{\text{BW}}^2 = 2$$

Solving this quadratic in $u_{\text{BW}}^2$ and taking the positive root yields the exact **second-order bandwidth formula**:

$$\omega_{\text{BW}} = \omega_n \sqrt{(1 - 2\zeta^2) + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$$

* **Speed vs. Noise Trade-Off:** Because $\omega_{\text{BW}} \propto \omega_n$ while rise time $t_r \propto 1/\omega_n$, their product $\omega_{\text{BW}} \cdot t_r \approx \text{constant}$! Increasing bandwidth makes the time response **faster**, at the cost of admitting more **high-frequency sensor noise**.

### 8.2.4 Cutoff rate and high-frequency roll-off

The **cutoff rate** is the asymptotic slope of $|T(j\omega)|$ in $\text{dB/decade}$ well beyond $\omega_{\text{BW}}$, equal to $-20(n - m)\text{ dB/decade}$. A steeper cutoff rate provides superior attenuation of high-frequency noise above the signal passband.

---

## 8.3 Bode Plot Foundations and Standard Time-Constant Form

Hendrik Bode realized that plotting magnitude in **decibels (logarithms)** against **logarithmic frequency** turns tedious multiplications and divisions of transfer-function factors into **simple straight-line graphical addition**!

### 8.3.1 Decibel magnitude scale ($20\log_{10}|G(j\omega)|$), logarithmic frequency axis, octaves, and decades

A **Bode plot** consists of two aligned semi-logarithmic graphs sharing a horizontal $\log_{10}\omega$ axis:
1. **Magnitude Plot:** $M_{\text{dB}}(\omega) = 20\log_{10}|G(j\omega)|$ (in $\text{dB}$).
2. **Phase Plot:** $\phi(\omega) = \angle G(j\omega)$ (in degrees).

Key logarithmic frequency intervals and slope conversions:
* **Decade:** A $10\times$ frequency ratio ($\omega_2 / \omega_1 = 10$).
* **Octave:** A $2\times$ frequency ratio ($\omega_2 / \omega_1 = 2$).
* Since $20\log_{10}(2) \approx 6.02\text{ dB}$:
  $$\pm 20\text{ dB/decade} \;\Longleftrightarrow\; \pm 6\text{ dB/octave}$$

### 8.3.2 Converting $G(s)H(s)$ into Bode time-constant standard form

To sketch Bode plots effortlessly, **always** factor every real pole $(s + p)$ and zero $(s + z)$ so the constant term equals **$1$** (**Bode time-constant form**):

$$G(s)H(s) = \frac{K (1 + s T_{z1})(1 + s T_{z2})\cdots\left(1 + \frac{2\zeta_z}{\omega_{nz}}s + \frac{s^2}{\omega_{nz}^2}\right)}{s^N (1 + s T_{p1})(1 + s T_{p2})\cdots\left(1 + \frac{2\zeta_p}{\omega_{np}}s + \frac{s^2}{\omega_{np}^2}\right)} e^{-sT}$$

Here, $K$ is the **Bode gain** (equal to $K_p$ for Type 0, $K_v$ for Type 1, and $K_a$ for Type 2!), and each corner (break) frequency is immediately $\omega_c = 1/T$.

### 8.3.3 Superposition of individual factor magnitude and phase curves

Taking $20\log_{10}|\cdot|$ and $\angle(\cdot)$ decomposes the entire transfer function into pure **addition and subtraction** of five elementary building blocks:

$$20\log_{10}|G(j\omega)H(j\omega)| = 20\log_{10} K + \sum 20\log_{10}|\text{zeros}| - \sum 20\log_{10}|\text{poles}|$$

$$\angle G(j\omega)H(j\omega) = \sum \angle(\text{zeros}) - \sum \angle(\text{poles}) - \omega T\left(\frac{180^\circ}{\pi}\right)$$

---

## 8.4 Elementary Bode Factors (Asymptotic and Exact Curves)

![Figure 8.2](./assets/Figure-8.2.png)
> *Figure 8.2: Asymptotic (straight-line) versus exact Bode magnitude and phase plots for the four core elementary factors: (a) origin pole $1/(j\omega)$, (b) simple real pole $(1 + j\omega T)^{-1}$ showing $-3\text{ dB}$ corner error, (c) quadratic pole pair for varying $\zeta$, and (d) pure time delay $e^{-j\omega T}$.*

### 8.4.1 Constant gain factor $K$

* **Magnitude:** Horizontal straight line at $20\log_{10}|K|\text{ dB}$ across all $\omega$. Multiplying $K$ shifts the entire magnitude curve vertically up or down **without changing the phase curve at all** (for $K > 0$).
* **Phase:** $0^\circ$ for $K > 0$; $-180^\circ$ (or $+180^\circ$) for $K < 0$.

### 8.4.2 Integral ($1/(j\omega)^N$) and derivative ($(j\omega)^N$) factors at the origin

* **Origin Poles $1/(j\omega)^N$:**
  * Magnitude: $20\log_{10}(\omega^{-N}) = -20N\log_{10}\omega$ — a straight line of constant slope **$-20N\text{ dB/decade}$** passing through **$0\text{ dB}$ at $\omega = 1\text{ rad/s}$**.
  * Phase: Constant **$-90^\circ N$** at all frequencies.
* **Origin Zeros $(j\omega)^N$:**
  * Magnitude: Straight line of slope **$+20N\text{ dB/decade}$** passing through $0\text{ dB}$ at $\omega = 1\text{ rad/s}$.
  * Phase: Constant **$+90^\circ N$** at all frequencies.

### 8.4.3 First-order pole $(1 + j\omega T)^{-1}$ and first-order zero $(1 + j\omega T)$: corner frequency, slope $\pm 20\text{ dB/dec}$, maximum $\pm 3\text{ dB}$ error, and phase asymptote ($0.1\omega_c$ to $10\omega_c$)

For a simple LHP pole $\frac{1}{1 + j\omega T}$ with **corner (break) frequency $\omega_c = 1/T$**:

* **Exact Magnitude:** $-20\log_{10}\sqrt{1 + (\omega/\omega_c)^2}\text{ dB}$.
  * Low-frequency asymptote ($\omega \ll \omega_c$): $0\text{ dB}$ (flat horizontal line).
  * High-frequency asymptote ($\omega \gg \omega_c$): $-20\log_{10}(\omega/\omega_c)$ (straight line of slope **$-20\text{ dB/dec}$** starting at $\omega = \omega_c$).
  * **Exact Error Corrections:** Maximum error occurs right at the corner frequency $\omega = \omega_c$, where exact magnitude is $-20\log_{10}\sqrt{2} = \mathbf{-3.01\text{ dB}}$; at one octave away ($\omega_c/2$ and $2\omega_c$), the exact error is only **$-0.97\text{ dB} \approx -1\text{ dB}$**!
* **Exact Phase:** $\phi(\omega) = -\tan^{-1}(\omega/\omega_c)$.
  * Passes through $-45^\circ$ at $\omega = \omega_c$; $\approx -5.7^\circ$ at $0.1\omega_c$; $\approx -84.3^\circ$ at $10\omega_c$.
  * **Straight-Line Phase Asymptote:** $0^\circ$ for $\omega \le 0.1\omega_c$, linear ramp of slope **$-45^\circ/\text{decade}$** from $0.1\omega_c$ to $10\omega_c$, and $-90^\circ$ for $\omega \ge 10\omega_c$ (maximum approximation error is $\le 5.7^\circ$).
* **First-Order LHP Zero $(1 + j\omega T)$:** Exact mirror image—asymptotic slope **$+20\text{ dB/dec}$** above $\omega_c$, exact error **$+3\text{ dB}$** at $\omega_c$, phase climbing from $0^\circ$ to $+90^\circ$ at **$+45^\circ/\text{dec}$** across $[0.1\omega_c, 10\omega_c]$.

### 8.4.4 Quadratic complex-conjugate poles and zeros: resonant peaking vs. $\zeta$ and sharp phase transition

For a quadratic pole pair $\left(1 + j\frac{2\zeta\omega}{\omega_n} - \frac{\omega^2}{\omega_n^2}\right)^{-1}$ with corner frequency $\omega_n$:
* **Magnitude Asymptote:** $0\text{ dB}$ for $\omega < \omega_n$, then slope **$-40\text{ dB/decade}$** for $\omega > \omega_n$.
* **Resonant Peaking Correction:** At $\omega = \omega_n$, exact magnitude is $-20\log_{10}(2\zeta)\text{ dB}$ (large positive resonant peak when $\zeta < 0.5$, e.g., $+14\text{ dB}$ at $\zeta = 0.1$).
* **Phase:** Drops from $0^\circ$ through **$-90^\circ$ at $\omega = \omega_n$** to **$-180^\circ$**; the smaller $\zeta$ is, the steeper the phase drop around $\omega_n$ (approaching an instantaneous $-180^\circ$ step as $\zeta \to 0$).
* *(Quadratic zeros are the exact vertical mirror image: $+40\text{ dB/dec}$, resonant notch, $+90^\circ \to +180^\circ$.)*

### 8.4.5 Transport lag (pure dead time) $e^{-j\omega T}$: flat $0\text{ dB}$ magnitude and linear phase lag $-\omega T$

* **Magnitude:** $20\log_{10}|e^{-j\omega T}| = 20\log_{10}(1) = \mathbf{0\text{ dB}}$ for all $\omega$ (does not change the magnitude curve!).
* **Phase:** $\phi(\omega) = -\omega T\text{ rad} = -57.3\,\omega T\text{ degrees}$ — plunges downward **exponentially fast on a logarithmic frequency axis**, rapidly destroying Phase Margin!

---

## 8.5 System Classification and Analysis from Bode Plots

### 8.5.1 Minimum-phase, non-minimum-phase (RHP zeros/poles or delay), and all-pass transfer functions

1. **Minimum-Phase System:** Every finite pole **and** every finite zero lies strictly in the **Left-Half $s$-Plane** (and zero pure time delay). For a given magnitude curve $|G(j\omega)|$, it exhibits the **smallest possible net phase lag** across frequency:
   $$\lim_{\omega \to \infty} \angle G(j\omega) = -90^\circ (n - m)$$
2. **Non-Minimum-Phase System:** Contains one or more **RHP zeros**, **RHP poles**, or a **pure time delay $e^{-sT}$**. Replacing an LHP zero $(1 + sT)$ with a mirror-image RHP zero $(1 - sT)$ leaves the **Bode magnitude plot IDENTICAL**, yet changes the phase from $+90^\circ$ to **$-90^\circ$** (an extra $180^\circ$ of destabilizing phase lag!).
3. **All-Pass System:** A special non-minimum-phase filter whose poles and zeros are mirror images across the $j\omega$-axis, such as:
   $$G_{\text{ap}}(s) = \frac{1 - sT}{1 + sT} \implies |G_{\text{ap}}(j\omega)| = 1 \;\;(0\text{ dB } \forall\omega), \qquad \angle G_{\text{ap}}(j\omega) = -2\tan^{-1}(\omega T) \in (0^\circ, -180^\circ)$$

![Figure 8.3](./assets/Figure-8.3.png)
> *Figure 8.3: Bode magnitude and phase comparison of a minimum-phase zero $(1+sT)$ versus a non-minimum-phase RHP zero $(1-sT)$ and all-pass filter $\frac{1-sT}{1+sT}$, illustrating identical magnitude curves with extra lagging phase.*

### 8.5.2 Bode's gain-phase relationship for minimum-phase systems

For any **minimum-phase** transfer function, the magnitude curve uniquely determines the phase curve across all frequencies! Specifically, wherever the Bode magnitude slope stays approximately constant at $-20k\text{ dB/decade}$ over a wide frequency band around $\omega_0$, the phase approaches:

$$\angle G(j\omega_0) \approx -90^\circ k$$

*Practical Design Rule:* To maintain a healthy positive Phase Margin ($\phi > -180^\circ$), shape the open-loop Bode magnitude curve so it crosses the **$0\text{ dB}$ line at a gentle slope of $-20\text{ dB/decade}$** (corresponding to $\approx -90^\circ$ to $-135^\circ$ phase), never at $-40$ or $-60\text{ dB/decade}$!

### 8.5.3 Determining system type and static error constants ($K_p, K_v, K_a$) directly from low-frequency asymptotes

Examine the **initial low-frequency straight-line asymptote** (below the lowest finite corner frequency):

| Initial Low-Frequency Slope | System Type | Low-Frequency Asymptote Equation | Reading Static Error Constant from Graph |
| :---: | :---: | :---: | :--- |
| **$0\text{ dB/dec}$** | **Type 0** | $20\log_{10} K_p$ | Initial horizontal magnitude directly equals $20\log_{10} K_p$ |
| **$-20\text{ dB/dec}$** | **Type 1** | $20\log_{10}(K_v/\omega)$ | Extended initial line crosses **$0\text{ dB}$ at $\omega = K_v$** (and equals $20\log_{10} K_v$ at $\omega = 1$) |
| **$-40\text{ dB/dec}$** | **Type 2** | $20\log_{10}(K_a/\omega^2)$ | Extended initial line crosses **$0\text{ dB}$ at $\omega = \sqrt{K_a}$** (and equals $20\log_{10} K_a$ at $\omega = 1$) |

### 8.5.4 Reading gain crossover frequency ($\omega_{gc}$), phase crossover frequency ($\omega_{pc}$), Gain Margin (GM), and Phase Margin (PM) from Bode plots

Relative stability of a minimum-phase system is quantified directly on the open-loop Bode plot by two crossover frequencies and two margins:

1. **Gain Crossover Frequency ($\omega_{gc}$):** Frequency where open-loop magnitude crosses unity ($0\text{ dB}$): $|G(j\omega_{gc})H(j\omega_{gc})| = 1$.
2. **Phase Crossover Frequency ($\omega_{pc}$):** Frequency where open-loop phase crosses $-180^\circ$: $\angle G(j\omega_{pc})H(j\omega_{pc}) = -180^\circ$.
3. **Gain Margin ($\text{GM}$):** Factor by which loop gain can be multiplied before instability (measured at $\omega_{pc}$):
   $$\text{GM} = \frac{1}{|G(j\omega_{pc})H(j\omega_{pc})|}, \qquad \text{GM}_{\text{dB}} = -20\log_{10}|G(j\omega_{pc})H(j\omega_{pc})|$$
4. **Phase Margin ($\text{PM}$):** Additional phase lag tolerable at $\omega_{gc}$ before reaching $-180^\circ$:
   $$\text{PM} = 180^\circ + \angle G(j\omega_{gc})H(j\omega_{gc})$$

For standard minimum-phase systems (monotonic crossing):
* **Stable:** $\omega_{gc} < \omega_{pc} \iff \text{GM}_{\text{dB}} > 0\text{ dB}$ **and** $\text{PM} > 0^\circ$.
* **Marginally Stable:** $\omega_{gc} = \omega_{pc} \iff \text{GM}_{\text{dB}} = 0\text{ dB}$ and $\text{PM} = 0^\circ$.
* **Unstable:** $\omega_{gc} > \omega_{pc} \iff \text{GM}_{\text{dB}} < 0\text{ dB}$ and $\text{PM} < 0^\circ$.

![Figure 8.4](./assets/Figure-8.4.png)
> *Figure 8.4: Annotated open-loop Bode magnitude and phase plots illustrating gain crossover $\omega_{gc}$, phase crossover $\omega_{pc}$, positive Gain Margin $\text{GM}_{\text{dB}}$ (vertical distance below $0\text{ dB}$ at $\omega_{pc}$), and positive Phase Margin $\text{PM}$ (vertical distance above $-180^\circ$ at $\omega_{gc}$).*

### 8.5.5 Inferring transfer functions from experimental Bode magnitude plots

```mermaid
flowchart LR
    BP["Experimental Asymptotic Bode Magnitude Plot"] --> S1["1. Read Initial Slope (-20N dB/dec) -> System Type N"]
    S1 --> S2["2. Read Initial Line Value at w = 1 or 0 dB Intercept -> Bode Gain K"]
    S2 --> S3["3. Mark Every Slope Change at Corner w_c: -20 dB/dec = Real Pole, +20 dB/dec = Real Zero, +-40 = Quadratic Pair"]
    S3 --> S4["4. Check Phase Plot Against Minimum-Phase Prediction to Detect RHP Zeros or Delay"]
```

Reading corner frequencies and slope transitions sequentially from left to right reconstructs the complete minimum-phase transfer function directly—and comparing measured phase against predicted minimum-phase lag immediately exposes any hidden RHP zeros or pure transport lag!

---

[[INDEX|← Syllabus]] | [[07-Root-Locus-Techniques|← Previous]] | [[09-Polar-Plots-and-Nyquist-Stability-Criterion|Next →]] | [[CHEATSHEET|Cheat Sheet]]
