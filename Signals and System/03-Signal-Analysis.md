---
subject: "Signals and Systems"
topic: 3
status: figures-pending
tags:
  - ec
  - signals-and-systems
---

[[EC-Concepts|← Syllabus]] | [[02-Systems|← Previous]] | [[04-Fourier-Series|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 3: Signal Analysis

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Chapter 3 Signal Analysis))
    Motivation
      Linearity and Superposition
      Energy and Power Accounting
      Optimal MMSE Approximation
    Vector-to-Signal Analogy
      Inner Product and Norm
      Optimal Projection Constant
      Orthogonality Principle
      Graphical Area Evaluation
    Orthogonal Signal Space
      Mutually Orthogonal Basis
      Independent Coefficients
      Bessels Inequality
      Completeness and Parsevals Identity
    Complex Signal Space
      Conjugate Inner Product
      Non-negative Energy
      Complex Parsevals Identity
```

## 3.1 Introduction

In Chapter 1 and Chapter 2, we classified signals and studied how systems process them in the time domain. However, analyzing complex signals (such as speech, ECG, radar echoes, or communication waveforms) directly in the time domain is often difficult because arbitrary waveforms do not reveal their frequency content, bandwidth, or energy distribution at a glance.

**Signal analysis** is the systematic decomposition of a complicated signal into a linear combination of simpler, well-understood elementary signals (called **basis functions**), much like breaking a 3-D vector into its $x$-, $y$-, and $z$-components.

### Why decompose signals?
1. **Linearity & Superposition:** If an LTI system's response to each elementary basis signal $g_n(t)$ is known (say $y_n(t) = \mathcal{T}\{g_n(t)\}$), then for any input $f(t) = \sum_n c_n g_n(t)$, the output is immediately
   $$y(t) = \sum_n c_n y_n(t)$$
2. **Energy and Power Accounting:** When the basis signals are **mutually orthogonal**, the total energy (or power) of $f(t)$ splits cleanly into the sum of the energies (or powers) of its individual components, with zero cross-terms.
3. **Optimal Approximation & Compression:** If we keep only the $N$ largest components of $f(t)$, we obtain the best possible $N$-term approximation in the **minimum mean-square error (MMSE)** sense. This is the mathematical foundation of Fourier series, Fourier transforms, wavelets, JPEG/MP3 compression, and orthogonal frequency-division multiplexing (OFDM).

> **Key Idea:** Signal analysis generalizes the geometry of Euclidean vectors ($\mathbb{R}^2, \mathbb{R}^3, \mathbb{R}^N$) to the geometry of functions (infinite-dimensional vector spaces, or *Hilbert spaces*). Every concept—length, angle, orthogonality, projection, and Pythagoras' theorem—has an exact counterpart for signals.

---

## 3.2 Analogy between Vectors and Signals

To build intuition for signal spaces, we start with ordinary geometric vectors and translate every operation into the language of continuous-time real signals defined on an interval $[t_1, t_2]$.

### 3.2.1 Review of Vector Component (Projection)

Consider two vectors $\mathbf{A}_1$ and $\mathbf{A}_2$ in Euclidean space. Suppose we wish to approximate $\mathbf{A}_1$ as a scalar multiple of $\mathbf{A}_2$:

$$\mathbf{A}_1 \approx c_{12} \mathbf{A}_2$$

The **error vector** in this approximation is:

$$\mathbf{e} = \mathbf{A}_1 - c_{12} \mathbf{A}_2$$

How should we choose the scalar $c_{12}$ so that $c_{12}\mathbf{A}_2$ is the *best* approximation to $\mathbf{A}_1$?
Geometrically, the error vector $\mathbf{e}$ has the **minimum possible length** $\|\mathbf{e}\|$ when $\mathbf{e}$ is **perpendicular (orthogonal)** to $\mathbf{A}_2$:

$$\mathbf{e} \perp \mathbf{A}_2 \iff \mathbf{e} \cdot \mathbf{A}_2 = 0$$

![Figure 3.1](./assets/Figure-3.1.png)
> *Figure 3.1: Geometric projection of vector $\mathbf{A}_1$ onto $\mathbf{A}_2$. The approximation $c_{12}\mathbf{A}_2$ minimizes the length of the error vector $\mathbf{e} = \mathbf{A}_1 - c_{12}\mathbf{A}_2$ when $\mathbf{e}$ is perpendicular to $\mathbf{A}_2$.*

Let us prove this algebraically by minimizing $\|\mathbf{e}\|^2$ with respect to $c_{12}$:

$$\|\mathbf{e}\|^2 = \mathbf{e} \cdot \mathbf{e} = (\mathbf{A}_1 - c_{12}\mathbf{A}_2) \cdot (\mathbf{A}_1 - c_{12}\mathbf{A}_2)$$
$$\|\mathbf{e}\|^2 = \mathbf{A}_1 \cdot \mathbf{A}_1 - 2 c_{12} (\mathbf{A}_1 \cdot \mathbf{A}_2) + c_{12}^2 (\mathbf{A}_2 \cdot \mathbf{A}_2)$$

Differentiating with respect to $c_{12}$ and setting the derivative to zero:

$$\frac{d}{dc_{12}}\|\mathbf{e}\|^2 = -2(\mathbf{A}_1 \cdot \mathbf{A}_2) + 2 c_{12} (\mathbf{A}_2 \cdot \mathbf{A}_2) = 0$$

Solving for $c_{12}$:

$$c_{12} = \frac{\mathbf{A}_1 \cdot \mathbf{A}_2}{\mathbf{A}_2 \cdot \mathbf{A}_2} = \frac{\mathbf{A}_1 \cdot \mathbf{A}_2}{\|\mathbf{A}_2\|^2}$$

Since the second derivative $\frac{d^2}{dc_{12}^2}\|\mathbf{e}\|^2 = 2\|\mathbf{A}_2\|^2 > 0$ (for $\mathbf{A}_2 \ne \mathbf{0}$), this value of $c_{12}$ guarantees a strict minimum.

**Special Case — Orthogonal Vectors:**
If $\mathbf{A}_1$ and $\mathbf{A}_2$ are perpendicular ($\mathbf{A}_1 \cdot \mathbf{A}_2 = 0$), then $c_{12} = 0$: $\mathbf{A}_1$ has **zero component** along $\mathbf{A}_2$.

---

### 3.2.2 Signal Component (Projection of One Signal onto Another)

Now consider two real-valued continuous-time signals $f_1(t)$ and $f_2(t)$ defined over a time interval $[t_1, t_2]$. Suppose we wish to approximate $f_1(t)$ by a scalar multiple of $f_2(t)$ over $[t_1, t_2]$:

$$f_1(t) \approx c_{12} f_2(t), \qquad t_1 \le t \le t_2$$

The **error signal** is:

$$e(t) = f_1(t) - c_{12} f_2(t)$$

![Figure 3.2](./assets/Figure-3.2.png)
> *Figure 3.2: Approximating a signal $f_1(t)$ over $[t_1, t_2]$ by $c_{12}f_2(t)$, showing $f_1(t)$, the scaled component $c_{12}f_2(t)$, and the residual error signal $e(t) = f_1(t) - c_{12}f_2(t)$.*

#### Choosing an Error Criterion
We cannot simply minimize $\int_{t_1}^{t_2} e(t)\,dt$, because large positive and negative errors could cancel each other out, giving a zero integral even when $e(t)$ is huge! Instead, we square the error before integrating—just as we used $\|\mathbf{e}\|^2$ for vectors.

Define the **mean-square error (MSE)** $\varepsilon$ over the interval $[t_1, t_2]$ as:

$$\varepsilon = \frac{1}{t_2 - t_1} \int_{t_1}^{t_2} e^2(t)\,dt = \frac{1}{t_2 - t_1} \int_{t_1}^{t_2} \big[f_1(t) - c_{12} f_2(t)\big]^2\,dt$$

*(Note: Minimizing the MSE $\varepsilon$ is equivalent to minimizing the **error energy** $E_e = \int_{t_1}^{t_2} e^2(t)\,dt$, since $t_2 - t_1 > 0$ is a constant.)*

#### Step-by-Step Derivation of $c_{12}$
Expand the integrand:

$$\varepsilon = \frac{1}{t_2 - t_1} \int_{t_1}^{t_2} \Big[ f_1^2(t) - 2 c_{12} f_1(t) f_2(t) + c_{12}^2 f_2^2(t) \Big]\,dt$$

By linearity of integration:

$$\varepsilon = \frac{1}{t_2 - t_1} \left[ \int_{t_1}^{t_2} f_1^2(t)\,dt - 2 c_{12} \int_{t_1}^{t_2} f_1(t) f_2(t)\,dt + c_{12}^2 \int_{t_1}^{t_2} f_2^2(t)\,dt \right]$$

To find the value of $c_{12}$ that minimizes $\varepsilon$, differentiate $\varepsilon$ with respect to $c_{12}$ and set the result to zero:

$$\frac{d\varepsilon}{dc_{12}} = \frac{1}{t_2 - t_1} \left[ -2 \int_{t_1}^{t_2} f_1(t) f_2(t)\,dt + 2 c_{12} \int_{t_1}^{t_2} f_2^2(t)\,dt \right] = 0$$

Assuming $f_2(t)$ is not identically zero on $[t_1, t_2]$ (so $\int_{t_1}^{t_2} f_2^2(t)\,dt > 0$), we obtain:

$$c_{12} \int_{t_1}^{t_2} f_2^2(t)\,dt = \int_{t_1}^{t_2} f_1(t) f_2(t)\,dt$$

$$\boxed{c_{12} = \frac{\displaystyle\int_{t_1}^{t_2} f_1(t) f_2(t)\,dt}{\displaystyle\int_{t_1}^{t_2} f_2^2(t)\,dt}}$$

Check the second derivative to confirm this is a minimum:

$$\frac{d^2\varepsilon}{dc_{12}^2} = \frac{2}{t_2 - t_1} \int_{t_1}^{t_2} f_2^2(t)\,dt > 0$$

Indeed, $\varepsilon(c_{12})$ is an upward-opening parabola, so $c_{12}$ gives the **unique global minimum**.

#### Orthogonality of the Optimal Error Signal
Notice that the condition $\frac{d\varepsilon}{dc_{12}} = 0$ can also be rewritten as:

$$\int_{t_1}^{t_2} \big[f_1(t) - c_{12}f_2(t)\big] f_2(t)\,dt = 0 \implies \int_{t_1}^{t_2} e(t) f_2(t)\,dt = 0$$

This is the **Orthogonality Principle**: the optimal error signal $e(t)$ is orthogonal to the approximating signal $f_2(t)$ over $[t_1, t_2]$—an exact counterpart of $\mathbf{e} \cdot \mathbf{A}_2 = 0$!

---

### 3.2.3 Orthogonal Signals and the Complete Vector–Signal Dictionary

If $c_{12} = 0$, then $f_1(t)$ contains **no component** of $f_2(t)$ over $[t_1, t_2]$. From the formula for $c_{12}$ (assuming $\int_{t_1}^{t_2} f_2^2(t)\,dt \ne 0$), this occurs if and only if:

$$\int_{t_1}^{t_2} f_1(t) f_2(t)\,dt = 0$$

Two real signals $f_1(t)$ and $f_2(t)$ satisfying this condition are said to be **mutually orthogonal over the interval $[t_1, t_2]$**.

```mermaid
flowchart LR
  subgraph V["Euclidean Vector Space"]
    V1["Vectors A1 and A2"] --> V2["Dot Product A1 . A2"]
    V2 --> V3["Projection c12 = Dot / NormSq"]
    V3 --> V4["Error e orthogonal to A2"]
  end
  subgraph S["Signal Space on t1 to t2"]
    S1["Signals f1 and f2"] --> S2["Integral of f1 times f2"]
    S2 --> S3["Projection c12 = Integral / Energy"]
    S3 --> S4["Error e orthogonal to f2"]
  end
  V1 -. "Analogy" .-> S1
  V2 -. "Analogy" .-> S2
  V3 -. "Analogy" .-> S3
  V4 -. "Analogy" .-> S4
```

| Concept | Vector Space ($\mathbb{R}^N$) | Signal Space on $[t_1, t_2]$ |
|---|---|---|
| **Object** | Vector $\mathbf{A}$ | Function $f(t)$ |
| **Inner (Dot) Product** | $\mathbf{A}_1 \cdot \mathbf{A}_2 = \sum_{k=1}^N A_{1k} A_{2k}$ | $\langle f_1, f_2 \rangle = \displaystyle\int_{t_1}^{t_2} f_1(t) f_2(t)\,dt$ |
| **Squared Norm / Energy** | $\|\mathbf{A}\|^2 = \mathbf{A} \cdot \mathbf{A}$ | $E_f = \|f\|^2 = \displaystyle\int_{t_1}^{t_2} f^2(t)\,dt$ |
| **Approximation** | $\mathbf{A}_1 \approx c_{12} \mathbf{A}_2$ | $f_1(t) \approx c_{12} f_2(t)$ |
| **Error** | $\mathbf{e} = \mathbf{A}_1 - c_{12}\mathbf{A}_2$ | $e(t) = f_1(t) - c_{12}f_2(t)$ |
| **Projection Constant** | $c_{12} = \dfrac{\mathbf{A}_1 \cdot \mathbf{A}_2}{\mathbf{A}_2 \cdot \mathbf{A}_2}$ | $c_{12} = \dfrac{\int_{t_1}^{t_2} f_1(t) f_2(t)\,dt}{\int_{t_1}^{t_2} f_2^2(t)\,dt}$ |
| **Orthogonality Condition** | $\mathbf{A}_1 \cdot \mathbf{A}_2 = 0$ | $\displaystyle\int_{t_1}^{t_2} f_1(t) f_2(t)\,dt = 0$ |

> [!important] Key Fact
> Orthogonality of two signals is always defined **with respect to a specific interval $[t_1, t_2]$**. Two signals that are orthogonal on $[0, 2\pi]$ (e.g., $\sin t$ and $\cos t$) may *not* be orthogonal on $[0, \pi/2]$: $\int_0^{\pi/2} \sin t \cos t\,dt = \tfrac{1}{2} \ne 0$.

---

## 3.3 Graphical Evaluation of a Component of One Function in the Other

When $f_1(t)$ and $f_2(t)$ are piecewise-linear or piecewise-constant signals (such as rectangular pulses, step functions, ramps, or Walsh functions), we can compute $c_{12}$ **graphically** without tedious symbolic integration by interpreting definite integrals as **signed areas**.

### Step-by-Step Graphical Procedure
To evaluate $c_{12} = \dfrac{\int_{t_1}^{t_2} f_1(t) f_2(t)\,dt}{\int_{t_1}^{t_2} f_2^2(t)\,dt}$ graphically:

1. **Plot $f_1(t)$ and $f_2(t)$** aligned on the same time axis over $[t_1, t_2]$.
2. **Construct the product waveform $p(t) = f_1(t) f_2(t)$:** Multiply the two waveforms point-by-point on each sub-interval where both are smooth/simple.
3. **Compute the numerator $I_{\text{num}} = \int_{t_1}^{t_2} f_1(t) f_2(t)\,dt$:** Find the net **signed area** under $p(t)$ (areas above the $t$-axis are positive; areas below are negative).
4. **Construct the squared waveform $f_2^2(t)$** and compute the denominator $I_{\text{den}} = \int_{t_1}^{t_2} f_2^2(t)\,dt$ as the total area under $f_2^2(t)$ (always positive).
5. **Divide:** $c_{12} = \dfrac{I_{\text{num}}}{I_{\text{den}}}$.

![Figure 3.3](./assets/Figure-3.3.png)
> *Figure 3.3: Graphical evaluation of $c_{12}$ for a triangular/ramp signal $f_1(t)$ projected onto a bipolar rectangular pulse $f_2(t)$ over $[0, 2]$. Shown vertically aligned: $f_1(t)$, $f_2(t)$, the product $f_1(t)f_2(t)$ with shaded positive/negative areas, and $f_2^2(t)$.*

---

## 3.4 Orthogonal Vector Space

So far we approximated a vector $\mathbf{A}_1$ using *one* vector $\mathbf{A}_2$. In general, a single vector cannot represent an arbitrary vector without error. To represent any vector in an $N$-dimensional space, we need a set of $N$ **mutually orthogonal vectors**.

### Definition
A set of $N$ non-zero vectors $\{\mathbf{x}_1, \mathbf{x}_2, \ldots, \mathbf{x}_N\}$ forms an **orthogonal vector set** if every pair of distinct vectors in the set is perpendicular:

$$\mathbf{x}_m \cdot \mathbf{x}_n = \begin{cases} 0, & m \ne n \\ \|\mathbf{x}_n\|^2 = K_n, & m = n \end{cases} \qquad \text{or compactly:} \quad \mathbf{x}_m \cdot \mathbf{x}_n = K_n \delta_{mn}$$

where $\delta_{mn}$ is the **Kronecker delta** ($\delta_{mn} = 1$ if $m = n$, and $0$ if $m \ne n$).
- If $K_n = 1$ for all $n$ (every basis vector has unit length), the set is called **orthonormal**.

![Figure 3.4](./assets/Figure-3.4.png)
> *Figure 3.4: A 3-D orthogonal vector space with mutually perpendicular basis vectors $\mathbf{x}_1, \mathbf{x}_2, \mathbf{x}_3$, showing an arbitrary vector $\mathbf{A}$ decomposed as $\mathbf{A} = c_1\mathbf{x}_1 + c_2\mathbf{x}_2 + c_3\mathbf{x}_3$.*

### Expansion of an Arbitrary Vector
Suppose we approximate an arbitrary vector $\mathbf{A}$ as a linear combination of the $N$ mutually orthogonal vectors:

$$\mathbf{A} = c_1 \mathbf{x}_1 + c_2 \mathbf{x}_2 + \cdots + c_N \mathbf{x}_N + \mathbf{e} = \sum_{n=1}^{N} c_n \mathbf{x}_n + \mathbf{e}$$

If $\{\mathbf{x}_1, \ldots, \mathbf{x}_N\}$ **spans** the space (a **complete** basis for that $N$-dimensional space, such as $\{\hat{\mathbf{i}}, \hat{\mathbf{j}}, \hat{\mathbf{k}}\}$ in $\mathbb{R}^3$), then the error vector is $\mathbf{e} = \mathbf{0}$ and the representation is exact:

$$\mathbf{A} = \sum_{n=1}^{N} c_n \mathbf{x}_n$$

To find any coefficient $c_k$, take the dot product of both sides with $\mathbf{x}_k$:

$$\mathbf{A} \cdot \mathbf{x}_k = \left(\sum_{n=1}^{N} c_n \mathbf{x}_n\right) \cdot \mathbf{x}_k = \sum_{n=1}^{N} c_n (\mathbf{x}_n \cdot \mathbf{x}_k)$$

Because $\mathbf{x}_n \cdot \mathbf{x}_k = 0$ for all $n \ne k$, every term in the sum vanishes except $n = k$:

$$\mathbf{A} \cdot \mathbf{x}_k = c_k (\mathbf{x}_k \cdot \mathbf{x}_k) = c_k K_k \implies \boxed{c_k = \frac{\mathbf{A} \cdot \mathbf{x}_k}{\mathbf{x}_k \cdot \mathbf{x}_k} = \frac{\mathbf{A} \cdot \mathbf{x}_k}{K_k}}$$

> **Key Advantage of Orthogonality:** Each coefficient $c_k$ depends **only** on $\mathbf{A}$ and $\mathbf{x}_k$—it is completely independent of all other basis vectors $\mathbf{x}_n$ ($n \ne k$). If we add more orthogonal vectors to improve an approximation, the previously computed coefficients $c_1, \ldots, c_N$ **do not change**! (For a non-orthogonal basis, adding a new vector would force us to solve a coupled system of linear equations all over again.)

---

## 3.5 Orthogonal Signal Space

We now extend the concept of an orthogonal vector space directly to continuous-time signals on an interval $[t_1, t_2]$.

A set of real-valued signals $\{g_1(t), g_2(t), \ldots, g_N(t)\}$ is said to be **mutually orthogonal** over the interval $[t_1, t_2]$ if:

$$\int_{t_1}^{t_2} g_m(t) g_n(t)\,dt = \begin{cases} 0, & m \ne n \\ K_n, & m = n \end{cases} = K_n \delta_{mn}$$

where $K_n = \int_{t_1}^{t_2} g_n^2(t)\,dt > 0$ is the energy of the $n$-th basis signal $g_n(t)$ over $[t_1, t_2]$.
- If $K_n = 1$ for all $n$, the set $\{g_n(t)\}$ is **orthonormal** on $[t_1, t_2]$.

```mermaid
flowchart TD
  A["Given Signal f and Interval t1 to t2"] --> B["Select Orthogonal Basis g1 to gN"]
  B --> C["Compute Basis Energies Kn"]
  C --> D["Compute Independent Coefficients cn"]
  D --> E["Form N-Term Approximation fN"]
  E --> F["Evaluate Minimum MSE and Bessels Inequality"]
  F --> G{"Is Basis Complete as N approaches infinity?"}
  G -- "Yes" --> H["MSE approaches 0 and Parsevals Identity Holds"]
  G -- "No" --> I["Residual Error Remains and Bessels Inequality is Strict"]
```

![Figure 3.5](./assets/Figure-3.5.png)
> *Figure 3.5: The first four Walsh functions $W_0(t), W_1(t), W_2(t), W_3(t)$ on $[0, 1]$, illustrating a mutually orthogonal (in fact orthonormal) set of piecewise-constant signals taking values $\pm 1$.*

---

### 3.5.1 Approximation of a Function by a Set of Mutually Orthogonal Functions

Suppose we wish to approximate an arbitrary real signal $f(t)$ over $[t_1, t_2]$ by a linear combination of $N$ mutually orthogonal functions $\{g_1(t), g_2(t), \ldots, g_N(t)\}$:

$$f(t) \approx f_N(t) = \sum_{n=1}^{N} c_n g_n(t), \qquad t_1 \le t \le t_2$$

The approximation error is:

$$e_N(t) = f(t) - \sum_{n=1}^{N} c_n g_n(t)$$

Our goal is to choose the coefficients $c_1, c_2, \ldots, c_N$ to minimize the **mean-square error** $\varepsilon_N$:

$$\varepsilon_N = \frac{1}{t_2 - t_1} \int_{t_1}^{t_2} \left[ f(t) - \sum_{n=1}^{N} c_n g_n(t) \right]^2\,dt$$

#### Complete Step-by-Step Derivation of $c_n$
Expand the square inside the integral:

$$\left[ f(t) - \sum_{n=1}^{N} c_n g_n(t) \right]^2 = f^2(t) - 2 f(t) \sum_{n=1}^{N} c_n g_n(t) + \left(\sum_{n=1}^{N} c_n g_n(t)\right)\left(\sum_{m=1}^{N} c_m g_m(t)\right)$$

Integrate term-by-term over $[t_1, t_2]$:

$$\int_{t_1}^{t_2} e_N^2(t)\,dt = \int_{t_1}^{t_2} f^2(t)\,dt - 2 \sum_{n=1}^{N} c_n \int_{t_1}^{t_2} f(t) g_n(t)\,dt + \sum_{n=1}^{N} \sum_{m=1}^{N} c_n c_m \int_{t_1}^{t_2} g_n(t) g_m(t)\,dt$$

Now apply the **orthogonality condition** $\int_{t_1}^{t_2} g_n(t) g_m(t)\,dt = K_n \delta_{mn}$: in the double sum, every cross-term ($m \ne n$) is zero, leaving only the diagonal terms ($m = n$):

$$\int_{t_1}^{t_2} e_N^2(t)\,dt = \int_{t_1}^{t_2} f^2(t)\,dt - 2 \sum_{n=1}^{N} c_n \int_{t_1}^{t_2} f(t) g_n(t)\,dt + \sum_{n=1}^{N} c_n^2 K_n$$

Thus, the mean-square error is:

$$\varepsilon_N(c_1, \ldots, c_N) = \frac{1}{t_2 - t_1} \left[ \int_{t_1}^{t_2} f^2(t)\,dt - 2 \sum_{n=1}^{N} c_n \int_{t_1}^{t_2} f(t) g_n(t)\,dt + \sum_{n=1}^{N} c_n^2 K_n \right]$$

To minimize $\varepsilon_N$, take the partial derivative with respect to an arbitrary coefficient $c_k$ ($k \in \{1, 2, \ldots, N\}$) and set it to zero:

$$\frac{\partial \varepsilon_N}{\partial c_k} = \frac{1}{t_2 - t_1} \left[ -2 \int_{t_1}^{t_2} f(t) g_k(t)\,dt + 2 c_k K_k \right] = 0$$

Solving for $c_k$:

$$2 c_k K_k = 2 \int_{t_1}^{t_2} f(t) g_k(t)\,dt \implies \boxed{c_k = \frac{1}{K_k} \int_{t_1}^{t_2} f(t) g_k(t)\,dt = \frac{\displaystyle\int_{t_1}^{t_2} f(t) g_k(t)\,dt}{\displaystyle\int_{t_1}^{t_2} g_k^2(t)\,dt}}$$

Verify that this is a minimum using the second partial derivative:

$$\frac{\partial^2 \varepsilon_N}{\partial c_k^2} = \frac{2 K_k}{t_2 - t_1} > 0$$

and all mixed partial derivatives $\frac{\partial^2 \varepsilon_N}{\partial c_k \partial c_j} = 0$ for $j \ne k$, so the Hessian matrix is diagonal with strictly positive entries. Therefore, this choice of $\{c_k\}$ yields the **unique global minimum** of $\varepsilon_N$.

---

### 3.5.2 Evaluation of Mean Square Error

Now let us substitute the optimal coefficients $c_n = \frac{1}{K_n} \int_{t_1}^{t_2} f(t) g_n(t)\,dt$ back into our expression for $\varepsilon_N$ to find the **minimum mean-square error**.

Notice that from the formula for $c_n$, we have:

$$\int_{t_1}^{t_2} f(t) g_n(t)\,dt = c_n K_n$$

Substitute this into the expression for $\varepsilon_N$:

$$\varepsilon_N = \frac{1}{t_2 - t_1} \left[ \int_{t_1}^{t_2} f^2(t)\,dt - 2 \sum_{n=1}^{N} c_n (c_n K_n) + \sum_{n=1}^{N} c_n^2 K_n \right]$$

Combine the two sums ($-2 + 1 = -1$):

$$\boxed{\varepsilon_N = \frac{1}{t_2 - t_1} \left[ \int_{t_1}^{t_2} f^2(t)\,dt - \sum_{n=1}^{N} c_n^2 K_n \right]}$$

#### Alternative Derivation (Completing the Square)
Even without calculus, we can complete the square in $\varepsilon_N$:

$$\varepsilon_N = \frac{1}{t_2 - t_1} \left[ \int_{t_1}^{t_2} f^2(t)\,dt + \sum_{n=1}^{N} K_n \left( c_n - \frac{1}{K_n}\int_{t_1}^{t_2} f(t) g_n(t)\,dt \right)^2 - \sum_{n=1}^{N} \frac{1}{K_n}\left(\int_{t_1}^{t_2} f(t) g_n(t)\,dt\right)^2 \right]$$

Since $K_n > 0$, the middle term is always $\ge 0$ and is minimized (set to $0$) precisely when $c_n = \frac{1}{K_n}\int_{t_1}^{t_2} f(t)g_n(t)\,dt$.

#### Bessel's Inequality
Because the integrand $e_N^2(t) \ge 0$ everywhere, the mean-square error must be non-negative:

$$\varepsilon_N \ge 0 \implies \int_{t_1}^{t_2} f^2(t)\,dt - \sum_{n=1}^{N} c_n^2 K_n \ge 0$$

Rearranging gives **Bessel's Inequality**:

$$\boxed{\sum_{n=1}^{N} c_n^2 K_n \le \int_{t_1}^{t_2} f^2(t)\,dt}$$

**Physical Interpretation:**
- $\int_{t_1}^{t_2} f^2(t)\,dt$ is the **total energy** of $f(t)$ on $[t_1, t_2]$.
- $c_n^2 K_n = \int_{t_1}^{t_2} [c_n g_n(t)]^2\,dt$ is the **energy of the $n$-th orthogonal component**.
- Bessel's inequality states that the sum of the energies of any finite number $N$ of orthogonal components can **never exceed** the total energy of the signal!
- Furthermore, because $c_n^2 K_n \ge 0$, adding more terms ($N \to N+1$) can **only decrease or leave unchanged** the mean-square error: $\varepsilon_{N+1} \le \varepsilon_N$.

---

### 3.5.3 Representation of a Function by a Closed or a Complete Set of Mutually Orthogonal Functions

An infinite mutually orthogonal set $\{g_1(t), g_2(t), \ldots\}$ on $[t_1, t_2]$ is said to be **closed** or **complete** if there is no non-zero finite-energy signal $f(t)$ on $[t_1, t_2]$ that is orthogonal to *every* $g_n(t)$ in the set. Equivalently, for every finite-energy signal $f(t)$ on $[t_1, t_2]$, the mean-square error vanishes as $N \to \infty$:

$$\lim_{N \to \infty} \varepsilon_N = \lim_{N \to \infty} \frac{1}{t_2 - t_1} \int_{t_1}^{t_2} \left[ f(t) - \sum_{n=1}^{N} c_n g_n(t) \right]^2\,dt = 0$$

When this holds, we say the series **converges in the mean** to $f(t)$, and we write:

$$f(t) = \sum_{n=1}^{\infty} c_n g_n(t), \qquad t_1 \le t \le t_2$$

where $c_n = \frac{1}{K_n} \int_{t_1}^{t_2} f(t) g_n(t)\,dt$.

*(Note on pointwise vs. mean-square convergence: Convergence in the mean ($\varepsilon_N \to 0$) allows $f(t)$ and $\sum_{n=1}^\infty c_n g_n(t)$ to differ at isolated points, such as jump discontinuities, because isolated points have zero area/energy.)*

#### Parseval's Identity (Energy / Power Theorem for Orthogonal Signal Spaces)
Setting $\lim_{N \to \infty} \varepsilon_N = 0$ in the MSE formula from Section 3.5.2:

$$\frac{1}{t_2 - t_1} \left[ \int_{t_1}^{t_2} f^2(t)\,dt - \sum_{n=1}^{\infty} c_n^2 K_n \right] = 0$$

we obtain **Parseval's Identity**:

$$\boxed{\int_{t_1}^{t_2} f^2(t)\,dt = \sum_{n=1}^{\infty} c_n^2 K_n}$$

Or, dividing both sides by $t_2 - t_1$ (average power over $[t_1, t_2]$):

$$\frac{1}{t_2 - t_1} \int_{t_1}^{t_2} f^2(t)\,dt = \sum_{n=1}^{\infty} c_n^2 \left(\frac{K_n}{t_2 - t_1}\right)$$

**Special Case — Orthonormal Basis ($K_n = 1$):**

$$\int_{t_1}^{t_2} f^2(t)\,dt = \sum_{n=1}^{\infty} c_n^2$$

This is the infinite-dimensional **Pythagorean Theorem**: the squared length (energy) of $f(t)$ equals the sum of the squares of its orthogonal coordinates.

#### Important Complete Orthogonal Sets in Engineering
| Orthogonal Set | Interval | $K_n$ | Applications |
|---|---|---|---|
| **Trigonometric Sinusoids** $\{1, \cos n\omega_0 t, \sin n\omega_0 t\}$ | $[t_0, t_0 + T]$, $T = \frac{2\pi}{\omega_0}$ | $T$ for $n=0$; $\frac{T}{2}$ for $n \ge 1$ | Trigonometric Fourier Series (Chapter 4) |
| **Complex Exponentials** $\{e^{jn\omega_0 t}\}_{n=-\infty}^\infty$ | $[t_0, t_0 + T]$ | $T$ | Exponential Fourier Series, LTI frequency response |
| **Walsh Functions** $\{W_n(t)\}_{n=0}^\infty$ | $[0, 1]$ | $1$ | Digital communications, CDMA, fast Hadamard transform |
| **Legendre Polynomials** $\{P_n(t)\}_{n=0}^\infty$ | $[-1, 1]$ | $\frac{2}{2n+1}$ | Antenna radiation, spherical harmonics |

![Figure 3.6](./assets/Figure-3.6.png)
> *Figure 3.6: Sinusoidal approximation of the bipolar square wave $f(t)$ on $[0, 2\pi]$ using 1 term ($\frac{4}{\pi}\sin t$), 2 terms ($\frac{4}{\pi}\sin t + \frac{4}{3\pi}\sin 3t$), and 3 terms ($\frac{4}{\pi}\sin t + \frac{4}{3\pi}\sin 3t + \frac{4}{5\pi}\sin 5t$), along with the corresponding error signals $e_N(t)$.*

![Figure 3.7](./assets/Figure-3.7.png)
> *Figure 3.7: Mean-square error $\varepsilon_N$ versus number of sinusoidal harmonics $N$ for the square-wave approximation, showing monotonic decay from $0.1894$ ($1$ term) toward $0$ as $N \to \infty$.*

![Figure 3.8](./assets/Figure-3.8.png)
> *Figure 3.8: Approximation of $f(t) = \sin(\pi t)$ on $[0, 1]$ by Walsh functions $W_0(t)$ and $W_1(t)$, showing the constant/staircase approximation $\frac{2}{\pi}W_0(t)$ and the residual error $e(t)$.*

---

## 3.6 Orthogonality in Complex Functions

In Signals and Systems, we frequently work with **complex-valued signals**, most notably the complex exponential $e^{j\omega t} = \cos\omega t + j\sin\omega t$. We must carefully generalize our definitions of energy, inner product, and orthogonality to complex functions.

### Why Complex Conjugation is Essential
If we naively defined the energy of a complex signal $f(t)$ as $\int_{t_1}^{t_2} f^2(t)\,dt$, the result could be negative or complex! For example, if $f(t) = j$, then $f^2(t) = -1 < 0$, which makes no physical sense for energy.

Instead, the **instantaneous power** / squared magnitude of a complex signal is $|f(t)|^2 = f(t) f^*(t) \ge 0$, where $f^*(t)$ denotes the **complex conjugate** of $f(t)$. Thus, the energy of $f(t)$ over $[t_1, t_2]$ is:

$$E_f = \int_{t_1}^{t_2} |f(t)|^2\,dt = \int_{t_1}^{t_2} f(t) f^*(t)\,dt \ge 0$$

### Complex Inner Product and Orthogonality
Accordingly, the **complex inner product** of two complex functions $f_1(t)$ and $f_2(t)$ over $[t_1, t_2]$ is defined with conjugation on the second function:

$$\langle f_1, f_2 \rangle = \int_{t_1}^{t_2} f_1(t) f_2^*(t)\,dt$$

Two complex functions $f_1(t)$ and $f_2(t)$ are **orthogonal** over $[t_1, t_2]$ if:

$$\boxed{\int_{t_1}^{t_2} f_1(t) f_2^*(t)\,dt = 0 \qquad \left(\text{equivalently, } \int_{t_1}^{t_2} f_1^*(t) f_2(t)\,dt = 0\right)}$$

*(Since $\int f_1^*(t)f_2(t)\,dt = \left[\int f_1(t)f_2^*(t)\,dt\right]^*$, one integral is zero if and only if the other is zero.)*

---

### Step-by-Step Derivation of Complex Projection Constant $c_{12}$
Suppose we approximate a complex signal $f_1(t)$ over $[t_1, t_2]$ by $c_{12} f_2(t)$, where $c_{12} = a + jb$ is in general a **complex** scalar. The mean-square error is:

$$\varepsilon = \frac{1}{t_2 - t_1} \int_{t_1}^{t_2} |f_1(t) - c_{12} f_2(t)|^2\,dt$$

Using $|z|^2 = z z^*$:

$$|f_1(t) - c_{12} f_2(t)|^2 = \big[f_1(t) - c_{12} f_2(t)\big] \big[f_1^*(t) - c_{12}^* f_2^*(t)\big]$$
$$= |f_1(t)|^2 - c_{12} f_2(t) f_1^*(t) - c_{12}^* f_1(t) f_2^*(t) + |c_{12}|^2 |f_2(t)|^2$$

Substitute $c_{12} = a + jb$, $c_{12}^* = a - jb$, and $|c_{12}|^2 = a^2 + b^2$, and denote $I_{12} = \int_{t_1}^{t_2} f_1(t) f_2^*(t)\,dt = \alpha + j\beta$ (so $\int_{t_1}^{t_2} f_2(t) f_1^*(t)\,dt = I_{12}^* = \alpha - j\beta$) and $E_2 = \int_{t_1}^{t_2} |f_2(t)|^2\,dt$:

$$\varepsilon(a, b) = \frac{1}{t_2 - t_1} \Big[ E_1 - (a + jb)(\alpha - j\beta) - (a - jb)(\alpha + j\beta) + (a^2 + b^2) E_2 \Big]$$

Expand the middle terms: $(a+jb)(\alpha-j\beta) + (a-jb)(\alpha+j\beta) = 2(a\alpha + b\beta)$. Therefore:

$$\varepsilon(a, b) = \frac{1}{t_2 - t_1} \Big[ E_1 - 2a\alpha - 2b\beta + (a^2 + b^2) E_2 \Big]$$

Differentiate with respect to $a$ and $b$ and set both to zero:

$$\frac{\partial \varepsilon}{\partial a} = \frac{1}{t_2 - t_1} (-2\alpha + 2a E_2) = 0 \implies a = \frac{\alpha}{E_2}$$
$$\frac{\partial \varepsilon}{\partial b} = \frac{1}{t_2 - t_1} (-2\beta + 2b E_2) = 0 \implies b = \frac{\beta}{E_2}$$

Combining $c_{12} = a + jb = \frac{\alpha + j\beta}{E_2} = \frac{I_{12}}{E_2}$:

$$\boxed{c_{12} = \frac{\displaystyle\int_{t_1}^{t_2} f_1(t) f_2^*(t)\,dt}{\displaystyle\int_{t_1}^{t_2} |f_2(t)|^2\,dt}}$$

*(Note the order of conjugation: $f_1(t)$ is unconjugated and $f_2^*(t)$ is conjugated!)*

---

### Orthogonal Set of Complex Functions and Complex Parseval's Identity

A set of complex functions $\{g_1(t), g_2(t), \ldots\}$ is **mutually orthogonal** on $[t_1, t_2]$ if:

$$\int_{t_1}^{t_2} g_m(t) g_n^*(t)\,dt = \begin{cases} 0, & m \ne n \\ K_n, & m = n \end{cases} = K_n \delta_{mn}$$

where $K_n = \int_{t_1}^{t_2} |g_n(t)|^2\,dt > 0$ is real and positive.

For any finite-energy complex signal $f(t)$ approximated by $\sum_{n=1}^N c_n g_n(t)$:
1. **Optimal Expansion Coefficients:**
   $$c_n = \frac{1}{K_n} \int_{t_1}^{t_2} f(t) g_n^*(t)\,dt$$
2. **Minimum Mean-Square Error:**
   $$\varepsilon_N = \frac{1}{t_2 - t_1} \left[ \int_{t_1}^{t_2} |f(t)|^2\,dt - \sum_{n=1}^{N} |c_n|^2 K_n \right]$$
3. **Complex Bessel's Inequality:**
   $$\sum_{n=1}^{N} |c_n|^2 K_n \le \int_{t_1}^{t_2} |f(t)|^2\,dt$$
4. **Completeness and Complex Parseval's Identity** (when $\lim_{N\to\infty}\varepsilon_N = 0$):
   $$f(t) = \sum_{n=1}^{\infty} c_n g_n(t), \qquad \boxed{\int_{t_1}^{t_2} |f(t)|^2\,dt = \sum_{n=1}^{\infty} |c_n|^2 K_n}$$

![Figure 3.9](./assets/Figure-3.9.png)
> *Figure 3.9: Complex-plane (Argand) interpretation of $e^{jk\omega_0 t}$ as a phasor rotating on the unit circle. Over one fundamental period $T = 2\pi/\omega_0$, the phasor completes $|k|$ full revolutions ($k = m - n \ne 0$), so its net vector sum (integral) is zero.*

---

## Chapter 3 Summary & Key Takeaways

1. **Vector–Signal Analogy:** Inner product $\leftrightarrow \int_{t_1}^{t_2} f_1(t) f_2(t)\,dt$; squared norm $\leftrightarrow \int_{t_1}^{t_2} f^2(t)\,dt$; orthogonality $\leftrightarrow \int_{t_1}^{t_2} f_1(t) f_2(t)\,dt = 0$.
2. **Optimal Projection:** Approximating $f_1(t) \approx c_{12} f_2(t)$ minimizes the MSE when $c_{12} = \frac{\int_{t_1}^{t_2} f_1(t)f_2(t)\,dt}{\int_{t_1}^{t_2} f_2^2(t)\,dt}$, making the error $e(t)$ orthogonal to $f_2(t)$.
3. **Orthogonal Expansion:** For a mutually orthogonal set $\{g_n(t)\}$ with $\int_{t_1}^{t_2} g_m(t)g_n(t)\,dt = K_n \delta_{mn}$, each optimal coefficient is independent: $c_n = \frac{1}{K_n}\int_{t_1}^{t_2} f(t)g_n(t)\,dt$.
4. **Bessel vs. Parseval:** For any finite $N$, $\sum_{n=1}^N c_n^2 K_n \le \int_{t_1}^{t_2} f^2(t)\,dt$ (**Bessel's inequality**). If the set is complete, equality holds as $N \to \infty$: $\sum_{n=1}^\infty c_n^2 K_n = \int_{t_1}^{t_2} f^2(t)\,dt$ (**Parseval's identity**).
5. **Complex Signals:** Always conjugate the second factor in the inner product: $\int_{t_1}^{t_2} f_1(t) f_2^*(t)\,dt$, and use $|c_n|^2$ in Bessel's inequality and Parseval's identity.

---

[[EC-Concepts|← Syllabus]] | [[02-Systems|← Previous]] | [[04-Fourier-Series|Next →]] | [[CHEATSHEET|Cheat Sheet]]
