# Chapter 2: Systems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see a block like **[ INSERT FIGURE HERE ]** followed by an italic caption. Insert the image at that spot.

---

## 2.1 Introduction

In Chapter 1 we studied **signals** — functions that carry information. Signals rarely exist in isolation; they are generated, transmitted, filtered, amplified, and interpreted by **systems**.

### Definition of a System
A **system** is a physical device, process, or mathematical algorithm that accepts one or more **input signals** (excitations) and transforms them into one or more **output signals** (responses).

Mathematically, a single-input single-output (SISO) system is represented as an **operator** $\mathcal{T}\{\cdot\}$ that maps an input signal to an output signal:

- **Continuous-time (CT) system:**
  $$y(t) = \mathcal{T}\{x(t)\}, \qquad t \in \mathbb{R}$$
- **Discrete-time (DT) system:**
  $$y[n] = \mathcal{T}\{x[n]\}, \qquad n \in \mathbb{Z}$$

> **[ INSERT FIGURE HERE ]**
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

> **[ INSERT FIGURE HERE ]**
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

> **[ INSERT FIGURE HERE ]**
> *Figure 2.3: Comparison between a lumped-parameter $RLC$ circuit (governed by an ODE) and a distributed-parameter transmission line of incremental sections $\Delta z$ (governed by a PDE).*

> **Key Fact:** In this course, unless stated otherwise, we work exclusively with **lumped-parameter** systems described by ODEs (CT) and difference equations (DT).

---

### 2.2.2 Static and Dynamic Systems

#### Definitions
- **Static (Memoryless) System:** The output at any instant $t_0$ (or $n_0$) depends **only** on the input at that **exact same instant** $t_0$ (or $n_0$). It does not depend on past or future values of the input.
  $$y(t_0) = f\big(x(t_0), t_0\big) \qquad \text{or} \qquad y[n_0] = f\big(x[n_0], n_0\big)$$
  Static systems are governed purely by **algebraic** equations (no derivatives, integrals, delays, or advances).

- **Dynamic (Memory) System:** The output at instant $t_0$ (or $n_0$) depends on **past and/or future** values of the input (i.e., values at $t \ne t_0$ or $n \ne n_0$).
  - Memory arises physically from energy-storage elements (capacitors, inductors, masses, springs) in CT, or delay registers ($z^{-1}$) in DT.
  - Dynamic systems are governed by **differential equations, integrals, difference equations, or time shifts**.

> **[ INSERT FIGURE HERE ]**
> *Figure 2.4: (a) Static system: resistive voltage divider $v_{\text{out}}(t) = R_2/(R_1+R_2)\,v_{\text{in}}(t)$; (b) Dynamic CT system: capacitor $v(t) = \frac{1}{C}\int_{-\infty}^{t} i(\tau)\,d\tau$; (c) Dynamic DT system: unit delay $y[n] = x[n-1]$.*

#### Worked Examples (Static vs Dynamic)

1. **$y(t) = 5x(t) + 2x^3(t)$**
   - At $t = t_0$, $y(t_0) = 5x(t_0) + 2x^3(t_0)$. Only $x(t_0)$ is needed.
   - **Conclusion:** **Static (memoryless)**.

2. **$y[n] = n\,x[n] + \cos(x[n])$**
   - At $n = n_0$, $y[n_0] = n_0 x[n_0] + \cos(x[n_0])$. Even though the multiplier $n$ varies with time, the system only looks at $x[n_0]$.
   - **Conclusion:** **Static (memoryless)**.

3. **$y[n] = x[n] - x[n-1]$** (first-difference system)
   - At $n = 2$, $y[2] = x[2] - x[1]$, which requires the past sample $x[1]$.
   - **Conclusion:** **Dynamic (with memory of depth 1)**.

4. **$y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$** (ideal integrator)
   - The output at $t$ accumulates all past values of $x(\tau)$ from $-\infty$ up to $t$.
   - **Conclusion:** **Dynamic (infinite memory)**.

5. **$y(t) = x(2t)$** (time compressor)
   - Evaluate at $t = 1$: $y(1) = x(2) \ne x(1)$. Since it needs $x(2)$ to compute $y(1)$, it depends on an instant other than $t=1$.
   - **Conclusion:** **Dynamic**.

6. **$y(t) = \dfrac{dx(t)}{dt}$** (ideal differentiator)
   - By definition, $\frac{dx(t)}{dt} = \lim_{\Delta t \to 0} \frac{x(t + \Delta t) - x(t)}{\Delta t}$, which depends on values of $x$ in an infinitesimal neighbourhood around $t$, not solely at $t$.
   - **Conclusion:** **Dynamic**.

---

### 2.2.3 Causal and Non-causal Systems

#### Definitions
- **Causal (Non-anticipative) System:** The output at any present instant $t_0$ (or $n_0$) depends **only on present and past** values of the input — i.e., on $x(t)$ for $t \le t_0$ (CT) or $x[n]$ for $n \le n_0$ (DT). It never peeks into the future.
  - **Formal equivalence test:** A system is causal if and only if for any two inputs $x_1, x_2$:
    $$x_1(t) = x_2(t) \;\forall\, t \le t_0 \implies y_1(t) = y_2(t) \;\forall\, t \le t_0$$

- **Non-causal (Anticipative) System:** The output at some instant $t_0$ (or $n_0$) depends on **future** values of the input ($t > t_0$ or $n > n_0$).
- **Anti-causal System:** A special case of non-causal systems where the output depends *exclusively* on future inputs ($t > t_0$ or $n > n_0$).

> **[ INSERT FIGURE HERE ]**
> *Figure 2.5: Time-axis dependence for causal vs non-causal systems: a causal system at $t_0$ only uses $x(t)$ for $t \le t_0$, whereas a non-causal system also accesses $t > t_0$.*

#### Key Facts on Causality
- **Every static (memoryless) system is automatically causal**, because $y(t_0)$ depends only on $x(t_0)$, which satisfies $t \le t_0$.
- **Physical realisability:** All real-time physical systems (circuits, mechanical systems, live audio) **must be causal** because nature cannot react to future inputs.
- **When are non-causal systems useful?** In **offline** processing (recorded audio/ECG) and **spatial** processing (2-D image filtering, where "future" simply means pixels to the right or below).
- **LTI Impulse Response Condition:** An LTI system with impulse response $h(t)$ (or $h[n]$) is causal if and only if:
  $$h(t) = 0 \;\text{for } t < 0 \quad \text{(CT)}, \qquad h[n] = 0 \;\text{for } n < 0 \quad \text{(DT)}$$

#### Worked Examples (Causality)

1. **$y(t) = x(t - 3) + 2x(t)$**
   - At any $t_0$, the arguments are $t_0 - 3 < t_0$ (past) and $t_0$ (present).
   - **Conclusion:** **Causal**.

2. **$y[n] = \dfrac{1}{3}\big(x[n+1] + x[n] + x[n-1]\big)$** (symmetric 3-point moving average)
   - At $n = 0$, $y[0] = \frac{1}{3}(x[1] + x[0] + x[-1])$. It requires $x[1]$, which is a future sample relative to $n=0$.
   - **Conclusion:** **Non-causal**.

3. **$y(t) = x(2t)$**
   - Test at $t = 1$: $y(1) = x(2)$. Since $2 > 1$, the output at $t=1$ depends on the future input at $t=2$. (At $t=-1$, $y(-1) = x(-2)$, which is past, but causality must hold for **all** $t$.)
   - **Conclusion:** **Non-causal**.

4. **$y(t) = x(-t)$** (time-reversal system)
   - Test at $t = -2$: $y(-2) = x(2)$. Since $2 > -2$, it depends on a future input.
   - **Conclusion:** **Non-causal**.

5. **$y[n] = x[n]\,\cos(n + 5)$**
   - The $+5$ is inside the system's own time-varying coefficient $\cos(n+5)$, **not** inside the input $x[\cdot]$. At $n_0$, $y[n_0] = x[n_0]\cos(n_0+5)$ only uses $x[n_0]$.
   - **Conclusion:** **Causal** (in fact, static!).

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

> **[ INSERT FIGURE HERE ]**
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

#### Step-by-Step Worked Examples (Linearity)

**Example 1:** Test $y(t) = t\,x(t) + \dfrac{dx(t)}{dt}$ for linearity.
- Let $y_1(t) = \mathcal{T}\{x_1(t)\} = t\,x_1(t) + x_1'(t)$ and $y_2(t) = \mathcal{T}\{x_2(t)\} = t\,x_2(t) + x_2'(t)$.
- Apply combined input $x_3(t) = a_1 x_1(t) + a_2 x_2(t)$:
  $$\begin{aligned}
  y_3(t) &= \mathcal{T}\{a_1 x_1(t) + a_2 x_2(t)\} \\
  &= t\big[a_1 x_1(t) + a_2 x_2(t)\big] + \frac{d}{dt}\big[a_1 x_1(t) + a_2 x_2(t)\big] \\
  &= a_1\big[t\,x_1(t) + x_1'(t)\big] + a_2\big[t\,x_2(t) + x_2'(t)\big] \\
  &= a_1 y_1(t) + a_2 y_2(t).
  \end{aligned}$$
- **Conclusion:** **Linear** (note that time-varying coefficients like $t$ do not break linearity!).

**Example 2:** Test $y(t) = x^2(t)$ for linearity.
- Check homogeneity with $x_2(t) = a\,x_1(t)$:
  $$y_2(t) = \big(a\,x_1(t)\big)^2 = a^2 x_1^2(t) = a^2 y_1(t) \ne a\,y_1(t) \quad (\text{for } a \ne 0, 1).$$
- Also check additivity: $(x_1 + x_2)^2 = x_1^2 + x_2^2 + 2x_1 x_2 \ne x_1^2 + x_2^2$.
- **Conclusion:** **Non-linear** (fails both homogeneity and additivity).

**Example 3:** Test $y[n] = 3x[n] + 5$ for linearity.
- Check zero-input: if $x[n] = 0$, then $y[n] = 5 \ne 0$.
- **Conclusion:** **Non-linear** (incrementally linear).

**Example 4:** Test $y[n] = \operatorname{Re}\{x[n]\}$ for linearity.
- Additivity: $\operatorname{Re}\{x_1[n] + x_2[n]\} = \operatorname{Re}\{x_1[n]\} + \operatorname{Re}\{x_2[n]\}$ (holds).
- Homogeneity over $\mathbb{C}$: let $x[n] = 1$ (so $y[n] = 1$) and $a = j$. Then:
  $$\mathcal{T}\{j \cdot 1\} = \operatorname{Re}\{j\} = 0 \ne j\,\mathcal{T}\{1\} = j.$$
- **Conclusion:** **Non-linear** over $\mathbb{C}$ (though linear if restricted to real scalars $a \in \mathbb{R}$).

**Example 5:** Test $y(t) = x(t^2)$ for linearity.
- Let $x_3(t) = a_1 x_1(t) + a_2 x_2(t)$:
  $$y_3(t) = x_3(t^2) = a_1 x_1(t^2) + a_2 x_2(t^2) = a_1 y_1(t) + a_2 y_2(t).$$
- **Conclusion:** **Linear**.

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

> **[ INSERT FIGURE HERE ]**
> *Figure 2.7: Shift-before vs shift-after test for time invariance: passing $x(t - t_0)$ through $\mathcal{T}$ must yield the exact same signal as shifting $y(t)$ by $t_0$.*

#### Step-by-Step Worked Examples (Time Invariance)

**Example 1:** Test $y(t) = x^2(t) + 3x(t - 1)$.
1. **Shift before:** Let $x_1(t) = x(t - t_0)$. Then:
   $$y_1(t) = x_1^2(t) + 3x_1(t - 1) = x^2(t - t_0) + 3x(t - t_0 - 1).$$
2. **Shift after:** Replace $t \to t - t_0$ in $y(t)$:
   $$y(t - t_0) = x^2(t - t_0) + 3x\big((t - t_0) - 1\big) = x^2(t - t_0) + 3x(t - t_0 - 1).$$
3. **Compare:** $y_1(t) = y(t - t_0)$ for all $t_0$.
- **Conclusion:** **Time-invariant** (even though it is non-linear!).

**Example 2:** Test $y(t) = t\,x(t)$.
1. **Shift before:** $x_1(t) = x(t - t_0) \implies y_1(t) = t\,x_1(t) = t\,x(t - t_0)$.
2. **Shift after:** Replace $t \to t - t_0$ in $y(t) = t\,x(t)$:
   $$y(t - t_0) = (t - t_0)\,x(t - t_0).$$
3. **Compare:** $t\,x(t - t_0) \ne (t - t_0)\,x(t - t_0)$ for $t_0 \ne 0$.
- **Conclusion:** **Time-varying**.

**Example 3:** Test $y(t) = x(2t)$ (time compression).
1. **Shift before:** $x_1(t) = x(t - t_0) \implies y_1(t) = x_1(2t) = x(2t - t_0)$.
2. **Shift after:** Replace $t \to t - t_0$ in $y(t) = x(2t)$:
   $$y(t - t_0) = x\big(2(t - t_0)\big) = x(2t - 2t_0).$$
3. **Compare:** $x(2t - t_0) \ne x(2t - 2t_0)$ for $t_0 \ne 0$.
- **Conclusion:** **Time-varying**. *(Rule of thumb: time-scaling $x(at)$ with $a \ne 1$, time-reversal $x(-t)$, and downsampling $x[Mn]$ are always time-varying!)*

**Example 4:** Test $y[n] = x[2n]$ (DT downsampler by 2).
1. **Shift before:** $x_1[n] = x[n - n_0] \implies y_1[n] = x_1[2n] = x[2n - n_0]$.
2. **Shift after:** $y[n - n_0] = x[2(n - n_0)] = x[2n - 2n_0]$.
3. **Compare:** $y_1[n] \ne y[n - n_0]$ (for $n_0 = 1$, $y_1[0] = x[-1]$ whereas $y[-1] = x[-2]$).
- **Conclusion:** **Time-varying**.

> **Key Fact:** A system that is both **Linear** (2.2.4) and **Time-Invariant** (2.2.5) is called an **LTI system**. LTI systems are completely characterised by their impulse response $h(t)$ (or $h[n]$) via convolution.

---

### 2.2.6 Stable and Unstable Systems

#### Bounded Signals and BIBO Stability
A signal $x(t)$ (or $x[n]$) is **bounded** if its magnitude never exceeds some finite constant $M_x$:
$$|x(t)| \le M_x < \infty \quad \forall\, t \in \mathbb{R} \qquad \text{or} \qquad |x[n]| \le M_x < \infty \quad \forall\, n \in \mathbb{Z}$$

A system is **BIBO stable** (**B**ounded-**I**nput **B**ounded-**O**utput stable) if **every** bounded input produces a bounded output:
$$|x(t)| \le M_x < \infty \implies |y(t)| \le M_y < \infty \quad \forall\, t$$
(and similarly for DT). If **even one** bounded input produces an unbounded output ($|y(t)| \to \infty$), the system is **BIBO unstable**.

> **[ INSERT FIGURE HERE ]**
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

#### Step-by-Step Worked Examples (Stability)

1. **Ideal integrator:** $y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$
   - Impulse response: $h(t) = u(t)$, and $\int_{-\infty}^{\infty} |u(\tau)|\,d\tau = \int_0^\infty 1\,d\tau = \infty$.
   - Direct test: apply bounded input $x(t) = u(t)$ ($|x(t)| \le 1$). Then $y(t) = \int_0^t 1\,d\tau = t\,u(t) \to \infty$ as $t \to \infty$.
   - **Conclusion:** **BIBO Unstable**.

2. **Exponential LTI system:** $h[n] = a^n u[n]$
   - Check absolute summability:
     $$\sum_{n=-\infty}^{\infty} |h[n]| = \sum_{n=0}^{\infty} |a|^n = \begin{cases} \dfrac{1}{1 - |a|} < \infty, & |a| < 1 \\ \infty, & |a| \ge 1 \end{cases}$$
   - **Conclusion:** **BIBO Stable** for $|a| < 1$; **Unstable** for $|a| \ge 1$.

3. **Non-linear system:** $y(t) = e^{x(t)}$
   - Let $|x(t)| \le M_x < \infty$, meaning $-M_x \le x(t) \le M_x$ (for real $x$).
   - Since $e^u$ is monotonically increasing, $|y(t)| = e^{x(t)} \le e^{M_x} < \infty$.
   - **Conclusion:** **BIBO Stable**.

4. **Time-varying system:** $y(t) = t\,x(t)$
   - Choose bounded input $x(t) = u(t)$ ($|x(t)| \le 1$). Then $y(t) = t\,u(t) \to \infty$ as $t \to \infty$.
   - **Conclusion:** **BIBO Unstable**.

5. **Reciprocal system:** $y(t) = \dfrac{1}{x(t)}$
   - Choose bounded input $x(t) = e^{-|t|}$ ($|x(t)| \le 1$). Then $y(t) = e^{|t|} \to \infty$ as $t \to \infty$ (or $x(t) = 0$ immediately gives division by zero).
   - **Conclusion:** **BIBO Unstable**.

---

### 2.2.7 Invertible and Non-invertible Systems

#### Definition
A system $\mathcal{T}$ is **invertible** if distinct inputs always produce distinct outputs (i.e., $\mathcal{T}$ is a **one-to-one / injective** mapping):
$$x_1(t) \ne x_2(t) \implies \mathcal{T}\{x_1(t)\} \ne \mathcal{T}\{x_2(t)\}$$

Equivalently, there exists an **inverse system** $\mathcal{T}^{-1}$ such that cascading $\mathcal{T}$ followed by $\mathcal{T}^{-1}$ recovers the exact original input:
$$\mathcal{T}^{-1}\{\mathcal{T}\{x(t)\}\} = x(t)$$

> **[ INSERT FIGURE HERE ]**
> *Figure 2.9: Invertibility: cascading a system $\mathcal{T}$ with its inverse $\mathcal{T}^{-1}$ yields the identity system, recovering $x(t)$ from $y(t)$.*

- **How to prove invertibility:** Solve the input–output equation algebraically for $x(t)$ (or $x[n]$) in terms of $y(t)$ (or $y[n]$).
- **How to prove non-invertibility:** Find **two distinct inputs** $x_1 \ne x_2$ that produce the **exact same output** $y_1 = y_2$.

#### Step-by-Step Worked Examples (Invertibility)

1. **$y(t) = 2x(t) + 3$**
   - Solve for $x(t)$: $x(t) = \dfrac{1}{2}\big(y(t) - 3\big)$.
   - **Conclusion:** **Invertible**, with inverse system $\mathcal{T}^{-1}\{y(t)\} = \frac{1}{2}(y(t) - 3)$.

2. **$y(t) = x^2(t)$**
   - Consider $x_1(t) = 1$ and $x_2(t) = -1$. Both give $y(t) = 1$. Given $y(t)$, we cannot tell whether the input was $+x(t)$ or $-x(t)$.
   - **Conclusion:** **Non-invertible**.

3. **Ideal delay:** $y[n] = x[n - n_0]$
   - Shift $y[n]$ forward by $n_0$: $y[n + n_0] = x[(n + n_0) - n_0] = x[n]$.
   - **Conclusion:** **Invertible**, with inverse $x[n] = y[n + n_0]$ (an ideal advance). *Note: The inverse of a causal delay is a non-causal advance!*

4. **DT Accumulator:** $y[n] = \sum_{k=-\infty}^{n} x[k]$
   - Subtract $y[n-1]$ from $y[n]$:
     $$y[n] - y[n-1] = \sum_{k=-\infty}^{n} x[k] - \sum_{k=-\infty}^{n-1} x[k] = x[n].$$
   - **Conclusion:** **Invertible**, with inverse system being the **first-difference** $x[n] = y[n] - y[n-1]$.

5. **Ideal differentiator:** $y(t) = \dfrac{dx(t)}{dt}$
   - Consider $x_1(t) = \sin t$ and $x_2(t) = \sin t + 5$. Both produce $y(t) = \cos t$; the DC constant $5$ is permanently lost.
   - **Conclusion:** **Non-invertible** (unless initial condition $x(-\infty)$ is known).

6. **DT Downsampler:** $y[n] = x[2n]$
   - Any two signals that agree at even indices $n = 0, \pm 2, \pm 4, \ldots$ but differ at odd indices produce the exact same $y[n]$ (odd samples are discarded).
   - **Conclusion:** **Non-invertible**.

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

> **[ INSERT FIGURE HERE ]**
> *Figure 2.10: (a) Non-recursive FIR filter structure and its finite-duration impulse response $h[n]$; (b) Recursive IIR filter structure with feedback and its infinite-duration decaying impulse response $h[n]$.*

#### Worked Examples (FIR vs IIR)

**Example 1 (FIR):** $y[n] = \dfrac{1}{3}\big(x[n] + x[n-1] + x[n-2]\big)$
- Apply $x[n] = \delta[n]$:
  $$h[n] = \frac{1}{3}\big(\delta[n] + \delta[n-1] + \delta[n-2]\big) = \begin{cases} \frac{1}{3}, & n = 0, 1, 2 \\ 0, & \text{otherwise} \end{cases}$$
- Duration is finite (3 samples). Check stability: $\sum |h[n]| = \frac{1}{3} + \frac{1}{3} + \frac{1}{3} = 1 < \infty$.
- **Conclusion:** **FIR** (always BIBO stable).

**Example 2 (IIR):** $y[n] - a\,y[n-1] = x[n]$ (initially at rest: $y[n] = 0$ for $n < 0$)
- Apply $x[n] = \delta[n]$ and compute sample by sample using $h[n] = a\,h[n-1] + \delta[n]$:
  - $n = 0$: $h[0] = a\,h[-1] + \delta[0] = 0 + 1 = 1$
  - $n = 1$: $h[1] = a\,h[0] + \delta[1] = a(1) + 0 = a$
  - $n = 2$: $h[2] = a\,h[1] + \delta[2] = a(a) + 0 = a^2$
  - In general: $h[n] = a^n u[n]$.
- Since $a^n \ne 0$ for all $n \ge 0$ (when $a \ne 0$), $h[n]$ never terminates.
- **Conclusion:** **IIR** (BIBO stable if and only if $|a| < 1$).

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
