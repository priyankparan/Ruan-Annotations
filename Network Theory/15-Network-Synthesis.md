---
subject: "Network Theory"
topic: 15
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[14-Filters-and-Attenuators|← Previous]] | [[INDEX|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 15. Network Synthesis

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Network Synthesis))
    Synthesis Foundations
      Analysis vs Synthesis
      Causality Stability Passivity
      Realizable Driving-Point Immittance
    Positive Real Functions
      PR Definition and Conditions
      Properties of PR Functions
      Testing for Positive Realness
      Hurwitz Polynomials and Sturm Theorem
    Driving-Point Properties
      Pole-Zero Restrictions
      Residue Conditions on jw Axis
      Foster Reactance Theorem
    Two-Element-Kind Synthesis
      LC Foster I and Foster II Forms
      LC Cauer I and Cauer II Forms
      RC Impedance and RL Admittance Synthesis
      RL Impedance and RC Admittance Synthesis
    General RLC and Transfer Synthesis
      Imaginary-Axis Pole-Zero Removal
      Minimum Functions and Brune Cycle
      Bott-Duffin Transformerless Synthesis
      Ladder Zero-Producing Sections
      Darlington Butterworth Chebyshev Synthesis
    Active Network Synthesis
      Gyrator Inductance Simulation
      Negative Impedance Converter NIC
      Op-Amp Biquad Filter Realizations
```

---

## 15.1 Introduction to Synthesis

### 15.1.1 Analysis versus synthesis

* **Network Analysis:** Given an interconnected circuit topology and all element values ($R, L, C$, sources), determine the unique terminal excitation-response behavior (driving-point immittance $Z(s)$ or transfer function $H(s)$). **The solution in analysis is unique.**
* **Network Synthesis:** Given a desired mathematical driving-point function $Z(s)$ or transfer function $H(s)$ (or frequency-domain specifications), determine whether a physical passive or active network exists that realizes it, and construct one or more circuit topologies with exact element values ($R, L, C$). **The solution in synthesis is non-unique**—many topologically distinct equivalent networks (such as Foster and Cauer canonical forms) can realize the exact same terminal function $Z(s)$.

### 15.1.2 Realizability concept

Before attempting to synthesize any rational function $F(s) = N(s)/D(s)$, we must verify **physical realizability**—the mathematical criteria guaranteeing that $F(s)$ can be built using a finite number of passive, positive-valued lumped $R, L, C$ elements (and ideal transformers if needed).

### 15.1.3 Causality and stability requirements

1. **Causality:** A passive physical network cannot respond before an excitation is applied ($h(t) = 0$ for $t < 0$), requiring $F(s)$ to be analytic in the open right-half $s$-plane ($\operatorname{Re}\{s\} > 0$).
2. **Stability & Passivity:** Because passive $R, L, C$ elements cannot generate net energy ($\int_{-\infty}^t v(\tau)i(\tau)\, d\tau \ge 0$), all poles and zeros of a passive driving-point immittance must lie in the closed left-half $s$-plane ($\operatorname{Re}\{s\} \le 0$), with any $j\omega$-axis poles/zeros being simple.

### 15.1.4 Realizable driving-point functions

Otto Brune proved in 1931 that a real rational function $Z(s)$ (or $Y(s)$) is realizable as the driving-point immittance of a finite passive $R\text{-}L\text{-}C$ network **if and only if** $Z(s)$ is a **Positive Real (PR) function**.

---

## 15.2 Positive Real Functions

### 15.2.1 Definition of positive real (PR) functions

A rational function $F(s)$ is **Positive Real (PR)** if and only if it satisfies two conditions:
1. $F(s)$ is **real** whenever $s$ is real ($\operatorname{Im}\{s\} = 0 \implies \operatorname{Im}\{F(s)\} = 0$, meaning all polynomial coefficients of $N(s)$ and $D(s)$ are real).
2. The real part of $F(s)$ is **non-negative everywhere in the open right-half $s$-plane**:
   $$\operatorname{Re}\{F(s)\} \ge 0 \qquad \text{for all } \operatorname{Re}\{s\} > 0$$

### 15.2.2 Necessary and sufficient conditions

Testing $\operatorname{Re}\{F(s)\} \ge 0$ across the entire infinite right-half plane directly is impractical. By complex function theory (maximum modulus theorem), a real rational function $F(s) = \frac{N(s)}{D(s)}$ (with common factors canceled) is **Positive Real if and only if ALL FOUR of the following conditions hold**:

1. **No RHP Poles:** $F(s)$ has **no poles in the open right-half $s$-plane** ($\operatorname{Re}\{p_k\} \le 0$), meaning $D(s)$ is a Hurwitz (or modified Hurwitz) polynomial.
2. **Simple $j\omega$-Axis Poles with Positive Real Residues:** Any poles of $F(s)$ lying directly on the imaginary axis ($s = \pm j\omega_0$, including $s = 0$ and $s = \infty$) must be **simple (non-repeated, multiplicity $1$)**, and their residues $k_0 = \left[(s - j\omega_0)F(s)\right]_{s = j\omega_0}$ must be **real and strictly positive** ($k_0 > 0$).
3. **Non-Negative Real Part on the $j\omega$-Axis:** Along the entire imaginary axis ($s = j\omega$, excluding pole frequencies):
   $$\operatorname{Re}\{F(j\omega)\} \ge 0 \qquad \text{for all } \omega \in (-\infty, \infty)$$
4. **Degree Bound:** The degrees of numerator $N(s)$ and denominator $D(s)$ differ by at most unity ($|m - n| \le 1$).

### 15.2.3 Properties of PR functions

1. **Reciprocal Invariance:** If $Z(s)$ is positive real, then its reciprocal $Y(s) = 1/Z(s)$ is **also positive real** (hence both poles and zeros of a PR function satisfy the exact same LHP / simple-$j\omega$-axis restrictions).
2. **Sum Invariance:** If $F_1(s)$ and $F_2(s)$ are PR, their sum $F_1(s) + F_2(s)$ is PR (corresponding to connecting impedances in series or admittances in parallel). *(Note: The difference $F_1(s) - F_2(s)$ or product $F_1(s)F_2(s)$ is **not** necessarily PR!)*
3. **Composition Invariance:** If $F_1(s)$ and $F_2(s)$ are PR, then $F_1\big(F_2(s)\big)$ is PR (the basis of frequency transformations).
4. **Phase Angle Bound:** Throughout the open RHP ($\operatorname{Re}\{s\} > 0$), $|\arg F(s)| \le |\arg s| < \frac{\pi}{2}$; on the $j\omega$-axis, $-90^\circ \le \arg F(j\omega) \le +90^\circ$.

### 15.2.4 Testing a function for positive realness

Write $F(s) = \frac{N(s)}{D(s)} = \frac{M_1(s) + N_1(s)}{M_2(s) + N_2(s)}$, where $M_1, M_2$ are the **even parts** and $N_1, N_2$ are the **odd parts** of $N(s)$ and $D(s)$. Evaluating $F(j\omega)$ (noting that $M(j\omega)$ is purely real and $N(j\omega)$ is purely imaginary, with $M(-s) = M(s)$ and $N(-s) = -N(s)$):

$$\operatorname{Re}\{F(j\omega)\} = \left.\frac{M_1(s) M_2(s) - N_1(s) N_2(s)}{M_2^2(s) - N_2^2(s)}\right\vert{}_{s = j\omega} = \frac{A(\omega^2)}{\vert{}D(j\omega)\vert{}^2}$$

Since the denominator $|D(j\omega)|^2 \ge 0$ everywhere, Condition 3 reduces to verifying that the even numerator polynomial $A(\omega^2) = \big[M_1(s)M_2(s) - N_1(s)N_2(s)\big]_{s=j\omega} \ge 0$ has **no real positive roots of odd multiplicity** for $\omega^2 > 0$.

### 15.2.5 Hurwitz polynomial properties

* A polynomial $P(s) = M(s) + N(s)$ is strictly Hurwitz iff all roots lie in the open LHP ($\operatorname{Re}\{s\} < 0$).
* **Fundamental Hurwitz Theorem:** For any Hurwitz polynomial $P(s) = M(s) + N(s)$, all roots of $M(s) = 0$ and all roots of $N(s) = 0$ lie **exclusively on the $j\omega$-axis**, are **simple**, and **strictly interlace (alternate)** along the $j\omega$-axis! Furthermore, the ratio $\frac{M(s)}{N(s)}$ (or $\frac{N(s)}{M(s)}$) is always a **lossless $LC$ reactance function**.


![Figure 15.10](./assets/Figure-15.10.png)
> *Figure 15.10: Hurwitz polynomial $s$-plane root distribution showing strict LHP roots versus simple $j\\omega$-axis roots tested via continued-fraction quotient positivity.*

### 15.2.6 Even and odd parts of a polynomial

For any polynomial $P(s) = a_n s^n + a_{n-1} s^{n-1} + \dots + a_0$:

$$M(s) = \frac{P(s) + P(-s)}{2} \quad (\text{even powers}), \qquad N(s) = \frac{P(s) - P(-s)}{2} \quad (\text{odd powers})$$

### 15.2.7 Sturm's theorem (overview)

**Sturm's Theorem** determines the exact number of distinct real roots of an even polynomial $A(x)$ (with $x = \omega^2$) inside the positive interval $(0, \infty)$ by constructing a sequence of Euclidean polynomial remainders $f_0(x) = A(x),\ f_1(x) = A'(x),\ f_2(x), \dots, f_k(x)$ and counting the difference in sign changes between $x = 0$ and $x \to +\infty$—providing a rigorous algebraic test for Condition 3 ($\operatorname{Re}\{F(j\omega)\} \ge 0$).

---

## 15.3 Properties of Driving-Point Functions

### 15.3.1 Immittance and its pole-zero locations

**Immittance** (a portmanteau of **im**pedance and ad**mittance**) denotes either $Z(s)$ or $Y(s)$. For two-element-kind networks ($LC$, $RC$, or $RL$), the poles and zeros obey strict geometric separation laws on the complex $s$-plane:

| Network Class | Pole & Zero Axis Location | Interlacing / Alternation Law | Critical Frequency Nearest Origin ($s = 0$) | Behavior as $s \to \infty$ |
| :--- | :--- | :--- | :--- | :--- |
| **Lossless $LC$** ($Z_{LC}$ or $Y_{LC}$) | **Imaginary ($j\omega$) axis** only (all simple, conjugate pairs) | Poles and zeros **strictly alternate** along the $j\omega$-axis | Either a **pole** or a **zero** at $s = 0$ | Either a **pole** or a **zero** at $s = \infty$ |
| **$RC$ Impedance ($Z_{RC}$) / $RL$ Admittance ($Y_{RL}$)** | **Negative real ($\sigma \le 0$) axis** only (all simple) | Poles and zeros **strictly alternate** along the $-\sigma$-axis | **Pole** is always nearest $s = 0$ (may be at $s = 0$) | **Zero** is always farthest left (or finite constant $R_\infty > 0$) |
| **$RL$ Impedance ($Z_{RL}$) / $RC$ Admittance ($Y_{RC}$)** | **Negative real ($\sigma \le 0$) axis** only (all simple) | Poles and zeros **strictly alternate** along the $-\sigma$-axis | **Zero** is always nearest $s = 0$ (may be at $s = 0$) | **Pole** is always farthest left (or finite constant $R_\infty > 0$) |

### 15.3.2 Residue conditions

* **For Lossless $LC$ Immittance:** All residues at $s = 0$, $s = \infty$, and $s = \pm j\omega_k$ are **real and strictly positive** ($k_0 > 0,\ k_\infty > 0,\ k_k > 0$).
* **For $Z_{RC}(s)$ and $Y_{RL}(s)$:** All residues at finite negative-real poles $s = -\sigma_k \le 0$ are **real and strictly positive** ($k_k > 0$).
* **For $Z_{RL}(s)$ and $Y_{RC}(s)$:** Residues of $Z_{RL}(s)$ at finite poles are **real and negative**, whereas residues of $Z_{RL}(s)/s$ are **real and positive**!

### 15.3.3 Behavior on the j-omega axis

By **Foster's Reactance Theorem**, any lossless $LC$ driving-point impedance $Z_{LC}(j\omega) = j X(\omega)$ has a purely imaginary value whose reactance slope with respect to frequency is **strictly positive everywhere**:

$$\frac{dX(\omega)}{d\omega} > 0 \qquad \forall\, \omega \notin \{\text{poles}\}$$

Similarly, along the negative real axis ($s = \sigma \le 0$), $\frac{dZ_{RC}(\sigma)}{d\sigma} < 0$ (monotonically decreasing) and $\frac{dZ_{RL}(\sigma)}{d\sigma} > 0$ (monotonically increasing).

### 15.3.4 Maxima and minima of real part

Because $\operatorname{Re}\{Z(s)\}$ is a harmonic function in the RHP, its minimum value in $\operatorname{Re}\{s\} \ge 0$ always occurs on the boundary ($s = j\omega$).

---

## 15.4 Synthesis of LC Driving-Point Immittances

### 15.4.1 Properties of LC functions

A lossless $LC$ driving-point immittance $F_{LC}(s)$ is always the **ratio of an even polynomial to an odd polynomial** (or odd to even), written in general factored form with $0 < \omega_1 < \omega_2 < \omega_3 < \dots$:

$$F_{LC}(s) = H \frac{(s^2 + \omega_1^2)(s^2 + \omega_3^2)\cdots}{s(s^2 + \omega_2^2)(s^2 + \omega_4^2)\cdots} \qquad \text{or} \qquad H \frac{s(s^2 + \omega_2^2)(s^2 + \omega_4^2)\cdots}{(s^2 + \omega_1^2)(s^2 + \omega_3^2)\cdots}$$

Every $LC$ function can be realized in **four canonical forms** (using the minimum possible number of reactive elements equal to the degree of the function):


![Figure 15.7](./assets/Figure-15.7.png)
> *Figure 15.7: Pole-zero interlacing patterns and reactance/impedance curves for $LC$ ($j\\omega$-axis poles/zeros) versus $RC$ and $RL$ (negative real $\\sigma$-axis poles/zeros) driving-point functions.*

### 15.4.2 Foster I form

* **Method (Partial-Fraction Expansion of $Z_{LC}(s)$):** Expand driving-point **impedance** $Z_{LC}(s)$ into partial fractions:
  $$Z_{LC}(s) = \frac{k_0}{s} + k_\infty s + \sum_{i=1}^{m} \frac{2 k_i s}{s^2 + \omega_i^2}$$
* **Circuit Realization:** A **series connection** of elementary one-port impedances:
  * Pole at origin $\dfrac{k_0}{s} \implies$ series **capacitor** $C_0 = \dfrac{1}{k_0}$.
  * Pole at infinity $k_\infty s \implies$ series **inductor** $L_\infty = k_\infty$.
  * Conjugate pole pair $\dfrac{2 k_i s}{s^2 + \omega_i^2} = \left[\dfrac{1}{2 k_i} s + \dfrac{\omega_i^2}{2 k_i s}\right]^{-1} \implies$ **parallel $L_i\text{-}C_i$ tank** with $C_i = \dfrac{1}{2 k_i}$ and $L_i = \dfrac{2 k_i}{\omega_i^2}$.

### 15.4.3 Foster II form

* **Method (Partial-Fraction Expansion of $Y_{LC}(s) = 1/Z_{LC}(s)$):** Expand driving-point **admittance** $Y_{LC}(s)$ into partial fractions:
  $$Y_{LC}(s) = \frac{k_0}{s} + k_\infty s + \sum_{i=1}^{m} \frac{2 k_i s}{s^2 + \omega_i^2}$$
* **Circuit Realization:** A **parallel connection** of elementary one-port admittances:
  * Pole at origin $\dfrac{k_0}{s} \implies$ shunt **inductor** $L_0 = \dfrac{1}{k_0}$.
  * Pole at infinity $k_\infty s \implies$ shunt **capacitor** $C_\infty = k_\infty$.
  * Conjugate pole pair $\dfrac{2 k_i s}{s^2 + \omega_i^2} \implies$ **series $L_i\text{-}C_i$ branch** with $L_i = \dfrac{1}{2 k_i}$ and $C_i = \dfrac{2 k_i}{\omega_i^2}$.

### 15.4.4 Cauer I form

* **Method (Continued-Fraction Expansion Removing Poles at $s = \infty$):** Arrange numerator and denominator polynomials in **descending powers of $s$** and perform repeated polynomial long division (inverting the remainder at each step) to strip away series inductors and shunt capacitors at $s \to \infty$:
  $$Z_{LC}(s) = L_1 s + \cfrac{1}{C_2 s + \cfrac{1}{L_3 s + \cfrac{1}{C_4 s + \dots}}}$$
* **Circuit Realization:** A **low-pass $LC$ ladder network** with series inductors ($L_1, L_3, \dots$) and shunt capacitors ($C_2, C_4, \dots$). *(If $\deg N < \deg D$, $L_1 = 0$ and the ladder starts with a shunt capacitor $C_2$.)*

### 15.4.5 Cauer II form

* **Method (Continued-Fraction Expansion Removing Poles at $s = 0$):** Arrange numerator and denominator polynomials in **ascending powers of $s$** and perform repeated long division to strip away series capacitors and shunt inductors at $s \to 0$:
  $$Z_{LC}(s) = \frac{1}{C_1 s} + \cfrac{1}{\dfrac{1}{L_2 s} + \cfrac{1}{\dfrac{1}{C_3 s} + \cfrac{1}{\dfrac{1}{L_4 s} + \dots}}}$$
* **Circuit Realization:** A **high-pass $LC$ ladder network** with series capacitors ($C_1, C_3, \dots$) and shunt inductors ($L_2, L_4, \dots$).

![Figure 15.1](./assets/Figure-15.1.png)
> *Figure 15.1: Four canonical lossless $LC$ synthesis topologies for the same driving-point impedance $Z_{LC}(s)$: (a) Foster I (series tanks), (b) Foster II (parallel series-branches), (c) Cauer I (low-pass ladder), and (d) Cauer II (high-pass ladder).*

### 15.4.6 Synthesis procedure and comparison of forms

| Canonical Form | Mathematical Expansion | Circuit Topology | Best Suited Application |
| :--- | :--- | :--- | :--- |
| **Foster I** | Partial fractions of $Z(s)$ | Series cascade of parallel $L\text{-}C$ tanks | Band-stop / multi-notch resonator banks |
| **Foster II** | Partial fractions of $Y(s)$ | Parallel bank of series $L\text{-}C$ branches | Multi-frequency harmonic trap filters |
| **Cauer I** | Continued fractions in **descending** powers of $s$ | Ladder of series $L$ and shunt $C$ | Low-pass filters with grounded capacitors |
| **Cauer II** | Continued fractions in **ascending** powers of $s$ | Ladder of series $C$ and shunt $L$ | High-pass filters with grounded inductors |

---

## 15.5 Synthesis of RC Driving-Point Impedances and RL Admittances

### 15.5.1 Properties of RC impedance and RL admittance

Because $Z_{RC}(s)$ and $Y_{RL}(s)$ share the **exact same mathematical structure** (simple alternating poles and zeros on the non-positive real axis $0 \le \sigma_{p1} < \sigma_{z1} < \sigma_{p2} < \sigma_{z2} < \dots$, with a pole closest to $s = 0$ and all positive residues), a single mathematical synthesis produces **both** $Z_{RC}(s)$ and its exact dual $Y_{RL}(s)$!

### 15.5.2 Foster I form

Expand $Z_{RC}(s)$ directly into partial fractions:

$$Z_{RC}(s) = R_\infty + \frac{k_0}{s} + \sum_{i=1}^{m} \frac{k_i}{s + \sigma_i}$$

* **For $Z_{RC}(s)$ (Series Realization):** Series resistor $R_\infty = Z_{RC}(\infty)$, series capacitor $C_0 = 1/k_0$, and series-connected **parallel $R_i\text{-}C_i$ pairs** with $C_i = \dfrac{1}{k_i}$ and $R_i = \dfrac{k_i}{\sigma_i}$.
* **For $Y_{RL}(s)$ (Parallel Realization):** Shunt conductance $G_\infty = Y_{RL}(\infty)$, shunt inductor $L_0 = 1/k_0$, and parallel-connected **series $R_i\text{-}L_i$ branches** with $L_i = \dfrac{1}{k_i}$ and $R_i = \dfrac{\sigma_i}{k_i}$.

### 15.5.3 Foster II form

> [!warning] Common Pitfall
> **Never expand $Y_{RC}(s)$ directly into partial fractions for Foster II!** Because $Y_{RC}(s) = 1/Z_{RC}(s)$ has a zero nearest the origin, its direct partial fractions have **negative residues**! Instead, always expand **$Y_{RC}(s)/s$** (or $Z_{RL}(s)/s$) into partial fractions first, and then multiply through by $s$:

$$\frac{Y_{RC}(s)}{s} = \frac{k_0}{s} + k_\infty + \sum_{i=1}^{m} \frac{k_i}{s + \sigma_i} \qquad \Longrightarrow \qquad Y_{RC}(s) = k_0 + k_\infty s + \sum_{i=1}^{m} \frac{k_i s}{s + \sigma_i}$$

* **For $Y_{RC}(s)$ (Parallel Realization):** Shunt conductance $G_0 = k_0$, shunt capacitor $C_\infty = k_\infty$, and parallel-connected **series $R_i\text{-}C_i$ branches** with $R_i = \dfrac{1}{k_i}$ and $C_i = \dfrac{k_i}{\sigma_i}$.
* **For $Z_{RL}(s)$ (Series Realization):** Series resistor $R_0 = k_0$, series inductor $L_\infty = k_\infty$, and series-connected **parallel $R_i\text{-}L_i$ pairs** with $G_i = \dfrac{1}{k_i} \implies R_i = k_i$ and $L_i = \dfrac{k_i}{\sigma_i}$.

### 15.5.4 Cauer I form

Perform continued-fraction expansion of $Z_{RC}(s)$ (or $Y_{RL}(s)$) in **descending powers of $s$** (removing constant $R$ at $s = \infty$ and pole $C s$ of admittance at $s = \infty$):

$$Z_{RC}(s) = R_1 + \cfrac{1}{C_2 s + \cfrac{1}{R_3 + \cfrac{1}{C_4 s + \dots}}}$$

yielding an **$R\text{-}C$ ladder** with **series resistors ($R_1, R_3, \dots$) and shunt capacitors ($C_2, C_4, \dots$)** (or shunt $G$ and series $L$ for $Y_{RL}$).

### 15.5.5 Cauer II form

Perform continued-fraction expansion of $Z_{RC}(s)$ (or $Y_{RL}(s)$) in **ascending powers of $s$** (removing pole $1/(Cs)$ at $s = 0$ and conductance $G = 1/R$ at $s = 0$):

$$Z_{RC}(s) = \frac{1}{C_1 s} + \cfrac{1}{G_2 + \cfrac{1}{\dfrac{1}{C_3 s} + \cfrac{1}{G_4 + \dots}}}$$

yielding an **$R\text{-}C$ ladder** with **series capacitors ($C_1, C_3, \dots$) and shunt resistors ($R_2 = 1/G_2, R_4 = 1/G_4, \dots$)**.

![Figure 15.2](./assets/Figure-15.2.png)
> *Figure 15.2: Four canonical $RC$ impedance synthesis networks for $Z_{RC}(s)$: (a) Foster I, (b) Foster II, (c) Cauer I ($R$-series / $C$-shunt ladder), and (d) Cauer II ($C$-series / $R$-shunt ladder).*

---

## 15.6 Synthesis of RL Impedances and RC Admittances

### 15.6.1 Properties of RL impedance and RC admittance

$Z_{RL}(s)$ and $Y_{RC}(s)$ share identical mathematical properties: simple alternating poles and zeros on the non-positive real axis ($0 \le \sigma_{z1} < \sigma_{p1} < \sigma_{z2} < \sigma_{p2} < \dots$) with a **zero closest to $s = 0$**.

### 15.6.2 Foster forms

* **Foster I Form of $Z_{RL}(s)$:** Expand **$Z_{RL}(s)/s$** into partial fractions and multiply by $s$ to obtain $Z_{RL}(s) = R_0 + L_\infty s + \sum \frac{k_i s}{s + \sigma_i}$ (series $R_0$, series $L_\infty$, and series-connected parallel $R_i\text{-}L_i$ pairs).
* **Foster II Form of $Z_{RL}(s)$:** Expand $Y_{RL}(s) = 1/Z_{RL}(s)$ directly into partial fractions $Y_{RL}(s) = G_\infty + \frac{k_0}{s} + \sum \frac{k_i}{s + \sigma_i}$ (parallel bank of series $R_i\text{-}L_i$ branches).

### 15.6.3 Cauer forms

* **Cauer I Form of $Z_{RL}(s)$:** Continued fractions in **descending powers of $s$** yields a ladder of **series inductors ($L_1, L_3, \dots$) and shunt resistors ($R_2, R_4, \dots$)**.
* **Cauer II Form of $Z_{RL}(s)$:** Continued fractions in **ascending powers of $s$** yields a ladder of **series resistors ($R_1, R_3, \dots$) and shunt inductors ($L_2, L_4, \dots$)**.

### 15.6.4 Relation to RC synthesis

By exact duality, every $RL$ impedance synthesis ($Z_{RL}(s)$) is algebraically identical to an $RC$ admittance synthesis ($Y_{RC}(s)$) with $L \leftrightarrow C$ and $R \leftrightarrow G$.

---


![Figure 15.4](./assets/Figure-15.4.png)
> *Figure 15.4: $RL$ impedance / $RC$ admittance synthesis networks in Foster I, Foster II, Cauer I, and Cauer II canonical ladder forms.*


![Figure 15.8](./assets/Figure-15.8.png)
> *Figure 15.8: Duality between $RL$ impedance ($Z_{RL}$) and $RC$ admittance ($Y_{RC}$) synthesis in Foster and Cauer canonical structures.*

## 15.7 Synthesis of General RLC Functions

When a positive real driving-point function $Z(s)$ contains all three element types ($R, L, C$), poles and zeros can lie anywhere inside the left-half $s$-plane (complex conjugate pairs), requiring systematic **Foster preamble reduction** followed by **Brune** or **Bott-Duffin** synthesis cycles.

### 15.7.1 Removal of poles and zeros on the imaginary axis

**Foster Preamble (Preliminary Simplification):** Before tackling complex interior poles/zeros, strip away all boundary singularities on the $j\omega$-axis (including $s = 0$ and $s = \infty$) without violating positive realness:
1. Remove any **poles of $Z(s)$ on the $j\omega$-axis** ($s = 0, \infty, \pm j\omega_i$) as **series** $C$, $L$, or parallel $L\text{-}C$ tank sections.
2. Invert the remainder to $Y_1(s) = 1/Z_1(s)$ and remove any **poles of $Y_1(s)$ on the $j\omega$-axis** (which were $j\omega$-axis zeros of $Z(s)$) as **shunt** $L$, $C$, or series $L\text{-}C$ branches.
3. Repeat until no poles or zeros remain on the entire $j\omega$-axis.

### 15.7.2 Minimum functions

After the Foster preamble, the remaining positive real function $Z_{\min}(s)$ has **no poles and no zeros on the $j\omega$-axis**; further subtracting its minimum real-axis resistance $R_{\min} = \min_{\omega} \operatorname{Re}\{Z_{\min}(j\omega)\}$ leaves a **minimum-resistance, minimum-reactance, minimum-susceptance PR function** $Z_0(s)$ whose real part touches zero ($\operatorname{Re}\{Z_0(j\omega_0)\} = 0$) at a finite frequency $\omega_0 > 0$.

### 15.7.3 Brune's method

**Brune's Synthesis Cycle (1931)** realizes *any* minimum PR function $Z_0(s)$ by creating a forced transmission zero at $\omega_0$ and reducing polynomial degree by $2$ per cycle:
1. At $\omega_0$ where $\operatorname{Re}\{Z_0(j\omega_0)\} = 0$, $Z_0(j\omega_0) = j X_0$ is purely reactive. Remove a series inductor $L_1 = X_0 / \omega_0$ so that $Z_1(s) = Z_0(s) - s L_1$ has a **zero at $s = \pm j\omega_0$**.
2. Invert $Y_1(s) = 1/Z_1(s)$ and remove the resulting $j\omega$-axis pole pair at $\pm j\omega_0$ as a **shunt series-$L_2 C_2$ branch** ($\omega_0^2 = 1/L_2 C_2$), leaving remainder impedance $Z_2(s)$ with a pole at $s = \infty$ ($L_3 s$).
3. Remove $L_3 s$, leaving a lower-degree PR remainder $Z_3(s)$. Because $L_1$ or $L_3$ is negative when $X_0 < 0$ (satisfying $L_1 L_2 + L_2 L_3 + L_3 L_1 = 0$), the T-network of inductors $(L_1, L_2, L_3)$ is physically realized as a **unity-coupled ($k = 1$) ideal transformer**!

### 15.7.4 Bott-Duffin synthesis (overview)

In 1949, Raoul Bott and Richard Duffin proved via **Richards' Theorem** that *every* PR function can be synthesized **without any transformers or mutually coupled coils**, using strictly positive $R, L,$ and $C$ elements arranged in a balanced Wheatstone-bridge structure—at the cost of using more passive elements per cycle ($6$ reactive elements instead of $2$).


![Figure 15.5](./assets/Figure-15.5.png)
> *Figure 15.5: Brune synthesis cycle extracting a series inductance, perfectly coupled transformer, and shunt capacitance from a minimum PR function, alongside Bott-Duffin transformerless synthesis.*

### 15.7.5 Transformerless synthesis

Used in integrated and PCB designs where magnetic transformers are undesirable, combining Bott-Duffin bridges, Miyata synthesis (for functions whose even part has roots solely at $0$ and $\infty$), and active gyrator circuits.

---

## 15.8 Synthesis of Transfer Functions

### 15.8.1 Properties of transfer functions

For a passive, reciprocal two-port network (such as open-circuit voltage transfer ratio $G_{21}(s) = V_2(s)/V_1(s) = Z_{21}(s)/Z_{11}(s)$ or transfer impedance $Z_{21}(s)$):
1. All poles of $H(s)$ must lie in the closed left-half $s$-plane (simple on the $j\omega$-axis).
2. Degrees satisfy $\deg N(s) \le \deg D(s)$.
3. For a **ladder network**, all finite transmission zeros ($N(s) = 0$) must lie on the $j\omega$-axis or in the LHP (RHP zeros require lattice, bridged-T, or twin-T topologies).

### 15.8.2 Synthesis of ladder networks

**Cauer / Guillemin Ladder Synthesis:** Given a doubly or singly terminated transfer function (e.g., $G_{21}(s) = \frac{1}{1 + \dots}$ or $Z_{21}(s) = \frac{N(s)}{D(s)}$):
1. Identify $Z_{11}(s)$ and $Z_{21}(s)$ by dividing numerator and denominator by the even or odd part of $D(s)$ (e.g., $G_{21}(s) = \frac{N(s)/M_2(s)}{1 + N_2(s)/M_2(s)} \implies Z_{11} = \frac{M_2}{N_2},\ Z_{21} = \frac{N}{N_2}$).
2. Realize $Z_{11}(s)$ as an $LC$ or $RC$ ladder using continued-fraction expansion (Cauer I/II) so that every pole removed creates the required transmission zeros at $s = \infty$ or $s = 0$.

### 15.8.3 Zero-producing sections

To realize a finite $j\omega$-axis transmission zero at $s = \pm j\omega_z$ inside a ladder network, **partial pole removal (zero-shifting)** adjusts a shunt or series reactance so that the remaining immittance vanishes at $\omega_z$, allowing insertion of a **shunt series-resonant tank** or **series parallel-resonant tank** tuned to $\omega_z$ that shorts/blocks the signal completely at $\omega_z$.


![Figure 15.6](./assets/Figure-15.6.png)
> *Figure 15.6: Zero-producing ladder sections (parallel $L\\text{-}C$ tank in series arm and series $L\\text{-}C$ trap in shunt arm) realizing finite transmission zeros.*

### 15.8.4 Darlington synthesis (overview)

Sidney Darlington proved in 1939 that **any** physically realizable positive real driving-point impedance $Z(s)$ can be realized as a **lossless $LC$ two-port network terminated in a single $1\ \Omega$ load resistor**—providing the universal foundation for synthesizing precision lossless doubly-terminated Butterworth, Chebyshev, and Elliptic filters.

### 15.8.5 Synthesis from Butterworth and Chebyshev responses

1. From pass-band/stop-band specs ($A_{\max}, \omega_p, A_{\min}, \omega_s$), determine filter order $n$ and left-half-plane poles $p_1, \dots, p_n$ of $\vert{}H(j\omega)\vert{}^2 = H(s)H(-s)\vert{}_{s=j\omega}$.
2. Form the normalized all-pole transfer function $H(s) = \frac{H_0}{\prod_{k=1}^n (s - p_k)}$ and extract the reflection coefficient $\vert{}\rho(j\omega)\vert{}^2 = 1 - \vert{}H(j\omega)\vert{}^2$.
3. Compute input impedance $Z_{\text{in}}(s) = \frac{1 - \rho(s)}{1 + \rho(s)}$ and synthesize it via **Cauer I continued-fraction expansion** into an alternating series-$L$ / shunt-$C$ lossless ladder terminated in $R_L = 1\ \Omega$, then frequency- and impedance-scale to $(R_0, \omega_c)$.

---


![Figure 15.9](./assets/Figure-15.9.png)
> *Figure 15.9: Doubly terminated lossless $LC$ ladder network ($R_s$–$LC$ ladder–$R_L$) realizing Butterworth or Chebyshev low-pass transfer functions.*

## 15.9 Active Network Elements and Synthesis

In integrated circuits and audio/instrumentation electronics, inductors are bulky, lossy, and impossible to fabricate on silicon at audio/kHz frequencies. **Active $RC$ synthesis** combines resistors, capacitors, and active operational amplifiers (or OTAs) to synthesize arbitrary complex pole pairs without a single physical inductor.

### 15.9.1 Gyrator

As introduced in Section 12.8.5, an **ideal gyrator** (gyration resistance $R_g$) satisfies $V_1 = -R_g I_2$ and $V_2 = +R_g I_1$, inverting any load impedance $Z_L$ into $Z_{\text{in}} = R_g^2 / Z_L$:
* **Antoniou Gyrator Circuit:** Uses **two op-amps**, four resistors ($R_1, R_2, R_3, R_4$), and **one grounded capacitor $C$** to realize a high-$Q$, ground-referenced **synthetic inductor**:
  $$Z_{\text{in}}(s) = s \left(\frac{R_1 R_3 R_4}{R_2} C\right) = s L_{\text{eq}}$$

### 15.9.2 Negative impedance converter

A **Negative Impedance Converter (NIC)**—realized with a single op-amp using positive and negative resistive feedback—inverts the sign of an impedance ($Z_{\text{in}}(s) = -Z_L(s)$), allowing cancellation of parasitic winding resistances or synthesis of active resonator poles.

### 15.9.3 Operational-amplifier-based realization (overview)

Higher-order active filters are built by cascading **second-order biquadratic (biquad) op-amp sections** ($H(s) = \frac{a_2 s^2 + a_1 s + a_0}{s^2 + (\omega_0/Q) s + \omega_0^2}$):

1. **Sallen-Key (VCVS) Topology:** Uses a single non-inverting op-amp buffer/gain stage with two resistors and two capacitors—simple and low-noise, ideal for low-to-moderate $Q$ ($Q < 5$) Butterworth/Bessel stages.
2. **Multiple-Feedback (MFB) Topology:** Uses an inverting op-amp with dual RC feedback paths—offers lower sensitivity to component tolerances at moderate $Q$ ($Q < 20$) and natural inverting gain.
3. **State-Variable / Kerwin-Huelsman-Newcomb (KHN) & Tow-Thomas Biquads:** Use two op-amp integrators plus a summing amplifier to provide **simultaneous low-pass, band-pass, and high-pass outputs** with independent orthogonal tuning of $\omega_0$, $Q$, and pass-band gain—ideal for high-$Q$ ($Q > 20$) precision filters.

![Figure 15.3](./assets/Figure-15.3.png)
> *Figure 15.3: Inductorless active $RC$ synthesis building blocks: (a) Antoniou two-op-amp gyrator simulating a grounded inductor $L_{\text{eq}} = \frac{R_1 R_3 R_4}{R_2} C$, and (b) Sallen-Key second-order low-pass active filter topology.*

---

[[INDEX|← Syllabus]] | [[14-Filters-and-Attenuators|← Previous]] | [[INDEX|Next →]]