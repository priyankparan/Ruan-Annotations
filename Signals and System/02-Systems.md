---
subject: "Signals and Systems"
topic: 2
status: figures-pending
tags:
  - ec
  - signals-and-systems
---

[[EC-Concepts|← Syllabus]] | [[01-Signals|← Previous]] | [[03-Signal-Analysis|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 2: Systems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Chapter 2 Systems))
    System Basics
      SISO Operator
      CT and DT Systems
      Interconnections
        Series Cascade
        Parallel
        Feedback
    Spatial Modeling
      Lumped Parameter ODEs
      Distributed Parameter PDEs
    Core System Properties
      Static vs Dynamic
      Causal vs Non-causal
      Linear vs Non-linear
      Time-Invariant vs Time-Varying
      BIBO Stable vs Unstable
      Invertible vs Non-invertible
    LTI and DT Filters
      Impulse Response
      FIR Non-recursive
      IIR Recursive
```

## 2.1 Introduction

In Chapter 1 we studied **signals** — functions that carry information. Signals rarely exist in isolation; they are generated, transmitted, filtered, amplified, and interpreted by **systems**.

### Definition of a System
A **system** is a physical device, process, or mathematical algorithm that accepts one or more **input signals** (excitations) and transforms them into one or more **output signals** (responses).

Mathematically, a single-input single-output (SISO) system is represented as an **operator** $\mathcal{T}\{\cdot\}$ that maps an input signal to an output signal:

- **Continuous-time (CT) system:**
  $$y(t) = \mathcal{T}\{x(t)\}, \qquad t \in \mathbb{R}$$
- **Discrete-time (DT) system:**
  $$y[n] = \mathcal{T}\{x[n]\}, \qquad n \in \mathbb{Z}$$

![Figure 2.1](./assets/Figure-2.1.png)
> *Figure 2.1: Block diagram representation of a continuous-time system $y(t) = \mathcal{T}\{x(t)\}$ and a discrete-time system $y[n] = \mathcal{T}\{x[n]\}$.*

**Physical and mathematical examples of systems:**
- **Electrical:** An $RC$ low-pass filter mapping input voltage $v_{\text{in}}(t)$ to capacitor voltage $v_{\text{out}}(t)$ via $RC\dfrac{dv_{\text{out}}(t)}{dt} + v_{\text{out}}(t) = v_{\text{in}}(t)$.
- **Mechanical:** A car suspension (mass–spring–damper) mapping road elevation $x(t)$ to chassis displacement $y(t)$.
- **Digital / Algorithmic:** A 3-point moving-average filter $y[n] = \frac{1}{3}(x[n] + x[n-1] + x[n-2])$ smoothing noisy sensor readings.
- **Hybrid:** An Analog-to-Digital Converter (ADC) followed by a DSP chip and a Digital-to-Analog Converter (DAC).

### System Interconnections
Complex systems are built by combining simpler subsystems in three fundamental ways:

1. **Series (Cascade) Interconnection:** The output of system $\mathcal{T}_1$ feeds directly into the input of system $\mathcal{T}_2$.
   $$w(t) = \mathcal{T}_1\{x(t)\}, \qquad y(t) = \mathcal{T}_2\{w(t)\} = \mathcal{T}_2\{\mathcal{T}_1\{x(t)\}\}$$
   > **Key Fact:** In general, $\mathcal{T}_2\{\mathcal{T}_1\{x(t)\}\} \ne \mathcal{T}_1\{\mathcal{T}_2\{x(t)\}\}$ (cascade order matters for non-linear or time-varying systems). For Linear Time-Invariant (LTI) systems, however, cascade order commutes.

2. **Parallel Interconnection:** The same input $x(t)$ is applied to $\mathcal{T}_1$ and $\mathcal{T}_2$, and their outputs are summed.
   $$y(t) = \mathcal{T}_1\{x(t)\} + \mathcal{T}_2\{x(t)\}$$

3. **Feedback Interconnection:** The output $y(t)$ is routed back through a feedback system $\mathcal{T}_2$ and subtracted from (negative feedback) or added to (positive feedback) the input $x(t)$.
   $$e(t) = x(t) \mp \mathcal{T}_2\{y(t)\}, \qquad y(t) = \mathcal{T}_1\{e(t)\}$$

![Figure 2.2](./assets/Figure-2.2.png)
> *Figure 2.2: Basic system interconnections: (a) series (cascade), (b) parallel, and (c) negative feedback.*

---

## 2.2 Classification of Systems

To analyse and design systems systematically, we classify them according to key mathematical and physical properties. Each property determines which analytical tools (differential equations, convolution, Fourier/Laplace/Z-transforms) apply.

| Classification Basis | Classes | Core Question |
|---|---|---|
| Spatial distribution | Lumped vs Distributed | Are parameters concentrated at points or spread over space? |
| Dependence on past/future | Static (memoryless) vs Dynamic (memory) | Does output at $t_0$ depend only on input at $t_0$? |
| Dependence on future | Causal vs Non-causal | Does output depend on future input values? |
| Superposition | Linear vs Non-linear | Does scaling and adding inputs scale and add outputs? |
| Time-shift behaviour | Time-invariant vs Time-varying | Does shifting the input merely shift the output? |
| Boundedness | Stable (BIBO) vs Unstable | Does every bounded input produce a bounded output? |
| Recoverability | Invertible vs Non-invertible | Can the input be uniquely recovered from the output? |
| Impulse response length | FIR vs IIR | Does the impulse response decay to zero in finite steps? |

```mermaid
flowchart TD
    S["Given System y = T(x)"] --> Q1{"Parameters concentrated at points?"}
    Q1 -- "Yes" --> L1["Lumped Parameter (ODE / Difference Eq)"]
    Q1 -- "No" --> D1["Distributed Parameter (PDE)"]
    L1 --> Q2{"Depends only on present input?"}
    Q2 -- "Yes" --> ST["Static (Memoryless) and Causal"]
    Q2 -- "No" --> DY["Dynamic (Has Memory)"]
    DY --> Q3{"Depends on future input?"}
    Q3 -- "Yes" --> NC["Non-causal"]
    Q3 -- "No" --> CA["Causal"]
    L1 --> Q4{"Satisfies Superposition?"}
    Q4 -- "Yes" --> LIN["Linear"]
    Q4 -- "No" --> NLIN["Non-linear"]
    LIN --> Q5{"Shift-before equals Shift-after?"}
    Q5 -- "Yes" --> LTI["LTI System (Characterised by h)"]
    Q5 -- "No" --> LTV["Linear Time-Varying (LTV)"]
```

---

### 2.2.1 Lumped Parameter and Distributed Parameter Systems

#### Origin and Physical Motivation
Physical systems occupy three-dimensional space. When a signal propagates through a medium (e.g., an electromagnetic wave along a wire or a pressure wave in a pipe), it travels at a finite speed $v$.
- If the physical dimensions $d$ of the device are **much smaller than the signal wavelength** $\lambda = v / f$ ($d \ll \lambda$), wave propagation delays across the device are negligible. We can treat energy storage and dissipation as concentrated at discrete points (**lumped**).
- If $d$ is **comparable to or larger than $\lambda$**, variations across space cannot be ignored (**distributed**).

#### Definitions and Governing Equations

1. **Lumped Parameter System:**
   - Physical properties (resistance, capacitance, inductance, mass, damping) are concentrated at discrete, isolated points in space.
   - Described by **Ordinary Differential Equations (ODEs)** in time $t$ (CT) or **Difference Equations** in $n$ (DT).
   - Has a **finite** number of state variables (finite-dimensional system).
   - **Examples:** Standard $RLC$ circuits, mass–spring–damper systems, op-amp filters.
     $$L\frac{di(t)}{dt} + R\,i(t) + \frac{1}{C}\int_{-\infty}^{t} i(\tau)\,d\tau = v(t)$$

2. **Distributed Parameter System:**
   - Physical properties are spread continuously throughout a spatial region.
   - Described by **Partial Differential Equations (PDEs)** involving both time $t$ and spatial coordinates $(x, y, z)$.
   - Has an **infinite** number of degrees of freedom (infinite-dimensional system).
   - **Examples:** Transmission lines (coaxial cables, waveguides), antennas, vibrating strings, heat conduction in a metal rod.
     $$\frac{\partial^2 v(z, t)}{\partial z^2} = LC\frac{\partial^2 v(z, t)}{\partial t^2} \qquad \text{(lossless transmission line wave equation)}$$

![Figure 2.3](./assets/Figure-2.3.png)
> *Figure 2.3: Comparison between a lumped-parameter $RLC$ circuit (governed by an ODE) and a distributed-parameter transmission line of incremental sections $\Delta z$ (governed by a PDE).*

> [!important] Key Fact
> In this course, unless stated otherwise, we work exclusively with **lumped-parameter** systems described by ODEs (CT) and difference equations (DT).

---

### 2.2.2 Static and Dynamic Systems

#### Definitions
- **Static (Memoryless) System:** The output at any instant $t_0$ (or $n_0$) depends **only** on the input at that **exact same instant** $t_0$ (or $n_0$). It does not depend on past or future values of the input.
  $$y(t_0) = f\big(x(t_0), t_0\big) \qquad \text{or} \qquad y[n_0] = f\big(x[n_0], n_0\big)$$
  Static systems are governed purely by **algebraic** equations (no derivatives, integrals, delays, or advances).

- **Dynamic (Memory) System:** The output at instant $t_0$ (or $n_0$) depends on **past and/or future** values of the input (i.e., values at $t \ne t_0$ or $n \ne n_0$).
  - Memory arises physically from energy-storage elements (capacitors, inductors, masses, springs) in CT, or delay registers ($z^{-1}$) in DT.
  - Dynamic systems are governed by **differential equations, integrals, difference equations, or time shifts**.

![Figure 2.4](./assets/Figure-2.4.png)
> *Figure 2.4: (a) Static system: resistive voltage divider $v_{\text{out}}(t) = R_2/(R_1+R_2)\,v_{\text{in}}(t)$; (b) Dynamic CT system: capacitor $v(t) = \frac{1}{C}\int_{-\infty}^{t} i(\tau)\,d\tau$; (c) Dynamic DT system: unit delay $y[n] = x[n-1]$.*

---

### 2.2.3 Causal and Non-causal Systems

#### Definitions
- **Causal (Non-anticipative) System:** The output at any present instant $t_0$ (or $n_0$) depends **only on present and past** values of the input — i.e., on $x(t)$ for $t \le t_0$ (CT) or $x[n]$ for $n \le n_0$ (DT). It never peeks into the future.
  - **Formal equivalence test:** A system is causal if and only if for any two inputs $x_1, x_2$:
    $$x_1(t) = x_2(t) \;\forall\, t \le t_0 \implies y_1(t) = y_2(t) \;\forall\, t \le t_0$$

- **Non-causal (Anticipative) System:** The output at some instant $t_0$ (or $n_0$) depends on **future** values of the input ($t > t_0$ or $n > n_0$).
- **Anti-causal System:** A special case of non-causal systems where the output depends *exclusively* on future inputs ($t > t_0$ or $n > n_0$).

![Figure 2.5](./assets/Figure-2.5.png)
> *Figure 2.5: Time-axis dependence for causal vs non-causal systems: a causal system at $t_0$ only uses $x(t)$ for $t \le t_0$, whereas a non-causal system also accesses $t > t_0$.*

#### Key Facts on Causality
- **Every static (memoryless) system is automatically causal**, because $y(t_0)$ depends only on $x(t_0)$, which satisfies $t \le t_0$.
- **Physical realisability:** All real-time physical systems (circuits, mechanical systems, live audio) **must be causal** because nature cannot react to future inputs.
- **When are non-causal systems useful?** In **offline** processing (recorded audio/ECG) and **spatial** processing (2-D image filtering, where "future" simply means pixels to the right or below).
- **LTI Impulse Response Condition:** An LTI system with impulse response $h(t)$ (or $h[n]$) is causal if and only if:
  $$h(t) = 0 \;\text{for } t < 0 \quad \text{(CT)}, \qquad h[n] = 0 \;\text{for } n < 0 \quad \text{(DT)}$$

---

### 2.2.4 Linear and Non-linear Systems

#### Origin and Definition
Linearity is the single most important property in Signals and Systems: it lets us decompose any complicated input into elementary building blocks (impulses, sinusoids, complex exponentials), find the response to each block, and add the responses together.

A system $\mathcal{T}$ is **linear** if and only if it obeys the **Principle of Superposition**, which consists of two conditions:

1. **Additivity:** The response to a sum of inputs equals the sum of the individual responses:
   $$\mathcal{T}\{x_1(t) + x_2(t)\} = \mathcal{T}\{x_1(t)\} + \mathcal{T}\{x_2(t)\}$$
2. **Homogeneity (Scaling):** Scaling the input by any constant $a \in \mathbb{C}$ scales the output by the same constant $a$:
   $$\mathcal{T}\{a\,x(t)\} = a\,\mathcal{T}\{x(t)\}$$

Combining both into a single **Superposition Test**:
$$\mathcal{T}\{a_1 x_1(t) + a_2 x_2(t)\} = a_1 \mathcal{T}\{x_1(t)\} + a_2 \mathcal{T}\{x_2(t)\}$$
for **all** inputs $x_1, x_2$ and **all** scalars $a_1, a_2$ (and analogously for DT signals $x_1[n], x_2[n]$). Any system that violates either condition is **non-linear**.

![Figure 2.6](./assets/Figure-2.6.png)
> *Figure 2.6: Block diagram of the superposition test: the output from the weighted sum of inputs (top path) must equal the weighted sum of individual outputs (bottom path).*

#### Crucial Corollary: Zero-Input $\implies$ Zero-Output
Setting $a_1 = a_2 = 0$ in the superposition equation gives:
$$\mathcal{T}\{0\} = 0$$
- **Quick disproof test:** If an input of $x(t) = 0$ produces a non-zero output $y(t) \ne 0$, the system is **immediately non-linear**.
- *(Caution: $\mathcal{T}\{0\} = 0$ is necessary but NOT sufficient for linearity! For example, $y(t) = x^2(t)$ gives $0$ for $x(t)=0$, yet it is non-linear.)*

#### Incrementally Linear Systems
Consider $y(t) = m\,x(t) + c$ with $c \ne 0$.
- For $x(t) = 0$, $y(t) = c \ne 0$, so it **fails linearity**.
- Such systems are called **incrementally linear** (or affine): their output is the sum of a linear response $m\,x(t)$ (zero-state response) and a constant offset $c$ (zero-input response).

---

### 2.2.5 Time-invariant and Time-varying Systems

#### Definition
A system is **time-invariant** (or **shift-invariant** in DT) if its behaviour and parameters do not change with time: a time shift in the input signal causes an **identical time shift** in the output signal.

Let $\mathcal{S}_{t_0}$ denote the time-shift operator: $\mathcal{S}_{t_0}\{x(t)\} = x(t - t_0)$. Then a system $\mathcal{T}$ is time-invariant if and only if $\mathcal{T}$ and $\mathcal{S}_{t_0}$ **commute** for every input $x(t)$ and every shift $t_0 \in \mathbb{R}$ (or $n_0 \in \mathbb{Z}$):

$$\mathcal{T}\{x(t - t_0)\} = y(t - t_0) \qquad \text{(CT)}$$
$$\mathcal{T}\{x[n - n_0]\} = y[n - n_0] \qquad \text{(DT)}$$

#### Standard Two-Step Test (Shift-Before vs Shift-After)
To test any system reliably without algebra errors, always compute two quantities separately and compare them:
1. **Shift-before-system ($y_1$):** Replace the input $x(t)$ by $x_1(t) = x(t - t_0)$ and pass it through the system:
   $$y_1(t) = \mathcal{T}\{x(t - t_0)\}$$
2. **Shift-after-system ($y_2$):** Take the original output $y(t) = \mathcal{T}\{x(t)\}$ and replace **every occurrence of $t$** with $t - t_0$:
   $$y_2(t) = y(t - t_0)$$
3. **Compare:** If $y_1(t) = y_2(t)$ for all $x(t)$ and all $t_0$, the system is **time-invariant**. Otherwise, it is **time-varying**.

![Figure 2.7](./assets/Figure-2.7.png)
> *Figure 2.7: Shift-before vs shift-after test for time invariance: passing $x(t - t_0)$ through $\mathcal{T}$ must yield the exact same signal as shifting $y(t)$ by $t_0$.*

> [!important] Key Fact
> A system that is both **Linear** (2.2.4) and **Time-Invariant** (2.2.5) is called an **LTI system**. LTI systems are completely characterised by their impulse response $h(t)$ (or $h[n]$) via convolution.

---

### 2.2.6 Stable and Unstable Systems

#### Bounded Signals and BIBO Stability
A signal $x(t)$ (or $x[n]$) is **bounded** if its magnitude never exceeds some finite constant $M_x$:
$$|x(t)| \le M_x < \infty \quad \forall\, t \in \mathbb{R} \qquad \text{or} \qquad |x[n]| \le M_x < \infty \quad \forall\, n \in \mathbb{Z}$$

A system is **BIBO stable** (**B**ounded-**I**nput **B**ounded-**O**utput stable) if **every** bounded input produces a bounded output:
$$|x(t)| \le M_x < \infty \implies |y(t)| \le M_y < \infty \quad \forall\, t$$
(and similarly for DT). If **even one** bounded input produces an unbounded output ($|y(t)| \to \infty$), the system is **BIBO unstable**.

![Figure 2.8](./assets/Figure-2.8.png)
> *Figure 2.8: Response to a bounded unit step input $x(t) = u(t)$: (a) BIBO stable system output remains bounded ($|y(t)| \le M_y$); (b) BIBO unstable system output grows without bound.*

#### Necessary and Sufficient Condition for LTI Systems
For an **LTI system** with impulse response $h(t)$ (CT) or $h[n]$ (DT), the output is given by convolution:
$$y(t) = \int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau, \qquad y[n] = \sum_{k=-\infty}^{\infty} h[k]\,x[n - k]$$

**Theorem:** An LTI system is BIBO stable **if and only if** its impulse response is **absolutely integrable** (CT) or **absolutely summable** (DT):
$$\int_{-\infty}^{\infty} |h(\tau)|\,d\tau < \infty \quad \text{(CT)}, \qquad \sum_{k=-\infty}^{\infty} |h[k]| < \infty \quad \text{(DT)}$$

**Complete Proof (CT case; DT is identical with $\sum$ replacing $\int$):**
- **Sufficiency ($\Leftarrow$):** Assume $\int_{-\infty}^{\infty} |h(\tau)|\,d\tau = S < \infty$, and let $|x(t)| \le M_x < \infty$ for all $t$. Using the triangle inequality for integrals:
  $$|y(t)| = \left|\int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau\right| \le \int_{-\infty}^{\infty} |h(\tau)|\,|x(t - \tau)|\,d\tau \le M_x \int_{-\infty}^{\infty} |h(\tau)|\,d\tau = M_x S < \infty.$$
  Thus $y(t)$ is bounded by $M_y = M_x S < \infty$, so the system is BIBO stable.

- **Necessity ($\Rightarrow$):** Suppose $\int_{-\infty}^{\infty} |h(\tau)|\,d\tau = \infty$. Choose a specific bounded input (at $t = 0$) defined by:
  $$x(-\tau) = \begin{cases} \dfrac{h^*(\tau)}{|h(\tau)|}, & h(\tau) \ne 0 \\ 0, & h(\tau) = 0 \end{cases}$$
  (For real $h(\tau)$, this is simply $x(-\tau) = \operatorname{sgn}(h(\tau))$.) Clearly $|x(t)| \le 1 < \infty$ everywhere, so $x(t)$ is bounded. Yet the output at $t = 0$ is:
  $$y(0) = \int_{-\infty}^{\infty} h(\tau)\,x(-\tau)\,d\tau = \int_{-\infty}^{\infty} |h(\tau)|\,d\tau = \infty.$$
  A bounded input produced an unbounded output, so the system is **unstable**. $\blacksquare$

*(Note: Other stability definitions exist in control theory — such as **asymptotic / zero-input stability**, where the natural response decays to zero as $t \to \infty$, and **marginal stability**, where poles lie on the imaginary axis / unit circle so $y(t)$ neither decays nor blows up for zero input, e.g., an ideal integrator or oscillator, which is BIBO unstable.)*

```mermaid
flowchart TD
    LTI["LTI System with Impulse Response h"] --> C1{"Check Causality"}
    C1 -- "h is 0 for all negative time" --> CAU["Causal LTI System"]
    C1 -- "h is non-zero for some negative time" --> NCAU["Non-causal LTI System"]
    LTI --> S1{"Check L1 or l1 Norm of h"}
    S1 -- "Absolute integral or sum of h is finite" --> BIBO["BIBO Stable"]
    S1 -- "Absolute integral or sum of h diverges" --> UNST["BIBO Unstable"]
```

---

### 2.2.7 Invertible and Non-invertible Systems

#### Definition
A system $\mathcal{T}$ is **invertible** if distinct inputs always produce distinct outputs (i.e., $\mathcal{T}$ is a **one-to-one / injective** mapping):
$$x_1(t) \ne x_2(t) \implies \mathcal{T}\{x_1(t)\} \ne \mathcal{T}\{x_2(t)\}$$

Equivalently, there exists an **inverse system** $\mathcal{T}^{-1}$ such that cascading $\mathcal{T}$ followed by $\mathcal{T}^{-1}$ recovers the exact original input:
$$\mathcal{T}^{-1}\{\mathcal{T}\{x(t)\}\} = x(t)$$

![Figure 2.9](./assets/Figure-2.9.png)
> *Figure 2.9: Invertibility: cascading a system $\mathcal{T}$ with its inverse $\mathcal{T}^{-1}$ yields the identity system, recovering $x(t)$ from $y(t)$.*

- **How to prove invertibility:** Solve the input–output equation algebraically for $x(t)$ (or $x[n]$) in terms of $y(t)$ (or $y[n]$).
- **How to prove non-invertibility:** Find **two distinct inputs** $x_1 \ne x_2$ that produce the **exact same output** $y_1 = y_2$.

---

### 2.2.8 FIR and IIR Systems

This classification applies primarily to **Discrete-Time LTI systems**, which are characterised by their **unit impulse response** $h[n] = \mathcal{T}\{\delta[n]\}$ (though CT systems can also have finite-duration or infinite-duration impulse responses).

#### 1. FIR (Finite Impulse Response) Systems
- **Definition:** The impulse response $h[n]$ has **finite duration** — it is zero outside a finite interval $N_1 \le n \le N_2$:
  $$h[n] = 0 \quad \text{for } n < N_1 \text{ and } n > N_2$$
  For a causal FIR system of order $M$ (length $M+1$), $h[n]$ is non-zero only for $0 \le n \le M$.
- **Difference equation (non-recursive):** The output depends *only* on present and past inputs (no feedback from past outputs):
  $$y[n] = \sum_{k=0}^{M} b_k\,x[n - k] = b_0 x[n] + b_1 x[n-1] + \cdots + b_M x[n-M]$$
  Setting $x[n] = \delta[n]$ directly gives $h[n] = b_n$ for $0 \le n \le M$ (and $0$ otherwise).

#### 2. IIR (Infinite Impulse Response) Systems
- **Definition:** The impulse response $h[n]$ has **infinite duration** — it is non-zero for infinitely many values of $n$ (typically for all $n \ge 0$ in causal IIR systems).
- **Difference equation (recursive):** The output depends on past outputs (**feedback**) as well as present/past inputs:
  $$y[n] + \sum_{k=1}^{N} a_k\,y[n - k] = \sum_{k=0}^{M} b_k\,x[n - k]$$
  where at least one feedback coefficient $a_k \ne 0$ (and there is no pole–zero cancellation making $h[n]$ finite). Because past outputs are fed back indefinitely, a single impulse $\delta[n]$ at $n=0$ keeps recirculating forever.

![Figure 2.10](./assets/Figure-2.10.png)
> *Figure 2.10: (a) Non-recursive FIR filter structure and its finite-duration impulse response $h[n]$; (b) Recursive IIR filter structure with feedback and its infinite-duration decaying impulse response $h[n]$.*

#### Comparison Table: FIR vs IIR Systems

| Feature | FIR System | IIR System |
|---|---|---|
| Impulse response $h[n]$ | Finite duration | Infinite duration |
| Structure | Non-recursive (no feedback) | Recursive (uses feedback) |
| BIBO Stability | **Always stable** (finite sum of finite $h[n]$) | **Conditionally stable** (depends on feedback coefficients / poles) |
| Phase response | Can be designed for **exact linear phase** | Generally non-linear phase |
| Computational cost | Needs higher order $M$ for sharp cutoffs | Needs lower order $N, M$ for sharp cutoffs |
| Analog prototype | No direct passive analog equivalent | Directly derived from analog filters (Butterworth, Chebyshev) |

---

### Summary: System Classification Reference Table

| Property | Mathematical Test (CT) | Mathematical Test (DT) | Quick Disproof / Rule of Thumb |
|---|---|---|---|
| **Static** | $y(t_0)$ depends only on $x(t_0)$ | $y[n_0]$ depends only on $x[n_0]$ | Any shift, derivative, or integral $\implies$ dynamic |
| **Causal** | $y(t_0)$ depends only on $x(t)$ for $t \le t_0$ | $y[n_0]$ depends only on $x[n]$ for $n \le n_0$ | Any future access ($t > t_0$) $\implies$ non-causal; LTI: $h(t)=0,\, t<0$ |
| **Linear** | $\mathcal{T}\{a_1 x_1 + a_2 x_2\} = a_1 y_1 + a_2 y_2$ | Same | If $\mathcal{T}\{0\} \ne 0$ or powers/products of $x$ appear $\implies$ non-linear |
| **Time-invariant** | $\mathcal{T}\{x(t - t_0)\} = y(t - t_0)$ | $\mathcal{T}\{x[n - n_0]\} = y[n - n_0]$ | Explicit $t$ or $n$ multipliers, or $x(at), x(-t)$ $\implies$ time-varying |
| **BIBO Stable** | $|x(t)| \le M_x \implies |y(t)| \le M_y$ | Same | LTI: $\int_{-\infty}^{\infty} |h(t)|\,dt < \infty$ or $\sum |h[n]| < \infty$ |
| **Invertible** | $x_1 \ne x_2 \implies y_1 \ne y_2$ | Same | Two distinct inputs giving same output $\implies$ non-invertible |
| **FIR / IIR** | (Mostly DT) | $h[n]$ finite vs infinite length | Feedback ($y[n-k]$ terms) typically $\implies$ IIR |

---

### Quick revision checklist for Chapter 2
- [ ] Understand lumped (ODE) vs distributed (PDE) parameter models
- [ ] Test static vs dynamic (watch out for $y(t) = x(2t)$ and $y[n] = n\,x[n]$)
- [ ] Test causality (remember: every static system is causal; $h(t)=0$ for $t<0$)
- [ ] Apply the full superposition test (additivity + homogeneity, and $\mathcal{T}\{0\}=0$)
- [ ] Perform the shift-before vs shift-after test for time invariance
- [ ] State and prove the $L^1 / \ell^1$ BIBO stability condition for LTI systems
- [ ] Determine invertibility and derive inverse systems (delay $\leftrightarrow$ advance, accumulator $\leftrightarrow$ first-difference)
- [ ] Distinguish FIR (non-recursive) vs IIR (recursive) from difference equations and $h[n]$

---

[[EC-Concepts|← Syllabus]] | [[01-Signals|← Previous]] | [[03-Signal-Analysis|Next →]] | [[CHEATSHEET|Cheat Sheet]]
