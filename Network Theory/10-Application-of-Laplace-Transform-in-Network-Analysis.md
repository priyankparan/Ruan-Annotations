---
subject: "Network Theory"
topic: 10
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[09-Transient-Analysis|← Previous]] | [[11-Network-Functions|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 10. Application of Laplace Transform in Network Analysis

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Laplace Transform in Network Analysis))
    Laplace Transform Fundamentals
      Unilateral Definition and ROC
      Standard Transform Pairs
      Linearity Shifting Scaling
      Time Differentiation and Integration
      Initial and Final Value Theorems
      Periodic and Singularity Transforms
      Convolution Theorem
    Inverse Laplace Transform
      Partial Fraction Expansion
      Simple Repeated and Complex Poles
      Heaviside Cover-Up Method
    s-Domain Circuit Elements
      Transformed R L C Elements
      Initial-Condition Series and Parallel Sources
      s-Domain Thevenin and Norton Equivalents
      Generalized Impedance Zs and Admittance Ys
    s-Domain Circuit Analysis
      Transient RLC Analysis
      s-Domain Mesh and Nodal Analysis
      Dependent Sources and Initial Storage
      Waveform Synthesis and Periodic Inputs
    Switching Coupled and Transform Relations
      Multiple Switching in s-Domain
      Mutually Coupled Coils and Ideal Transformer
      Laplace vs Fourier Transform

```

## 10.1 Laplace Transform Fundamentals

Developed by Pierre-Simon Laplace and operationalized for electric circuits by Oliver Heaviside, the **Laplace transform** maps integro-differential equations in the time domain ($t$) into algebraic rational equations in the complex frequency domain ($s = \sigma + j\omega$). Crucially, the unilateral Laplace transform **automatically embeds initial conditions** ($i_L(0^-)$ and $v_C(0^-)$) directly into the algebraic equations, solving simultaneously for both the natural transient response and the forced steady-state response in a single unified procedure.

### 10.1.1 Definition and region of convergence

For a causal function $f(t)$ ($f(t) = 0$ for $t < 0$), the **one-sided (unilateral) Laplace transform** $F(s) = \mathcal{L}\{f(t)\}$ is defined as:

$$
F(s) = \int_{0^-}^{\infty} f(t)\, e^{-s t}\, dt, \qquad s = \sigma + j\omega
$$

where the lower limit $0^-$ ensures that impulses and discontinuities occurring right at $t = 0$ are captured completely.

* **Region of Convergence (ROC):** The set of complex values $s = \sigma + j\omega$ (specifically $\operatorname{Re}\{s\} = \sigma > \sigma_0$, a right-half-plane boundary) for which the improper integral converges absolutely ($\int_{0^-}^{\infty} \vert{}f(t)\vert{} e^{-\sigma t}\, dt < \infty$).

* **Inverse Laplace Transform (Bromwich Integral):** Recovers $f(t)$ for $t > 0$ along a vertical contour $\sigma > \sigma_0$:
  

  $$
  f(t) = \mathcal{L}^{-1}\{F(s)\} = \frac{1}{2\pi j}\int_{\sigma - j\infty}^{\sigma + j\infty} F(s)\, e^{s t}\, ds
  $$


![Figure 10.5](./assets/Figure-10.5.png)
> *Figure 10.5: Region of Convergence (ROC) half-planes and vertical strips in the complex $s$-plane for right-sided (causal), left-sided (anti-causal), and two-sided signals.*

### 10.1.2 Laplace transforms of common functions

| Time-Domain Function $f(t)$ ($t \ge 0^-$) | Laplace Transform $F(s) = \mathcal{L}\{f(t)\}$ | Region of Convergence (ROC) | 
| ----- | ----- | ----- | 
| **Unit Impulse** $\delta(t)$ | $1$ | All $s$ | 
| **Unit Step** $u(t)$ | $\dfrac{1}{s}$ | $\operatorname{Re}\{s\} > 0$ | 
| **Unit Ramp** $t\, u(t)$ | $\dfrac{1}{s^2}$ | $\operatorname{Re}\{s\} > 0$ | 
| **Power Function** $t^n u(t)$ **(**$n = 1, 2, \dots$**)** | $\dfrac{n!}{s^{n+1}}$ | $\operatorname{Re}\{s\} > 0$ | 
| **Decaying Exponential** $e^{-at} u(t)$ | $\dfrac{1}{s + a}$ | $\operatorname{Re}\{s\} > -\operatorname{Re}\{a\}$ | 
| **Time-Weighted Exponential** $t\, e^{-at} u(t)$ | $\dfrac{1}{(s + a)^2}$ | $\operatorname{Re}\{s\} > -\operatorname{Re}\{a\}$ | 
| **General Exponential Power** $\dfrac{t^{n-1}}{(n-1)!} e^{-at} u(t)$ | $\dfrac{1}{(s + a)^n}$ | $\operatorname{Re}\{s\} > -\operatorname{Re}\{a\}$ | 
| **Sine Wave** $\sin(\omega t)\, u(t)$ | $\dfrac{\omega}{s^2 + \omega^2}$ | $\operatorname{Re}\{s\} > 0$ | 
| **Cosine Wave** $\cos(\omega t)\, u(t)$ | $\dfrac{s}{s^2 + \omega^2}$ | $\operatorname{Re}\{s\} > 0$ | 
| **Damped Sine** $e^{-at}\sin(\omega t)\, u(t)$ | $\dfrac{\omega}{(s + a)^2 + \omega^2}$ | $\operatorname{Re}\{s\} > -\operatorname{Re}\{a\}$ | 
| **Damped Cosine** $e^{-at}\cos(\omega t)\, u(t)$ | $\dfrac{s + a}{(s + a)^2 + \omega^2}$ | $\operatorname{Re}\{s\} > -\operatorname{Re}\{a\}$ | 

### 10.1.3 Properties: linearity, shifting, scaling

1. **Linearity:** $\mathcal{L}\{a_1 f_1(t) + a_2 f_2(t)\} = a_1 F_1(s) + a_2 F_2(s)$

2. **Time Shifting (Delay by** $t_0 > 0$**):**
   

   $$
   \mathcal{L}\{f(t - t_0)\, u(t - t_0)\} = e^{-s t_0} F(s)
   $$

3. **Frequency Shifting (**$s$**-Domain Translation):**
   

   $$
   \mathcal{L}\{e^{-a t} f(t)\} = F(s + a)
   $$

4. **Time Scaling (**$a > 0$**):**
   

   $$
   \mathcal{L}\{f(a t)\} = \frac{1}{a} F\left(\frac{s}{a}\right)
   $$

### 10.1.4 Differentiation and integration in the s-domain

* **Time Differentiation Theorem:** Integrating $\int_{0^-}^{\infty} \frac{df}{dt} e^{-st}\, dt$ by parts yields:
  

  $$
  \mathcal{L}\left\{\frac{df(t)}{dt}\right\} = s F(s) - f(0^-)
  $$

  
  Applying recursively for the second derivative:
  

  $$
  \mathcal{L}\left\{\frac{d^2 f(t)}{dt^2}\right\} = s^2 F(s) - s f(0^-) - f'(0^-)
  $$

* **Time Integration Theorem:**
  

  $$
  \mathcal{L}\left\{\int_{0^-}^{t} f(\tau)\, d\tau\right\} = \frac{F(s)}{s}
  $$

* **Frequency Differentiation & Integration:**
  

  $$
  \mathcal{L}\{t\, f(t)\} = -\frac{dF(s)}{ds}, \qquad \mathcal{L}\left\{\frac{f(t)}{t}\right\} = \int_{s}^{\infty} F(\sigma)\, d\sigma
  $$

### 10.1.5 Initial value and final value theorems

These two asymptotic theorems extract $f(0^+)$ and $f(\infty)$ directly from $F(s)$ **without performing an inverse Laplace transform**:

1. **Initial Value Theorem (IVT):** Valid for any $f(t)$ containing no impulses or higher-order singularities at $t = 0$ (i.e., $F(s)$ is strictly proper, $\deg(\text{num}) < \deg(\text{den})$):
   

   $$
   f(0^+) = \lim_{t \to 0^+} f(t) = \lim_{s \to \infty} s F(s)
   $$

2. **Final Value Theorem (FVT):** Valid **if and only if** all poles of $s F(s)$ lie strictly inside the **open left-half** $s$**-plane** ($\operatorname{Re}\{p_k\} < 0$, meaning $f(t)$ settles to a finite constant steady-state value):
   

   $$
   f(\infty) = \lim_{t \to \infty} f(t) = \lim_{s \to 0} s F(s)
   $$

> [!warning] Common Pitfall
> **Never apply the Final Value Theorem to unstable or purely oscillatory functions!** For example, if $f(t) = \sin(\omega t) u(t)$, then $s F(s) = \frac{s\omega}{s^2 + \omega^2}$ has imaginary-axis poles at $s = \pm j\omega$. Blindly plugging $s \to 0$ gives $0$, whereas $\lim_{t \to \infty}\sin(\omega t)$ does not exist! Always check pole locations of $s F(s)$ first.

### 10.1.6 Laplace transform of periodic functions

If $f(t)$ is a causal periodic function for $t \ge 0$ with fundamental period $T$ ($f(t + T) = f(t)$) and $F_1(s) = \int_0^T f(t) e^{-st}\, dt$ is the Laplace transform of its **first cycle alone**, summing the geometric series $1 + e^{-sT} + e^{-2sT} + \dots = \frac{1}{1 - e^{-sT}}$ yields:

$$
F(s) = \frac{F_1(s)}{1 - e^{-sT}} = \frac{1}{1 - e^{-sT}}\int_{0}^{T} f(t)\, e^{-s t}\, dt
$$


![Figure 10.7](./assets/Figure-10.7.png)
> *Figure 10.7: Periodic waveform $f(t) = f(t + T)$ decomposed into its first-period window $f_1(t)$ and time-shifted replicas for deriving $\\mathcal{L}\\{f(t)\\} = F_1(s)/(1 - e^{-sT})$.*

### 10.1.7 Transforms of singularity functions

* **Unit Impulse:** $\mathcal{L}\{\delta(t)\} = 1$, $\quad \mathcal{L}\{\delta(t - t_0)\} = e^{-s t_0}$ ($t_0 \ge 0$).

* **Unit Doublet:** $\mathcal{L}\{\delta'(t)\} = s$.

* **Unit Step & Ramp:** $\mathcal{L}\{u(t)\} = \frac{1}{s}$, $\quad \mathcal{L}\{u(t - t_0)\} = \frac{e^{-s t_0}}{s}$, $\quad \mathcal{L}\{r(t)\} = \frac{1}{s^2}$.

### 10.1.8 Convolution theorem

Time-domain convolution of two causal functions $f_1(t)$ and $f_2(t)$ maps directly to **algebraic multiplication** in the $s$-domain (and vice versa):

$$
\mathcal{L}\{f_1(t) * f_2(t)\} = \mathcal{L}\left\{\int_{0}^{t} f_1(\tau)\, f_2(t - \tau)\, d\tau\right\} = F_1(s)\, F_2(s)
$$

## 10.2 Inverse Laplace Transform

In lumped linear circuit analysis, $F(s)$ is always a ratio of two real polynomials $F(s) = \frac{N(s)}{D(s)}$. If $F(s)$ is improper ($\deg N \ge \deg D$), perform polynomial long division first to separate out impulsive/polynomial terms ($k_0 + k_1 s + \dots$) plus a strictly proper rational remainder $\frac{N_1(s)}{D(s)}$ ($\deg N_1 < \deg D$).

### 10.2.1 Partial fraction expansion

Factor the denominator polynomial $D(s)$ into linear and irreducible quadratic factors to decompose $\frac{N_1(s)}{D(s)}$ into a sum of elementary table entries.

### 10.2.2 Simple, repeated, and complex poles

1. **Distinct Real Poles (**$s = -p_1, -p_2, \dots, -p_n$**):**
   

   $$
   F(s) = \frac{K_1}{s + p_1} + \frac{K_2}{s + p_2} + \dots + \frac{K_n}{s + p_n} \quad \Longleftrightarrow \quad f(t) = \left(K_1 e^{-p_1 t} + K_2 e^{-p_2 t} + \dots + K_n e^{-p_n t}\right) u(t)
   $$

   
   where each residue $K_i$ is found by **Heaviside's cover-up rule**:
   

   $$
   K_i = \Big[(s + p_i)\, F(s)\Big]_{s = -p_i}
   $$

2. **Repeated Poles of Multiplicity** $r$ **at** $s = -p$**:**
   

   $$
   F(s) = \frac{C_1}{s + p} + \frac{C_2}{(s + p)^2} + \dots + \frac{C_r}{(s + p)^r} + \dots
   $$

   
   where the coefficients are extracted via differentiation:
   

   $$
   C_{r - k} = \frac{1}{k!} \left[\frac{d^k}{ds^k}\Big((s + p)^r F(s)\Big)\right]_{s = -p}, \qquad k = 0, 1, \dots, r - 1
   $$

   
   and invert term-by-term via $\mathcal{L}^{-1}\left\{\frac{1}{(s + p)^m}\right\} = \frac{t^{m-1}}{(m-1)!} e^{-p t} u(t)$.

3. **Complex-Conjugate Pole Pair (**$s = -\alpha \pm j\omega_d$**):**
   Complete the square in the quadratic denominator $(s + \alpha)^2 + \omega_d^2$ and split the numerator into cosine and sine terms:
   

   $$
   \frac{A(s + \alpha) + B\omega_d}{(s + \alpha)^2 + \omega_d^2} \quad \Longleftrightarrow \quad e^{-\alpha t}\big[A\cos(\omega_d t) + B\sin(\omega_d t)\big] u(t)
   $$

   
   *(Alternatively, using complex residue* $K = \vert{}K\vert{}\angle\theta = \big[(s + \alpha - j\omega_d)F(s)\big]_{s = -\alpha + j\omega_d}$*, the pair inverts directly to* $2\vert{}K\vert{} e^{-\alpha t}\cos(\omega_d t + \theta) u(t)$*.)*

### 10.2.3 Heaviside expansion

For a strictly proper rational function $F(s) = \frac{N(s)}{D(s)}$ having $n$ **distinct** poles $s_1, s_2, \dots, s_n$ ($D'(s_k) \ne 0$), Heaviside's general expansion theorem gives $f(t)$ immediately without factoring $D(s)$ explicitly:

$$
f(t) = \mathcal{L}^{-1}\left\{\frac{N(s)}{D(s)}\right\} = \sum_{k=1}^{n} \frac{N(s_k)}{D'(s_k)}\, e^{s_k t}\, u(t)
$$

### 10.2.4 Inverse transform using tables

Combine partial-fraction residues, frequency shifting $F(s + a) \leftrightarrow e^{-at}f(t)$, and time shifting $e^{-st_0}F(s) \leftrightarrow f(t - t_0)u(t - t_0)$ with the standard transform table in Section 10.1.2.

## 10.3 s-Domain Circuit Elements

Taking the unilateral Laplace transform of each passive element's time-domain $v\text{-}i$ law replaces differential and integral operators with algebraic $s$-domain impedances and **independent initial-condition sources**.

### 10.3.1 Transformed resistor, inductor, and capacitor

1. **Resistor (**$R$**):** $v_R(t) = R\, i_R(t) \iff V_R(s) = R\, I_R(s)$ (no initial condition).

2. **Inductor (**$L$**) with Initial Current** $i_L(0^-)$**:**

   * Taking $\mathcal{L}\left\{v_L(t) = L\frac{di_L}{dt}\right\}$:
     

     $$
     V_L(s) = s L\, I_L(s) - L\, i_L(0^-)
     $$

     
     *(Series model: impedance* $sL$ *in series with a voltage source* $L i_L(0^-)$ *aiding* $I_L(s)$*, i.e., `−` to `+` in the direction of current.)*

   * Solving for $I_L(s)$:
     

     $$
     I_L(s) = \frac{1}{sL} V_L(s) + \frac{i_L(0^-)}{s}
     $$

     
     *(Parallel model: admittance* $\frac{1}{sL}$ *in parallel with a current source* $\frac{i_L(0^-)}{s}$ *in the direction of* $I_L(s)$*.)*

3. **Capacitor (**$C$**) with Initial Voltage** $v_C(0^-)$**:**

   * Taking $\mathcal{L}\left\{i_C(t) = C\frac{dv_C}{dt}\right\}$:
     

     $$
     I_C(s) = s C\, V_C(s) - C\, v_C(0^-)
     $$

     
     *(Parallel model: admittance* $sC$ *in parallel with a current source* $C v_C(0^-)$ *directed from `-` to `+` terminal.)*

   * Solving for $V_C(s)$:
     

     $$
     V_C(s) = \frac{1}{sC} I_C(s) + \frac{v_C(0^-)}{s}
     $$

     
     *(Series model: impedance* $\frac{1}{sC}$ *in series with a voltage source* $\frac{v_C(0^-)}{s}$ *matching the polarity of* $v_C(0^-)$*.)*

### 10.3.2 Initial-condition sources

| Element & Initial Condition | $s$-Domain Series (Thévenin) Equivalent | $s$-Domain Parallel (Norton) Equivalent | 
| ----- | ----- | ----- | 
| **Resistor (**$R$**)** | Impedance $R$ | Admittance $G = 1/R$ | 
| **Inductor (**$L, i_L(0^-)$**)** | Impedance $sL$ in series with voltage source $L i_L(0^-)$ (`-` to `+` along $I_L$) | Admittance $\dfrac{1}{sL}$ in parallel with current source $\dfrac{i_L(0^-)}{s}$ | 
| **Capacitor (**$C, v_C(0^-)$**)** | Impedance $\dfrac{1}{sC}$ in series with voltage source $\dfrac{v_C(0^-)}{s}$ (`+` to `-` matching $v_C$) | Admittance $sC$ in parallel with current source $C v_C(0^-)$ | 

![Figure 10.1](./assets/Figure-10.1.png)
> *Figure 10.1: Time-domain elements and their exact* $s$*-domain series (Thévenin) and parallel (Norton) equivalent circuits incorporating initial inductor current* $i_L(0^-)$ *and initial capacitor voltage* $v_C(0^-)$*.*

### 10.3.3 Thevenin and Norton equivalents in the s-domain

Any linear two-terminal $R\text{-}L\text{-}C$ network with independent sources, dependent sources, and initial stored energies transforms into an $s$-domain Thévenin equivalent $\big(V_{\text{Th}}(s), Z_{\text{Th}}(s)\big)$ or $s$-domain Norton equivalent $\big(I_N(s), Y_N(s)\big)$ where $V_{\text{Th}}(s) = I_N(s) Z_{\text{Th}}(s)$ and $Z_{\text{Th}}(s)$ is the driving-point impedance with all independent external sources *and* all initial-condition sources set to zero.


![Figure 10.3](./assets/Figure-10.3.png)
> *Figure 10.3: Transformed $s$-domain Thévenin ($V_{th}(s), Z_{th}(s)$) and Norton ($I_N(s), Y_N(s)$) equivalent circuits incorporating initial-condition sources.*

### 10.3.4 Impedance and admittance in the s-domain

For relaxed elements (zero initial conditions):

$$
Z_R(s) = R, \qquad Z_L(s) = sL, \qquad Z_C(s) = \frac{1}{sC}, \qquad Y_R(s) = G, \qquad Y_L(s) = \frac{1}{sL}, \qquad Y_C(s) = sC
$$

## 10.4 Analysis of Circuits Using Laplace Transform

### 10.4.1 Transient analysis of R-L, R-C, and R-L-C circuits

1. **Determine Pre-Switch Initial Conditions (**$t = 0^-$**):** Solve the pre-switch circuit for $i_L(0^-)$ and $v_C(0^-)$.

2. **Draw the** $s$**-Domain Equivalent Circuit:** Replace every source $x(t)$ with $X(s)$ and every $R, L, C$ with its $s$-domain impedance and initial-condition source.

3. **Solve Algebraically in the** $s$**-Domain:** Apply voltage/current division, mesh, nodal, or Thévenin/Norton methods to express the desired output $Y(s)$ as a rational function of $s$.

4. **Invert to Time Domain:** Use partial fraction expansion and transform tables to obtain $y(t)$ for $t \ge 0^+$.

### 10.4.2 Mesh and nodal analysis in the s-domain

* $s$**-Domain Mesh Analysis:** Choose the **series** initial-condition equivalents for $L$ and $C$ (voltage sources $L i_L(0^-)$ and $v_C(0^-)/s$) so every branch is a voltage-source-impedance combination, and write $\mathbf{Z}_{\text{mesh}}(s)\,\mathbf{I}(s) = \mathbf{V}_s(s)$.

* $s$**-Domain Nodal Analysis:** Choose the **parallel** initial-condition equivalents for $L$ and $C$ (current sources $i_L(0^-)/s$ and $C v_C(0^-)$) so every branch is a current-source-admittance combination, and write $\mathbf{Y}_{\text{node}}(s)\,\mathbf{V}(s) = \mathbf{I}_s(s)$.

### 10.4.3 Circuits with dependent sources

Transform dependent sources directly by replacing time variables with $s$-domain variables ($v_x(t) \leftrightarrow V_x(s)$, $i_x(t) \leftrightarrow I_x(s)$) and solve the algebraic system simultaneously.

### 10.4.4 Circuits with initial energy storage

By linearity, any $s$-domain response decomposes cleanly into two physical parts:

$$
Y(s) = \underbrace{Y_{\text{ZIR}}(s)}_{\text{Zero-Input Response (due solely to } i_L(0^-), v_C(0^-)\text{)}} + \underbrace{Y_{\text{ZSR}}(s)}_{\text{Zero-State Response (due solely to external sources } X(s)\text{)}}
$$

### 10.4.5 Response to step, ramp, impulse, and sinusoidal inputs

For a relaxed network with transfer function $H(s) = Y_{\text{ZSR}}(s) / X(s)$:

* **Impulse Input (**$X(s) = 1$**):** $Y(s) = H(s) \implies y(t) = h(t)$.

* **Step Input (**$X(s) = 1/s$**):** $Y(s) = \frac{H(s)}{s}$.

* **Ramp Input (**$X(s) = 1/s^2$**):** $Y(s) = \frac{H(s)}{s^2}$.

* **Sinusoidal Input (**$x(t) = A\sin(\omega t)u(t) \implies X(s) = \frac{A\omega}{s^2 + \omega^2}$**):** Partial fraction expansion separates the transient poles of $H(s)$ from the steady-state sinusoidal poles at $s = \pm j\omega$.

### 10.4.6 Waveform synthesis and periodic inputs

Express piecewise inputs as sums of shifted steps/ramps (e.g., $x(t) = \sum A_k u(t - t_k) + \sum m_k r(t - t_k)$), transform each term using $e^{-s t_k}$, multiply by $H(s)$, and invert term-by-term using $\mathcal{L}^{-1}\{e^{-s t_k} G(s)\} = g(t - t_k) u(t - t_k)$.

![Figure 10.2](./assets/Figure-10.2.png)
> *Figure 10.2: Complete* $s$*-domain network analysis workflow converting a switched time-domain* $R\text{-}L\text{-}C$ *circuit with initial stored energy into an algebraic* $s$*-domain circuit, solving via nodal/mesh equations, and inverting back to* $y(t)$*.*

## 10.5 Circuits with Switching and Coupled Elements

### 10.5.1 Multiple switching in the s-domain

* **Single Switching at** $t = t_0 > 0$**:** Either shift the time origin to $t' = t - t_0$ (using $i_L(t_0^-)$ and $v_C(t_0^-)$ as initial conditions at $t' = 0$), OR model a switch closing at $t = t_0$ as a step-modulated source/branch and apply the time-shifting property $e^{-s t_0}$.

* **Sequential Switching at** $t = 0$ **and** $t = t_1$**:** Solve Interval 1 ($0 \le t < t_1$) in the $s$-domain, evaluate $i_L(t_1^-)$ and $v_C(t_1^-)$ at $t = t_1$, and re-initialize a fresh $s$-domain equivalent circuit at shifted time $t' = t - t_1$ for Interval 2 ($t \ge t_1$).


![Figure 10.6](./assets/Figure-10.6.png)
> *Figure 10.6: Multi-stage switching in the $s$-domain using delayed step excitations $u(t - T)$ and time-shift factors $e^{-sT}$.*

### 10.5.2 Mutually coupled circuits in the s-domain

Taking the Laplace transform of the coupled-inductor equations $v_1 = L_1\frac{di_1}{dt} \pm M\frac{di_2}{dt}$ and $v_2 = \pm M\frac{di_1}{dt} + L_2\frac{di_2}{dt}$ incorporates both initial currents $i_1(0^-)$ and $i_2(0^-)$:

$$
V_1(s) = s L_1 I_1(s) \pm s M I_2(s) - \big[L_1 i_1(0^-) \pm M i_2(0^-)\big]
$$

$$
V_2(s) = \pm s M I_1(s) + s L_2 I_2(s) - \big[\pm M i_1(0^-) + L_2 i_2(0^-)\big]
$$

For relaxed coupled coils sharing a common node, the conductively coupled T-equivalent ($L_a = L_1 \mp M,\ L_b = L_2 \mp M,\ L_c = \pm M$) transforms directly into $s$-domain impedances $sL_a, sL_b, sL_c$.


![Figure 10.4](./assets/Figure-10.4.png)
> *Figure 10.4: $s$-domain equivalent circuit of mutually coupled coils ($sL_1, sL_2, sM$) including initial-current sources and coupled dependent voltage sources.*

### 10.5.3 Ideal transformer in the s-domain

Because an ideal transformer ($N_1 : N_2 = 1 : n$) stores zero magnetic energy, its time-domain algebraic constraints transform unchanged into the $s$-domain:

$$
V_2(s) = n\, V_1(s), \qquad I_2(s) = \frac{1}{n}\, I_1(s), \qquad Z_{\text{in}}(s) = \frac{1}{n^2} Z_L(s)
$$

## 10.6 Relation to Other Transforms

### 10.6.1 Laplace versus Fourier transform

| Feature / Property | Unilateral Laplace Transform $F(s)$ | Continuous-Time Fourier Transform $F(j\omega)$ | 
| ----- | ----- | ----- | 
| **Defining Integral** | $\displaystyle \int_{0^-}^{\infty} f(t)\, e^{-(\sigma + j\omega)t}\, dt$ | $\displaystyle \int_{-\infty}^{\infty} f(t)\, e^{-j\omega t}\, dt$ | 
| **Transform Variable** | Complex frequency $s = \sigma + j\omega$ | Real angular frequency $\omega$ ($s = j\omega$) | 
| **Signal Class Handled** | Causal signals, including **growing exponentials** ($e^{+at}$), steps, and ramps | Absolutely integrable energy signals ($\int_{-\infty}^{\infty} \vert{}f(t)\vert{}\, dt < \infty$) and generalized periodic signals | 
| **Initial Conditions** | **Included automatically** ($f(0^-)$) | **Not included** (zero-state steady-state frequency spectrum only) | 
| **Primary Circuit Use** | Complete transient + steady-state analysis, stability, control systems | Spectral analysis, filtering, communication signals, non-causal signals | 

* **Direct Equivalence:** When $f(t)$ is causal ($f(t) = 0$ for $t < 0$) and all poles of $F(s)$ lie strictly in the **open left-half** $s$**-plane** (so the ROC includes the imaginary axis $\sigma = 0$), the Fourier transform equals the Laplace transform evaluated on the $j\omega$-axis:
  

  $$
  F(j\omega) = \left.F(s)\right\vert{}_{s = j\omega}
  $$

### 10.6.2 Steady-state response from transfer function

**Derivation of the Sinusoidal Steady-State Theorem:**
Suppose a stable LTI network (all poles of $H(s)$ in the open LHP) with rational transfer function $H(s)$ is excited at $t = 0$ by a cosine input $x(t) = X_m \cos(\omega_0 t + \theta_x)\, u(t) = \operatorname{Re}\left\{X_m e^{j\theta_x} e^{j\omega_0 t}\right\} u(t)$. Using $X(s) = \frac{X_m (s\cos\theta_x - \omega_0\sin\theta_x)}{s^2 + \omega_0^2}$ and expanding $Y(s) = H(s) X(s)$ into partial fractions:

$$
Y(s) = \underbrace{\sum_{\text{poles of } H(s)} \frac{R_k}{s - p_k}}_{\text{Decays to } 0 \text{ as } t \to \infty} + \frac{K}{s - j\omega_0} + \frac{K^*}{s + j\omega_0}
$$

Evaluating the residue $K$ at the excitation pole $s = +j\omega_0$:

$$
K = \Big[(s - j\omega_0)\, H(s)\, X(s)\Big]_{s = j\omega_0} = H(j\omega_0) \left(\frac{X_m e^{j\theta_x}}{2}\right) = \frac{1}{2} \vert{}H(j\omega_0)\vert{} X_m\, e^{j(\theta_x + \angle H(j\omega_0))}
$$

Inverting $\frac{K}{s - j\omega_0} + \frac{K^*}{s + j\omega_0} = 2\operatorname{Re}\{K e^{j\omega_0 t}\}$ proves that as $t \to \infty$, the **sinusoidal steady-state output** $y_{\text{ss}}(t)$ is obtained immediately by evaluating $H(s)$ at $s = j\omega_0$:

$$
y_{\text{ss}}(t) = X_m \vert{}H(j\omega_0)\vert{} \cos\big(\omega_0 t + \theta_x + \angle H(j\omega_0)\big)
$$

### 10.6.3 Time-domain and s-domain correspondence

| Time-Domain Operation / Feature | $s$-Domain Counterpart | 
| ----- | ----- | 
| Differentiation $\dfrac{d}{dt}$ / Integration $\displaystyle\int_{0^-}^t d\tau$ | Multiplication by $s$ / Division by $s$ | 
| Delay by $t_0$ ($f(t - t_0)u(t - t_0)$) | Multiplication by $e^{-s t_0}$ | 
| Exponential damping $e^{-\alpha t} f(t)$ | Frequency shift $F(s + \alpha)$ | 
| Convolution $x(t) * h(t)$ | Algebraic product $X(s)\, H(s)$ | 
| Pole at $s = -\alpha$ (real, LHP) | Decaying exponential $e^{-\alpha t}$ (time constant $\tau = 1/\alpha$) | 
| Complex poles at $s = -\alpha \pm j\omega_d$ (LHP) | Damped oscillation $e^{-\alpha t}\cos(\omega_d t + \phi)$ | 
| Pole at origin $s = 0$ (simple) / $s = 0$ (double) | Constant DC step $u(t)$ / Linear ramp $t\, u(t)$ | 

[[INDEX|← Syllabus]] | [[09-Transient-Analysis|← Previous]] | [[11-Network-Functions|Next →]]