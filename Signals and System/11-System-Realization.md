---
subject: "Signals and Systems"
topic: 11
status: figures-pending
tags:
  - ec
  - signals-and-systems
---

[[EC-Concepts|← Syllabus]] | [[10-Z-Transforms|← Previous]] | [[12-Discrete-Time-Fourier-Transform|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 11: System Realization

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((System Realization))
    Building Blocks
      "Summer and Subtractor"
      "Scalar Multiplier (Gain K)"
      "Integrator (1/s)"
      "Why Avoid Differentiators"
    Direct Forms
      "Direct Form-I (Zeros then Poles)"
      "Non-canonical (N + M integrators)"
      "Direct Form-II (Poles then Zeros)"
      "Canonical (N integrators)"
    Modular Forms
      "Cascade Form (Product of Biquads)"
      "Parallel Form (Partial Fractions)"
      "Low Coefficient Sensitivity"
      "Canonical (N integrators)"
    Engineering Tradeoffs
      "Hardware and Memory Cost"
      "Pole Sensitivity"
      "Independent Tuning"
      "Latency and Dynamic Range"
```

## 11.1 Introduction

In earlier chapters, we represented linear time-invariant (LTI) systems abstractly using differential equations, impulse responses $h(t)$, and transfer functions $H(s)$. **System realization** (also called *system synthesis* or *implementation*) is the process of translating an abstract mathematical description—most commonly a rational transfer function $H(s)$—into an explicit **block diagram** (or signal-flow graph) constructed from elementary hardware or software building blocks.

### Why System Realization Matters
A single transfer function $H(s)$ has **infinitely many** mathematically equivalent block-diagram realizations. Although all valid realizations produce the exact same input–output behaviour under ideal arithmetic, they differ dramatically in practical engineering metrics:
1. **Hardware / Memory Cost:** Different structures require different numbers of integrators (energy-storage elements such as capacitors in analog circuits, or state variables in numerical simulations).
2. **Coefficient Sensitivity:** In high-order systems, small tolerances in component values (resistors, capacitors) or finite-precision rounding can shift pole locations drastically in some structures while leaving others nearly unaffected.
3. **Modularity and Tuning:** Some structures allow individual poles or resonant frequencies to be tuned independently without disturbing the rest of the system.
4. **Dynamic Range and Noise:** The ordering and grouping of blocks affect internal signal amplitudes (avoiding op-amp saturation) and noise accumulation.

### Basic Building Blocks for Continuous-Time Systems

Any rational, causal continuous-time LTI system can be realized using just **three** elementary building blocks:

1. **Summer (Adder / Subtractor):**
   Combines two or more signals linearly. Each input branch is labelled with a $+$ or $-$ sign:
   $$y(t) = x_1(t) + x_2(t) - x_3(t) \quad \Longleftrightarrow \quad Y(s) = X_1(s) + X_2(s) - X_3(s)$$

2. **Scalar Multiplier (Gain Block):**
   Multiplies a signal by a real constant $K$ (implemented in analog hardware by an inverting/non-inverting amplifier or resistive attenuator):
   $$y(t) = K\,x(t) \quad \Longleftrightarrow \quad Y(s) = K\,X(s)$$

3. **Integrator ($1/s$ Block):**
   Computes the running integral of its input signal. Assuming zero initial state at $t = -\infty$ (or $t = 0^-$ for causal systems):
   $$y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau \quad \Longleftrightarrow \quad Y(s) = \frac{1}{s} X(s) = s^{-1} X(s)$$

![Figure 11.1](./assets/Figure-11.1.png)
> *Figure 11.1: The three elementary building blocks for continuous-time system realization: (a) Summer/Subtractor, (b) Scalar Multiplier with gain K, and (c) Integrator shown in both time-domain (integral) and s-domain (1/s) notation.*

> **Key Fact — Why Integrators Instead of Differentiators?**
> In principle, a differential equation could be drawn using differentiator blocks ($s$). In practice, **differentiators are strictly avoided** in analog and numerical realizations for three reasons:
> 1. **High-Frequency Noise Amplification:** The frequency response of a differentiator is $H(j\omega) = j\omega$, whose magnitude $|j\omega| = \omega$ grows without bound as $\omega \to \infty$. Any tiny high-frequency thermal noise or step discontinuity is amplified into huge spikes that saturate amplifiers.
> 2. **Noise Smoothing of Integrators:** An integrator has $H(j\omega) = \frac{1}{j\omega}$, whose magnitude $\frac{1}{\omega}$ attenuates high-frequency noise.
> 3. **Physical Hardware:** Op-amp integrators (an op-amp with a feedback capacitor) are stable and easy to build, whereas op-amp differentiators are prone to oscillation and instability.

---

## 11.2 Realization of Continuous-Time Systems

Consider a general causal, continuous-time LTI system described by an $N$-th order linear constant-coefficient differential equation (LCCDE):

$$\frac{d^N y(t)}{dt^N} + a_{N-1}\frac{d^{N-1} y(t)}{dt^{N-1}} + \dots + a_1 \frac{dy(t)}{dt} + a_0 y(t) = b_M \frac{d^M x(t)}{dt^M} + b_{M-1}\frac{d^{M-1} x(t)}{dt^{M-1}} + \dots + b_1 \frac{dx(t)}{dt} + b_0 x(t)$$

where the leading denominator coefficient has been normalized to $a_N = 1$. Taking the Laplace transform of both sides with zero initial conditions gives the **rational transfer function**:

$$H(s) = \frac{Y(s)}{X(s)} = \frac{B(s)}{A(s)} = \frac{b_M s^M + b_{M-1} s^{M-1} + \dots + b_1 s + b_0}{s^N + a_{N-1} s^{N-1} + \dots + a_1 s + a_0}$$

For the system to be **physically realizable** without pure differentiators (i.e., a **proper** rational function), we require:
$$M \le N$$
- If $M < N$, $H(s)$ is **strictly proper**.
- If $M = N$, $H(s)$ is **biproper** (there is a direct feed-through path from input to output).

To express $H(s)$ exclusively in terms of **integrators** ($s^{-1} = 1/s$), we divide both the numerator and denominator by $s^N$ (setting $b_k = 0$ for $M < k \le N$ if $M < N$):

$$H(s) = \frac{b_N + b_{N-1} s^{-1} + b_{N-2} s^{-2} + \dots + b_1 s^{-(N-1)} + b_0 s^{-N}}{1 + a_{N-1} s^{-1} + a_{N-2} s^{-2} + \dots + a_1 s^{-(N-1)} + a_0 s^{-N}}$$

Equivalently, if we write the numerator and denominator directly as polynomials in $s^{-1}$ of degrees $M$ and $N$ (with $\beta_k$ and $\alpha_k$ denoting coefficients of $s^{-k}$):

$$H(s) = \frac{\sum_{k=0}^{M} \beta_k s^{-k}}{1 + \sum_{k=1}^{N} \alpha_k s^{-k}}$$

In the sections below, we derive the four standard realization structures for $H(s)$.

---

### 11.2.1 Realization of Systems in Direct Form-I

**Direct Form-I** is obtained by factoring the transfer function $H(s)$ into two cascaded subsystems—the **all-zero (numerator) section** $H_1(s)$ placed **first**, followed by the **all-pole (denominator) section** $H_2(s)$:

$$H(s) = \frac{Y(s)}{X(s)} = H_1(s)\,H_2(s)$$

where:
$$H_1(s) = B(s) = b_N + b_{N-1}s^{-1} + \dots + b_0 s^{-N}, \qquad H_2(s) = \frac{1}{A(s)} = \frac{1}{1 + a_{N-1}s^{-1} + \dots + a_0 s^{-N}}$$

#### Step-by-Step Algebraic Derivation

1. **Introduce an intermediate signal $W(s)$** between the two sections:
   $$W(s) = H_1(s)\,X(s) \qquad \text{and} \qquad Y(s) = H_2(s)\,W(s)$$

2. **Expand the numerator section $W(s) = H_1(s) X(s)$:**
   $$W(s) = b_N X(s) + b_{N-1} s^{-1} X(s) + b_{N-2} s^{-2} X(s) + \dots + b_0 s^{-N} X(s)$$
   Notice that $s^{-1} X(s)$ is the output of integrating $X(s)$ once, $s^{-2} X(s)$ is the output of integrating $X(s)$ twice, and so on up to $s^{-N} X(s)$ (or $s^{-M} X(s)$ when expressed in minimal negative powers of $s$).

3. **Expand the denominator section $Y(s) = H_2(s) W(s)$:**
   Cross-multiplying $Y(s) = \frac{W(s)}{1 + a_{N-1}s^{-1} + \dots + a_0 s^{-N}}$ yields:
   $$Y(s)\left(1 + a_{N-1}s^{-1} + a_{N-2}s^{-2} + \dots + a_0 s^{-N}\right) = W(s)$$
   Solving for $Y(s)$:
   $$Y(s) = W(s) - a_{N-1} s^{-1} Y(s) - a_{N-2} s^{-2} Y(s) - \dots - a_0 s^{-N} Y(s)$$
   Here, $s^{-1} Y(s), s^{-2} Y(s), \dots, s^{-N} Y(s)$ are obtained by passing the output $Y(s)$ through a **second** chain of $N$ integrators and feeding the scaled signals back with negative signs to the summer that forms $Y(s)$.

4. **Count the integrators:**
   - The input (numerator) branch uses one integrator chain of length $M$ (when $H_1(s)$ has $M$ negative-power terms, or $N$ if $M = N$ and written in $s^{-N}$ form).
   - The output (denominator) branch uses a separate integrator chain of length $N$.
   - Total number of integrators required:
     $$\text{Integrators in Direct Form-I} = N + M \quad (\text{or } 2N \text{ when } M = N)$$

![Figure 11.2](./assets/Figure-11.2.png)
> *Figure 11.2: General Direct Form-I realization of an N-th order continuous-time LTI system. The left-hand feed-forward section implements W(s) = H_1(s)X(s) using M (up to N) integrators, and the right-hand feedback section implements Y(s) = H_2(s)W(s) using N integrators, requiring N + M integrators in total.*

> **Key Fact — Non-Canonical Nature of Direct Form-I:**
> Because an $N$-th order differential equation only has $N$ independent initial conditions (and therefore requires at most $N$ state variables / integrators), Direct Form-I is **non-canonical**—it uses $N + M$ integrators instead of the theoretical minimum of $N$. However, it has a straightforward correspondence with the original difference/differential coefficients and can be useful when $W(s)$ needs to be explicitly observed.

---

### 11.2.2 Realization of Systems in Direct Form-II

**Direct Form-II** (also called the **Canonical Direct Form**) exploits the **commutativity of cascaded LTI systems**: since $H_1(s)$ and $H_2(s)$ are both LTI, reversing their order does not change the overall transfer function:

$$H(s) = H_2(s)\,H_1(s) = \left(\frac{1}{A(s)}\right) B(s)$$

We now place the **all-pole (denominator) section** $H_2(s)$ **first**, followed by the **all-zero (numerator) section** $H_1(s)$.

#### Step-by-Step Algebraic Derivation

1. **Introduce a new intermediate signal $W(s)$** (different from the $W(s)$ in Direct Form-I):
   $$W(s) = H_2(s)\,X(s) = \frac{1}{A(s)} X(s) \qquad \text{and} \qquad Y(s) = H_1(s)\,W(s) = B(s)\,W(s)$$

2. **Expand the all-pole section $W(s) = \frac{X(s)}{A(s)}$:**
   $$W(s)\left(1 + a_{N-1}s^{-1} + a_{N-2}s^{-2} + \dots + a_0 s^{-N}\right) = X(s)$$
   Solving for $W(s)$:
   $$W(s) = X(s) - a_{N-1} s^{-1} W(s) - a_{N-2} s^{-2} W(s) - \dots - a_0 s^{-N} W(s)$$

3. **Expand the all-zero section $Y(s) = B(s) W(s)$:**
   $$Y(s) = b_N W(s) + b_{N-1} s^{-1} W(s) + b_{N-2} s^{-2} W(s) + \dots + b_0 s^{-N} W(s)$$

4. **Crucial Observation — Merging the Integrator Chains:**
   Look at the signals needed by both equations:
   - The feedback equation for $W(s)$ requires $s^{-1}W(s), s^{-2}W(s), \dots, s^{-N}W(s)$.
   - The feed-forward equation for $Y(s)$ requires $W(s), s^{-1}W(s), s^{-2}W(s), \dots, s^{-N}W(s)$ (up to $s^{-M}W(s)$ or $s^{-N}W(s)$).

   Because **both** equations operate on the **exact same signal $W(s)$**, the two integrator chains are redundant and **collapse into a single shared chain**!
   - Total number of integrators required:
     $$\text{Integrators in Direct Form-II} = \max(N, M) = N \quad (\text{for any causal proper system } M \le N)$$

```mermaid
flowchart LR
    DF1["Direct Form-I: H1(s) then H2(s)"] -->|"Two separate chains (N + M integrators)"| Commute["Commute LTI Blocks: H2(s) then H1(s)"]
    Commute -->|"Same intermediate signal W(s)"| Merge["Merge Redundant Integrator Chains"]
    Merge --> DF2["Direct Form-II: Canonical (N integrators)"]
```

![Figure 11.3](./assets/Figure-11.3.png)
> *Figure 11.3: General Direct Form-II (canonical) realization of an N-th order continuous-time LTI system. A single shared chain of N integrators generates W(s), s^-1 W(s), ..., s^-N W(s); the left-hand feedback paths implement the poles (coefficients -a_k) and the right-hand feed-forward paths implement the zeros (coefficients b_k).*

> **Key Fact — Why Direct Form-II is Called "Canonical":**
> A realization is **canonical** if it uses the absolute minimum number of integrators (state variables) required to realize an $N$-th order transfer function, which is $N$. Direct Form-II achieves this minimum ($\max(N, M) = N$ for $M \le N$), cutting the integrator count in half compared to Direct Form-I when $M = N$.

#### Practical Limitation of Direct Forms (I and II)
Despite its minimal integrator count, Direct Form-II (and Direct Form-I) suffers from **high coefficient sensitivity** for high-order systems ($N \ge 3$):
- The polynomial roots (poles and zeros) are nonlinear, tightly coupled functions of the coefficients $a_k$ and $b_k$.
- A tiny perturbation in a single coefficient $a_k$ shifts **all** $N$ poles simultaneously, which can easily push a pole into the right-half $s$-plane and destabilize a high-order filter.
- This motivates decomposing high-order systems into **Cascade** and **Parallel** forms.

---

### 11.2.3 Realization of Systems in Cascade Form

In the **Cascade Form**, the $N$-th order transfer function $H(s)$ is factored into a **product** of lower-order transfer functions—specifically **first-order** and **second-order** (biquadratic) sections—connected in series:

$$H(s) = K \prod_{k=1}^{L} H_k(s) = K \cdot H_1(s) \cdot H_2(s) \cdots H_L(s)$$

where $K$ is an overall scalar gain, and each $H_k(s)$ has **real coefficients**:
- **First-order section** (for a real pole and/or real zero):
  $$H_k(s) = \frac{1 + \beta_{1k} s^{-1}}{1 + \alpha_{1k} s^{-1}} \quad \text{or} \quad \frac{s + z_k}{s + p_k}$$
- **Second-order (biquad) section** (for a complex-conjugate pole pair and/or zero pair, or two real poles/zeros):
  $$H_k(s) = \frac{1 + \beta_{1k} s^{-1} + \beta_{2k} s^{-2}}{1 + \alpha_{1k} s^{-1} + \alpha_{2k} s^{-2}} \quad \text{or} \quad \frac{s^2 + \beta_{1k} s + \beta_{2k}}{s^2 + \alpha_{1k} s + \alpha_{2k}}$$

#### Step-by-Step Construction Procedure
1. **Factor the numerator $B(s)$ and denominator $A(s)$** over the complex numbers to find all zeros and poles, pulling out the leading gain $K$.
2. **Group complex-conjugate pairs together:** Any complex-conjugate pole pair $s = -\sigma \pm j\omega_d$ is multiplied out into a real quadratic factor $(s + \sigma - j\omega_d)(s + \sigma + j\omega_d) = s^2 + 2\sigma s + (\sigma^2 + \omega_d^2)$ so that **all hardware multipliers remain purely real**.
3. **Pair zeros with poles** to form $L$ causal, proper first-order or second-order sections $H_k(s)$.
4. **Realize each section $H_k(s)$ in Direct Form-II** (using 1 integrator per first-order section and 2 integrators per second-order section) and connect the sections in series.
5. **Total integrators:** Because the sum of the orders of the sections equals $N$, the Cascade Form is also **canonical**, requiring **$N$ integrators**.

![Figure 11.4](./assets/Figure-11.4.png)
> *Figure 11.4: General Cascade Form realization of H(s) = K H_1(s) H_2(s) ... H_L(s). Each first- or second-order section H_k(s) is realized in Direct Form-II, and the sections are connected in series.*

#### Engineering Advantages of Cascade Form
- **Low Coefficient Sensitivity:** Each section $H_k(s)$ controls only 1 or 2 poles and zeros. Perturbing a coefficient inside $H_k(s)$ affects only that local section's poles/zeros, leaving all other poles untouched.
- **Independent Tuning:** Each biquad stage can be tuned (e.g., center frequency $\omega_0$ and quality factor $Q$) independently.
- **Note on Pole–Zero Pairing and Ordering:** While mathematically $H_1(s)H_2(s) = H_2(s)H_1(s)$, in physical analog/digital circuits, pairing nearby poles and zeros together and ordering sections carefully maximizes dynamic range and prevents internal overflow or noise amplification.

---

### 11.2.4 Realization of Systems in Parallel Form

In the **Parallel Form**, the transfer function $H(s)$ is decomposed into a **sum** of first-order and second-order sections (plus a constant feed-through term $C$ if $M = N$) using **Partial Fraction Expansion (PFE)**:

$$H(s) = C + \sum_{k=1}^{L} H_k(s) = C + H_1(s) + H_2(s) + \dots + H_L(s)$$

#### Step-by-Step Construction Procedure
1. **Check if $M = N$ (biproper):** If the degree of $B(s)$ equals the degree of $A(s)$, perform **polynomial long division** first to extract the constant $C$:
   $$H(s) = C + \frac{\tilde{B}(s)}{A(s)}, \qquad \deg(\tilde{B}) < \deg(A)$$
   (If $M < N$, then $C = 0$.)
2. **Perform Partial Fraction Expansion** on the strictly proper part $\frac{\tilde{B}(s)}{A(s)}$:
   - **Distinct real poles** $s = -p_k$: give first-order terms
     $$H_k(s) = \frac{R_k}{s + p_k} = \frac{R_k s^{-1}}{1 + p_k s^{-1}}$$
   - **Complex-conjugate pole pairs** $s = -\sigma \pm j\omega_d$: combine the two conjugate terms into a single **real second-order section**:
     $$\frac{R_k}{s + \sigma - j\omega_d} + \frac{R_k^*}{s + \sigma + j\omega_d} = \frac{\gamma_{1k} s + \gamma_{0k}}{s^2 + 2\sigma s + (\sigma^2 + \omega_d^2)}$$
   - **Repeated real poles** of multiplicity $r$, $(s + p)^r$: yield terms $\frac{R_1}{s+p} + \frac{R_2}{(s+p)^2} + \dots + \frac{R_r}{(s+p)^r}$, which can be realized either as a cascaded chain of $\frac{1}{s+p}$ blocks or grouped into a higher-order section.
3. **Realize each $H_k(s)$ in Direct Form-II**, drive all parallel branches (and the constant branch $C$, if present) with the same input $X(s)$, and **sum their outputs** at a single output summer to form $Y(s)$.
4. **Total integrators:** For distinct poles (real or complex-conjugate), the sum of section orders equals $N$, so the Parallel Form is **canonical**, requiring **$N$ integrators**.

![Figure 11.5](./assets/Figure-11.5.png)
> *Figure 11.5: General Parallel Form realization of H(s) = C + H_1(s) + H_2(s) + ... + H_L(s). All branches receive the common input X(s) and their outputs are combined by a single output summer to produce Y(s).*

#### Engineering Advantages of Parallel Form
- **Minimum Latency / Maximum Speed:** All sections process $X(s)$ simultaneously rather than waiting for signals to propagate through a series chain.
- **No Error Propagation:** Noise or quantization error generated in one branch $H_k(s)$ does not pass through subsequent sections.
- **Independent Pole Control:** Each branch independently sets one real pole or one complex-conjugate pole pair. (However, zeros are determined globally by the sum of all branches, making zero locations harder to tune individually than in Cascade Form.)

---

### Comparison of Continuous-Time Realization Structures

For an $N$-th order causal proper system ($M \le N$, assuming distinct poles for Parallel Form):

| Property | Direct Form-I | Direct Form-II | Cascade Form | Parallel Form |
|---|---|---|---|---|
| **Mathematical Form** | $H(s) = B(s) \cdot \frac{1}{A(s)}$ | $H(s) = \frac{1}{A(s)} \cdot B(s)$ | $H(s) = K \prod_{k=1}^{L} H_k(s)$ | $H(s) = C + \sum_{k=1}^{L} H_k(s)$ |
| **Number of Integrators** | $N + M$ (or $2N$ if $M=N$) | $\max(N, M) = N$ | $N$ | $N$ |
| **Canonical?** | No | **Yes** | **Yes** | **Yes** |
| **Coefficient Sensitivity** | High (for $N \ge 3$) | High (for $N \ge 3$) | **Low** | **Low** |
| **Modularity / Tuning** | Low (coupled polynomials) | Low (coupled polynomials) | **High** (independent pole–zero sections) | **High** (independent pole sections) |
| **Signal Latency** | 2 stages in series | 1 shared stage | $L$ stages in series | **1 stage** (all branches in parallel) |

```mermaid
flowchart TD
    Start["Start: Proper Rational H(s) of Order N"] --> Q1{"Low Order (N <= 2)?"}
    Q1 -->|"Yes"| Q2{"Minimize Integrators?"}
    Q2 -->|"Yes"| DF2["Direct Form-II (Canonical, N Integrators)"]
    Q2 -->|"No, Need W(s) = B(s)X(s)"| DF1["Direct Form-I (Non-Canonical, N + M Integrators)"]
    Q1 -->|"No (N >= 3): Avoid High Pole Sensitivity"| Q3{"Need Minimum Latency / Parallelism?"}
    Q3 -->|"Yes"| Par["Parallel Form (Sum via Partial Fractions, N Integrators)"]
    Q3 -->|"No, Need Independent Pole-Zero Tuning"| Cas["Cascade Form (Product of 1st/2nd-Order Biquads, N Integrators)"]
```

---

[[EC-Concepts|← Syllabus]] | [[10-Z-Transforms|← Previous]] | [[12-Discrete-Time-Fourier-Transform|Next →]] | [[CHEATSHEET|Cheat Sheet]]
