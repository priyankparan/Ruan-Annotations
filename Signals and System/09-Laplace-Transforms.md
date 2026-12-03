---
subject: "Signals and Systems"
topic: 9
status: figures-pending
tags:
  - ec
  - signals-and-systems
---

[[EC-Concepts|← Syllabus]] | [[08-Sampling|← Previous]] | [[10-Z-Transforms|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 9: Laplace Transforms

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Chapter 9 Laplace Transforms))
    Foundations
      "Complex Frequency s = sigma + j omega"
      Bilateral vs Unilateral
      Region of Convergence ROC
      Existence and Exponential Order
      Relation to CTFT
    Standard Transforms
      "Impulses Steps Ramps"
      "Real and Complex Exponentials"
      "Sinusoids and Hyperbolics"
      Damped Signals
    Properties and Theorems
      Linearity and Shifting
      Time and Frequency Scaling
      "Time Differentiation and Integration"
      "s-Domain Differentiation"
      Time Convolution
      "Initial and Final Value Theorems"
      Time Periodicity
    Inversion Methods
      Partial Fraction Expansion
      Bromwich Contour Integral
      ROC Inspection for Bilateral
    Applications
      LCCDE Solution ZIR and ZSR
      Waveform Synthesis
      "s-Domain Circuit Analysis"
      "RL RC and RLC Step Responses"
```

## 9.1 Introduction

In Chapter 7, the **Continuous-Time Fourier Transform (CTFT)** allowed us to represent a signal $x(t)$ as a superposition of undamped complex exponentials $e^{j\omega t}$. However, the CTFT has two major limitations:

1. **Restricted class of signals:** Many practically important signals — such as the unit step $u(t)$ (in the strict classical sense without impulses), the ramp $t u(t)$, and growing exponentials $e^{at}u(t)$ ($a > 0$) — are **not absolutely integrable**, so their classical Fourier integrals do not converge.
2. **Initial conditions in differential equations:** The CTFT is awkward when solving linear constant-coefficient differential equations (LCCDEs) with **non-zero initial conditions** (such as an initially charged capacitor or an inductor carrying initial current at $t = 0^-$).

The **Laplace Transform** overcomes both limitations by replacing the purely imaginary frequency variable $j\omega$ with the **complex frequency**

$$s = \sigma + j\omega, \qquad \sigma = \operatorname{Re}\{s\} \in \mathbb{R}, \quad \omega = \operatorname{Im}\{s\} \in \mathbb{R}.$$

The basis functions become **damped or growing complex exponentials** $e^{st} = e^{\sigma t} e^{j\omega t}$. Multiplying $x(t)$ by the real exponential factor $e^{-\sigma t}$ forces the integrand to decay for suitably chosen $\sigma$, making the transform integral converge for a far wider class of signals.

![Figure 9.1](./assets/Figure-9.1.png)
> *Figure 9.1: The complex s-plane (s = σ + jω) showing the real axis σ, imaginary axis jω, and the time-domain behaviour of e^{st}: exponentially decaying oscillations in the left half-plane (σ < 0), sustained oscillations on the jω-axis (σ = 0), and exponentially growing oscillations in the right half-plane (σ > 0).*

### Bilateral (Two-Sided) Laplace Transform

For an arbitrary continuous-time signal $x(t)$ defined over $-\infty < t < \infty$, the **bilateral Laplace transform** is defined as:

$$X(s) = \mathcal{L}\{x(t)\} = \int_{-\infty}^{\infty} x(t) e^{-st}\,dt.$$

The inverse bilateral Laplace transform (Section 9.9) recovers $x(t)$ via a contour integral in the complex $s$-plane:

$$x(t) = \mathcal{L}^{-1}\{X(s)\} = \frac{1}{2\pi j} \int_{\sigma - j\infty}^{\sigma + j\infty} X(s) e^{st}\,ds.$$

### Unilateral (One-Sided) Laplace Transform

In most engineering problems — especially causal LTI systems, transient circuit analysis, and initial-value problems — signals are switched on at $t = 0$ (or we only care about $t \ge 0$ given the system state at $t = 0^-$). The **unilateral Laplace transform** is defined as:

$$X_u(s) = \mathcal{L}_u\{x(t)\} = \int_{0^-}^{\infty} x(t) e^{-st}\,dt.$$

> **Key Fact ($0^-$ vs $0^+$ as the lower limit):**
> We use $t = 0^-$ (just before $t = 0$) rather than $t = 0^+$ as the lower integration limit. Why?
> 1. If $x(t)$ contains an impulse $\delta(t)$ or higher-order singularity at $t = 0$, integrating from $0^-$ captures its full area ($\int_{0^-}^{\infty} \delta(t) e^{-st}\,dt = 1$), whereas integrating from $0^+$ would miss it.
> 2. When solving differential equations, initial conditions are naturally specified at $t = 0^-$ (before any input applied at $t = 0$ takes effect).

Note that if $x(t)$ is **causal** ($x(t) = 0$ for $t < 0^-$), the bilateral and unilateral Laplace transforms are **identical**. Throughout this chapter, we write $X(s)$ for both, explicitly noting wherever a property or result is specific to the unilateral or bilateral definition.

---

## 9.2 Region of Convergence

Because the Laplace integral $\int_{-\infty}^{\infty} x(t) e^{-st}\,dt$ depends on the complex variable $s = \sigma + j\omega$, it does not necessarily converge for all $s \in \mathbb{C}$.

**Definition:** The **Region of Convergence (ROC)** of a Laplace transform $X(s)$ is the set of all complex numbers $s = \sigma + j\omega$ in the $s$-plane for which the defining integral converges:

$$\text{ROC} = \left\{ s \in \mathbb{C} \;\middle|\; \int_{-\infty}^{\infty} \left|x(t) e^{-st}\right| dt < \infty \right\}.$$

Since $|e^{-st}| = |e^{-(\sigma + j\omega)t}| = |e^{-\sigma t}| \cdot |e^{-j\omega t}| = e^{-\sigma t}$ (because $|e^{-j\omega t}| = 1$), the convergence condition depends **only on $\sigma = \operatorname{Re}\{s\}$** and not on $\omega$:

$$\int_{-\infty}^{\infty} |x(t)| e^{-\sigma t}\,dt < \infty.$$

Therefore, **ROCs always consist of vertical strips, half-planes, the entire $s$-plane, or the empty set** bounded by lines parallel to the $j\omega$-axis.

### Why the ROC is Essential: Non-Uniqueness Without ROC

Consider two completely different signals:

1. **Right-sided exponential:** $x_1(t) = e^{-at} u(t)$
   $$X_1(s) = \int_0^\infty e^{-at} e^{-st}\,dt = \int_0^\infty e^{-(s+a)t}\,dt = \left[\frac{e^{-(s+a)t}}{-(s+a)}\right]_0^\infty = \frac{1}{s+a}, \quad \text{provided } \operatorname{Re}\{s\} > -a.$$

2. **Left-sided exponential:** $x_2(t) = -e^{-at} u(-t)$
   $$X_2(s) = \int_{-\infty}^0 -e^{-at} e^{-st}\,dt = -\int_{-\infty}^0 e^{-(s+a)t}\,dt = -\left[\frac{e^{-(s+a)t}}{-(s+a)}\right]_{-\infty}^0 = \frac{1}{s+a}, \quad \text{provided } \operatorname{Re}\{s\} < -a.$$

Both signals yield the **exact same algebraic expression** $\frac{1}{s+a}$, yet $x_1(t) \neq x_2(t)$! They are distinguished **only by their ROCs**.

![Figure 9.2](./assets/Figure-9.2.png)
> *Figure 9.2: Comparison of ROCs in the s-plane for two signals sharing the algebraic transform X(s) = 1/(s+a): (a) right-sided signal e^{-at}u(t) with pole at s = -a and shaded ROC Re{s} > -a; (b) left-sided signal -e^{-at}u(-t) with pole at s = -a and shaded ROC Re{s} < -a.*

> [!important] Key Fact
> For the **bilateral** Laplace transform, a signal $x(t)$ is uniquely determined **only by the pair $\{X(s), \text{ROC}\}$**. For the **unilateral** Laplace transform, all signals are implicitly restricted to $t \ge 0^-$, so the ROC is always a right half-plane $\operatorname{Re}\{s\} > \sigma_0$ and the algebraic expression $X(s)$ alone uniquely specifies $x(t)$ for $t \ge 0^-$.

---

## 9.3 Existence of Laplace Transform

A signal $x(t)$ possesses a Laplace transform if there exists at least one real value $\sigma$ for which $x(t)e^{-\sigma t}$ is absolutely integrable:

$$\int_{-\infty}^{\infty} |x(t)| e^{-\sigma t}\,dt < \infty.$$

### Sufficient Conditions for Existence (Unilateral)

A causal signal $x(t)$ ($t \ge 0$) is guaranteed to have a unilateral Laplace transform if:
1. $x(t)$ is **piecewise continuous** on every finite interval $[0, T]$ ($T > 0$) — i.e., it has at most finitely many finite jump discontinuities in any finite interval.
2. $x(t)$ is of **exponential order** as $t \to \infty$: there exist real constants $M > 0$, $\sigma_0 \in \mathbb{R}$, and $T_0 \ge 0$ such that
   $$|x(t)| \le M e^{\sigma_0 t} \quad \text{for all } t \ge T_0.$$

Under these two conditions, for any $s = \sigma + j\omega$ with $\sigma > \sigma_0$:

$$\int_{T_0}^{\infty} |x(t)| e^{-\sigma t}\,dt \le M \int_{T_0}^{\infty} e^{-(\sigma - \sigma_0)t}\,dt = \frac{M e^{-(\sigma - \sigma_0)T_0}}{\sigma - \sigma_0} < \infty.$$

Thus the Laplace transform exists for all $\operatorname{Re}\{s\} > \sigma_0$. The infimum of all such $\sigma_0$ is called the **abscissa of convergence**.

### Signals That Do Not Have a Laplace Transform

- **Super-exponentially growing signals:** e.g., $x(t) = e^{t^2} u(t)$. For any real $\sigma$, $\lim_{t\to\infty} e^{t^2 - \sigma t} = \infty$, so the integral diverges everywhere in the $s$-plane ($\text{ROC} = \varnothing$).
- **Two-sided signals with incompatible growth rates:** e.g., $x(t) = e^{-t} u(t) + e^{-2t} u(-t)$ requires $\sigma > -1$ for the right-sided part and $\sigma < -2$ for the left-sided part. Since $(-1, \infty) \cap (-\infty, -2) = \varnothing$, no bilateral Laplace transform exists.

---


![Figure 9.13](./assets/Figure-9.13.png)
> *Figure 9.13: Exponential weighting $e^{-\\sigma t}|x(t)|$ illustrating why $X(s)$ converges for $\\sigma > \\sigma_0$ (inside ROC) and diverges for $\\sigma < \\sigma_0$.*

## 9.4 Advantages and Limitations of Laplace Transform

### Advantages
1. **Converts differential/integral equations into algebraic equations:** Differentiation in time becomes multiplication by $s$ in the $s$-domain, turning LCCDEs into polynomial equations.
2. **Handles initial conditions automatically:** The unilateral Laplace transform incorporates $x(0^-), x'(0^-), \dots$ directly into the algebraic equation, yielding both the **zero-input response (ZIR)** and **zero-state response (ZSR)** in a single step.
3. **Broader existence than CTFT:** Unstable systems and growing/non-integrable signals (such as $u(t)$, $t u(t)$, $e^{at}u(t)$ with $a > 0$) have well-defined Laplace transforms.
4. **Pole-zero geometric insight:** System stability, natural frequencies, damping ratio, and transient vs steady-state behaviour are immediately visible from the pole-zero plot in the $s$-plane.
5. **Direct $s$-domain circuit analysis:** Resistors, inductors, and capacitors become $s$-domain impedances ($R$, $sL$, $1/(sC)$) with initial conditions represented as independent sources.

### Limitations
1. **Applicable primarily to LTI systems:** Cannot directly solve nonlinear or time-varying differential equations (except special cases).
2. **Does not directly give physical frequency spectrum unless $j\omega$-axis is in ROC:** For unstable signals/systems whose ROC excludes the $j\omega$-axis, $X(j\omega)$ does not exist.
3. **Inversion can be algebraically tedious:** Higher-order systems require partial fraction expansion or complex contour integration.
4. **Unilateral transform discards $t < 0^-$:** Only captures behaviour for $t \ge 0^-$ (though this is an advantage for causal initial-value problems).

---

## 9.5 Relation between Fourier Transform and Laplace Transform

Compare the bilateral Laplace transform and the Continuous-Time Fourier Transform (CTFT):

$$X(s) = \int_{-\infty}^{\infty} x(t) e^{-(\sigma + j\omega)t}\,dt = \int_{-\infty}^{\infty} \left[x(t) e^{-\sigma t}\right] e^{-j\omega t}\,dt = \mathcal{F}\left\{x(t) e^{-\sigma t}\right\}.$$

Thus, the Laplace transform evaluated along the vertical line $\operatorname{Re}\{s\} = \sigma$ is simply the **Fourier transform of the exponentially weighted signal $x(t)e^{-\sigma t}$**.

Setting $\sigma = 0$ (i.e., $s = j\omega$):

$$X(s)\big|_{s = j\omega} = \int_{-\infty}^{\infty} x(t) e^{-j\omega t}\,dt = X(j\omega) = \mathcal{F}\{x(t)\}.$$

> [!important] Key Fact
> > - **If the $j\omega$-axis ($\operatorname{Re}\{s\} = 0$) lies strictly inside the ROC of $X(s)$**, then the CTFT $X(j\omega)$ converges and equals $X(s)\big|_{s=j\omega}$.
> - **If the $j\omega$-axis lies on the boundary of the ROC** (for example, $x(t) = u(t)$ has $X(s) = 1/s$ with ROC $\operatorname{Re}\{s\} > 0$), you **cannot** simply substitute $s = j\omega$! For $u(t)$, substituting $s = j\omega$ gives $\frac{1}{j\omega}$, which misses the $\pi \delta(\omega)$ term in $U(j\omega) = \pi\delta(\omega) + \frac{1}{j\omega}$.
> - **If the $j\omega$-axis is outside the ROC** (e.g., $x(t) = e^{2t}u(t)$, ROC $\operatorname{Re}\{s\} > 2$), the CTFT does **not** exist.

![Figure 9.3](./assets/Figure-9.3.png)
> *Figure 9.3: Relation between the Laplace transform and Fourier transform in the s-plane: when the jω-axis lies inside the shaded ROC, evaluating X(s) along s = jω yields the CTFT X(jω).*

---

## 9.6 One-sided (Unilateral) Laplace Transform of Some Commonly Used Signals

Throughout this section, we use the unilateral definition $X(s) = \int_{0^-}^{\infty} x(t) e^{-st}\,dt$.

### 9.6.1 Impulse Function

Let $x(t) = \delta(t)$. By the sifting property of the Dirac delta function (and because $0^-$ is strictly to the left of $0$):

$$X(s) = \int_{0^-}^{\infty} \delta(t) e^{-st}\,dt = e^{-s \cdot 0} = 1.$$

- **Result:** $\delta(t) \longleftrightarrow 1$
- **ROC:** Entire $s$-plane ($\forall s \in \mathbb{C}$).
- **Shifted impulse ($t_0 \ge 0$):** $\delta(t - t_0) \longleftrightarrow \int_{0^-}^{\infty} \delta(t - t_0) e^{-st}\,dt = e^{-s t_0}$, ROC: entire $s$-plane.

### 9.6.2 Step Function

Let $x(t) = u(t)$. Since $u(t) = 1$ for $t \ge 0$:

$$X(s) = \int_{0^-}^{\infty} 1 \cdot e^{-st}\,dt = \left[\frac{e^{-st}}{-s}\right]_{0}^{\infty} = \lim_{T \to \infty} \left(\frac{e^{-(\sigma + j\omega)T}}{-s}\right) + \frac{1}{s}.$$

The limit $\lim_{T\to\infty} e^{-\sigma T} e^{-j\omega T} = 0$ if and only if $\sigma = \operatorname{Re}\{s\} > 0$.

- **Result:** $u(t) \longleftrightarrow \dfrac{1}{s}$
- **ROC:** $\operatorname{Re}\{s\} > 0$ (open right half-plane; pole at $s = 0$).

### 9.6.3 Ramp Function

Let $x(t) = r(t) = t u(t)$. Using integration by parts ($\int u\,dv = uv - \int v\,du$) with $u = t$, $dv = e^{-st}\,dt$, so $du = dt$, $v = -\frac{e^{-st}}{s}$:

$$X(s) = \int_0^\infty t e^{-st}\,dt = \left[-\frac{t e^{-st}}{s}\right]_0^\infty + \frac{1}{s}\int_0^\infty e^{-st}\,dt.$$

For $\operatorname{Re}\{s\} > 0$, $\lim_{t\to\infty} t e^{-\sigma t} = 0$ (exponential beats polynomial), so the boundary term vanishes and:

$$X(s) = 0 + \frac{1}{s} \cdot \frac{1}{s} = \frac{1}{s^2}.$$

- **Result:** $t u(t) \longleftrightarrow \dfrac{1}{s^2}$
- **ROC:** $\operatorname{Re}\{s\} > 0$ (double pole at $s = 0$).

### 9.6.4 Parabolic Function

Let $x(t) = \frac{t^2}{2} u(t)$ (unit parabolic function) or more generally $t^n u(t)$ for integer $n \ge 0$.

For $t^n u(t)$, integrating by parts with $u = t^n$, $dv = e^{-st}\,dt$:

$$\mathcal{L}\{t^n u(t)\} = \left[-\frac{t^n e^{-st}}{s}\right]_0^\infty + \frac{n}{s}\int_0^\infty t^{n-1} e^{-st}\,dt = \frac{n}{s}\mathcal{L}\{t^{n-1}u(t)\}, \quad \operatorname{Re}\{s\} > 0.$$

Applying this recursion $n$ times down to $\mathcal{L}\{u(t)\} = \frac{1}{s}$:

$$\mathcal{L}\{t^n u(t)\} = \frac{n(n-1)\cdots 1}{s^n} \cdot \frac{1}{s} = \frac{n!}{s^{n+1}}.$$

Setting $n = 2$ and dividing by $2$:

$$\mathcal{L}\left\{\frac{t^2}{2} u(t)\right\} = \frac{1}{2} \cdot \frac{2!}{s^3} = \frac{1}{s^3}.$$

- **Result:** $\dfrac{t^2}{2} u(t) \longleftrightarrow \dfrac{1}{s^3}$, and generally $t^n u(t) \longleftrightarrow \dfrac{n!}{s^{n+1}}$
- **ROC:** $\operatorname{Re}\{s\} > 0$ (pole of order $n+1$ at $s = 0$).

### 9.6.5 Real Exponential Function

Let $x(t) = e^{-at} u(t)$, where $a \in \mathbb{R}$:

$$X(s) = \int_0^\infty e^{-at} e^{-st}\,dt = \int_0^\infty e^{-(s+a)t}\,dt = \left[\frac{e^{-(s+a)t}}{-(s+a)}\right]_0^\infty.$$

Here $\left|e^{-(s+a)t}\right| = e^{-(\sigma + a)t} \to 0$ as $t \to \infty$ if and only if $\sigma + a > 0$, i.e., $\operatorname{Re}\{s\} > -a$.

- **Result:** $e^{-at} u(t) \longleftrightarrow \dfrac{1}{s + a}$, ROC: $\operatorname{Re}\{s\} > -a$ (pole at $s = -a$).
- **Growing exponential ($a \to -a$):** $e^{at} u(t) \longleftrightarrow \dfrac{1}{s - a}$, ROC: $\operatorname{Re}\{s\} > a$ (pole at $s = a$).

### 9.6.6 Complex Exponential Function

Let $x(t) = e^{s_0 t} u(t)$, where $s_0 = \sigma_0 + j\omega_0 \in \mathbb{C}$:

$$X(s) = \int_0^\infty e^{s_0 t} e^{-st}\,dt = \int_0^\infty e^{-(s - s_0)t}\,dt = \left[\frac{e^{-(s - s_0)t}}{-(s - s_0)}\right]_0^\infty = \frac{1}{s - s_0}.$$

Convergence requires $\operatorname{Re}\{s - s_0\} > 0$, i.e., $\operatorname{Re}\{s\} > \operatorname{Re}\{s_0\} = \sigma_0$.

For the pure complex sinusoid $x(t) = e^{j\omega_0 t} u(t)$ (setting $s_0 = j\omega_0$, so $\sigma_0 = 0$):

- **Result:** $e^{j\omega_0 t} u(t) \longleftrightarrow \dfrac{1}{s - j\omega_0}$, ROC: $\operatorname{Re}\{s\} > 0$ (pole at $s = j\omega_0$).
- **General complex exponential:** $e^{s_0 t} u(t) \longleftrightarrow \dfrac{1}{s - s_0}$, ROC: $\operatorname{Re}\{s\} > \operatorname{Re}\{s_0\}$.

### 9.6.7 Sine and Cosine Functions

Using Euler's identities:

$$\cos(\omega_0 t) u(t) = \frac{e^{j\omega_0 t} + e^{-j\omega_0 t}}{2} u(t), \qquad \sin(\omega_0 t) u(t) = \frac{e^{j\omega_0 t} - e^{-j\omega_0 t}}{2j} u(t).$$

By linearity and Section 9.6.6 (both terms have ROC $\operatorname{Re}\{s\} > 0$):

$$\mathcal{L}\{\cos(\omega_0 t) u(t)\} = \frac{1}{2}\left(\frac{1}{s - j\omega_0} + \frac{1}{s + j\omega_0}\right) = \frac{1}{2}\left(\frac{2s}{s^2 + \omega_0^2}\right) = \frac{s}{s^2 + \omega_0^2}.$$

$$\mathcal{L}\{\sin(\omega_0 t) u(t)\} = \frac{1}{2j}\left(\frac{1}{s - j\omega_0} - \frac{1}{s + j\omega_0}\right) = \frac{1}{2j}\left(\frac{2j\omega_0}{s^2 + \omega_0^2}\right) = \frac{\omega_0}{s^2 + \omega_0^2}.$$

- **Results:**
  $$\cos(\omega_0 t) u(t) \longleftrightarrow \frac{s}{s^2 + \omega_0^2}, \qquad \sin(\omega_0 t) u(t) \longleftrightarrow \frac{\omega_0}{s^2 + \omega_0^2}$$
- **ROC:** $\operatorname{Re}\{s\} > 0$ (complex conjugate poles at $s = \pm j\omega_0$; $\cos$ also has a zero at $s = 0$).

### 9.6.8 Hyperbolic Sine and Cosine Functions

Using the definitions $\cosh(at) = \dfrac{e^{at} + e^{-at}}{2}$ and $\sinh(at) = \dfrac{e^{at} - e^{-at}}{2}$ ($a \in \mathbb{R}$):

$$\mathcal{L}\{\cosh(at) u(t)\} = \frac{1}{2}\left(\frac{1}{s - a} + \frac{1}{s + a}\right) = \frac{s}{s^2 - a^2},$$

$$\mathcal{L}\{\sinh(at) u(t)\} = \frac{1}{2}\left(\frac{1}{s - a} - \frac{1}{s + a}\right) = \frac{a}{s^2 - a^2}.$$

Since the two exponential terms require $\operatorname{Re}\{s\} > a$ and $\operatorname{Re}\{s\} > -a$, the intersection is $\operatorname{Re}\{s\} > |a|$.

- **Results:**
  $$\cosh(at) u(t) \longleftrightarrow \frac{s}{s^2 - a^2}, \qquad \sinh(at) u(t) \longleftrightarrow \frac{a}{s^2 - a^2}$$
- **ROC:** $\operatorname{Re}\{s\} > |a|$ (real poles at $s = \pm a$).

### 9.6.9 Damped Sine and Cosine Functions

Consider $e^{-\alpha t} \cos(\omega_0 t) u(t)$ and $e^{-\alpha t} \sin(\omega_0 t) u(t)$ ($\alpha, \omega_0 \in \mathbb{R}$). By direct integration (or the frequency-shift property $s \to s + \alpha$ proved in Section 9.7.8):

$$\mathcal{L}\{e^{-\alpha t}\cos(\omega_0 t) u(t)\} = \int_0^\infty e^{-(s+\alpha)t} \frac{e^{j\omega_0 t} + e^{-j\omega_0 t}}{2}\,dt = \frac{1}{2}\left(\frac{1}{s + \alpha - j\omega_0} + \frac{1}{s + \alpha + j\omega_0}\right) = \frac{s + \alpha}{(s + \alpha)^2 + \omega_0^2},$$

$$\mathcal{L}\{e^{-\alpha t}\sin(\omega_0 t) u(t)\} = \frac{1}{2j}\left(\frac{1}{s + \alpha - j\omega_0} - \frac{1}{s + \alpha + j\omega_0}\right) = \frac{\omega_0}{(s + \alpha)^2 + \omega_0^2}.$$

Convergence requires $\operatorname{Re}\{s + \alpha\} > 0$, i.e., $\operatorname{Re}\{s\} > -\alpha$.

- **Results:**
  $$e^{-\alpha t}\cos(\omega_0 t) u(t) \longleftrightarrow \frac{s + \alpha}{(s + \alpha)^2 + \omega_0^2}, \qquad e^{-\alpha t}\sin(\omega_0 t) u(t) \longleftrightarrow \frac{\omega_0}{(s + \alpha)^2 + \omega_0^2}$$
- **ROC:** $\operatorname{Re}\{s\} > -\alpha$ (complex conjugate poles at $s = -\alpha \pm j\omega_0$; damped cosine has a zero at $s = -\alpha$).

### 9.6.10 Damped Hyperbolic Sine and Cosine Functions

Similarly, multiplying $\cosh(at)u(t)$ and $\sinh(at)u(t)$ by $e^{-\alpha t}$ shifts $s \to s + \alpha$:

$$\mathcal{L}\{e^{-\alpha t}\cosh(at) u(t)\} = \frac{1}{2}\left(\frac{1}{s + \alpha - a} + \frac{1}{s + \alpha + a}\right) = \frac{s + \alpha}{(s + \alpha)^2 - a^2},$$

$$\mathcal{L}\{e^{-\alpha t}\sinh(at) u(t)\} = \frac{1}{2}\left(\frac{1}{s + \alpha - a} - \frac{1}{s + \alpha + a}\right) = \frac{a}{(s + \alpha)^2 - a^2}.$$

Convergence requires $\operatorname{Re}\{s + \alpha\} > |a|$, i.e., $\operatorname{Re}\{s\} > -\alpha + |a|$.

- **Results:**
  $$e^{-\alpha t}\cosh(at) u(t) \longleftrightarrow \frac{s + \alpha}{(s + \alpha)^2 - a^2}, \qquad e^{-\alpha t}\sinh(at) u(t) \longleftrightarrow \frac{a}{(s + \alpha)^2 - a^2}$$
- **ROC:** $\operatorname{Re}\{s\} > -\alpha + |a|$ (poles at $s = -\alpha \pm a$).

![Figure 9.4](./assets/Figure-9.4.png)
> *Figure 9.4: Pole-zero and ROC plots in the s-plane for standard unilateral signals: (a) u(t), (b) t u(t), (c) e^{-at}u(t), and (d) e^{-αt}cos(ω_0 t)u(t), showing poles (×), zeros (○), and shaded right half-plane ROCs.*

### Summary Table of Standard Unilateral Laplace Transforms

| Signal $x(t)$ ($t \ge 0^-$) | Laplace Transform $X(s)$ | ROC |
|---|---|---|
| $\delta(t)$ | $1$ | All $s$ |
| $\delta(t - t_0),\; t_0 \ge 0$ | $e^{-st_0}$ | All $s$ |
| $u(t)$ | $\dfrac{1}{s}$ | $\operatorname{Re}\{s\} > 0$ |
| $t u(t)$ | $\dfrac{1}{s^2}$ | $\operatorname{Re}\{s\} > 0$ |
| $\dfrac{t^2}{2}u(t)$ | $\dfrac{1}{s^3}$ | $\operatorname{Re}\{s\} > 0$ |
| $t^n u(t)$ | $\dfrac{n!}{s^{n+1}}$ | $\operatorname{Re}\{s\} > 0$ |
| $e^{-at} u(t)$ | $\dfrac{1}{s + a}$ | $\operatorname{Re}\{s\} > -a$ |
| $t^n e^{-at} u(t)$ | $\dfrac{n!}{(s + a)^{n+1}}$ | $\operatorname{Re}\{s\} > -a$ |
| $e^{s_0 t} u(t)$ | $\dfrac{1}{s - s_0}$ | $\operatorname{Re}\{s\} > \operatorname{Re}\{s_0\}$ |
| $\cos(\omega_0 t) u(t)$ | $\dfrac{s}{s^2 + \omega_0^2}$ | $\operatorname{Re}\{s\} > 0$ |
| $\sin(\omega_0 t) u(t)$ | $\dfrac{\omega_0}{s^2 + \omega_0^2}$ | $\operatorname{Re}\{s\} > 0$ |
| $\cosh(at) u(t)$ | $\dfrac{s}{s^2 - a^2}$ | $\operatorname{Re}\{s\} > |a|$ |
| $\sinh(at) u(t)$ | $\dfrac{a}{s^2 - a^2}$ | $\operatorname{Re}\{s\} > |a|$ |
| $e^{-\alpha t}\cos(\omega_0 t) u(t)$ | $\dfrac{s + \alpha}{(s + \alpha)^2 + \omega_0^2}$ | $\operatorname{Re}\{s\} > -\alpha$ |
| $e^{-\alpha t}\sin(\omega_0 t) u(t)$ | $\dfrac{\omega_0}{(s + \alpha)^2 + \omega_0^2}$ | $\operatorname{Re}\{s\} > -\alpha$ |
| $e^{-\alpha t}\cosh(at) u(t)$ | $\dfrac{s + \alpha}{(s + \alpha)^2 - a^2}$ | $\operatorname{Re}\{s\} > -\alpha + |a|$ |
| $e^{-\alpha t}\sinh(at) u(t)$ | $\dfrac{a}{(s + \alpha)^2 - a^2}$ | $\operatorname{Re}\{s\} > -\alpha + |a|$ |

---

## 9.7 Properties and Theorems of Laplace Transform

Let $x(t) \longleftrightarrow X(s)$ with ROC $R$, and $x_i(t) \longleftrightarrow X_i(s)$ with ROC $R_i$ ($i = 1, 2$).

### 9.7.1 Linearity Property

**Statement:**
$$a_1 x_1(t) + a_2 x_2(t) \longleftrightarrow a_1 X_1(s) + a_2 X_2(s), \qquad \text{ROC} \supseteq R_1 \cap R_2.$$

**Proof:**
$$\mathcal{L}\{a_1 x_1(t) + a_2 x_2(t)\} = \int_{-\infty}^{\infty} [a_1 x_1(t) + a_2 x_2(t)] e^{-st}\,dt = a_1 \int_{-\infty}^{\infty} x_1(t)e^{-st}\,dt + a_2 \int_{-\infty}^{\infty} x_2(t)e^{-st}\,dt = a_1 X_1(s) + a_2 X_2(s).$$
Both integrals converge in $R_1 \cap R_2$. The ROC can be larger than $R_1 \cap R_2$ if pole-zero cancellation occurs (for example, $e^{-at}u(t) - e^{-at}u(t) = 0$ has ROC = entire $s$-plane).

### 9.7.2 Time Shift Property

**Statement (Bilateral):**
$$x(t - t_0) \longleftrightarrow e^{-s t_0} X(s), \qquad \text{ROC} = R.$$

**Statement (Unilateral, causal delay $t_0 \ge 0$):**
$$x(t - t_0) u(t - t_0) \longleftrightarrow e^{-s t_0} X(s), \qquad \text{ROC} = R.$$

**Proof:** Let $\tau = t - t_0$, so $t = \tau + t_0$ and $dt = d\tau$:
$$\mathcal{L}\{x(t - t_0)\} = \int_{-\infty}^{\infty} x(\tau) e^{-s(\tau + t_0)}\,d\tau = e^{-s t_0} \int_{-\infty}^{\infty} x(\tau) e^{-s\tau}\,d\tau = e^{-s t_0} X(s).$$
Because $|e^{-st_0}| = e^{-\sigma t_0}$ is finite for all finite $s \in \mathbb{C}$, the ROC is unchanged ($R$).

> **Warning (Unilateral Time Shift):** For the unilateral transform, $x(t - t_0)$ (without $u(t - t_0)$) equals $e^{-st_0} X(s)$ **only if** $x(t) = 0$ for $-t_0 \le t < 0$. Otherwise, $\int_{0^-}^{\infty} x(t - t_0) e^{-st}\,dt = e^{-st_0} \left[X(s) + \int_{-t_0}^{0^-} x(\tau)e^{-s\tau}\,d\tau\right]$.

### 9.7.3 Time Scaling Property

**Statement:** For any non-zero real constant $a \neq 0$ (bilateral) or $a > 0$ (unilateral):
$$x(at) \longleftrightarrow \frac{1}{|a|} X\left(\frac{s}{a}\right), \qquad \text{ROC} = a R = \{s \in \mathbb{C} \mid s/a \in R\}.$$

**Proof:** Let $\tau = at$.
- If $a > 0$: $t = \tau/a$, $dt = d\tau/a$, limits remain $-\infty$ to $\infty$ (or $0^-$ to $\infty$):
  $$\mathcal{L}\{x(at)\} = \int_{-\infty}^{\infty} x(\tau) e^{-(s/a)\tau} \frac{d\tau}{a} = \frac{1}{a} X\left(\frac{s}{a}\right).$$
- If $a < 0$ (bilateral only): $t = \tau/a$, $dt = d\tau/a$, and the limits flip from $(-\infty, \infty)$ to $(\infty, -\infty)$, introducing a minus sign that turns $1/a$ into $-1/a = 1/|a|$:
  $$\mathcal{L}\{x(at)\} = \int_{\infty}^{-\infty} x(\tau) e^{-(s/a)\tau} \frac{d\tau}{a} = \frac{1}{|a|} X\left(\frac{s}{a}\right).$$
Convergence requires $s/a \in R$, i.e., $s \in aR$. (Time compression $a > 1$ expands the ROC; time expansion $0 < a < 1$ shrinks the ROC.)

### 9.7.4 Time Reversal Property

**Statement (Bilateral):**
$$x(-t) \longleftrightarrow X(-s), \qquad \text{ROC} = -R = \{s \in \mathbb{C} \mid -s \in R\}.$$

**Proof:** Set $a = -1$ in the Time Scaling Property (Section 9.7.3), or substitute $\tau = -t$:
$$\mathcal{L}\{x(-t)\} = \int_{-\infty}^{\infty} x(-t) e^{-st}\,dt = \int_{-\infty}^{\infty} x(\tau) e^{-(-s)\tau}\,d\tau = X(-s).$$
If $R = \{\sigma_1 < \operatorname{Re}\{s\} < \sigma_2\}$, then $-R = \{-\sigma_2 < \operatorname{Re}\{s\} < -\sigma_1\}$.

### 9.7.5 Transform of Derivatives Property

**Statement (Unilateral):**
$$\frac{dx(t)}{dt} \longleftrightarrow s X(s) - x(0^-)$$
$$\frac{d^2 x(t)}{dt^2} \longleftrightarrow s^2 X(s) - s x(0^-) - x'(0^-)$$
$$\frac{d^n x(t)}{dt^n} \longleftrightarrow s^n X(s) - \sum_{k=0}^{n-1} s^{n-1-k} x^{(k)}(0^-).$$

**Proof:** Using integration by parts on the unilateral integral with $u = e^{-st}$ and $dv = \frac{dx(t)}{dt}\,dt$:

$$\mathcal{L}_u\left\{\frac{dx(t)}{dt}\right\} = \int_{0^-}^{\infty} \frac{dx(t)}{dt} e^{-st}\,dt = \left[x(t) e^{-st}\right]_{0^-}^{\infty} - \int_{0^-}^{\infty} x(t) \left(-s e^{-st}\right) dt.$$

For $s$ in the ROC of $X(s)$ (where $x(t)$ is of exponential order $\sigma_0$ and $\operatorname{Re}\{s\} > \sigma_0$), $\lim_{t\to\infty} x(t) e^{-st} = 0$, leaving:

$$\mathcal{L}_u\left\{\frac{dx(t)}{dt}\right\} = -x(0^-) + s \int_{0^-}^{\infty} x(t) e^{-st}\,dt = s X(s) - x(0^-).$$

For the second derivative, apply the first-derivative rule to $y(t) = x'(t)$:

$$\mathcal{L}_u\{x''(t)\} = s \mathcal{L}_u\{x'(t)\} - x'(0^-) = s\left[s X(s) - x(0^-)\right] - x'(0^-) = s^2 X(s) - s x(0^-) - x'(0^-).$$

By mathematical induction, the $n$-th derivative formula follows immediately.

**Bilateral version:** Since $x(t)e^{-st} \to 0$ at both $t \to \pm\infty$ inside the ROC, $\mathcal{L}\{x^{(n)}(t)\} = s^n X(s)$, with $\text{ROC} \supseteq R$.

### 9.7.6 Transform of Integrals Property

**Statement (Unilateral):**
$$\int_{0^-}^t x(\tau)\,d\tau \longleftrightarrow \frac{X(s)}{s}, \qquad \text{ROC} \supseteq R \cap \{\operatorname{Re}\{s\} > 0\}.$$

If the integral starts at $-\infty$ instead of $0^-$:
$$\int_{-\infty}^t x(\tau)\,d\tau \longleftrightarrow \frac{X(s)}{s} + \frac{1}{s}\int_{-\infty}^{0^-} x(\tau)\,d\tau.$$

**Proof:** Let $g(t) = \int_{0^-}^t x(\tau)\,d\tau$. Then $g'(t) = x(t)$ and $g(0^-) = 0$. Applying the derivative property (Section 9.7.5) to $g(t)$:

$$X(s) = \mathcal{L}_u\{g'(t)\} = s G(s) - g(0^-) = s G(s) \implies G(s) = \frac{X(s)}{s}.$$

The factor $1/s$ introduces a pole at $s = 0$, which restricts the ROC to $\operatorname{Re}\{s\} > 0$ (intersected with $R$). For $\int_{-\infty}^t x(\tau)\,d\tau = \int_{-\infty}^{0^-} x(\tau)\,d\tau + \int_{0^-}^t x(\tau)\,d\tau$, the constant term $\int_{-\infty}^{0^-} x(\tau)\,d\tau$ transforms as $\frac{1}{s}\int_{-\infty}^{0^-} x(\tau)\,d\tau$.

**Bilateral version:** $\int_{-\infty}^t x(\tau)\,d\tau \longleftrightarrow \frac{X(s)}{s}$, $\text{ROC} \supseteq R \cap \{\operatorname{Re}\{s\} > 0\}$ (which also follows from convolving $x(t)$ with $u(t)$).

### 9.7.7 Differentiation in $s$-domain Property

**Statement:**
$$-t x(t) \longleftrightarrow \frac{dX(s)}{ds}, \qquad (-t)^n x(t) \longleftrightarrow \frac{d^n X(s)}{ds^n}, \qquad \text{ROC} = R.$$

**Proof:** Differentiate $X(s) = \int_{-\infty}^{\infty} x(t) e^{-st}\,dt$ with respect to $s$ (valid inside the open ROC):

$$\frac{dX(s)}{ds} = \frac{d}{ds} \int_{-\infty}^{\infty} x(t) e^{-st}\,dt = \int_{-\infty}^{\infty} x(t) \frac{\partial}{\partial s}\left(e^{-st}\right) dt = \int_{-\infty}^{\infty} [-t x(t)] e^{-st}\,dt = \mathcal{L}\{-t x(t)\}.$$

Repeating $n$ times yields $\mathcal{L}\{(-t)^n x(t)\} = \frac{d^n X(s)}{ds^n}$, or equivalently $t^n x(t) \longleftrightarrow (-1)^n \frac{d^n X(s)}{ds^n}$.

### 9.7.8 Frequency Shift Property

**Statement:** For any complex constant $s_0 \in \mathbb{C}$:
$$e^{s_0 t} x(t) \longleftrightarrow X(s - s_0), \qquad \text{ROC} = R + \operatorname{Re}\{s_0\} = \{s \in \mathbb{C} \mid s - s_0 \in R\}.$$

**Proof:**
$$\mathcal{L}\{e^{s_0 t} x(t)\} = \int_{-\infty}^{\infty} x(t) e^{s_0 t} e^{-st}\,dt = \int_{-\infty}^{\infty} x(t) e^{-(s - s_0)t}\,dt = X(s - s_0).$$
Convergence requires $s - s_0 \in R$, so every point in the ROC shifts horizontally by $\operatorname{Re}\{s_0\}$.

### 9.7.9 Time Convolution Property

**Statement:**
$$y(t) = (x_1 * x_2)(t) = \int_{-\infty}^{\infty} x_1(\tau) x_2(t - \tau)\,d\tau \longleftrightarrow X_1(s) X_2(s), \qquad \text{ROC} \supseteq R_1 \cap R_2.$$

(For causal signals in the unilateral transform, the convolution integral runs from $0^-$ to $t$.)

**Proof:**
$$Y(s) = \int_{-\infty}^{\infty} \left[\int_{-\infty}^{\infty} x_1(\tau) x_2(t - \tau)\,d\tau\right] e^{-st}\,dt.$$

Interchanging the order of integration (valid for $s \in R_1 \cap R_2$ by Fubini's theorem) and substituting $\lambda = t - \tau$ ($t = \lambda + \tau$, $dt = d\lambda$):

$$Y(s) = \int_{-\infty}^{\infty} x_1(\tau) \left[\int_{-\infty}^{\infty} x_2(\lambda) e^{-s(\lambda + \tau)}\,d\lambda\right] d\tau = \left[\int_{-\infty}^{\infty} x_1(\tau) e^{-s\tau}\,d\tau\right] \left[\int_{-\infty}^{\infty} x_2(\lambda) e^{-s\lambda}\,d\lambda\right] = X_1(s) X_2(s).$$

> **Key Fact (LTI Systems):** For an LTI system with impulse response $h(t)$ and system function $H(s) = \mathcal{L}\{h(t)\}$, the zero-state output $y(t) = x(t) * h(t)$ satisfies $Y(s) = H(s) X(s)$.

### 9.7.10 Multiplication or Modulation or Convolution in $s$-domain Property

**Statement:**
$$x_1(t) x_2(t) \longleftrightarrow \frac{1}{2\pi j} \int_{c - j\infty}^{c + j\infty} X_1(\lambda) X_2(s - \lambda)\,d\lambda,$$
where the vertical line $\operatorname{Re}\{\lambda\} = c$ lies in $R_1$ and $\operatorname{Re}\{s - \lambda\} \in R_2$, giving $\text{ROC} \supseteq R_1 + R_2$ (if $R_1: \sigma > \sigma_1$ and $R_2: \sigma > \sigma_2$, then $\text{ROC}: \operatorname{Re}\{s\} > \sigma_1 + \sigma_2$).

**Proof:** Write $x_1(t)$ using the inverse Laplace transform along $\operatorname{Re}\{\lambda\} = c \in R_1$:

$$x_1(t) = \frac{1}{2\pi j} \int_{c - j\infty}^{c + j\infty} X_1(\lambda) e^{\lambda t}\,d\lambda.$$

Substitute into the Laplace integral of $x_1(t) x_2(t)$ and interchange the order of integration:

$$\mathcal{L}\{x_1(t) x_2(t)\} = \int_{-\infty}^{\infty} \left[\frac{1}{2\pi j} \int_{c - j\infty}^{c + j\infty} X_1(\lambda) e^{\lambda t}\,d\lambda\right] x_2(t) e^{-st}\,dt = \frac{1}{2\pi j} \int_{c - j\infty}^{c + j\infty} X_1(\lambda) \left[\int_{-\infty}^{\infty} x_2(t) e^{-(s - \lambda)t}\,dt\right] d\lambda.$$

The inner integral is $X_2(s - \lambda)$ provided $s - \lambda \in R_2$, completing the proof.

### 9.7.11 Conjugation and Conjugate Symmetry Property

**Statement:**
$$x^*(t) \longleftrightarrow X^*(s^*), \qquad \text{ROC} = R.$$

If $x(t)$ is **real-valued** ($x^*(t) = x(t)$), then:
$$X(s^*) = X^*(s) \quad \text{(Conjugate Symmetry)}.$$

**Proof:**
$$\mathcal{L}\{x^*(t)\} = \int_{-\infty}^{\infty} x^*(t) e^{-st}\,dt = \left[\int_{-\infty}^{\infty} x(t) e^{-s^* t}\,dt\right]^* = X^*(s^*).$$
For real $x(t)$, $x^*(t) = x(t) \implies X^*(s^*) = X(s) \implies X(s^*) = X^*(s)$.

> [!important] Key Fact
> Conjugate symmetry implies that for any real signal or real LTI system, if $s_0$ is a pole (or zero) of $X(s)$, then $s_0^*$ is also a pole (or zero) of $X(s)$ of the same multiplicity. Complex poles and zeros of real systems always occur in **complex-conjugate pairs**.

### 9.7.12 Parseval's Relation or Theorem or Property

**Statement:** For two signals $x_1(t)$ and $x_2(t)$:
$$\int_{-\infty}^{\infty} x_1(t) x_2^*(t)\,dt = \frac{1}{2\pi j} \int_{c - j\infty}^{c + j\infty} X_1(s) X_2^*(-s^*)\,ds,$$
provided the vertical contour $\operatorname{Re}\{s\} = c$ lies inside $R_1 \cap (-R_2)$.

**Proof:** Express $x_2^*(t)$ using the inverse transform of $x_2^*(t) \leftrightarrow X_2^*(s^*)$ (Section 9.7.11) along $\operatorname{Re}\{\lambda\} = -c \in R_2$:

$$\int_{-\infty}^{\infty} x_1(t) x_2^*(t)\,dt = \int_{-\infty}^{\infty} x_1(t) \left[\frac{1}{2\pi j} \int_{-c - j\infty}^{-c + j\infty} X_2^*(\lambda^*) e^{\lambda t}\,d\lambda\right] dt.$$

Set $s = -\lambda$ (so $ds = -d\lambda$, and as $\lambda$ goes from $-c - j\infty$ to $-c + j\infty$, $s$ goes from $c + j\infty$ to $c - j\infty$; the minus sign flips the limits back to $c - j\infty \to c + j\infty$):

$$\int_{-\infty}^{\infty} x_1(t) x_2^*(t)\,dt = \frac{1}{2\pi j} \int_{c - j\infty}^{c + j\infty} X_2^*(-s^*) \left[\int_{-\infty}^{\infty} x_1(t) e^{-st}\,dt\right] ds = \frac{1}{2\pi j} \int_{c - j\infty}^{c + j\infty} X_1(s) X_2^*(-s^*)\,ds.$$

When $x_1(t) = x_2(t) = x(t)$ is an energy signal whose ROC contains the $j\omega$-axis ($c = 0$, $s = j\omega$, $-s^* = j\omega$, $ds = j\,d\omega$), this reduces to Fourier Parseval's energy theorem:

$$\int_{-\infty}^{\infty} |x(t)|^2\,dt = \frac{1}{2\pi} \int_{-\infty}^{\infty} |X(j\omega)|^2\,d\omega.$$

### 9.7.13 Initial Value Theorem

**Statement:** If $x(t)$ is causal ($x(t) = 0$ for $t < 0$) and contains no impulses or higher-order singularities at $t = 0$ (equivalently, $X(s)$ is strictly proper, $\lim_{s\to\infty} X(s) = 0$), then:

$$x(0^+) = \lim_{t \to 0^+} x(t) = \lim_{s \to \infty} s X(s).$$

**Proof:** Start from the unilateral derivative property (Section 9.7.5) and split the integral at $t = 0^+$:

$$s X(s) - x(0^-) = \int_{0^-}^{\infty} \frac{dx(t)}{dt} e^{-st}\,dt = \int_{0^-}^{0^+} \frac{dx(t)}{dt} e^{-st}\,dt + \int_{0^+}^{\infty} \frac{dx(t)}{dt} e^{-st}\,dt.$$

If $x(t)$ has a finite jump from $x(0^-)$ to $x(0^+)$ at $t = 0$ (so $x'(t)$ has an impulse $[x(0^+) - x(0^-)]\delta(t)$), the first integral evaluates to $x(0^+) - x(0^-)$ because $e^{-s\cdot 0} = 1$. Thus:

$$s X(s) - x(0^-) = \left[x(0^+) - x(0^-)\right] + \int_{0^+}^{\infty} \frac{dx(t)}{dt} e^{-st}\,dt \implies s X(s) = x(0^+) + \int_{0^+}^{\infty} \frac{dx(t)}{dt} e^{-st}\,dt.$$

Taking the limit as $s \to \infty$ (with $\operatorname{Re}\{s\} \to \infty$), the remaining integral over $(0^+, \infty)$ vanishes by the dominated convergence theorem, giving:

$$\lim_{s \to \infty} s X(s) = x(0^+).$$

> **Warning:** If $X(s)$ is **not strictly proper** (e.g., $X(s) = \frac{s+2}{s+1} = 1 + \frac{1}{s+1}$, which corresponds to $\delta(t) + e^{-t}u(t)$), then $\lim_{s\to\infty} s X(s) = \infty$, which does not equal $x(0^+) = 1$. In such cases, first perform polynomial division to separate the impulse part, and apply the IVT to the strictly proper remainder.

### 9.7.14 Final Value Theorem

**Statement:** If $x(t)$ is causal ($x(t) = 0$ for $t < 0$) and **all poles of $s X(s)$ lie strictly in the open left half-plane** ($\operatorname{Re}\{s\} < 0$), then:

$$\lim_{t \to \infty} x(t) = \lim_{s \to 0} s X(s).$$

**Proof:** From the unilateral derivative property:

$$s X(s) - x(0^-) = \int_{0^-}^{\infty} \frac{dx(t)}{dt} e^{-st}\,dt.$$

Since all poles of $s X(s)$ lie strictly in the LHP ($\operatorname{Re}\{s\} < 0$), the ROC of $s X(s)$ includes $s = 0$. Taking the limit $s \to 0$:

$$\lim_{s \to 0} s X(s) - x(0^-) = \int_{0^-}^{\infty} \frac{dx(t)}{dt}\,dt = \lim_{t \to \infty} x(t) - x(0^-).$$

Cancelling $-x(0^-)$ from both sides yields:

$$\lim_{t \to \infty} x(t) = \lim_{s \to 0} s X(s).$$

> **Warning (When FVT Fails!):** Always check the poles of $sX(s)$ **before** applying the FVT!
> - **Oscillatory signals:** $x(t) = \cos(\omega_0 t) u(t) \implies sX(s) = \frac{s^2}{s^2 + \omega_0^2}$ has poles at $s = \pm j\omega_0$ on the $j\omega$-axis. Blindly applying FVT gives $\lim_{s\to 0} \frac{s^2}{s^2+\omega_0^2} = 0$, which is **wrong** because $\lim_{t\to\infty}\cos(\omega_0 t)$ does not exist.
> - **Unbounded signals:** $x(t) = e^{2t} u(t) \implies sX(s) = \frac{s}{s - 2}$ has a RHP pole at $s = 2$. Blindly applying FVT gives $0$, which is **wrong** because $e^{2t} \to \infty$.
> - **Note:** A single simple pole of $X(s)$ at $s = 0$ (e.g., $X(s) = \frac{1}{s(s+1)}$) **is allowed**, because the $s$ in $sX(s)$ cancels it, leaving $sX(s) = \frac{1}{s+1}$ whose only pole is at $s = -1 < 0$.

### 9.7.15 Time Periodicity Property (Laplace Transform of Periodic Functions)

**Statement:** Let $x(t)$ be a causal periodic signal with period $T > 0$, i.e., $x(t) = 0$ for $t < 0$ and $x(t + T) = x(t)$ for all $t \ge 0$. Let $x_1(t)$ be the first-period pulse:

$$x_1(t) = \begin{cases} x(t), & 0 \le t < T \\ 0, & \text{otherwise.} \end{cases}$$

Then the Laplace transform of $x(t)$ is:

$$X(s) = \frac{X_1(s)}{1 - e^{-sT}}, \qquad \text{ROC: } \operatorname{Re}\{s\} > 0,$$

where $X_1(s) = \int_0^T x(t) e^{-st}\,dt$.

**Proof:** Express $x(t)$ as an infinite sum of shifted copies of $x_1(t)$:

$$x(t) = \sum_{n=0}^{\infty} x_1(t - nT).$$

Taking the Laplace transform term-by-term using the Time Shift Property (Section 9.7.2):

$$X(s) = \sum_{n=0}^{\infty} X_1(s) e^{-n s T} = X_1(s) \sum_{n=0}^{\infty} \left(e^{-sT}\right)^n.$$

For $\operatorname{Re}\{s\} > 0$, we have $\left|e^{-sT}\right| = e^{-\sigma T} < 1$, so the geometric series converges to $\frac{1}{1 - e^{-sT}}$:

$$X(s) = \frac{X_1(s)}{1 - e^{-sT}}.$$

**Alternative proof (splitting the integral):**
$$X(s) = \int_0^T x(t) e^{-st}\,dt + \int_T^\infty x(t) e^{-st}\,dt = X_1(s) + \int_0^\infty x(\tau + T) e^{-s(\tau + T)}\,d\tau = X_1(s) + e^{-sT} X(s) \implies X(s)(1 - e^{-sT}) = X_1(s).$$

![Figure 9.5](./assets/Figure-9.5.png)
> *Figure 9.5: Graphical illustration of the Time Periodicity Property: decomposing a causal periodic signal x(t) of period T into shifted copies x_1(t - nT) of the first-period pulse x_1(t).*

---

## 9.8 Inversion of Unilateral Laplace Transform

In most practical problems, $X(s)$ is a **rational function** of $s$:

$$X(s) = \frac{N(s)}{D(s)} = \frac{b_m s^m + b_{m-1} s^{m-1} + \cdots + b_0}{a_n s^n + a_{n-1} s^{n-1} + \cdots + a_0}.$$

If $m \ge n$ (improper rational function), we first perform **polynomial long division** to write:

$$X(s) = Q(s) + \frac{R(s)}{D(s)},$$

where $Q(s) = c_0 + c_1 s + \cdots + c_{m-n} s^{m-n}$ (which inverts to impulses and derivatives of impulses: $c_0 \delta(t) + c_1 \delta'(t) + \cdots$) and $\frac{R(s)}{D(s)}$ is **strictly proper** ($\deg R < \deg D$). We then decompose the strictly proper part using **Partial Fraction Expansion (PFE)** based on the poles of $D(s)$.

### 9.8.1 Distinct Poles

Suppose $D(s)$ has $n$ distinct real (or simple) poles $p_1, p_2, \dots, p_n$:

$$X(s) = \frac{N(s)}{(s - p_1)(s - p_2)\cdots(s - p_n)} = \sum_{k=1}^{n} \frac{A_k}{s - p_k}.$$

The residue $A_k$ is found by multiplying both sides by $(s - p_k)$ and setting $s = p_k$ (**Heaviside cover-up method**):

$$A_k = \left[(s - p_k) X(s)\right]_{s = p_k}.$$

Inverting term-by-term (since unilateral ROC is $\operatorname{Re}\{s\} > \max_k \operatorname{Re}\{p_k\}$):

$$x(t) = \left(\sum_{k=1}^{n} A_k e^{p_k t}\right) u(t).$$

### 9.8.2 Multiple Poles

Suppose $X(s)$ has a pole at $s = p_1$ of multiplicity $r > 1$, along with other distinct poles $p_{r+1}, \dots, p_n$:

$$X(s) = \frac{N(s)}{(s - p_1)^r (s - p_{r+1})\cdots(s - p_n)} = \sum_{k=1}^{r} \frac{A_{1,k}}{(s - p_1)^k} + \sum_{j=r+1}^{n} \frac{A_j}{s - p_j}.$$

To find $A_{1,k}$ ($k = 1, \dots, r$), multiply by $(s - p_1)^r$ to define $\phi(s) = (s - p_1)^r X(s) = A_{1,r} + A_{1,r-1}(s - p_1) + \cdots + A_{1,1}(s - p_1)^{r-1} + \cdots$. Differentiating $r - k$ times and evaluating at $s = p_1$:

$$A_{1,k} = \frac{1}{(r - k)!} \left.\frac{d^{r-k}}{ds^{r-k}}\left[(s - p_1)^r X(s)\right]\right|_{s = p_1}, \qquad k = 1, 2, \dots, r.$$

Using the standard pair $\dfrac{t^{k-1}}{(k-1)!} e^{p_1 t} u(t) \longleftrightarrow \dfrac{1}{(s - p_1)^k}$:

$$x(t) = \left[\sum_{k=1}^{r} A_{1,k} \frac{t^{k-1}}{(k-1)!} e^{p_1 t} + \sum_{j=r+1}^{n} A_j e^{p_j t}\right] u(t).$$

### 9.8.3 Complex Roots

When $D(s)$ has a pair of complex conjugate poles $p = -\alpha + j\omega_0$ and $p^* = -\alpha - j\omega_0$, there are two equivalent methods:

**Method 1: Completing the Square (Recommended for Real Signals)**
Keep the irreducible quadratic factor $(s + \alpha)^2 + \omega_0^2$ intact:

$$\frac{B s + C}{(s + \alpha)^2 + \omega_0^2} = B \frac{s + \alpha}{(s + \alpha)^2 + \omega_0^2} + \frac{C - B\alpha}{\omega_0} \frac{\omega_0}{(s + \alpha)^2 + \omega_0^2}.$$

Inverting directly using Section 9.6.9 gives a real damped sinusoid:

$$\left[B e^{-\alpha t}\cos(\omega_0 t) + \frac{C - B\alpha}{\omega_0} e^{-\alpha t}\sin(\omega_0 t)\right] u(t).$$

**Method 2: Complex Partial Fractions**
Expand $\dfrac{K}{s + \alpha - j\omega_0} + \dfrac{K^*}{s + \alpha + j\omega_0}$, where $K = |K| e^{j\theta}$ is found by cover-up at $s = -\alpha + j\omega_0$. Then:

$$K e^{(-\alpha + j\omega_0)t} + K^* e^{(-\alpha - j\omega_0)t} = 2\operatorname{Re}\left\{|K| e^{j\theta} e^{-\alpha t} e^{j\omega_0 t}\right\} = 2|K| e^{-\alpha t} \cos(\omega_0 t + \theta) u(t).$$

---


![Figure 9.14](./assets/Figure-9.14.png)
> *Figure 9.14: Partial-fraction pole-residue decomposition mapping real, repeated, and complex-conjugate $s$-plane poles to exponential/damped-sinusoid time components.*

## 9.9 Inversion of Bilateral Laplace Transform

### 1. Bromwich Contour Integral

The formal inverse Laplace transform is given by the **Bromwich integral**:

$$x(t) = \frac{1}{2\pi j} \int_{\sigma - j\infty}^{\sigma + j\infty} X(s) e^{st}\,ds,$$

where the vertical line $\operatorname{Re}\{s\} = \sigma$ lies **strictly inside the ROC** of $X(s)$.

**Derivation from the Inverse CTFT:** Since $X(\sigma + j\omega) = \mathcal{F}\{x(t) e^{-\sigma t}\}$ (Section 9.5), applying the inverse CTFT gives:

$$x(t) e^{-\sigma t} = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(\sigma + j\omega) e^{j\omega t}\,d\omega \implies x(t) = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(\sigma + j\omega) e^{(\sigma + j\omega)t}\,d\omega.$$

Substituting $s = \sigma + j\omega$, so $ds = j\,d\omega$ ($d\omega = ds/j$), and changing limits to $\sigma - j\infty \to \sigma + j\infty$ yields the Bromwich integral.

**Evaluation via Cauchy's Residue Theorem:**
- **For $t > 0$:** Close the vertical contour to the **left** with a large semicircle $C_L$ of radius $R \to \infty$ (where $\operatorname{Re}\{s\} < \sigma$, so $|e^{st}| = e^{\operatorname{Re}\{s\}t} \to 0$ on $C_L$). By Cauchy's Residue Theorem:
  $$x(t) = \sum_{\text{poles } p_k \text{ to the left of } \operatorname{Re}\{s\}=\sigma} \operatorname{Res}_{s = p_k}\left[X(s) e^{st}\right], \quad t > 0.$$
- **For $t < 0$:** Close the contour to the **right** with a large semicircle $C_R$ (clockwise, introducing a minus sign, where $\operatorname{Re}\{s\} > \sigma$ so $e^{\operatorname{Re}\{s\}t} \to 0$ for $t < 0$):
  $$x(t) = -\sum_{\text{poles } p_k \text{ to the right of } \operatorname{Re}\{s\}=\sigma} \operatorname{Res}_{s = p_k}\left[X(s) e^{st}\right], \quad t < 0.$$

![Figure 9.6](./assets/Figure-9.6.png)
> *Figure 9.6: The Bromwich contour in the s-plane: vertical integration line Re{s} = σ inside the ROC, closed by a large left-hand semicircle C_L for t > 0 (enclosing poles to the left of the ROC) and a right-hand semicircle C_R for t < 0 (enclosing poles to the right of the ROC).*

### 2. Bilateral Inversion by Partial Fractions + ROC Inspection

For rational $X(s)$ with a specified ROC:
1. Perform partial fraction expansion as in Section 9.8.
2. For each pole $p_k$:
   - If $\operatorname{Re}\{p_k\}$ lies **to the left** of the ROC (i.e., the ROC is $\operatorname{Re}\{s\} > \operatorname{Re}\{p_k\}$), invert $\frac{A_k}{s - p_k}$ as a **right-sided** term: $+A_k e^{p_k t} u(t)$.
   - If $\operatorname{Re}\{p_k\}$ lies **to the right** of the ROC (i.e., the ROC is $\operatorname{Re}\{s\} < \operatorname{Re}\{p_k\}$), invert $\frac{A_k}{s - p_k}$ as a **left-sided** term: $-A_k e^{p_k t} u(-t)$.

---

## 9.10 ROCs for Various Classes of Signals

### 9.10.1 Right-sided Signals

A signal $x(t)$ is **right-sided** if $x(t) = 0$ for all $t < t_1$ (for some finite $t_1 \in \mathbb{R}$; if $t_1 = 0$, it is **causal**).
- If $x(t)$ has a Laplace transform and converges for some $\sigma_0$, then for any $\sigma > \sigma_0$ and $t \ge t_1$:
  $$e^{-\sigma t} = e^{-\sigma_0 t} e^{-(\sigma - \sigma_0)t} \le e^{-\sigma_0 t} e^{-(\sigma - \sigma_0)t_1}.$$
  Hence $\int_{t_1}^{\infty} |x(t)| e^{-\sigma t}\,dt < \infty$ as well.
- **ROC:** A **right half-plane** $\operatorname{Re}\{s\} > \sigma_{\max}$, lying strictly to the right of the rightmost pole.

### 9.10.2 Left-sided Signals

A signal $x(t)$ is **left-sided** if $x(t) = 0$ for all $t > t_2$ (for some finite $t_2 \in \mathbb{R}$; if $t_2 = 0$, it is **anti-causal**).
- By symmetric reasoning (for $t \le t_2$, decreasing $\sigma$ makes $e^{-\sigma t}$ smaller), if the integral converges at $\sigma_0$, it converges for all $\sigma < \sigma_0$.
- **ROC:** A **left half-plane** $\operatorname{Re}\{s\} < \sigma_{\min}$, lying strictly to the left of the leftmost pole.

### 9.10.3 Two-sided Signals

A **two-sided signal** extends over both $t \to -\infty$ and $t \to +\infty$. Splitting $x(t) = x_R(t) + x_L(t)$ into a right-sided part ($t \ge 0$) with ROC $\operatorname{Re}\{s\} > \sigma_1$ and a left-sided part ($t < 0$) with ROC $\operatorname{Re}\{s\} < \sigma_2$:
- **ROC:** The intersection is a **vertical strip** $\sigma_1 < \operatorname{Re}\{s\} < \sigma_2$ (provided $\sigma_1 < \sigma_2$; if $\sigma_1 \ge \sigma_2$, the ROC is empty and the Laplace transform does not exist).

### 9.10.4 Finite Duration Signals

A signal $x(t)$ is of **finite duration** if $x(t) = 0$ outside a bounded interval $t_1 \le t \le t_2$ (with $-\infty < t_1 \le t_2 < \infty$).
- If $x(t)$ is absolutely integrable on $[t_1, t_2]$, then for **every** finite $s = \sigma + j\omega \in \mathbb{C}$, $e^{-\sigma t}$ is bounded on $[t_1, t_2]$ ($\max(e^{-\sigma t_1}, e^{-\sigma t_2})$), so:
  $$\int_{t_1}^{t_2} |x(t)| e^{-\sigma t}\,dt \le \max\left(e^{-\sigma t_1}, e^{-\sigma t_2}\right) \int_{t_1}^{t_2} |x(t)|\,dt < \infty.$$
- **ROC:** The **entire $s$-plane** ($\forall s \in \mathbb{C}$). (No finite poles can exist in $X(s)$!)

![Figure 9.7](./assets/Figure-9.7.png)
> *Figure 9.7: ROC geometries in the s-plane for the four signal classes: (a) right-sided signal (Re{s} > σ_max), (b) left-sided signal (Re{s} < σ_min), (c) two-sided signal (vertical strip σ_1 < Re{s} < σ_2), and (d) finite-duration signal (entire s-plane).*

```mermaid
flowchart TD
    A["Signal x(t) or Impulse Response h(t)"] --> B{"Duration and Support?"}
    B -->|"Finite Duration (Abs. Integrable)"| C["ROC: Entire s-Plane (No Finite Poles)"]
    B -->|"Right-Sided (t >= t_1)"| D["ROC: Right Half-Plane Re(s) > sigma_max"]
    B -->|"Left-Sided (t <= t_2)"| E["ROC: Left Half-Plane Re(s) < sigma_min"]
    B -->|"Two-Sided"| F{"Does sigma_1 < sigma_2?"}
    F -->|"Yes"| G["ROC: Vertical Strip sigma_1 < Re(s) < sigma_2"]
    F -->|"No"| H["ROC: Empty Set (Transform Does Not Exist)"]
    D --> I{"Causal LTI System: All Poles in Open LHP?"}
    I -->|"Yes (Re(p_k) < 0)"| J["j omega-Axis in ROC -> BIBO Stable"]
    I -->|"No (Poles on j omega-Axis or RHP)"| K["j omega-Axis Not in ROC -> Unstable"]
```

### 9.10.5 Properties of ROC

Every Region of Convergence obeys the following eight fundamental properties:

1. **Parallel to the $j\omega$-axis:** The ROC consists of vertical strips in the $s$-plane (because convergence depends only on $\sigma = \operatorname{Re}\{s\}$).
2. **No poles inside the ROC:** By definition, $X(s)$ converges at every point in the ROC, so the ROC cannot contain any poles of $X(s)$.
3. **Finite-duration signals:** If $x(t)$ has finite duration and is absolutely integrable, its ROC is the **entire $s$-plane**.
4. **Right-sided signals:** The ROC is of the form $\operatorname{Re}\{s\} > \sigma_{\max}$ (a right half-plane).
5. **Left-sided signals:** The ROC is of the form $\operatorname{Re}\{s\} < \sigma_{\min}$ (a left half-plane).
6. **Two-sided signals:** The ROC is a vertical strip $\sigma_1 < \operatorname{Re}\{s\} < \sigma_2$ (or empty).
7. **Connectedness for rational transforms:** For rational $X(s)$, the ROC is a single connected region bounded by poles (or extending to $\pm\infty$).
8. **LTI Stability and Causality:**
   - A causal LTI system has a right-sided impulse response $h(t)$, so its ROC is a right half-plane $\operatorname{Re}\{s\} > \sigma_{\max}$.
   - An LTI system is **BIBO stable** if and only if the **$j\omega$-axis lies inside the ROC** of $H(s)$.
   - Therefore, a **causal** LTI system with rational $H(s)$ is **BIBO stable** if and only if **all poles of $H(s)$ lie strictly in the open left half-plane ($\operatorname{Re}\{p_k\} < 0$)**.

---

## 9.11 Solution of Differential Equations Using Laplace Transform

Consider an $n$-th order linear constant-coefficient differential equation (LCCDE):

$$\sum_{k=0}^{n} a_k \frac{d^k y(t)}{dt^k} = \sum_{k=0}^{m} b_k \frac{d^k x(t)}{dt^k}, \qquad t \ge 0^-,$$

with initial conditions $y(0^-), y'(0^-), \dots, y^{(n-1)}(0^-)$ and known input $x(t)$ ($t \ge 0^-$).

### Step-by-Step Procedure
1. **Transform both sides** using the unilateral derivative property (Section 9.7.5).
2. **Collect terms** in $Y(s)$ on the left-hand side and move all initial-condition terms and input terms to the right-hand side:
   $$D(s) Y(s) = N(s) X(s) + I(s),$$
   where $D(s) = \sum_{k=0}^n a_k s^k$ is the characteristic polynomial and $I(s)$ contains the initial conditions.
3. **Solve for $Y(s)$:**
   $$Y(s) = \underbrace{\frac{I(s)}{D(s)}}_{Y_{\text{ZIR}}(s)} + \underbrace{\frac{N(s)}{D(s)} X(s)}_{Y_{\text{ZSR}}(s)}.$$
   - $Y_{\text{ZIR}}(s)$ gives the **Zero-Input Response** (due solely to initial conditions).
   - $Y_{\text{ZSR}}(s)$ gives the **Zero-State Response** (due solely to the input $x(t)$).
4. **Invert $Y(s)$** via partial fractions (Section 9.8) to obtain $y(t)$ for $t \ge 0^-$.

```mermaid
flowchart LR
    A["Time-Domain LCCDE or Circuit (t >= 0-)"] --> B["Unilateral Laplace Transform"]
    B --> C["Incorporate Initial Conditions at t = 0-"]
    C --> D["Algebraic Equation: D(s)Y(s) = N(s)X(s) + I(s)"]
    D --> E["Zero-Input Response Y_ZIR(s) = I(s)/D(s)"]
    D --> F["Zero-State Response Y_ZSR(s) = N(s)X(s)/D(s)"]
    E --> G["Total Response Y(s) = Y_ZIR(s) + Y_ZSR(s)"]
    F --> G
    G --> H["Partial Fraction Expansion (PFE)"]
    H --> I["Inverse Transform -> y(t) for t >= 0-"]
```

---


![Figure 9.15](./assets/Figure-9.15.png)
> *Figure 9.15: Complete differential-equation time response $y(t) = y_{zi}(t) + y_{zs}(t)$ decomposing zero-input natural decay and zero-state forced response.*

## 9.12 Waveform Synthesis

**Waveform synthesis** is the technique of expressing a piecewise-defined causal waveform $x(t)$ as a linear combination of delayed unit steps $u(t - a)$, delayed ramps $r(t - a) = (t - a)u(t - a)$, and delayed higher-order powers, so that its Laplace transform can be written directly by inspection.

### Building-Block Rules
- **Jump of $+A$ at $t = a$:** add $A u(t - a) \longleftrightarrow \dfrac{A}{s} e^{-as}$.
- **Slope change of $+m$ at $t = a$:** add $m (t - a) u(t - a) \longleftrightarrow \dfrac{m}{s^2} e^{-as}$.
- **Curvature change of $+c$ at $t = a$:** add $\dfrac{c}{2}(t - a)^2 u(t - a) \longleftrightarrow \dfrac{c}{s^3} e^{-as}$.

### Standard Examples

1. **Rectangular pulse** of height $A$ from $t = t_1$ to $t = t_2$:
   $$x(t) = A\left[u(t - t_1) - u(t - t_2)\right] \implies X(s) = \frac{A}{s}\left(e^{-s t_1} - e^{-s t_2}\right).$$

2. **Symmetric triangular pulse** rising linearly from $0$ at $t = 0$ to $A$ at $t = T$, then falling linearly to $0$ at $t = 2T$:
   - At $t = 0$: slope changes from $0$ to $+A/T$ ($\Delta m = +A/T$).
   - At $t = T$: slope changes from $+A/T$ to $-A/T$ ($\Delta m = -2A/T$).
   - At $t = 2T$: slope changes from $-A/T$ to $0$ ($\Delta m = +A/T$).
   $$x(t) = \frac{A}{T}\left[t u(t) - 2(t - T)u(t - T) + (t - 2T)u(t - 2T)\right],$$
   $$X(s) = \frac{A}{T s^2}\left(1 - 2e^{-sT} + e^{-2sT}\right) = \frac{A}{T s^2}\left(1 - e^{-sT}\right)^2.$$

3. **Gate-function / Window method:** Any piecewise function $g_1(t)$ on $[t_1, t_2]$ and $g_2(t)$ on $[t_2, t_3]$ can be written as:
   $$x(t) = g_1(t)\left[u(t - t_1) - u(t - t_2)\right] + g_2(t)\left[u(t - t_2) - u(t - t_3)\right].$$
   To apply the time-shift property, rewrite $g_k(t)$ in terms of $(t - t_k)$ before transforming.

![Figure 9.8](./assets/Figure-9.8.png)
> *Figure 9.8: Waveform synthesis by superposition of elementary shifted functions: (a) rectangular pulse A[u(t - t_1) - u(t - t_2)], and (b) triangular pulse constructed from three shifted ramp functions.*

---

## 9.13 Circuit Analysis Using Laplace Transforms

To analyse linear lumped circuits in the $s$-domain, we transform each element's $v$–$i$ relation using the unilateral Laplace transform:

| Element | Time-Domain Relation | $s$-Domain Relation | $s$-Domain Impedance & Initial-Condition Source |
|---|---|---|---|
| **Resistor ($R$)** | $v(t) = R i(t)$ | $V(s) = R I(s)$ | Impedance $Z_R(s) = R$ (no memory) |
| **Inductor ($L$)** | $v(t) = L\dfrac{di(t)}{dt}$ | $V(s) = sL I(s) - L i_L(0^-)$ | Impedance $sL$ in series with voltage source $L i_L(0^-)$ (opposing current), **or** parallel current source $\dfrac{i_L(0^-)}{s}$ |
| **Capacitor ($C$)** | $i(t) = C\dfrac{dv(t)}{dt}$ | $I(s) = sC V(s) - C v_C(0^-)$ | Impedance $\dfrac{1}{sC}$ in series with voltage source $\dfrac{v_C(0^-)}{s}$, **or** parallel current source $C v_C(0^-)$ |

![Figure 9.9](./assets/Figure-9.9.png)
> *Figure 9.9: s-domain equivalent models of passive circuit elements with initial conditions: (a) resistor R; (b) inductor L with initial current i_L(0^-) as series voltage source or parallel current source; (c) capacitor C with initial voltage v_C(0^-) as series voltage source or parallel current source.*

Once the circuit is redrawn in the $s$-domain, standard KVL, KCL, nodal analysis, mesh analysis, and Thévenin/Norton equivalents apply algebraically!

### 9.13.1 Step and Impulse Responses of Series $R$-$L$ Circuit

Consider a series $R$-$L$ circuit driven by an input voltage $v_i(t)$ with zero initial inductor current $i(0^-) = 0$.

By KVL in the $s$-domain:

$$(R + sL) I(s) = V_i(s) \implies I(s) = \frac{V_i(s)}{L\left(s + \frac{R}{L}\right)}.$$

Let the time constant be $\tau = \frac{L}{R}$ (so $\frac{R}{L} = \frac{1}{\tau}$).

1. **Step Response ($v_i(t) = V_0 u(t) \implies V_i(s) = \dfrac{V_0}{s}$):**
   $$I(s) = \frac{V_0}{L s\left(s + \frac{R}{L}\right)} = \frac{V_0}{R}\left(\frac{1}{s} - \frac{1}{s + \frac{R}{L}}\right).$$
   Inverting:
   $$i(t) = \frac{V_0}{R}\left(1 - e^{-(R/L)t}\right) u(t) = \frac{V_0}{R}\left(1 - e^{-t/\tau}\right) u(t).$$
   The inductor voltage is $v_L(t) = L\frac{di}{dt} = V_0 e^{-t/\tau} u(t)$ (for $t > 0$; at $t = 0^+$, $v_L(0^+) = V_0$).

2. **Impulse Response ($v_i(t) = \delta(t) \implies V_i(s) = 1$, unit impulse):**
   $$H_I(s) = \frac{I(s)}{V_i(s)} = \frac{1/L}{s + \frac{R}{L}} \implies h_I(t) = \frac{1}{L} e^{-(R/L)t} u(t).$$
   Check: $h_I(t) = \frac{d}{dt}\left[\frac{1}{R}(1 - e^{-(R/L)t})u(t)\right] = \frac{1}{L}e^{-(R/L)t}u(t)$, as expected for an LTI system.

![Figure 9.10](./assets/Figure-9.10.png)
> *Figure 9.10: Series R-L circuit in the time domain and s-domain, along with its unit-step current response i(t) = (1/R)(1 - e^{-t/τ})u(t) and unit-impulse current response h(t) = (1/L)e^{-t/τ}u(t) (τ = L/R).*

### 9.13.2 Step and Impulse Responses of Series $R$-$C$ Circuit

Consider a series $R$-$C$ circuit driven by $v_i(t)$ with zero initial capacitor voltage $v_C(0^-) = 0$.

By KVL in the $s$-domain:

$$\left(R + \frac{1}{sC}\right) I(s) = V_i(s) \implies I(s) = \frac{s C V_i(s)}{sRC + 1} = \frac{1}{R} \frac{s}{s + \frac{1}{RC}} V_i(s).$$

The capacitor voltage is $V_C(s) = \frac{1}{sC} I(s)$:

$$V_C(s) = \frac{\frac{1}{RC}}{s + \frac{1}{RC}} V_i(s).$$

Let the time constant be $\tau = RC$.

1. **Step Response ($v_i(t) = V_0 u(t) \implies V_i(s) = \dfrac{V_0}{s}$):**
   $$V_C(s) = \frac{V_0 \cdot \frac{1}{RC}}{s\left(s + \frac{1}{RC}\right)} = V_0\left(\frac{1}{s} - \frac{1}{s + \frac{1}{RC}}\right) \implies v_C(t) = V_0\left(1 - e^{-t/(RC)}\right) u(t).$$
   $$I(s) = \frac{V_0}{R\left(s + \frac{1}{RC}\right)} \implies i(t) = \frac{V_0}{R} e^{-t/(RC)} u(t).$$

2. **Impulse Response ($v_i(t) = \delta(t) \implies V_i(s) = 1$):**
   - For capacitor voltage output:
     $$H_V(s) = \frac{\frac{1}{RC}}{s + \frac{1}{RC}} \implies h_V(t) = \frac{1}{RC} e^{-t/(RC)} u(t).$$
   - For current output ($H_I(s) = \frac{1}{R}\frac{s}{s + 1/(RC)} = \frac{1}{R} - \frac{1}{R^2 C}\frac{1}{s + 1/(RC)}$):
     $$h_I(t) = \frac{1}{R}\delta(t) - \frac{1}{R^2 C} e^{-t/(RC)} u(t).$$
     (The impulse $\frac{1}{R}\delta(t)$ occurs because the capacitor acts as a short circuit to an instantaneous voltage impulse.)

![Figure 9.11](./assets/Figure-9.11.png)
> *Figure 9.11: Series R-C circuit in the time domain and s-domain, along with its step responses v_C(t) = V_0(1 - e^{-t/τ})u(t) and i(t) = (V_0/R)e^{-t/τ}u(t) (τ = RC).*

### 9.13.3 Step Response of Series $R$-$L$-$C$ Circuit

Consider a series $R$-$L$-$C$ circuit with zero initial conditions ($i(0^-) = 0$, $v_C(0^-) = 0$) driven by a step voltage $v_i(t) = V_0 u(t)$ ($V_i(s) = V_0/s$).

By KVL in the $s$-domain:

$$\left(R + sL + \frac{1}{sC}\right) I(s) = \frac{V_0}{s} \implies I(s) = \frac{V_0/L}{s^2 + \frac{R}{L}s + \frac{1}{LC}}.$$

The capacitor voltage is $V_C(s) = \frac{1}{sC} I(s)$:

$$V_C(s) = \frac{V_0 \omega_n^2}{s\left(s^2 + 2\zeta\omega_n s + \omega_n^2\right)},$$

where we define the **undamped natural frequency** $\omega_n$, **neper frequency (attenuation)** $\alpha$, and **damping ratio** $\zeta$:

$$\omega_n = \frac{1}{\sqrt{LC}}, \qquad \alpha = \frac{R}{2L}, \qquad \zeta = \frac{\alpha}{\omega_n} = \frac{R}{2}\sqrt{\frac{C}{L}}.$$

The characteristic equation $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$ has roots:

$$s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_n^2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}.$$

There are **three distinct damping regimes**:

#### Case 1: Overdamped ($\zeta > 1$, i.e., $R > 2\sqrt{L/C}$)
The characteristic roots $s_1, s_2 = -\alpha \pm \sqrt{\alpha^2 - \omega_n^2}$ are **real, negative, and distinct** ($s_2 < s_1 < 0$).

- **Current:**
  $$I(s) = \frac{V_0}{L(s_1 - s_2)}\left(\frac{1}{s - s_1} - \frac{1}{s - s_2}\right) \implies i(t) = \frac{V_0}{2L\sqrt{\alpha^2 - \omega_n^2}}\left(e^{s_1 t} - e^{s_2 t}\right) u(t).$$
- **Capacitor Voltage:** Using PFE on $V_C(s) = \frac{V_0 s_1 s_2}{s(s - s_1)(s - s_2)}$:
  $$v_C(t) = V_0 \left[1 + \frac{s_2 e^{s_1 t} - s_1 e^{s_2 t}}{s_1 - s_2}\right] u(t).$$
  The response approaches $V_0$ monotonically without oscillation.

#### Case 2: Critically Damped ($\zeta = 1$, i.e., $R = 2\sqrt{L/C}$)
The characteristic equation has a **repeated real pole** at $s_1 = s_2 = -\alpha = -\omega_n$.

- **Current:**
  $$I(s) = \frac{V_0/L}{(s + \alpha)^2} \implies i(t) = \frac{V_0}{L} t e^{-\alpha t} u(t).$$
- **Capacitor Voltage:**
  $$V_C(s) = \frac{V_0 \alpha^2}{s(s + \alpha)^2} = V_0\left[\frac{1}{s} - \frac{1}{s + \alpha} - \frac{\alpha}{(s + \alpha)^2}\right] \implies v_C(t) = V_0\left[1 - (1 + \alpha t)e^{-\alpha t}\right] u(t).$$
  Critically damped gives the **fastest possible non-oscillatory** rise to $V_0$.

#### Case 3: Underdamped ($0 < \zeta < 1$, i.e., $R < 2\sqrt{L/C}$)
The characteristic roots are **complex conjugates**:

$$s_{1,2} = -\alpha \pm j\omega_d, \qquad \omega_d = \omega_n\sqrt{1 - \zeta^2} = \sqrt{\frac{1}{LC} - \left(\frac{R}{2L}\right)^2},$$

where $\omega_d$ is the **damped natural frequency**.

- **Current:** Completing the square in $I(s) = \frac{V_0/L}{(s + \alpha)^2 + \omega_d^2}$:
  $$i(t) = \frac{V_0}{L \omega_d} e^{-\alpha t} \sin(\omega_d t) u(t).$$
- **Capacitor Voltage:** Expanding $V_C(s) = \frac{V_0 \omega_n^2}{s\left[(s + \alpha)^2 + \omega_d^2\right]}$:
  $$V_C(s) = V_0\left[\frac{1}{s} - \frac{s + \alpha}{(s + \alpha)^2 + \omega_d^2} - \frac{\alpha}{\omega_d}\frac{\omega_d}{(s + \alpha)^2 + \omega_d^2}\right].$$
  Inverting term-by-term:
  $$v_C(t) = V_0\left[1 - e^{-\alpha t}\left(\cos(\omega_d t) + \frac{\alpha}{\omega_d}\sin(\omega_d t)\right)\right] u(t) = V_0\left[1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1 - \zeta^2}}\sin(\omega_d t + \theta)\right] u(t),$$
  where $\theta = \arccos(\zeta) = \arctan\left(\frac{\sqrt{1-\zeta^2}}{\zeta}\right)$. The response exhibits damped oscillations (overshoot and ringing) decaying at rate $e^{-\alpha t}$.

![Figure 9.12](./assets/Figure-9.12.png)
> *Figure 9.12: Series R-L-C circuit in the time domain and s-domain, together with pole locations in the s-plane and normalized step responses v_C(t)/V_0 for overdamped (ζ > 1), critically damped (ζ = 1), and underdamped (0 < ζ < 1) regimes.*

### Summary Comparison of Series $R$-$L$-$C$ Step Responses

| Regime | Condition on $\zeta$ | Poles $s_{1,2}$ | Capacitor Voltage $v_C(t)$ ($t \ge 0$) | Behaviour |
|---|---|---|---|---|
| **Overdamped** | $\zeta > 1$ | Two distinct negative real poles | $V_0\left[1 + \dfrac{s_2 e^{s_1 t} - s_1 e^{s_2 t}}{s_1 - s_2}\right]$ | Slow, no overshoot |
| **Critically Damped** | $\zeta = 1$ | Double real pole at $-\alpha = -\omega_n$ | $V_0\left[1 - (1 + \alpha t)e^{-\alpha t}\right]$ | Fastest non-oscillatory |
| **Underdamped** | $0 < \zeta < 1$ | Complex conjugates $-\alpha \pm j\omega_d$ | $V_0\left[1 - e^{-\alpha t}\left(\cos\omega_d t + \dfrac{\alpha}{\omega_d}\sin\omega_d t\right)\right]$ | Overshoot + damped ringing |
| **Undamped** | $\zeta = 0$ ($R = 0$) | Imaginary poles $\pm j\omega_n$ | $V_0\left[1 - \cos(\omega_n t)\right]$ | Sustained oscillation |

---

[[EC-Concepts|← Syllabus]] | [[08-Sampling|← Previous]] | [[10-Z-Transforms|Next →]] | [[CHEATSHEET|Cheat Sheet]]
