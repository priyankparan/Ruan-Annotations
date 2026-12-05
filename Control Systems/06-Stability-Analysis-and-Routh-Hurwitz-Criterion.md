---
subject: "Control Systems"
topic: 6
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[05-Steady-State-Error-and-Static-Error-Constants|← Previous]] | [[07-Root-Locus-Techniques|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 6. Stability Analysis and Routh-Hurwitz Criterion

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Stability Analysis and Routh-Hurwitz Criterion))
    Concept of Stability
      Physical Equilibrium Intuition
      BIBO vs Asymptotic Stability
      s-Plane Pole Location Taxonomy
      Absolute vs Relative Stability
    Necessary Conditions
      Hurwitz Polynomials
      Coefficient Presence and Sign Rules
      Hurwitz Determinants
    Routh-Hurwitz Criterion
      Routh Array Construction
      First-Column Sign Changes
      Row-Scaling Invariance
    Special Cases
      Case 1 First-Column Zero and Epsilon Method
      Case 2 All-Zero Row and Auxiliary Polynomial
      Symmetric Root Geometry and Counting
    Control Design Applications
      Stability Range of Gain K
      Marginal Gain and Oscillation Frequency
      Relative Stability via Axis Shift
```

---

## 6.1 Concept and Definitions of Stability

Picture a marble resting in three different landscapes: at the bottom of a bowl, perched on top of an inverted dome, and sitting on a flat tabletop. Nudge the marble slightly—in the bowl it rolls back to rest (**asymptotically stable**); on the dome it flies off forever (**unstable**); on the flat table it neither returns nor runs away (**marginally stable**). In control engineering, stability is the single non-negotiable requirement: an unstable controller is worse than no controller at all.

![Figure 6.1](./assets/Figure-6.1.png)
> *Figure 6.1: Physical equilibrium intuition of stability: (a) marble in a concave bowl (asymptotically stable), (b) marble on an inverted dome (unstable), and (c) marble on a flat horizontal surface (marginally stable).*

### 6.1.1 Physical intuition of stable, unstable, and marginally stable equilibria

A physical control system is **stable** if, whenever disturbed from equilibrium by a bounded force or temporary command, its stored energy dissipates so that the response remains bounded and returns to steady state. It is **unstable** if internal feedback injects more energy than friction removes, causing oscillations or excursions to grow exponentially until hardware saturates or breaks.

### 6.1.2 Bounded-Input Bounded-Output (BIBO) stability and absolute integrability of $h(t)$

An LTI system with impulse response $h(t)$ is **BIBO stable** if every bounded input $|r(t)| \le M_r < \infty$ produces a bounded output $|c(t)| \le M_c < \infty$ for all $t \ge 0$. From the convolution integral:

$$|c(t)| = \left|\int_0^t h(\tau)\, r(t - \tau)\, d\tau\right| \le M_r \int_0^\infty |h(\tau)|\, d\tau$$

Thus, a **necessary and sufficient condition for BIBO stability** is that the impulse response be **absolutely integrable**:

$$\int_0^\infty |h(t)|\, dt < \infty$$

In the $s$-plane, this holds **if and only if every pole of the transfer function $T(s)$ lies strictly inside the open Left-Half Plane ($\operatorname{Re}(p_i) < 0$)**.

### 6.1.3 Asymptotic (zero-input / internal) stability and relation to BIBO stability

A system is **asymptotically stable** if its zero-input (natural) response to any finite initial state decays to zero as $t \to \infty$ ($\lim_{t\to\infty} \mathbf{x}(t) = \mathbf{0}$).
* For a **minimal** LTI system (no pole-zero cancellations), **asymptotic stability $\Longleftrightarrow$ BIBO stability**.
* If an **unstable pole in the RHP is canceled by an identical RHP zero** in $T(s)$, the external transfer function looks BIBO stable, yet the hidden internal state still blows up—meaning the system is **internally unstable**!

### 6.1.4 Pole-location taxonomy in the $s$-plane: open LHP, simple $j\omega$-axis poles, repeated $j\omega$-axis poles, and RHP poles

| Pole Location in $s$-Plane | Natural Mode in $h(t)$ | Asymptotic / BIBO Stability |
| :--- | :--- | :--- |
| **Strict Open LHP** ($\operatorname{Re}(s) < 0$, simple or repeated) | $e^{-\sigma t}, \; t^k e^{-\sigma t}\cos(\omega_d t + \phi) \to 0$ | **Strictly Stable (Asymptotically & BIBO Stable)** |
| **Simple (non-repeated) poles on $j\omega$-axis** ($s = 0$ or $s = \pm j\omega_0$) | Constant $1$ or sustained sinusoid $\cos(\omega_0 t)$ | **Marginally Stable** (NOT BIBO stable: resonant input $\cos\omega_0 t$ produces $t\sin\omega_0 t \to \infty$) |
| **Repeated poles on $j\omega$-axis** ($1/s^2$ or $1/(s^2+\omega_0^2)^2$) | $t$ or $t\cos(\omega_0 t) \to \infty$ | **Unstable** |
| **Any pole in Open RHP** ($\operatorname{Re}(s) > 0$) | $e^{+\sigma t}$ or $e^{+\sigma t}\cos(\omega_d t) \to \infty$ | **Unstable** |

![Figure 6.2](./assets/Figure-6.2.png)
> *Figure 6.2: Complete $s$-plane stability map matching pole locations in the open LHP (decaying modes), simple $j\omega$-axis (sustained oscillation), repeated $j\omega$-axis (linearly growing oscillation), and open RHP (exponentially diverging modes) directly to their impulse responses.*

### 6.1.5 Absolute stability vs. relative stability

* **Absolute Stability:** A binary yes/no answer—are *all* closed-loop poles strictly in the open LHP?
* **Relative Stability:** A quantitative measure of *how far* inside the stable LHP the dominant poles sit (how quickly transients die out and how much gain/phase drift the system can tolerate before turning unstable).

---

## 6.2 Necessary Conditions for Stability (Hurwitz Polynomials)

For a 1st- or 2nd-order characteristic polynomial, we can find the roots directly with the quadratic formula. For a 5th- or 6th-order polynomial—or one containing an unknown gain parameter $K$—exact root factoring is impossible analytically. **Hurwitz** and **Routh** discovered how to test whether *every* root lies in the open LHP purely by inspecting the polynomial's coefficients!

### 6.2.1 Characteristic polynomial $P(s) = a_n s^n + a_{n-1} s^{n-1} + \dots + a_0$

Write the closed-loop characteristic equation $1 + G(s)H(s) = 0$ in expanded polynomial form with leading coefficient $a_n > 0$:

$$P(s) = a_n s^n + a_{n-1} s^{n-1} + a_{n-2} s^{n-2} + \dots + a_1 s + a_0 = 0$$

A polynomial $P(s)$ is called a **strict Hurwitz polynomial** if all of its roots satisfy $\operatorname{Re}(s_i) < 0$.

### 6.2.2 Necessary conditions: all coefficients present and sharing the same sign

Every strict Hurwitz polynomial factors exclusively into products of positive-coefficient real terms $(s + \alpha_i)$ ($\alpha_i > 0$) and positive-coefficient quadratic terms $(s^2 + 2\sigma_k s + \sigma_k^2 + \omega_{dk}^2)$ ($\sigma_k > 0$). Multiplying purely positive factors can **never** cancel a power of $s$ or create a negative coefficient! Therefore, two **necessary conditions** for stability are:

1. **No Missing Powers:** Every coefficient $a_n, a_{n-1}, \dots, a_1, a_0$ must be **strictly nonzero** ($a_k \ne 0$).
2. **Identical Sign:** Every coefficient $a_k$ must have the **exact same sign** (all strictly positive once normalized to $a_n > 0$).

If any coefficient is zero or negative, you can immediately declare the system **not strictly stable** without building a Routh array!

### 6.2.3 Why necessary conditions are sufficient only for order $n \le 2$ (counterexample at $n \ge 3$)

* For $n = 1$ ($a_1 s + a_0 = 0$) and $n = 2$ ($a_2 s^2 + a_1 s + a_0 = 0$), having all coefficients strictly positive guarantees $\operatorname{Re}(s) < 0$ (both necessary **and sufficient**).
* For $n = 3$ ($a_3 s^3 + a_2 s^2 + a_1 s + a_0 = 0$), positive coefficients alone are **NOT sufficient**! Factoring $(s + \alpha)(s^2 - 2\delta s + \omega^2) = s^3 + (\alpha - 2\delta)s^2 + (\omega^2 - 2\alpha\delta)s + \alpha\omega^2$ produces all positive coefficients whenever $\alpha > 2\delta$ and $\omega^2 > 2\alpha\delta$, even though two roots sit in the RHP at $+\delta \pm j\sqrt{\omega^2 - \delta^2}$! The exact necessary and sufficient condition for $n = 3$ (with $a_k > 0$) is the **inner-outer product inequality**:
  $$a_2 a_1 > a_3 a_0$$

### 6.2.4 Hurwitz determinant formulation overview

Adolf Hurwitz showed that $P(s)$ (with $a_n > 0$) is strictly Hurwitz **if and only if** all $n$ leading principal minors $\Delta_1, \Delta_2, \dots, \Delta_n$ of the $n \times n$ **Hurwitz matrix** are strictly positive ($\Delta_k > 0$):

$$\Delta_1 = a_{n-1} > 0, \qquad \Delta_2 = \begin{vmatrix} a_{n-1} & a_{n-3} \\ a_n & a_{n-2} \end{vmatrix} > 0, \qquad \Delta_3 = \begin{vmatrix} a_{n-1} & a_{n-3} & a_{n-5} \\ a_n & a_{n-2} & a_{n-4} \\ 0 & a_{n-1} & a_{n-3} \end{vmatrix} > 0, \dots$$

Evaluating high-order determinants directly is tedious; Edward Routh proved an algebraically equivalent tabular elimination—the **Routh Array**—that computes ratios of consecutive Hurwitz determinants effortlessly!

---

## 6.3 The Routh-Hurwitz Stability Criterion

### 6.3.1 Construction of the Routh array from polynomial coefficients

Arrange the polynomial coefficients into two initial rows ($s^n$ and $s^{n-1}$) alternating even and odd indices, then compute every subsequent row down to $s^0$ using $2 \times 2$ cross-multiplied determinants divided by the pivot directly above:

$$\begin{array}{c|cccc}
s^n & a_n & a_{n-2} & a_{n-4} & \cdots \\
s^{n-1} & a_{n-1} & a_{n-3} & a_{n-5} & \cdots \\
s^{n-2} & b_1 & b_2 & b_3 & \cdots \\
s^{n-3} & c_1 & c_2 & c_3 & \cdots \\
\vdots & \vdots & \vdots & & \\
s^0 & \dots & & &
\end{array}$$

where each row element is computed from the **two immediately preceding rows**:

$$b_1 = \frac{a_{n-1} a_{n-2} - a_n a_{n-3}}{a_{n-1}}, \qquad b_2 = \frac{a_{n-1} a_{n-4} - a_n a_{n-5}}{a_{n-1}}, \qquad b_k = \frac{a_{n-1} a_{n-2k} - a_n a_{n-2k-1}}{a_{n-1}}$$

$$c_1 = \frac{b_1 a_{n-3} - a_{n-1} b_2}{b_1}, \qquad c_2 = \frac{b_1 a_{n-5} - a_{n-1} b_3}{b_1}, \qquad \dots$$

Missing elements beyond the end of a row are treated as $0$. Note that every entry in the first column equals a ratio of consecutive Hurwitz determinants: $b_1 = \Delta_2/\Delta_1$, $c_1 = \Delta_3/\Delta_2$, and so on.

![Figure 6.3](./assets/Figure-6.3.png)
> *Figure 6.3: Step-by-step schematic of Routh array cross-multiplication pivots showing how each entry $b_k$ and $c_k$ forms from the leading column and column $k+1$ of the two rows immediately above.*

### 6.3.2 Statement of Routh's criterion: sign changes in the first column equal the number of RHP roots

> [!important] Key Fact
> **The Routh-Hurwitz Theorem:** Assuming no row terminates prematurely with a zero in the first column, the system is **strictly stable** if and only if **every element in the first column of the Routh array is strictly positive** (same sign as $a_n > 0$). Furthermore, the **exact number of roots lying in the open Right-Half Plane ($\operatorname{Re}(s) > 0$)** equals the **number of sign changes** encountered when scanning down the first column from $s^n$ to $s^0$.

### 6.3.3 Row-scaling invariance (multiplying/dividing any row by a positive constant)

Multiplying or dividing **any complete row** of the Routh array by any **strictly positive constant** ($c > 0$) never alters the signs of any current or subsequent first-column elements, and dramatically simplifies hand algebra by clearing fractions or huge common factors! *(Never multiply a row by a negative number.)*

---

## 6.4 Special Cases in the Routh Array

Because each new row divides by the leading element of the row above, two degenerate cases interrupt standard array construction—and both reveal rich structural facts about the roots!

```mermaid
flowchart TD
    R["Build Next Row of Routh Array"] --> Z{"Is First Element = 0?"}
    Z -- "No" --> N["Continue Normal Array Construction"]
    Z -- "Yes" --> ALL{"Are ALL Elements in This Row = 0?"}
    ALL -- "No (Case 1)" --> C1["Replace Leading 0 with Small epsilon > 0 or Reverse Polynomial s -> 1/z"]
    ALL -- "Yes (Case 2)" --> C2["Form Even Auxiliary Polynomial A(s) from Row Directly Above"]
    C2 --> D2["Differentiate dA(s)/ds and Place Coefficients into the Zero Row"]
    D2 --> CONT["Complete Array; Solve A(s) = 0 for Symmetric Roots"]
```

### 6.4.1 Special Case 1: Zero in the first column with at least one nonzero element in the same row

Division by zero occurs in the very next row even though the polynomial has no symmetric roots forcing an all-zero row. This guarantees the polynomial is **not strictly Hurwitz** (at least one root lies in the RHP or on the $j\omega$-axis), and we resolve the pivot to count exact RHP roots.

### 6.4.2 Epsilon ($\epsilon \to 0^+$) method and reverse-polynomial ($s \to 1/z$) method

1. **Epsilon ($\epsilon$) Method:** Replace the lone leading zero with a tiny positive parameter $\epsilon > 0$, complete the remaining rows algebraically in terms of $\epsilon$, and take $\lim_{\epsilon \to 0^+}$ to read the sign of every first-column entry. *(Check carefully: if the sign above and below $\epsilon$ are opposite, that indicates two sign changes or a complex pair; if $\epsilon$ sits between identical signs, e.g., $+, +\epsilon, -, +$, evaluate exact limits of every term.)*
2. **Reverse-Polynomial ($s \to 1/z$) Method (Cleaner Alternative):** Substitute $s = 1/z$ and multiply by $z^n$ to reverse the coefficient order:
   $$\tilde{P}(z) = a_0 z^n + a_1 z^{n-1} + \dots + a_n = 0$$
   Because $\operatorname{Re}(1/s) = \frac{\operatorname{Re}(s)}{|s|^2}$ preserves the exact sign of the real part of every nonzero root, $\tilde{P}(z)$ has the **exact same count of RHP, LHP, and $j\omega$-axis roots** as $P(s)$—and almost always avoids the Case 1 zero pivot altogether!

### 6.4.3 Special Case 2: Entire row of zeros (row of premature termination)

When an **entire row vanishes identically** (say row $s^{2k-1}$ is all zeros), the row immediately **above** it ($s^{2k}$) defines an **even polynomial** $A(s)$ that is an exact **factor** of $P(s)$:

$$P(s) = A(s)\, Q(s)$$

### 6.4.4 Auxiliary polynomial $A(s)$, even-polynomial root symmetry (imaginary pairs, real opposite pairs, quadrantal symmetry), and derivative replacement

Because the **auxiliary polynomial** $A(s)$ contains only even powers of $s$ ($A(-s) = A(s)$), whenever $s_0$ is a root of $A(s) = 0$, **$-s_0$ must also be a root**! Combined with complex-conjugate symmetry for real coefficients, roots of $A(s) = 0$ occur strictly in **origin-symmetric patterns**:

1. **Purely imaginary conjugate pairs:** $\pm j\omega_0$ (on the $j\omega$-axis).
2. **Real opposite pairs:** $+\sigma_0$ and $-\sigma_0$ (one RHP, one LHP).
3. **Quadrantal symmetric quartets:** $\pm \sigma_0 \pm j\omega_0$ (two RHP, two LHP).

To resume the Routh array past the all-zero row:
1. Write $A(s)$ from the row directly above the all-zero row.
2. Differentiate with respect to $s$ to obtain $\dfrac{dA(s)}{ds}$.
3. Replace the all-zero row with the coefficients of $\dfrac{dA(s)}{ds}$ and finish the array down to $s^0$.

![Figure 6.4](./assets/Figure-6.4.png)
> *Figure 6.4: The three origin-symmetric root geometries that trigger an all-zero row (even auxiliary polynomial $A(s)$) in a Routh array: (a) purely imaginary pair $\pm j\omega_0$, (b) real opposite pair $\pm\sigma_0$, and (c) quadrantal quartet $\pm\sigma_0 \pm j\omega_0$.*

### 6.4.5 Interpreting total LHP, RHP, and $j\omega$-axis root counts across both above and below the auxiliary row

Suppose the auxiliary row $A(s)$ has even degree $2k$, and let:
* $N_{\text{above}}$ = number of first-column sign changes **strictly above** row $A(s)$ (counts RHP roots of the quotient $Q(s)$).
* $N_{\text{below}}$ = number of first-column sign changes **from row $A(s)$ down to $s^0$** (counts RHP roots of $A(s)$!).

Because every RHP root of $A(s)$ has an exact mirror-image LHP partner inside $A(s)$:
* **Inside $A(s)$ (degree $2k$):** There are $N_{\text{below}}$ RHP roots, an equal $N_{\text{below}}$ LHP roots, and the remaining
  $$N_{j\omega} = 2k - 2 N_{\text{below}}$$
  roots lie **strictly on the $j\omega$-axis**!
* **Total RHP roots of $P(s)$:** $N_{\text{RHP}} = N_{\text{above}} + N_{\text{below}}$ (total sign changes across the entire first column).
* **Total LHP roots of $P(s)$:** $N_{\text{LHP}} = n - N_{\text{RHP}} - N_{j\omega}$.

> [!warning] Common Pitfall
> **Repeated $j\omega$-Axis Roots Are Unstable!** If an auxiliary polynomial has degree $4$ (e.g., $A(s) = (s^2 + \omega_0^2)^2$) and zero sign changes below it, $N_{j\omega} = 4$ gives **repeated** imaginary roots $\pm j\omega_0, \pm j\omega_0$—which produce $t\cos(\omega_0 t)$ and make the system **unstable**, NOT marginally stable! Always factor $A(s)$ to verify multiplicity whenever $N_{j\omega} \ge 4$.

---

## 6.5 Applications of Routh-Hurwitz in Control Design

### 6.5.1 Determining the range of loop gain $K$ (or design parameters) for closed-loop stability

Leaving an adjustable controller gain $K$ (or two parameters $K_p, K_i$) symbolically inside $1 + K G(s)H(s) = 0$ produces first-column entries that are rational functions of $K$. Enforcing **every first-column entry strictly $> 0$** yields simultaneous inequalities whose intersection gives the exact **stable operating range** $K_{\min} < K < K_{\max}$.

### 6.5.2 Finding marginal gain $K_{\text{cr}}$ and sustained oscillation frequency $\omega_{\text{osc}}$

At the exact stability boundary $K = K_{\text{cr}}$ (**critical / ultimate gain**), the $s^1$ row vanishes identically (Case 2 all-zero row!), placing a simple pair of closed-loop poles directly onto the $j\omega$-axis:

1. Solve the $s^1$-row expression $= 0$ for $K = K_{\text{cr}}$.
2. Substitute $K = K_{\text{cr}}$ into the $s^2$ row directly above to form the quadratic auxiliary equation $A(s) = \alpha s^2 + \beta = 0$.
3. Solve for the exact **sustained oscillation frequency**:
   $$s = \pm j\sqrt{\frac{\beta}{\alpha}} \implies \omega_{\text{osc}} = \sqrt{\frac{\beta}{\alpha}}$$

This exact pair $(K_{\text{cr}}, \omega_{\text{osc}})$ directly determines imaginary-axis crossings on the Root Locus (Chapter 7) and the Ziegler-Nichols ultimate-gain parameters (Chapter 10)!

### 6.5.3 Relative stability analysis via leftward axis shift ($s = z - \sigma$)

Standard Routh-Hurwitz only tests whether all poles satisfy $\operatorname{Re}(s) < 0$. To verify whether **every closed-loop pole satisfies a guaranteed settling-time bound $\operatorname{Re}(s) < -\sigma_0$** (relative stability), shift the imaginary axis leftward by $\sigma_0 > 0$ using the linear substitution:

$$s = z - \sigma_0 \qquad (\sigma_0 > 0)$$

Expanding $P(z - \sigma_0) = 0$ produces a new polynomial in $z$ whose open LHP ($\operatorname{Re}(z) < 0$) corresponds identically to $\operatorname{Re}(s) < -\sigma_0$! Running a standard Routh array on $P(z - \sigma_0)$ with zero sign changes guarantees **every pole lies strictly left of $-\sigma_0$** (ensuring $2\%$ settling time $t_s < 4/\sigma_0$).

![Figure 6.5](./assets/Figure-6.5.png)
> *Figure 6.5: Relative stability via $s$-plane axis shifting ($s = z - \sigma_0$): mapping the vertical line $\operatorname{Re}(s) = -\sigma_0$ onto the imaginary axis $\operatorname{Re}(z) = 0$ so standard Routh-Hurwitz tests guaranteed settling-time margins.*

---

[[INDEX|← Syllabus]] | [[05-Steady-State-Error-and-Static-Error-Constants|← Previous]] | [[07-Root-Locus-Techniques|Next →]] | [[CHEATSHEET|Cheat Sheet]]
