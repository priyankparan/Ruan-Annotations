# Chapter 10: Z-Transforms

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see a block like **[ INSERT FIGURE HERE ]** followed by an italic caption. Insert the image at that spot.

---

## 10.1 Introduction

### Motivation and Origin
In continuous-time signal analysis, the **Laplace transform** generalizes the Continuous-Time Fourier Transform (CTFT) by multiplying $x(t)$ with a real decaying/growing factor $e^{-\sigma t}$ so that unstable or growing signals (such as $u(t)$ or $e^{at}u(t)$ with $a > 0$) can be analyzed in the complex $s$-plane ($s = \sigma + j\Omega$).

In discrete-time signal analysis, the **Discrete-Time Fourier Transform (DTFT)** is defined as:

$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n]\, e^{-j\omega n}$$

The DTFT converges only when $x[n]$ is absolutely summable ($\sum_{n=-\infty}^{\infty} |x[n]| < \infty$), or at least square-summable. Consequently, many fundamental discrete-time sequences — such as the unit step $u[n]$, the unit ramp $n u[n]$, or growing exponentials $a^n u[n]$ with $|a| > 1$ — do **not** have a convergent DTFT in the ordinary sense.

To overcome this limitation, we multiply $x[n]$ by a real exponential weighting factor $r^{-n}$ ($r > 0$) before taking the DTFT:

$$\sum_{n=-\infty}^{\infty} \left(x[n]\, r^{-n}\right) e^{-j\omega n} = \sum_{n=-\infty}^{\infty} x[n]\, \left(r e^{j\omega}\right)^{-n}$$

Defining the complex variable $z = r e^{j\omega}$ yields the **Z-transform**, which is the discrete-time counterpart of the Laplace transform.

### Bilateral (Two-Sided) Z-Transform
The **bilateral (two-sided) Z-transform** of a discrete-time sequence $x[n]$ is defined as:

$$X(z) = \mathcal{Z}\{x[n]\} = \sum_{n=-\infty}^{\infty} x[n]\, z^{-n}$$

where $z$ is a complex variable in the **$z$-plane**:

$$z = r e^{j\omega} = \operatorname{Re}(z) + j\operatorname{Im}(z), \qquad |z| = r, \quad \angle z = \omega$$

Because this is an infinite power series in $z$ and $z^{-1}$, it does not necessarily converge for all $z \in \mathbb{C}$. The set of all complex values $z$ for which the series converges absolutely,

$$\text{ROC} = \left\{ z \in \mathbb{C} \;\middle|\; \sum_{n=-\infty}^{\infty} |x[n]\, z^{-n}| = \sum_{n=-\infty}^{\infty} |x[n]|\, |z|^{-n} < \infty \right\}$$

is called the **Region of Convergence (ROC)**.

> **Key Fact:** A Z-transform specification is **incomplete without its ROC**. Two completely different time-domain sequences can produce the exact same algebraic expression for $X(z)$ and are distinguished *only* by their ROCs.

### Unilateral (One-Sided) Z-Transform
The **unilateral (one-sided) Z-transform** is defined solely over non-negative time indices $n \ge 0$:

$$X^+(z) = \mathcal{Z}_u\{x[n]\} = \sum_{n=0}^{\infty} x[n]\, z^{-n}$$

- For **causal** sequences ($x[n] = 0$ for $n < 0$), the bilateral and unilateral Z-transforms are identical: $X^+(z) = X(z)$.
- The unilateral Z-transform is especially valuable for solving **linear constant-coefficient difference equations (LCCDEs) with non-zero initial conditions** (see Section 10.10), because its time-shifting property explicitly captures initial values $x[-1], x[-2], \ldots$ and $y[-1], y[-2], \ldots$.

### Mapping from the $s$-Plane to the $z$-Plane ($z = e^{s T_s}$)
Suppose a continuous-time signal $x(t)$ is ideally sampled every $T_s$ seconds to form the impulse-sampled signal:

$$x_s(t) = \sum_{n=-\infty}^{\infty} x(n T_s)\, \delta(t - n T_s)$$

Taking the bilateral Laplace transform of $x_s(t)$:

$$X_s(s) = \int_{-\infty}^{\infty} \left[ \sum_{n=-\infty}^{\infty} x(n T_s)\, \delta(t - n T_s) \right] e^{-st}\, dt = \sum_{n=-\infty}^{\infty} x(n T_s)\, e^{-s n T_s}$$

Writing $x[n] = x(n T_s)$ and substituting $z = e^{s T_s}$, we obtain:

$$X(z) = \sum_{n=-\infty}^{\infty} x[n]\, z^{-n}, \qquad z = e^{s T_s}$$

Writing $s = \sigma + j\Omega$ in Cartesian form:

$$z = e^{(\sigma + j\Omega) T_s} = e^{\sigma T_s}\, e^{j\Omega T_s} = r\, e^{j\omega}$$

Comparing magnitudes and angles gives the exact **s-to-z mapping** rules:

$$r = |z| = e^{\sigma T_s}, \qquad \omega = \Omega T_s$$

where $\omega$ is the normalized digital angular frequency (in radians/sample). This mapping has profound geometric consequences:

| $s$-plane region / locus | Condition on $\sigma, \Omega$ | $z$-plane image ($z = e^{s T_s}$) | Condition on $r, \omega$ |
|---|---|---|---|
| **Left-Half Plane (LHP)** | $\sigma < 0$ | **Interior of unit circle** | $r = e^{\sigma T_s} < 1$ |
| **Imaginary Axis ($j\Omega$-axis)** | $\sigma = 0$ | **Unit circle** | $r = e^{0} = 1$ |
| **Right-Half Plane (RHP)** | $\sigma > 0$ | **Exterior of unit circle** | $r = e^{\sigma T_s} > 1$ |
| **Origin ($s = 0$)** | $\sigma = 0, \Omega = 0$ | **Point $z = 1$** | $r = 1, \omega = 0$ |
| **Constant-$\sigma$ vertical line** | $\sigma = \sigma_0$ | **Circle of radius $r_0 = e^{\sigma_0 T_s}$** | $\|z\| = r_0$ |
| **Constant-$\Omega$ horizontal line** | $\Omega = \Omega_0$ | **Ray at angle $\omega_0 = \Omega_0 T_s$** | $\angle z = \omega_0$ |
| **Horizontal strip of width $\Omega_s = \frac{2\pi}{T_s}$** | $-\frac{\pi}{T_s} \le \Omega \le \frac{\pi}{T_s}$ | **Entire $z$-plane (one-to-one)** | $-\pi \le \omega \le \pi$ |

Because $e^{j(\Omega + k\Omega_s)T_s} = e^{j(\Omega T_s + 2\pi k)} = e^{j\Omega T_s}$ for any integer $k$, the $s$-to-$z$ mapping is **many-to-one**: every horizontal strip of height $\Omega_s = 2\pi / T_s$ in the $s$-plane maps onto the entire $z$-plane.

> **[ INSERT FIGURE HERE ]**
> *Figure 10.1: Mapping from the complex s-plane (s = σ + jΩ) to the complex z-plane (z = r e^{jω}) via z = e^{sT_s}. The left-half s-plane (σ < 0) maps inside the unit circle (|z| < 1), the jΩ-axis maps onto the unit circle (|z| = 1), the right-half s-plane (σ > 0) maps outside the unit circle (|z| > 1), and each horizontal strip of width 2π/T_s in the s-plane maps onto the entire z-plane.*

### Inverse Z-Transform (Preview)
The sequence $x[n]$ is recovered from $X(z)$ and its ROC via the **contour integral** (derived from Cauchy's residue theorem in Section 10.7.3):

$$x[n] = \mathcal{Z}^{-1}\{X(z)\} = \frac{1}{2\pi j} \oint_C X(z)\, z^{n-1}\, dz$$

where $C$ is any closed counterclockwise contour around the origin that lies **entirely within the ROC** of $X(z)$.

---

## 10.2 Relation between Discrete Time Fourier Transform (DTFT) and Z-Transform

Substituting $z = r e^{j\omega}$ into the bilateral Z-transform definition:

$$X(r e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n]\, \left(r e^{j\omega}\right)^{-n} = \sum_{n=-\infty}^{\infty} \left(x[n]\, r^{-n}\right) e^{-j\omega n} = \operatorname{DTFT}\left\{x[n]\, r^{-n}\right\}$$

Thus, along any circle of radius $r$ in the ROC, $X(re^{j\omega})$ is simply the DTFT of the exponentially weighted sequence $x[n] r^{-n}$.

### Evaluating on the Unit Circle ($|z| = 1$)
When $r = 1$, $z = e^{j\omega}$ traces the **unit circle** in the $z$-plane. Setting $z = e^{j\omega}$ gives:

$$X(z)\Big|_{z = e^{j\omega}} = X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n]\, e^{-j\omega n} = \operatorname{DTFT}\{x[n]\}$$

- As $\omega$ increases from $0$ to $2\pi$ (or $-\pi$ to $\pi$), the point $z = e^{j\omega}$ moves counterclockwise around the unit circle once:
  - $\omega = 0 \implies z = 1$ (DC / zero frequency).
  - $\omega = \pi/2 \implies z = j$ (quarter sampling rate).
  - $\omega = \pi \implies z = -1$ (Nyquist / highest discrete frequency).
  - $\omega = -\pi/2 \implies z = -j$.
- This immediately explains why the DTFT $X(e^{j\omega})$ is **always periodic with period $2\pi$**: adding $2\pi$ to $\omega$ returns to the exact same point on the unit circle.

### Condition for Existence of the DTFT
> **Key Fact:** The DTFT of $x[n]$ exists (in the absolute summability sense) **if and only if the unit circle $|z| = 1$ lies inside the ROC** of $X(z)$.

- **Example 1:** $x[n] = (0.5)^n u[n]$ has $X(z) = \frac{1}{1 - 0.5z^{-1}}$ with ROC $|z| > 0.5$. Since $|z| = 1$ is inside $|z| > 0.5$, its DTFT exists and equals $X(e^{j\omega}) = \frac{1}{1 - 0.5e^{-j\omega}}$.
- **Example 2:** $x[n] = 2^n u[n]$ has $X(z) = \frac{1}{1 - 2z^{-1}}$ with ROC $|z| > 2$. Since $|z| = 1$ is *outside* the ROC, its DTFT does **not** exist.
- **Boundary Case ($u[n]$):** $X(z) = \frac{1}{1 - z^{-1}}$ has ROC $|z| > 1$. The pole at $z = 1$ lies right *on* the unit circle, so the unit circle is on the boundary of (not inside) the ROC. Consequently, the DTFT of $u[n]$ does not converge in the ordinary sense and requires Dirac delta impulses ($\frac{1}{1 - e^{-j\omega}} + \pi\delta(\omega)$ for $|\omega| \le \pi$).

> **[ INSERT FIGURE HERE ]**
> *Figure 10.2: The complex z-plane showing the unit circle |z| = 1 (z = e^{jω}) with key frequency points ω = 0 (z = 1), ω = π/2 (z = j), ω = ±π (z = −1), and ω = −π/2 (z = −j), lying inside an annular Region of Convergence r_1 < |z| < r_2 (r_1 < 1 < r_2).*

---

## 10.3 Z-Transforms of Some Common Sequences

In all derivations below, recall the **infinite geometric series** formula:

$$\sum_{n=0}^{\infty} w^n = \frac{1}{1 - w}, \qquad \text{converges if and only if } |w| < 1$$

### 10.3.1 The Unit-sample Sequence (The Unit-impulse Sequence)

The unit-sample sequence is defined as:

$$\delta[n] = \begin{cases} 1, & n = 0 \\ 0, & n \ne 0 \end{cases}$$

**Derivation:**

$$X(z) = \sum_{n=-\infty}^{\infty} \delta[n]\, z^{-n} = \delta[0]\, z^0 = 1$$

Since the sum has only one non-zero term ($1$), it converges for **every** $z \in \mathbb{C}$, including $z = 0$ and $z = \infty$.

$$\boxed{\delta[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; 1, \qquad \text{ROC: entire } z\text{-plane}}$$

**Shifted unit-sample sequence $\delta[n - k]$:**

$$\mathcal{Z}\{\delta[n - k]\} = \sum_{n=-\infty}^{\infty} \delta[n - k]\, z^{-n} = z^{-k}$$

- If $k > 0$ (delay): $z^{-k} = 1/z^k$ blows up at $z = 0$, so **ROC: $|z| > 0$** (entire $z$-plane except $z = 0$).
- If $k < 0$ (advance): $z^{|k|}$ blows up at $z = \infty$, so **ROC: $|z| < \infty$** (entire $z$-plane except $z = \infty$).

---

### 10.3.2 The Unit-step Sequence

The causal unit-step sequence is:

$$u[n] = \begin{cases} 1, & n \ge 0 \\ 0, & n < 0 \end{cases}$$

**Derivation:**

$$X(z) = \sum_{n=-\infty}^{\infty} u[n]\, z^{-n} = \sum_{n=0}^{\infty} 1 \cdot z^{-n} = \sum_{n=0}^{\infty} \left(z^{-1}\right)^n$$

Applying the geometric series formula with $w = z^{-1}$, this converges if and only if $|z^{-1}| < 1 \iff |z| > 1$:

$$X(z) = \frac{1}{1 - z^{-1}} = \frac{z}{z - 1}, \qquad \text{ROC: } |z| > 1$$

- **Pole:** $z = 1$.
- **Zero:** $z = 0$.

$$\boxed{u[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{1}{1 - z^{-1}} = \frac{z}{z - 1}, \qquad \text{ROC: } |z| > 1}$$

**Anti-causal counterpart $-u[-n - 1]$:**

$$\mathcal{Z}\{-u[-n - 1]\} = -\sum_{n=-\infty}^{-1} z^{-n} = -\sum_{m=1}^{\infty} z^m = -\frac{z}{1 - z} = \frac{z}{z - 1} = \frac{1}{1 - z^{-1}}$$

which converges for $|z| < 1$. Notice that $u[n]$ and $-u[-n-1]$ have the **exact same $X(z)$** but **disjoint ROCs**!

---

### 10.3.3 The Unit-ramp Sequence

The causal unit-ramp sequence is:

$$r[n] = n\, u[n] = \begin{cases} n, & n \ge 0 \\ 0, & n < 0 \end{cases}$$

**Derivation:**

$$X(z) = \sum_{n=0}^{\infty} n\, z^{-n}$$

Start from the unit-step series, valid for $|z| > 1$:

$$\sum_{n=0}^{\infty} z^{-n} = \frac{1}{1 - z^{-1}}$$

Differentiate both sides with respect to $z$ (valid inside the open disk of convergence $|z| > 1$):

$$\frac{d}{dz}\left(\sum_{n=0}^{\infty} z^{-n}\right) = \sum_{n=0}^{\infty} (-n)\, z^{-n-1} = -z^{-1} \sum_{n=0}^{\infty} n\, z^{-n}$$

On the right-hand side:

$$\frac{d}{dz}\left(\frac{1}{1 - z^{-1}}\right) = -\frac{1}{(1 - z^{-1})^2} \cdot \frac{d}{dz}(1 - z^{-1}) = -\frac{z^{-2}}{(1 - z^{-1})^2}$$

Equating both sides and multiplying by $-z$:

$$X(z) = \sum_{n=0}^{\infty} n\, z^{-n} = \frac{z^{-1}}{(1 - z^{-1})^2} = \frac{z}{(z - 1)^2}, \qquad \text{ROC: } |z| > 1$$

- **Poles:** double pole at $z = 1$.
- **Zero:** $z = 0$.

$$\boxed{n\, u[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{z^{-1}}{(1 - z^{-1})^2} = \frac{z}{(z - 1)^2}, \qquad \text{ROC: } |z| > 1}$$

---

### 10.3.4 The Exponential Sequence

#### Case A: Causal exponential sequence $x[n] = a^n\, u[n]$ ($a \in \mathbb{C}$, $a \ne 0$)

**Derivation:**

$$X(z) = \sum_{n=0}^{\infty} a^n\, z^{-n} = \sum_{n=0}^{\infty} \left(a z^{-1}\right)^n$$

By the geometric series formula with $w = a z^{-1}$, convergence requires $|a z^{-1}| < 1 \iff |z| > |a|$:

$$X(z) = \frac{1}{1 - a z^{-1}} = \frac{z}{z - a}, \qquad \text{ROC: } |z| > |a|$$

- **Pole:** $z = a$.
- **Zero:** $z = 0$.

$$\boxed{a^n\, u[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{1}{1 - a z^{-1}} = \frac{z}{z - a}, \qquad \text{ROC: } |z| > |a|}$$

#### Case B: Anti-causal exponential sequence $x[n] = -a^n\, u[-n - 1]$

**Derivation:**

$$X(z) = -\sum_{n=-\infty}^{-1} a^n\, z^{-n} = -\sum_{m=1}^{\infty} a^{-m}\, z^m \qquad (\text{let } m = -n)$$

Factor out $a^{-1} z$ and apply the geometric series formula for $|a^{-1} z| < 1 \iff |z| < |a|$:

$$X(z) = -\frac{a^{-1} z}{1 - a^{-1} z} = -\frac{z}{a - z} = \frac{z}{z - a} = \frac{1}{1 - a z^{-1}}, \qquad \text{ROC: } |z| < |a|$$

$$\boxed{-a^n\, u[-n - 1] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{1}{1 - a z^{-1}} = \frac{z}{z - a}, \qquad \text{ROC: } |z| < |a|}$$

> **[ INSERT FIGURE HERE ]**
> *Figure 10.3: Comparison of pole-zero plots and Regions of Convergence for (a) the causal sequence a^n u[n] (ROC: |z| > |a|, shaded exterior) and (b) the anti-causal sequence −a^n u[−n−1] (ROC: |z| < |a|, shaded interior). Both have the identical pole at z = a and zero at z = 0.*

#### Case C: Exponentially weighted ramp $x[n] = n\, a^n\, u[n]$

Differentiating $\sum_{n=0}^{\infty} (a z^{-1})^n = \frac{1}{1 - a z^{-1}}$ with respect to $z$ (or using the differentiation property from Section 10.6.6):

$$-z \frac{d}{dz}\left(\frac{1}{1 - a z^{-1}}\right) = -z \cdot \frac{-a z^{-2}}{(1 - a z^{-1})^2} = \frac{a z^{-1}}{(1 - a z^{-1})^2} = \frac{a z}{(z - a)^2}, \qquad \text{ROC: } |z| > |a|$$

$$\boxed{n\, a^n\, u[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{a z^{-1}}{(1 - a z^{-1})^2} = \frac{a z}{(z - a)^2}, \qquad \text{ROC: } |z| > |a|}$$

---

### 10.3.5 The Sinusoidal Sequence

Consider the causal sinusoidal sequence $x[n] = \sin(\omega_0 n)\, u[n]$ ($\omega_0 \in \mathbb{R}$).

**Derivation:**
Using Euler's identity $\sin(\omega_0 n) = \frac{e^{j\omega_0 n} - e^{-j\omega_0 n}}{2j}$:

$$x[n] = \frac{1}{2j} \left(e^{j\omega_0}\right)^n u[n] - \frac{1}{2j} \left(e^{-j\omega_0}\right)^n u[n]$$

Using the causal exponential pair $a^n u[n] \leftrightarrow \frac{1}{1 - a z^{-1}}$ with $a = e^{j\omega_0}$ (ROC $|z| > |e^{j\omega_0}| = 1$) and $a = e^{-j\omega_0}$ (ROC $|z| > 1$):

$$X(z) = \frac{1}{2j} \left( \frac{1}{1 - e^{j\omega_0} z^{-1}} - \frac{1}{1 - e^{-j\omega_0} z^{-1}} \right)$$

Combine over a common denominator:

$$X(z) = \frac{1}{2j} \cdot \frac{(1 - e^{-j\omega_0} z^{-1}) - (1 - e^{j\omega_0} z^{-1})}{(1 - e^{j\omega_0} z^{-1})(1 - e^{-j\omega_0} z^{-1})}$$

Simplify numerator and denominator using $e^{j\omega_0} - e^{-j\omega_0} = 2j\sin\omega_0$ and $e^{j\omega_0} + e^{-j\omega_0} = 2\cos\omega_0$:

$$X(z) = \frac{1}{2j} \cdot \frac{2j\sin(\omega_0)\, z^{-1}}{1 - (e^{j\omega_0} + e^{-j\omega_0})z^{-1} + z^{-2}} = \frac{z^{-1}\sin\omega_0}{1 - 2z^{-1}\cos\omega_0 + z^{-2}} = \frac{z\sin\omega_0}{z^2 - 2z\cos\omega_0 + 1}$$

The ROC is the intersection $|z| > 1 \cap |z| > 1 = \{|z| > 1\}$.

- **Poles:** complex conjugate pair on the unit circle at $z = e^{\pm j\omega_0}$.
- **Zero:** $z = 0$ (and $z = \infty$).

$$\boxed{\sin(\omega_0 n)\, u[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{z^{-1}\sin\omega_0}{1 - 2z^{-1}\cos\omega_0 + z^{-2}} = \frac{z\sin\omega_0}{z^2 - 2z\cos\omega_0 + 1}, \qquad \text{ROC: } |z| > 1}$$

**Damped sinusoidal sequence $r_0^n \sin(\omega_0 n)\, u[n]$ ($r_0 > 0$):**
Replacing $z$ by $z / r_0$ (exponential scaling property, Section 10.6.3):

$$r_0^n \sin(\omega_0 n)\, u[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{r_0 z^{-1}\sin\omega_0}{1 - 2 r_0 z^{-1}\cos\omega_0 + r_0^2 z^{-2}} = \frac{r_0 z\sin\omega_0}{z^2 - 2 r_0 z\cos\omega_0 + r_0^2}, \qquad \text{ROC: } |z| > r_0$$

---

### 10.3.6 The Cosinusoidal Sequence

Consider the causal cosinusoidal sequence $x[n] = \cos(\omega_0 n)\, u[n]$ ($\omega_0 \in \mathbb{R}$).

**Derivation:**
Using Euler's identity $\cos(\omega_0 n) = \frac{e^{j\omega_0 n} + e^{-j\omega_0 n}}{2}$:

$$x[n] = \frac{1}{2}\left(e^{j\omega_0}\right)^n u[n] + \frac{1}{2}\left(e^{-j\omega_0}\right)^n u[n]$$

Applying the causal exponential pair for $|z| > 1$:

$$X(z) = \frac{1}{2} \left( \frac{1}{1 - e^{j\omega_0} z^{-1}} + \frac{1}{1 - e^{-j\omega_0} z^{-1}} \right) = \frac{1}{2} \cdot \frac{(1 - e^{-j\omega_0} z^{-1}) + (1 - e^{j\omega_0} z^{-1})}{1 - 2z^{-1}\cos\omega_0 + z^{-2}}$$

$$X(z) = \frac{1}{2} \cdot \frac{2 - 2\cos(\omega_0)\, z^{-1}}{1 - 2z^{-1}\cos\omega_0 + z^{-2}} = \frac{1 - z^{-1}\cos\omega_0}{1 - 2z^{-1}\cos\omega_0 + z^{-2}} = \frac{z(z - \cos\omega_0)}{z^2 - 2z\cos\omega_0 + 1}$$

- **Poles:** complex conjugate pair on the unit circle at $z = e^{\pm j\omega_0}$.
- **Zeros:** $z = 0$ and $z = \cos\omega_0$.

$$\boxed{\cos(\omega_0 n)\, u[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{1 - z^{-1}\cos\omega_0}{1 - 2z^{-1}\cos\omega_0 + z^{-2}} = \frac{z(z - \cos\omega_0)}{z^2 - 2z\cos\omega_0 + 1}, \qquad \text{ROC: } |z| > 1}$$

**Damped cosinusoidal sequence $r_0^n \cos(\omega_0 n)\, u[n]$ ($r_0 > 0$):**

$$r_0^n \cos(\omega_0 n)\, u[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{1 - r_0 z^{-1}\cos\omega_0}{1 - 2 r_0 z^{-1}\cos\omega_0 + r_0^2 z^{-2}} = \frac{z(z - r_0\cos\omega_0)}{z^2 - 2 r_0 z\cos\omega_0 + r_0^2}, \qquad \text{ROC: } |z| > r_0$$

> **[ INSERT FIGURE HERE ]**
> *Figure 10.4: Pole-zero plot and ROC for the damped cosinusoidal sequence r_0^n cos(ω_0 n) u[n], showing complex conjugate poles at z = r_0 e^{±jω_0}, zeros at z = 0 and z = r_0 cos(ω_0), and the shaded ROC |z| > r_0.*

### Summary Table of Common Z-Transform Pairs

| Sequence $x[n]$ | $X(z)$ (in $z^{-1}$) | $X(z)$ (in $z$) | ROC |
|---|---|---|---|
| $\delta[n]$ | $1$ | $1$ | Entire $z$-plane |
| $\delta[n - k],\; k > 0$ | $z^{-k}$ | $\frac{1}{z^k}$ | $|z| > 0$ |
| $\delta[n + k],\; k > 0$ | $z^{k}$ | $z^{k}$ | $|z| < \infty$ |
| $u[n]$ | $\frac{1}{1 - z^{-1}}$ | $\frac{z}{z - 1}$ | $|z| > 1$ |
| $-u[-n - 1]$ | $\frac{1}{1 - z^{-1}}$ | $\frac{z}{z - 1}$ | $|z| < 1$ |
| $n\, u[n]$ | $\frac{z^{-1}}{(1 - z^{-1})^2}$ | $\frac{z}{(z - 1)^2}$ | $|z| > 1$ |
| $a^n\, u[n]$ | $\frac{1}{1 - a z^{-1}}$ | $\frac{z}{z - a}$ | $|z| > |a|$ |
| $-a^n\, u[-n - 1]$ | $\frac{1}{1 - a z^{-1}}$ | $\frac{z}{z - a}$ | $|z| < |a|$ |
| $n\, a^n\, u[n]$ | $\frac{a z^{-1}}{(1 - a z^{-1})^2}$ | $\frac{a z}{(z - a)^2}$ | $|z| > |a|$ |
| $-n\, a^n\, u[-n - 1]$ | $\frac{a z^{-1}}{(1 - a z^{-1})^2}$ | $\frac{a z}{(z - a)^2}$ | $|z| < |a|$ |
| $\sin(\omega_0 n)\, u[n]$ | $\frac{z^{-1}\sin\omega_0}{1 - 2z^{-1}\cos\omega_0 + z^{-2}}$ | $\frac{z\sin\omega_0}{z^2 - 2z\cos\omega_0 + 1}$ | $|z| > 1$ |
| $\cos(\omega_0 n)\, u[n]$ | $\frac{1 - z^{-1}\cos\omega_0}{1 - 2z^{-1}\cos\omega_0 + z^{-2}}$ | $\frac{z(z - \cos\omega_0)}{z^2 - 2z\cos\omega_0 + 1}$ | $|z| > 1$ |
| $r_0^n \sin(\omega_0 n)\, u[n]$ | $\frac{r_0 z^{-1}\sin\omega_0}{1 - 2r_0 z^{-1}\cos\omega_0 + r_0^2 z^{-2}}$ | $\frac{r_0 z\sin\omega_0}{z^2 - 2r_0 z\cos\omega_0 + r_0^2}$ | $|z| > r_0$ |
| $r_0^n \cos(\omega_0 n)\, u[n]$ | $\frac{1 - r_0 z^{-1}\cos\omega_0}{1 - 2r_0 z^{-1}\cos\omega_0 + r_0^2 z^{-2}}$ | $\frac{z(z - r_0\cos\omega_0)}{z^2 - 2r_0 z\cos\omega_0 + r_0^2}$ | $|z| > r_0$ |

---

## 10.4 Z-Transform and ROC of Finite Duration Sequences

A **finite-duration sequence** $x[n]$ is non-zero only on a finite interval $N_1 \le n \le N_2$, where $-\infty < N_1 \le N_2 < \infty$. Its Z-transform is a finite polynomial in $z$ and $z^{-1}$:

$$X(z) = \sum_{n=N_1}^{N_2} x[n]\, z^{-n}$$

Because there are only finitely many terms, convergence is guaranteed for **every finite non-zero $z$** ($0 < |z| < \infty$). The only points that can fail to converge are $z = 0$ (where $z^{-n} \to \infty$ for $n > 0$) and $z = \infty$ (where $z^{-n} = z^{|n|} \to \infty$ for $n < 0$).

This gives three distinct cases:

1. **Causal finite-duration sequence ($0 \le N_1 \le N_2$, with $N_2 > 0$):**
   $$X(z) = x[N_1] z^{-N_1} + \cdots + x[N_2] z^{-N_2}$$
   Contains only negative powers of $z$ (and possibly a constant term $x[0]$). Thus it diverges only at $z = 0$:
   $$\text{ROC: } |z| > 0 \quad (\text{entire } z\text{-plane except } z = 0)$$
   *(Special case: if $N_1 = N_2 = 0$, $x[n] = c\,\delta[n]$ has $X(z) = c$ and ROC is the entire $z$-plane including $0$ and $\infty$.)*

2. **Anti-causal finite-duration sequence ($N_1 \le N_2 \le 0$, with $N_1 < 0$):**
   $$X(z) = x[N_1] z^{|N_1|} + \cdots + x[N_2] z^{|N_2|}$$
   Contains only positive powers of $z$ (and possibly $x[0]$). Thus it diverges only at $z = \infty$:
   $$\text{ROC: } |z| < \infty \quad (\text{entire } z\text{-plane except } z = \infty)$$

3. **Two-sided finite-duration sequence ($N_1 < 0 < N_2$):**
   Contains both positive powers ($n < 0$) and negative powers ($n > 0$) of $z$. It diverges at both $z = 0$ and $z = \infty$:
   $$\text{ROC: } 0 < |z| < \infty \quad (\text{entire } z\text{-plane except } z = 0 \text{ and } z = \infty)$$

**Worked Example:**
Find the Z-transform and ROC of $x[n] = \{2, -1, \underset{\uparrow}{3}, 4, 5\}$ (so $n = -2, -1, 0, 1, 2$):

$$X(z) = 2z^2 - z + 3 + 4z^{-1} + 5z^{-2}$$

Since $X(z)$ contains both $z^2$ (diverges at $z = \infty$) and $z^{-2}$ (diverges at $z = 0$), the **ROC is $0 < |z| < \infty$**.

---

## 10.5 Properties of ROC

The Region of Convergence of a Z-transform $X(z)$ obeys **eight fundamental properties**:

1. **The ROC is a ring or disk in the $z$-plane centered at the origin.**
   Convergence of $\sum_{n=-\infty}^{\infty} |x[n]\, z^{-n}| = \sum_{n=-\infty}^{\infty} |x[n]|\, |z|^{-n}$ depends *only* on the magnitude $|z| = r$, not on the angle $\omega = \angle z$. Therefore, if $z_0$ is in the ROC, the entire circle $|z| = |z_0|$ is in the ROC.

2. **The ROC cannot contain any poles.**
   At a pole $z = p_k$, $|X(z)| \to \infty$, so the series cannot converge there. Thus, poles always lie *outside* the ROC (often forming its boundaries).

3. **If $x[n]$ is of finite duration, the ROC is the entire $z$-plane except possibly $z = 0$ and/or $z = \infty$.**
   (See Section 10.4.)

4. **If $x[n]$ is a right-sided sequence** ($x[n] = 0$ for $n < N_1$), **the ROC extends outward from the outermost pole to $\infty$:**
   $$\text{ROC: } |z| > r_{\max}$$
   (The point $z = \infty$ is included if $N_1 \ge 0$, and excluded if $N_1 < 0$.)

5. **If $x[n]$ is a left-sided sequence** ($x[n] = 0$ for $n > N_2$), **the ROC extends inward from the innermost non-zero pole to $0$:**
   $$\text{ROC: } |z| < r_{\min}$$
   (The point $z = 0$ is included if $N_2 \le 0$, and excluded if $N_2 > 0$.)

6. **If $x[n]$ is a two-sided sequence** (extends to both $+\infty$ and $-\infty$), **the ROC is an annular ring** $r_1 < |z| < r_2$ bounded on the inside by a pole at $|z| = r_1$ (from the right-sided part) and on the outside by a pole at $|z| = r_2$ (from the left-sided part).
   - If $r_1 \ge r_2$, the two regions $|z| > r_1$ and $|z| < r_2$ have **no overlap**, so the ROC is empty and the Z-transform **does not exist**.

7. **The ROC must be a connected region.**
   For any rational $X(z)$, the ROC is a single connected annulus (or disk, or exterior of a circle) containing no poles. It can never consist of two disconnected rings.

8. **The DTFT of $x[n]$ converges (absolutely) if and only if the ROC of $X(z)$ includes the unit circle $|z| = 1$.**

> **[ INSERT FIGURE HERE ]**
> *Figure 10.5: The four canonical ROC geometries in the z-plane: (a) Right-sided sequence (ROC: |z| > r_max, exterior to outermost pole); (b) Left-sided sequence (ROC: |z| < r_min, interior to innermost pole); (c) Two-sided sequence (ROC: r_1 < |z| < r_2, annular ring between poles); (d) Empty ROC when r_1 > r_2 (no common convergence region, Z-transform does not exist).*

---

## 10.6 Properties of Z-Transform

Throughout this section, let:

$$x[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; X(z) \quad (\text{ROC: } R), \qquad x_1[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; X_1(z) \quad (\text{ROC: } R_1), \qquad x_2[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; X_2(z) \quad (\text{ROC: } R_2)$$

### 10.6.1 Linearity Property

**Statement:** For any complex constants $a_1, a_2$:

$$a_1 x_1[n] + a_2 x_2[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; a_1 X_1(z) + a_2 X_2(z), \qquad \text{ROC} \supseteq R_1 \cap R_2$$

**Proof:**

$$\mathcal{Z}\{a_1 x_1[n] + a_2 x_2[n]\} = \sum_{n=-\infty}^{\infty} \big(a_1 x_1[n] + a_2 x_2[n]\big) z^{-n} = a_1 \sum_{n=-\infty}^{\infty} x_1[n] z^{-n} + a_2 \sum_{n=-\infty}^{\infty} x_2[n] z^{-n} = a_1 X_1(z) + a_2 X_2(z)$$

Both sums converge simultaneously on $R_1 \cap R_2$.

> **Key Fact (Why $\supseteq$ instead of $=$):** If a linear combination produces **pole-zero cancellation** (for instance, $u[n] - u[n-1] = \delta[n]$ cancels the pole at $z = 1$), the resulting ROC can be **larger** than $R_1 \cap R_2$.

---

### 10.6.2 Time Shifting Property

#### Bilateral Time Shifting
**Statement:** For any integer $n_0$:

$$x[n - n_0] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; z^{-n_0} X(z), \qquad \text{ROC} = R \text{ (except possibly } z = 0 \text{ or } z = \infty\text{)}$$

**Proof:**
Let $m = n - n_0$, so $n = m + n_0$:

$$\mathcal{Z}\{x[n - n_0]\} = \sum_{n=-\infty}^{\infty} x[n - n_0]\, z^{-n} = \sum_{m=-\infty}^{\infty} x[m]\, z^{-(m + n_0)} = z^{-n_0} \sum_{m=-\infty}^{\infty} x[m]\, z^{-m} = z^{-n_0} X(z)$$

Multiplying by $z^{-n_0}$ does not change convergence for any $0 < |z| < \infty$, though it may add or remove a pole at $z = 0$ (if $n_0 > 0$) or $z = \infty$ (if $n_0 < 0$).

#### Unilateral Time Shifting (Essential for Difference Equations)
For the unilateral Z-transform $X^+(z) = \sum_{n=0}^{\infty} x[n]\, z^{-n}$, shifting brings in **initial conditions**:

1. **Delay by $k > 0$ samples ($x[n - k]$):**
   $$\mathcal{Z}_u\{x[n - k]\} = \sum_{n=0}^{\infty} x[n - k]\, z^{-n} = \sum_{m=-k}^{\infty} x[m]\, z^{-(m+k)} = z^{-k} \left( \sum_{m=-k}^{-1} x[m]\, z^{-m} + \sum_{m=0}^{\infty} x[m]\, z^{-m} \right)$$
   $$\boxed{\mathcal{Z}_u\{x[n - k]\} = z^{-k} X^+(z) + \sum_{m=1}^{k} x[-m]\, z^{-(k - m)}}$$
   In particular, for $k = 1$ and $k = 2$:
   - $\mathcal{Z}_u\{x[n - 1]\} = z^{-1} X^+(z) + x[-1]$
   - $\mathcal{Z}_u\{x[n - 2]\} = z^{-2} X^+(z) + x[-1] z^{-1} + x[-2]$

2. **Advance by $k > 0$ samples ($x[n + k]$):**
   $$\mathcal{Z}_u\{x[n + k]\} = \sum_{n=0}^{\infty} x[n + k]\, z^{-n} = z^k \sum_{m=k}^{\infty} x[m]\, z^{-m} = z^k \left( X^+(z) - \sum_{m=0}^{k-1} x[m]\, z^{-m} \right)$$
   $$\boxed{\mathcal{Z}_u\{x[n + k]\} = z^k X^+(z) - \sum_{m=0}^{k-1} x[m]\, z^{k - m}}$$

---

### 10.6.3 Multiplication by an Exponential Sequence Property

**Statement:** For any non-zero complex number $z_0$:

$$z_0^n\, x[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; X\!\left(\frac{z}{z_0}\right), \qquad \text{ROC} = |z_0|\, R = \{ z \mid z/z_0 \in R \}$$

**Proof:**

$$\mathcal{Z}\{z_0^n\, x[n]\} = \sum_{n=-\infty}^{\infty} z_0^n\, x[n]\, z^{-n} = \sum_{n=-\infty}^{\infty} x[n] \left(\frac{z}{z_0}\right)^{-n} = X\!\left(\frac{z}{z_0}\right)$$

Convergence holds when $z/z_0 \in R$. If $R = \{r_1 < |z| < r_2\}$, then the new ROC is $|z_0| r_1 < |z| < |z_0| r_2$.

- **Special case (frequency shift / modulation):** With $z_0 = e^{j\omega_0}$ ($|z_0| = 1$):
  $$e^{j\omega_0 n}\, x[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; X\!\left(e^{-j\omega_0} z\right), \qquad \text{ROC} = R$$
  This rotates all poles and zeros counterclockwise by $\omega_0$ radians.

---

### 10.6.4 Time Reversal Property

**Statement:**

$$x[-n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; X(z^{-1}), \qquad \text{ROC} = \frac{1}{R} = \{ z \mid z^{-1} \in R \}$$

**Proof:**
Let $m = -n$:

$$\mathcal{Z}\{x[-n]\} = \sum_{n=-\infty}^{\infty} x[-n]\, z^{-n} = \sum_{m=-\infty}^{\infty} x[m]\, z^{m} = \sum_{m=-\infty}^{\infty} x[m]\, \left(z^{-1}\right)^{-m} = X(z^{-1})$$

If $R = \{r_1 < |z| < r_2\}$, then $r_1 < |z|^{-1} < r_2 \implies \frac{1}{r_2} < |z| < \frac{1}{r_1}$.

---

### 10.6.5 Time Expansion Property

Define the **upsampled (time-expanded)** sequence by an integer factor $k \ge 1$ (inserting $k - 1$ zeros between consecutive samples):

$$x_{(k)}[n] = \begin{cases} x[n/k], & \text{if } n \text{ is a multiple of } k \\ 0, & \text{otherwise} \end{cases}$$

**Statement:**

$$x_{(k)}[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; X(z^k), \qquad \text{ROC} = R^{1/k} = \{ z \mid z^k \in R \}$$

**Proof:**
Only indices $n = mk$ ($m \in \mathbb{Z}$) are non-zero:

$$\mathcal{Z}\{x_{(k)}[n]\} = \sum_{n=-\infty}^{\infty} x_{(k)}[n]\, z^{-n} = \sum_{m=-\infty}^{\infty} x[m]\, z^{-mk} = \sum_{m=-\infty}^{\infty} x[m]\, \left(z^k\right)^{-m} = X(z^k)$$

If $R = \{r_1 < |z| < r_2\}$, then $r_1 < |z|^k < r_2 \implies r_1^{1/k} < |z| < r_2^{1/k}$.

---

### 10.6.6 Multiplication by $n$ or Differentiation in $z$-domain Property

**Statement:**

$$n\, x[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; -z \frac{d X(z)}{dz}, \qquad \text{ROC} = R$$

**Proof:**
Differentiating $X(z) = \sum_{n=-\infty}^{\infty} x[n]\, z^{-n}$ term-by-term with respect to $z$ (valid inside the open ROC):

$$\frac{d X(z)}{dz} = \sum_{n=-\infty}^{\infty} x[n]\, (-n)\, z^{-n-1} = -z^{-1} \sum_{n=-\infty}^{\infty} \big(n\, x[n]\big) z^{-n} = -z^{-1}\, \mathcal{Z}\{n\, x[n]\}$$

Multiplying both sides by $-z$:

$$\mathcal{Z}\{n\, x[n]\} = -z \frac{d X(z)}{dz}$$

---

### 10.6.7 Conjugation Property

**Statement:**

$$x^*[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; X^*(z^*), \qquad \text{ROC} = R$$

**Proof:**

$$\mathcal{Z}\{x^*[n]\} = \sum_{n=-\infty}^{\infty} x^*[n]\, z^{-n} = \left( \sum_{n=-\infty}^{\infty} x[n]\, (z^*)^{-n} \right)^* = X^*(z^*)$$

**Corollary (Real sequences):** If $x[n]$ is real-valued ($x^*[n] = x[n]$), then $X(z) = X^*(z^*)$, which implies that any complex poles and zeros of $X(z)$ must occur in **complex conjugate pairs**.

---

### 10.6.8 Convolution Property

Let $y[n] = x_1[n] * x_2[n] = \sum_{k=-\infty}^{\infty} x_1[k]\, x_2[n - k]$.

**Statement:**

$$x_1[n] * x_2[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; X_1(z)\, X_2(z), \qquad \text{ROC} \supseteq R_1 \cap R_2$$

**Proof:**
For $z \in R_1 \cap R_2$ (where absolute convergence permits interchanging the order of summation):

$$\mathcal{Z}\{x_1[n] * x_2[n]\} = \sum_{n=-\infty}^{\infty} \left( \sum_{k=-\infty}^{\infty} x_1[k]\, x_2[n - k] \right) z^{-n} = \sum_{k=-\infty}^{\infty} x_1[k] \left( \sum_{n=-\infty}^{\infty} x_2[n - k]\, z^{-n} \right)$$

Substituting $m = n - k$ ($n = m + k$) in the inner sum:

$$= \sum_{k=-\infty}^{\infty} x_1[k]\, z^{-k} \left( \sum_{m=-\infty}^{\infty} x_2[m]\, z^{-m} \right) = X_1(z)\, X_2(z)$$

Again, pole-zero cancellation between $X_1(z)$ and $X_2(z)$ can make the final ROC larger than $R_1 \cap R_2$.

---

### 10.6.9 The Multiplication Property or Complex Convolution Property

**Statement:**

$$x_1[n]\, x_2[n] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{1}{2\pi j} \oint_C X_1(v)\, X_2\!\left(\frac{z}{v}\right) v^{-1}\, dv, \qquad \text{ROC} \supseteq R_1 \cdot R_2$$

where $R_1 \cdot R_2 = \{ r_1 r_2 \mid r_1 \in R_1,\; r_2 \in R_2 \}$, and $C$ is a counterclockwise closed contour around the origin lying in the overlap region $v \in R_1$ and $z/v \in R_2$.

**Proof:**
Substitute the inverse Z-transform $x_1[n] = \frac{1}{2\pi j} \oint_C X_1(v)\, v^{n-1}\, dv$ into $\mathcal{Z}\{x_1[n]\, x_2[n]\}$:

$$\mathcal{Z}\{x_1[n]\, x_2[n]\} = \sum_{n=-\infty}^{\infty} \left( \frac{1}{2\pi j} \oint_C X_1(v)\, v^{n-1}\, dv \right) x_2[n]\, z^{-n}$$

Interchanging summation and integration (valid inside the common ROC):

$$= \frac{1}{2\pi j} \oint_C X_1(v) \left[ \sum_{n=-\infty}^{\infty} x_2[n] \left(\frac{z}{v}\right)^{-n} \right] v^{-1}\, dv = \frac{1}{2\pi j} \oint_C X_1(v)\, X_2\!\left(\frac{z}{v}\right) v^{-1}\, dv$$

---

### 10.6.10 Correlation Property

Define the **cross-correlation** of $x[n]$ and $y[n]$ as:

$$r_{xy}[l] = \sum_{n=-\infty}^{\infty} x[n]\, y^*[n - l] = x[l] * y^*[-l]$$

**Statement:**

$$r_{xy}[l] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; R_{xy}(z) = X(z)\, Y^*\!\left(\frac{1}{z^*}\right), \qquad \text{ROC} \supseteq R_x \cap \frac{1}{R_y}$$

For **real** sequences ($y^*[n] = y[n]$), this simplifies to:

$$R_{xy}(z) = X(z)\, Y(z^{-1})$$

**Proof:**
Since $r_{xy}[l] = x[l] * g[l]$ where $g[l] = y^*[-l]$, combine Time Reversal (10.6.4) and Conjugation (10.6.7):

$$\mathcal{Z}\{y^*[-l]\} = Y^*\!\left((z^{-1})^*\right) = Y^*\!\left(\frac{1}{z^*}\right), \qquad \text{ROC} = \frac{1}{R_y}$$

By the Convolution Property (10.6.8):

$$R_{xy}(z) = X(z)\, Y^*\!\left(\frac{1}{z^*}\right)$$

---

### 10.6.11 Accumulation Property

Let $y[n] = \sum_{k=-\infty}^{n} x[k]$ be the running sum (discrete-time integrator) of $x[n]$.

**Statement:**

$$\sum_{k=-\infty}^{n} x[k] \;\stackrel{\mathcal{Z}}{\longleftrightarrow}\; \frac{1}{1 - z^{-1}}\, X(z) = \frac{z}{z - 1}\, X(z), \qquad \text{ROC} \supseteq R \cap \{|z| > 1\}$$

**Proof:**
Notice that the running sum is the convolution of $x[n]$ with the unit step $u[n]$:

$$y[n] = \sum_{k=-\infty}^{n} x[k] = \sum_{k=-\infty}^{\infty} x[k]\, u[n - k] = x[n] * u[n]$$

Applying the Convolution Property (10.6.8) with $\mathcal{Z}\{u[n]\} = \frac{1}{1 - z^{-1}}$ (ROC: $|z| > 1$):

$$Y(z) = X(z)\, \frac{1}{1 - z^{-1}}, \qquad \text{ROC} \supseteq R \cap \{|z| > 1\}$$

---

### 10.6.12 Parseval's Theorem or Relation or Property

**Statement:** If the ROCs of $X_1(z)$ and $X_2^*(1/z^*)$ overlap (for example, if both $x_1[n]$ and $x_2[n]$ have finite energy and the unit circle $|z| = 1$ lies in $R_1 \cap \frac{1}{R_2}$):

$$\sum_{n=-\infty}^{\infty} x_1[n]\, x_2^*[n] = \frac{1}{2\pi j} \oint_C X_1(v)\, X_2^*\!\left(\frac{1}{v^*}\right) v^{-1}\, dv$$

For $x_1[n] = x_2[n] = x[n]$ (total signal energy):

$$\sum_{n=-\infty}^{\infty} |x[n]|^2 = \frac{1}{2\pi j} \oint_C X(v)\, X^*\!\left(\frac{1}{v^*}\right) v^{-1}\, dv$$

**Proof:**
In the Complex Convolution Property (10.6.9), replace $x_2[n]$ with $x_2^*[n]$ (whose Z-transform is $X_2^*(z^*)$) and evaluate at $z = 1$:

$$\left. \mathcal{Z}\{x_1[n]\, x_2^*[n]\} \right|_{z = 1} = \sum_{n=-\infty}^{\infty} x_1[n]\, x_2^*[n] = \frac{1}{2\pi j} \oint_C X_1(v)\, X_2^*\!\left(\left(\frac{1}{v}\right)^*\right) v^{-1}\, dv$$

Setting $v = e^{j\omega}$ ($dv = j e^{j\omega} d\omega$, $1/v^* = e^{j\omega}$) recovers the DTFT Parseval relation $\sum |x[n]|^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi} |X(e^{j\omega})|^2 d\omega$.

---

### 10.6.13 Initial Value Theorem

**Statement:** If $x[n]$ is **causal** ($x[n] = 0$ for $n < 0$), then:

$$x[0] = \lim_{z \to \infty} X(z)$$

**Proof:**
Since $x[n] = 0$ for $n < 0$, the Z-transform expands as:

$$X(z) = \sum_{n=0}^{\infty} x[n]\, z^{-n} = x[0] + x[1]\, z^{-1} + x[2]\, z^{-2} + \cdots$$

Taking the limit as $z \to \infty$, every term $z^{-n} \to 0$ for $n \ge 1$, leaving:

$$\lim_{z \to \infty} X(z) = x[0]$$

*(Extension: $x[1] = \lim_{z\to\infty} z\big(X(z) - x[0]\big)$, and in general $x[k] = \lim_{z\to\infty} z^k \big(X(z) - \sum_{m=0}^{k-1} x[m] z^{-m}\big)$.)*

---

### 10.6.14 Final Value Theorem

**Statement:** If $x[n]$ is **causal** and all poles of $(1 - z^{-1}) X(z)$ lie **strictly inside the unit circle** ($|z| < 1$), then:

$$\lim_{n \to \infty} x[n] = \lim_{z \to 1} \left(1 - z^{-1}\right) X(z) = \lim_{z \to 1} \frac{z - 1}{z}\, X(z)$$

**Proof:**
Consider the unilateral Z-transform of the first difference $x[n] - x[n - 1]$:

$$\sum_{n=0}^{\infty} \big(x[n] - x[n - 1]\big) z^{-n} = X(z) - z^{-1} X(z) = (1 - z^{-1}) X(z)$$

(since $x[-1] = 0$ by causality). Now take the limit $z \to 1$:

$$\lim_{z \to 1} (1 - z^{-1}) X(z) = \lim_{N \to \infty} \sum_{n=0}^{N} \big(x[n] - x[n - 1]\big) = \lim_{N \to \infty} \big(x[N] - x[-1]\big) = \lim_{N \to \infty} x[N]$$

where the interchange of limit and sum is valid precisely when $(1 - z^{-1}) X(z)$ converges at $z = 1$, i.e., all its poles lie strictly inside the unit circle $|z| < 1$ (so $X(z)$ itself can have at most a *simple* pole at $z = 1$, and no poles on or outside $|z| = 1$ otherwise).

> **Warning:** Always verify the pole condition before applying the Final Value Theorem! For $x[n] = (-1)^n u[n]$, $X(z) = \frac{1}{1 + z^{-1}}$ has a pole at $z = -1$ (on the unit circle). The formula $(1 - z^{-1})X(z)|_{z=1}$ falsely gives $0$, whereas $(-1)^n$ oscillates and has no limit.

### Summary Table of Z-Transform Properties

| Property | Time Domain | $z$-Domain | ROC |
|---|---|---|---|
| **Linearity** | $a_1 x_1[n] + a_2 x_2[n]$ | $a_1 X_1(z) + a_2 X_2(z)$ | $\supseteq R_1 \cap R_2$ |
| **Time Shifting (Bilateral)** | $x[n - n_0]$ | $z^{-n_0} X(z)$ | $R$ (except $0$ or $\infty$) |
| **Exp. Scaling** | $z_0^n\, x[n]$ | $X(z / z_0)$ | $|z_0|\, R$ |
| **Time Reversal** | $x[-n]$ | $X(z^{-1})$ | $1 / R$ |
| **Time Expansion** | $x_{(k)}[n]$ | $X(z^k)$ | $R^{1/k}$ |
| **Diff. in $z$-domain** | $n\, x[n]$ | $-z \frac{dX(z)}{dz}$ | $R$ |
| **Conjugation** | $x^*[n]$ | $X^*(z^*)$ | $R$ |
| **Convolution** | $x_1[n] * x_2[n]$ | $X_1(z)\, X_2(z)$ | $\supseteq R_1 \cap R_2$ |
| **Multiplication** | $x_1[n]\, x_2[n]$ | $\frac{1}{2\pi j} \oint_C X_1(v) X_2(z/v) v^{-1} dv$ | $\supseteq R_1 \cdot R_2$ |
| **Correlation** | $x[n] * y^*[-n]$ | $X(z)\, Y^*(1/z^*)$ | $\supseteq R_x \cap (1/R_y)$ |
| **Accumulation** | $\sum_{k=-\infty}^n x[k]$ | $\frac{1}{1 - z^{-1}} X(z)$ | $\supseteq R \cap \{|z| > 1\}$ |
| **Parseval's Relation** | $\sum_{n=-\infty}^\infty |x[n]|^2$ | $\frac{1}{2\pi j}\oint_C X(v) X^*(1/v^*) v^{-1} dv$ | $|z|=1 \subset R \cap (1/R)$ |
| **Initial Value** | $x[0]$ (causal) | $\lim_{z\to\infty} X(z)$ | — |
| **Final Value** | $\lim_{n\to\infty} x[n]$ (causal) | $\lim_{z\to 1} (1 - z^{-1}) X(z)$ | Poles of $(1-z^{-1})X(z)$ in $|z|<1$ |

---

## 10.7 Inverse Z-Transform

The formal inverse Z-transform is the contour integral $x[n] = \frac{1}{2\pi j} \oint_C X(z)\, z^{n-1}\, dz$. In practice, four standard methods are used to invert $X(z)$ given its ROC.

### 10.7.1 Long Division Method

Also called the **power series expansion method**, this directly expands $X(z)$ into a Laurent series $\sum_{n=-\infty}^{\infty} x[n]\, z^{-n}$ and reads off $x[n]$ as the coefficient of $z^{-n}$.

- **If ROC is $|z| > r_{\max}$ (causal / right-sided):** Write numerator and denominator in **descending powers of $z$** (or ascending powers of $z^{-1}$) and perform polynomial long division to obtain negative powers $z^0, z^{-1}, z^{-2}, \ldots$.
- **If ROC is $|z| < r_{\min}$ (anti-causal / left-sided):** Write numerator and denominator in **ascending powers of $z$** (starting with the lowest power of $z$) and divide to obtain positive powers $z^0, z^1, z^2, \ldots$.

> **Limitation:** Long division gives sample values one by one ($x[0], x[1], x[2], \ldots$), rather than a closed-form formula in $n$.

**Worked Example:**
Find the first four non-zero samples of $x[n]$ for $X(z) = \frac{1}{1 - 1.5 z^{-1} + 0.5 z^{-2}}$ for:
**(a) ROC: $|z| > 1$ (causal)** and **(b) ROC: $|z| < 0.5$ (anti-causal)**.

- **(a) ROC: $|z| > 1$:** Divide $1$ by $(1 - 1.5 z^{-1} + 0.5 z^{-2})$ in ascending powers of $z^{-1}$:
  - Quotient term 1: $1 \implies$ remainder $1.5 z^{-1} - 0.5 z^{-2}$
  - Quotient term 2: $+1.5 z^{-1} \implies$ remainder $(2.25 - 0.5)z^{-2} - 0.75 z^{-3} = 1.75 z^{-2} - 0.75 z^{-3}$
  - Quotient term 3: $+1.75 z^{-2} \implies$ remainder $(2.625 - 0.75)z^{-3} - 0.875 z^{-4} = 1.875 z^{-3} - 0.875 z^{-4}$
  - Quotient term 4: $+1.875 z^{-3} \implies \cdots$
  $$X(z) = 1 + 1.5 z^{-1} + 1.75 z^{-2} + 1.875 z^{-3} + \cdots$$
  Hence $x[0] = 1,\; x[1] = 1.5,\; x[2] = 1.75,\; x[3] = 1.875$ (and $x[n] = 0$ for $n < 0$).

- **(b) ROC: $|z| < 0.5$:** Rewrite $X(z) = \frac{z^2}{z^2 - 1.5 z + 0.5} = \frac{z^2}{0.5 - 1.5 z + z^2}$ and divide in **ascending powers of $z$**:
  - $\frac{z^2}{0.5} = 2z^2 \implies$ remainder $3z^3 - 2z^4$
  - $\frac{3z^3}{0.5} = 6z^3 \implies$ remainder $7z^4 - 6z^5$
  - $\frac{7z^4}{0.5} = 14z^4 \implies \cdots$
  $$X(z) = 2z^2 + 6z^3 + 14z^4 + \cdots$$
  Reading off the coefficients of $z^{-n}$: $x[-2] = 2,\; x[-3] = 6,\; x[-4] = 14,\; \ldots$ (and $x[n] = 0$ for $n \ge -1$).

---

### 10.7.2 Partial Fraction Expansion Method

When $X(z)$ is a rational function $X(z) = \frac{N(z)}{D(z)}$, we decompose it into a sum of elementary first- or second-order terms whose inverse Z-transforms are known from Section 10.3.

**Standard Procedure (expanding $X(z)/z$):**
1. If $\deg_z N(z) \ge \deg_z D(z)$ (or in $z^{-1}$, $M \ge N$), perform **one step of long division** first so that the remainder is strictly proper, yielding $\delta[n], \delta[n-1], \ldots$ terms.
2. Factor $D(z)$ into poles $p_1, p_2, \ldots, p_N$, and expand $\frac{X(z)}{z}$ (so that multiplying back by $z$ gives terms of the form $\frac{A_k z}{z - p_k} = \frac{A_k}{1 - p_k z^{-1}}$):
   - **Distinct poles ($p_k$):**
     $$\frac{X(z)}{z} = \sum_{k=1}^{N} \frac{A_k}{z - p_k}, \qquad A_k = \left. (z - p_k) \frac{X(z)}{z} \right|_{z = p_k}$$
   - **Repeated pole of multiplicity $m$ at $z = p$:**
     Contributes $\sum_{r=1}^{m} \frac{C_r}{(z - p)^r}$, where:
     $$C_{m-j} = \frac{1}{j!} \left. \frac{d^j}{dz^j} \left[ (z - p)^m \frac{X(z)}{z} \right] \right|_{z = p}, \qquad j = 0, 1, \ldots, m - 1$$
3. Multiply both sides by $z$ to obtain $X(z)$.
4. Use the **ROC** to decide whether each pole $p_k$ corresponds to a **right-sided** term ($|z| > |p_k| \implies p_k^n u[n]$) or a **left-sided** term ($|z| < |p_k| \implies -p_k^n u[-n-1]$).

**Worked Example:**
Find $x[n]$ for $X(z) = \frac{z(z + 1)}{(z - 0.5)(z - 2)}$ with **ROC: $0.5 < |z| < 2$**.

1. Divide by $z$:
   $$\frac{X(z)}{z} = \frac{z + 1}{(z - 0.5)(z - 2)} = \frac{A}{z - 0.5} + \frac{B}{z - 2}$$
2. Compute residues:
   $$A = \left.\frac{z + 1}{z - 2}\right|_{z = 0.5} = \frac{1.5}{-1.5} = -1, \qquad B = \left.\frac{z + 1}{z - 0.5}\right|_{z = 2} = \frac{3}{1.5} = 2$$
3. Multiply by $z$:
   $$X(z) = -\frac{z}{z - 0.5} + \frac{2z}{z - 2}$$
4. Apply ROC $0.5 < |z| < 2$:
   - Pole at $0.5$: ROC satisfies $|z| > 0.5 \implies$ causal: $-(0.5)^n\, u[n]$.
   - Pole at $2$: ROC satisfies $|z| < 2 \implies$ anti-causal: $2\big(-(2)^n\, u[-n - 1]\big) = -2 \cdot 2^n\, u[-n - 1]$.
   $$x[n] = -(0.5)^n\, u[n] - 2^{n+1}\, u[-n - 1]$$

---

### 10.7.3 Residue Method

From Cauchy's Residue Theorem, the inverse Z-transform contour integral is:

$$x[n] = \frac{1}{2\pi j} \oint_C X(z)\, z^{n-1}\, dz = \sum_{\substack{\text{poles } p_k \\ \text{inside } C}} \operatorname{Res}\!\left[ X(z)\, z^{n-1},\; z = p_k \right]$$

where $C$ is a counterclockwise closed contour inside the ROC encircling the origin.

- For a **simple pole** at $z = p_k$:
  $$\operatorname{Res}\!\left[ X(z)\, z^{n-1},\; z = p_k \right] = \lim_{z \to p_k} (z - p_k)\, X(z)\, z^{n-1}$$
- For a **pole of order $m$** at $z = p_k$:
  $$\operatorname{Res}\!\left[ X(z)\, z^{n-1},\; z = p_k \right] = \frac{1}{(m - 1)!} \lim_{z \to p_k} \frac{d^{m-1}}{dz^{m-1}} \left[ (z - p_k)^m\, X(z)\, z^{n-1} \right]$$

> **Tip for $n < 0$:** When $n < 0$, $z^{n-1}$ introduces a pole of order $|n| + 1$ at $z = 0$ inside $C$. Instead of differentiating $|n|$ times at $z = 0$, it is much easier to substitute $z = 1/w$ ($dz = -w^{-2} dw$, reversing contour orientation), which converts the integral into residues at poles *outside* $C$ (now inside $|w|$-contour).

> **[ INSERT FIGURE HERE ]**
> *Figure 10.6: Counterclockwise integration contour C in the z-plane lying inside an annular ROC r_1 < |z| < r_2, enclosing the origin and all poles with |p_k| ≤ r_1 (while excluding poles with |p_k| ≥ r_2).*

**Worked Example:**
Find $x[n]$ for $n \ge 0$ for $X(z) = \frac{z^2}{(z - 0.5)(z - 0.25)}$, **ROC: $|z| > 0.5$**.

For $n \ge 0$, $X(z) z^{n-1} = \frac{z^{n+1}}{(z - 0.5)(z - 0.25)}$ has no pole at $z = 0$ (since $n + 1 \ge 1$), and both simple poles $z = 0.5$ and $z = 0.25$ lie inside $C$ ($|z| > 0.5$):

$$\operatorname{Res}(z = 0.5) = \frac{(0.5)^{n+1}}{0.5 - 0.25} = \frac{(0.5)^{n+1}}{0.25} = 2 (0.5)^n$$

$$\operatorname{Res}(z = 0.25) = \frac{(0.25)^{n+1}}{0.25 - 0.5} = \frac{(0.25)^{n+1}}{-0.25} = -(0.25)^n$$

Therefore, for $n \ge 0$:

$$x[n] = \big[2(0.5)^n - (0.25)^n\big]\, u[n]$$

*(Check: $x[0] = 2 - 1 = 1$, matching $\lim_{z\to\infty} X(z) = 1$.)*

---

### 10.7.4 Convolution Method

By the Convolution Property (10.6.8), if $X(z)$ can be factored as a product $X(z) = X_1(z)\, X_2(z)$ where $x_1[n] = \mathcal{Z}^{-1}\{X_1(z)\}$ and $x_2[n] = \mathcal{Z}^{-1}\{X_2(z)\}$ are known, then:

$$x[n] = x_1[n] * x_2[n] = \sum_{k=-\infty}^{\infty} x_1[k]\, x_2[n - k]$$

**Worked Example:**
Find $x[n]$ for $X(z) = \frac{1}{(1 - a z^{-1})(1 - b z^{-1})}$ with $a \ne b$ and **ROC: $|z| > \max(|a|, |b|)$**.

Factor $X(z) = X_1(z)\, X_2(z)$ with:
- $X_1(z) = \frac{1}{1 - a z^{-1}} \implies x_1[n] = a^n\, u[n]$
- $X_2(z) = \frac{1}{1 - b z^{-1}} \implies x_2[n] = b^n\, u[n]$

Convolve for $n \ge 0$:

$$x[n] = \sum_{k=0}^{n} a^k\, b^{n - k} = b^n \sum_{k=0}^{n} \left(\frac{a}{b}\right)^k = b^n \cdot \frac{1 - (a/b)^{n+1}}{1 - a/b} = \frac{b^{n+1} - a^{n+1}}{b - a}\, u[n] = \frac{a^{n+1} - b^{n+1}}{a - b}\, u[n]$$

*(If $a = b$, the sum has $n + 1$ identical terms $a^n$, giving $x[n] = (n + 1) a^n\, u[n]$.)*

---

## 10.8 Transform Analysis of LTI Systems

### 10.8.1 System Function and Impulse Response

For a discrete-time Linear Time-Invariant (LTI) system with impulse response $h[n]$, the output $y[n]$ for any input $x[n]$ is the convolution:

$$y[n] = x[n] * h[n]$$

Taking the bilateral Z-transform using the Convolution Property (10.6.8):

$$Y(z) = H(z)\, X(z)$$

where **$H(z) = \mathcal{Z}\{h[n]\}$** is the **system function** (or **transfer function**) of the LTI system:

$$H(z) = \frac{Y(z)}{X(z)} = \sum_{n=-\infty}^{\infty} h[n]\, z^{-n}$$

In factored **pole-zero form**:

$$H(z) = K\, \frac{\prod_{k=1}^{M} (1 - z_k z^{-1})}{\prod_{k=1}^{N} (1 - p_k z^{-1})} = K\, z^{N - M}\, \frac{\prod_{k=1}^{M} (z - z_k)}{\prod_{k=1}^{N} (z - p_k)}$$

where $z_k$ are the **zeros**, $p_k$ are the **poles**, and $K$ is the gain constant.

#### System Interconnections in the $z$-Domain
- **Cascade (Series):** $H_{\text{eq}}(z) = H_1(z)\, H_2(z)$
- **Parallel:** $H_{\text{eq}}(z) = H_1(z) + H_2(z)$
- **Negative Feedback:** $H_{\text{eq}}(z) = \frac{G(z)}{1 + G(z)\, H(z)}$

> **[ INSERT FIGURE HERE ]**
> *Figure 10.7: LTI system interconnections in the z-domain: (a) Cascade connection H_eq(z) = H_1(z)H_2(z), (b) Parallel connection H_eq(z) = H_1(z) + H_2(z), and (c) Negative feedback connection H_eq(z) = G(z) / [1 + G(z)H(z)].*

---

### 10.8.2 Relationship between Transfer Function and Difference Equation

A general $N$-th order linear constant-coefficient difference equation (LCCDE) is:

$$\sum_{k=0}^{N} a_k\, y[n - k] = \sum_{m=0}^{M} b_m\, x[n - m] \qquad (a_0 \ne 0)$$

Assuming the system is LTI (zero initial conditions / initially at rest), take the bilateral Z-transform of both sides using the Linearity (10.6.1) and Time-Shifting (10.6.2) properties:

$$\sum_{k=0}^{N} a_k\, z^{-k}\, Y(z) = \sum_{m=0}^{M} b_m\, z^{-m}\, X(z)$$

Factoring out $Y(z)$ and $X(z)$:

$$Y(z) \sum_{k=0}^{N} a_k\, z^{-k} = X(z) \sum_{m=0}^{M} b_m\, z^{-m}$$

Dividing by $X(z)$ gives the rational **transfer function**:

$$H(z) = \frac{Y(z)}{X(z)} = \frac{\sum_{m=0}^{M} b_m\, z^{-m}}{\sum_{k=0}^{N} a_k\, z^{-k}} = \frac{b_0 + b_1 z^{-1} + \cdots + b_M z^{-M}}{a_0 + a_1 z^{-1} + \cdots + a_N z^{-N}}$$

- **FIR (Finite Impulse Response) / All-zero system:** $a_k = 0$ for $k \ge 1$, so $H(z) = \sum_{m=0}^{M} \frac{b_m}{a_0} z^{-m}$ has poles only at $z = 0$.
- **IIR (Infinite Impulse Response) system:** At least one $a_k \ne 0$ for $k \ge 1$, introducing non-zero poles.

**Worked Example:**
An LTI causal system is described by $y[n] - \frac{3}{4} y[n - 1] + \frac{1}{8} y[n - 2] = 2 x[n] - x[n - 1]$. Find $H(z)$, its poles and zeros, and $h[n]$.

1. Take the Z-transform:
   $$\left(1 - \frac{3}{4} z^{-1} + \frac{1}{8} z^{-2}\right) Y(z) = \left(2 - z^{-1}\right) X(z)$$
2. Form $H(z)$ and factor:
   $$H(z) = \frac{2 - z^{-1}}{1 - \frac{3}{4} z^{-1} + \frac{1}{8} z^{-2}} = \frac{z(2z - 1)}{\left(z - \frac{1}{2}\right)\left(z - \frac{1}{4}\right)}$$
   - **Zeros:** $z = 0,\; z = \frac{1}{2}$.
   - **Poles:** $z = \frac{1}{2},\; z = \frac{1}{4}$.
   *(Notice pole-zero cancellation at $z = \frac{1}{2}$!)*
3. After cancellation:
   $$H(z) = \frac{2z}{z - \frac{1}{4}} = \frac{2}{1 - \frac{1}{4} z^{-1}}$$
4. Since the system is causal, the ROC is $|z| > \frac{1}{4}$, giving:
   $$h[n] = 2\left(\frac{1}{4}\right)^n u[n]$$

---

## 10.9 Stability and Causality

### Causality Condition
An LTI system is **causal** if and only if $h[n] = 0$ for all $n < 0$. In the $z$-domain:

> **Key Fact (Causality):** A rational LTI system with system function $H(z)$ is **causal** if and only if:
> 1. The **ROC is the exterior of a circle** $|z| > r_{\max}$ (outside the outermost pole), **AND**
> 2. **$z = \infty$ is included in the ROC** — equivalently, $\lim_{z\to\infty} H(z)$ is finite (i.e., the degree of the numerator in $z$ does not exceed the degree of the denominator in $z$: $M \le N$).

### BIBO Stability Condition
An LTI system is **Bounded-Input Bounded-Output (BIBO) stable** if and only if its impulse response is absolutely summable:

$$\sum_{n=-\infty}^{\infty} |h[n]| < \infty$$

In the $z$-domain, $\sum_{n=-\infty}^{\infty} |h[n]\, z^{-n}|$ evaluated on $|z| = 1$ is precisely $\sum_{n=-\infty}^{\infty} |h[n]|$. Therefore:

> **Key Fact (Stability):** An LTI system is **BIBO stable** if and only if the **unit circle $|z| = 1$ lies inside the ROC** of $H(z)$.

### Causal AND Stable LTI Systems
Combining both conditions:
- Causality requires $\text{ROC} = \{|z| > r_{\max}\}$ (where $r_{\max} = \max_k |p_k|$ is the magnitude of the outermost pole).
- Stability requires $|z| = 1 \subset \text{ROC}$.

Both hold simultaneously if and only if $r_{\max} < 1$:

> **Key Fact (Causal + Stable):** A **causal** LTI system with rational transfer function $H(z)$ is **BIBO stable** if and only if **all poles of $H(z)$ lie strictly inside the unit circle**:
> $$|p_k| < 1 \quad \text{for all poles } p_k$$

- If any pole has $|p_k| > 1$, the causal system is **unstable** (impulse response grows exponentially).
- If a simple pole lies **on** the unit circle ($|p_k| = 1$), the causal system is **marginally stable** (not BIBO stable; e.g., $u[n]$ has a bounded step response to $\delta[n]$ but unbounded response to $u[n]$).
- A **non-causal** system can still be stable if its annular ROC $r_1 < |z| < r_2$ contains $|z| = 1$ (i.e., $r_1 < 1 < r_2$).

> **[ INSERT FIGURE HERE ]**
> *Figure 10.8: Stability and causality in the z-plane: (a) Causal and BIBO stable system — all poles strictly inside |z| = 1, ROC |z| > r_max contains the unit circle; (b) Causal and unstable system — a pole outside |z| = 1, ROC |z| > r_max excludes the unit circle; (c) Non-causal and BIBO stable system — poles inside and outside |z| = 1, annular ROC r_1 < |z| < r_2 contains the unit circle.*

**Second-Order Stability Triangle (Jury Criterion for $D(z) = 1 + a_1 z^{-1} + a_2 z^{-2}$):**
Both poles lie strictly inside the unit circle if and only if:

$$|a_2| < 1, \qquad 1 + a_1 + a_2 > 0, \qquad 1 - a_1 + a_2 > 0$$

---

## 10.10 Solution of Difference Equations Using Z-Transforms

When a system has **non-zero initial conditions** (e.g., $y[-1], y[-2], \ldots$), the bilateral Z-transform cannot directly incorporate them. Instead, we use the **unilateral Z-transform** $Y^+(z) = \sum_{n=0}^{\infty} y[n]\, z^{-n}$ and its time-shifting property (Section 10.6.2):

$$\mathcal{Z}_u\{y[n - k]\} = z^{-k} Y^+(z) + \sum_{m=1}^{k} y[-m]\, z^{-(k - m)}$$

### Step-by-Step Procedure
1. **Take the unilateral Z-transform** of both sides of the difference equation, substituting all known initial conditions $y[-1], y[-2], \ldots, y[-N]$ (and $x[-1], \ldots$).
2. **Solve algebraically for $Y^+(z)$** and separate it into two parts:
   $$Y^+(z) = \underbrace{Y_{\text{zi}}^+(z)}_{\text{Zero-Input Response (ZIR)}} + \underbrace{Y_{\text{zs}}^+(z)}_{\text{Zero-State Response (ZSR)}}$$
   - **$Y_{\text{zi}}^+(z)$** depends *only* on the initial conditions (with $x[n] = 0$).
   - **$Y_{\text{zs}}^+(z)$** depends *only* on the input $x[n]$ (with zero initial conditions, so $Y_{\text{zs}}^+(z) = H(z) X^+(z)$).
3. **Perform partial fraction expansion** on $Y^+(z)$ and take the inverse Z-transform to obtain $y[n]$ for $n \ge 0$.
4. Optionally classify terms into **transient response** (decays to $0$ as $n \to \infty$, from poles with $|p_k| < 1$) and **steady-state response** (persists as $n \to \infty$, from poles of $X^+(z)$).

### Complete Worked Example (Non-Zero Initial Conditions)
Solve the difference equation:

$$y[n] - \frac{5}{6} y[n - 1] + \frac{1}{6} y[n - 2] = u[n], \qquad n \ge 0$$

given initial conditions $y[-1] = 1$ and $y[-2] = 0$.

**Step 1: Take the unilateral Z-transform.**
- $\mathcal{Z}_u\{y[n]\} = Y^+(z)$
- $\mathcal{Z}_u\{y[n - 1]\} = z^{-1} Y^+(z) + y[-1] = z^{-1} Y^+(z) + 1$
- $\mathcal{Z}_u\{y[n - 2]\} = z^{-2} Y^+(z) + y[-1] z^{-1} + y[-2] = z^{-2} Y^+(z) + z^{-1}$
- $\mathcal{Z}_u\{u[n]\} = \frac{1}{1 - z^{-1}}$

Substitute into the difference equation:

$$Y^+(z) - \frac{5}{6}\big(z^{-1} Y^+(z) + 1\big) + \frac{1}{6}\big(z^{-2} Y^+(z) + z^{-1}\big) = \frac{1}{1 - z^{-1}}$$

**Step 2: Group $Y^+(z)$ and separate ZIR and ZSR.**

$$\left(1 - \frac{5}{6} z^{-1} + \frac{1}{6} z^{-2}\right) Y^+(z) - \frac{5}{6} + \frac{1}{6} z^{-1} = \frac{1}{1 - z^{-1}}$$

Note that $1 - \frac{5}{6} z^{-1} + \frac{1}{6} z^{-2} = \left(1 - \frac{1}{2} z^{-1}\right)\left(1 - \frac{1}{3} z^{-1}\right)$. Solving for $Y^+(z)$:

$$Y^+(z) = \underbrace{\frac{\frac{5}{6} - \frac{1}{6} z^{-1}}{\left(1 - \frac{1}{2} z^{-1}\right)\left(1 - \frac{1}{3} z^{-1}\right)}}_{Y_{\text{zi}}^+(z)} + \underbrace{\frac{1}{\left(1 - z^{-1}\right)\left(1 - \frac{1}{2} z^{-1}\right)\left(1 - \frac{1}{3} z^{-1}\right)}}_{Y_{\text{zs}}^+(z)}$$

**Step 3: Partial fraction expansion.**

For $Y_{\text{zi}}^+(z)$ (multiply numerator and denominator by $z^2$ and divide by $z$):

$$\frac{Y_{\text{zi}}^+(z)}{z} = \frac{\frac{5}{6} z - \frac{1}{6}}{\left(z - \frac{1}{2}\right)\left(z - \frac{1}{3}\right)} = \frac{A_1}{z - \frac{1}{2}} + \frac{A_2}{z - \frac{1}{3}}$$

- $A_1 = \left.\frac{\frac{5}{6}z - \frac{1}{6}}{z - \frac{1}{3}}\right|_{z=1/2} = \frac{\frac{5}{12} - \frac{2}{12}}{\frac{1}{2} - \frac{1}{3}} = \frac{3/12}{1/6} = \frac{3}{2}$
- $A_2 = \left.\frac{\frac{5}{6}z - \frac{1}{6}}{z - \frac{1}{2}}\right|_{z=1/3} = \frac{\frac{5}{18} - \frac{3}{18}}{\frac{1}{3} - \frac{1}{2}} = \frac{2/18}{-1/6} = -\frac{2}{3}$

Thus:

$$y_{\text{zi}}[n] = \left[ \frac{3}{2}\left(\frac{1}{2}\right)^n - \frac{2}{3}\left(\frac{1}{3}\right)^n \right] u[n]$$

For $Y_{\text{zs}}^+(z)$:

$$\frac{Y_{\text{zs}}^+(z)}{z} = \frac{z^2}{(z - 1)\left(z - \frac{1}{2}\right)\left(z - \frac{1}{3}\right)} = \frac{B_0}{z - 1} + \frac{B_1}{z - \frac{1}{2}} + \frac{B_2}{z - \frac{1}{3}}$$

- $B_0 = \frac{1^2}{(1 - 1/2)(1 - 1/3)} = \frac{1}{(1/2)(2/3)} = 3$
- $B_1 = \frac{(1/2)^2}{(1/2 - 1)(1/2 - 1/3)} = \frac{1/4}{(-1/2)(1/6)} = -3$
- $B_2 = \frac{(1/3)^2}{(1/3 - 1)(1/3 - 1/2)} = \frac{1/9}{(-2/3)(-1/6)} = 1$

Thus:

$$y_{\text{zs}}[n] = \left[ 3 - 3\left(\frac{1}{2}\right)^n + \left(\frac{1}{3}\right)^n \right] u[n]$$

**Step 4: Total response ($n \ge 0$).**

$$y[n] = y_{\text{zi}}[n] + y_{\text{zs}}[n] = \left[ 3 - \frac{3}{2}\left(\frac{1}{2}\right)^n + \frac{1}{3}\left(\frac{1}{3}\right)^n \right] u[n]$$

**Verification (direct recursion check):**
- At $n = 0$: Formula gives $y[0] = 3 - \frac{3}{2} + \frac{1}{3} = \frac{11}{6}$. Recursion gives $y[0] = \frac{5}{6}(1) - \frac{1}{6}(0) + 1 = \frac{11}{6}$. ✓
- At $n = 1$: Formula gives $y[1] = 3 - \frac{3}{4} + \frac{1}{9} = \frac{85}{36}$. Recursion gives $y[1] = \frac{5}{6}\!\left(\frac{11}{6}\right) - \frac{1}{6}(1) + 1 = \frac{55}{36} + \frac{30}{36} = \frac{85}{36}$. ✓
- Steady-state as $n \to \infty$: $y_{\text{ss}} = 3$ (matching Final Value Theorem: $\lim_{z\to 1} (1 - z^{-1}) Y^+(z) = \frac{1}{1 - 5/6 + 1/6} = 3$). ✓
