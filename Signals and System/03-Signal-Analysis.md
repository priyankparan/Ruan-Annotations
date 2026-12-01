# Chapter 3: Signal Analysis

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see a block like **[ INSERT FIGURE HERE ]** followed by an italic caption. Insert the image at that spot.

---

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

> **[ INSERT FIGURE HERE ]**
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

> **[ INSERT FIGURE HERE ]**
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

| Concept | Vector Space ($\mathbb{R}^N$) | Signal Space on $[t_1, t_2]$ |
|---|---|---|
| **Object** | Vector $\mathbf{A}$ | Function $f(t)$ |
| **Inner (Dot) Product** | $\mathbf{A}_1 \cdot \mathbf{A}_2 = \sum_{k=1}^N A_{1k} A_{2k}$ | $\langle f_1, f_2 \rangle = \displaystyle\int_{t_1}^{t_2} f_1(t) f_2(t)\,dt$ |
| **Squared Norm / Energy** | $\|\mathbf{A}\|^2 = \mathbf{A} \cdot \mathbf{A}$ | $E_f = \|f\|^2 = \displaystyle\int_{t_1}^{t_2} f^2(t)\,dt$ |
| **Approximation** | $\mathbf{A}_1 \approx c_{12} \mathbf{A}_2$ | $f_1(t) \approx c_{12} f_2(t)$ |
| **Error** | $\mathbf{e} = \mathbf{A}_1 - c_{12}\mathbf{A}_2$ | $e(t) = f_1(t) - c_{12}f_2(t)$ |
| **Projection Constant** | $c_{12} = \dfrac{\mathbf{A}_1 \cdot \mathbf{A}_2}{\mathbf{A}_2 \cdot \mathbf{A}_2}$ | $c_{12} = \dfrac{\int_{t_1}^{t_2} f_1(t) f_2(t)\,dt}{\int_{t_1}^{t_2} f_2^2(t)\,dt}$ |
| **Orthogonality Condition** | $\mathbf{A}_1 \cdot \mathbf{A}_2 = 0$ | $\displaystyle\int_{t_1}^{t_2} f_1(t) f_2(t)\,dt = 0$ |

> **Key Fact:** Orthogonality of two signals is always defined **with respect to a specific interval $[t_1, t_2]$**. Two signals that are orthogonal on $[0, 2\pi]$ (e.g., $\sin t$ and $\cos t$) may *not* be orthogonal on $[0, \pi/2]$: $\int_0^{\pi/2} \sin t \cos t\,dt = \tfrac{1}{2} \ne 0$.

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

> **[ INSERT FIGURE HERE ]**
> *Figure 3.3: Graphical evaluation of $c_{12}$ for a triangular/ramp signal $f_1(t)$ projected onto a bipolar rectangular pulse $f_2(t)$ over $[0, 2]$. Shown vertically aligned: $f_1(t)$, $f_2(t)$, the product $f_1(t)f_2(t)$ with shaded positive/negative areas, and $f_2^2(t)$.*

### Worked Example 3.1 (Graphical Evaluation)
Let $f_1(t) = t$ for $0 \le t \le 2$, and let $f_2(t)$ be the bipolar rectangular pulse:

$$f_2(t) = \begin{cases} +1, & 0 \le t < 1 \\ -1, & 1 \le t \le 2 \end{cases}$$

Find the component $c_{12}$ of $f_2(t)$ contained in $f_1(t)$ over $[0, 2]$, and compute the resulting minimum mean-square error.

**Solution:**
1. **Product $p(t) = f_1(t) f_2(t)$:**
   - On $[0, 1)$: $p(t) = t \cdot (+1) = t$ (a right triangle of base $1$ and height $1$).
     $$\text{Area}_1 = +\frac{1}{2}(1)(1) = +0.5$$
   - On $[1, 2]$: $p(t) = t \cdot (-1) = -t$ (a trapezoid below the axis with parallel vertical sides of heights $-1$ and $-2$, and width $1$).
     $$\text{Area}_2 = -\frac{1 + 2}{2}(1) = -1.5$$
   - Total numerator integral:
     $$\int_0^2 f_1(t) f_2(t)\,dt = 0.5 - 1.5 = -1.0$$

2. **Squared waveform $f_2^2(t)$:**
   - Since $f_2(t) = \pm 1$ everywhere on $[0, 2]$, $f_2^2(t) = 1$ on $[0, 2]$ (a rectangle of width $2$ and height $1$).
   - Denominator integral:
     $$\int_0^2 f_2^2(t)\,dt = (2)(1) = 2.0$$

3. **Projection constant $c_{12}$:**
   $$c_{12} = \frac{-1.0}{2.0} = -0.5$$
   So the best approximation of $f_1(t) = t$ by $f_2(t)$ on $[0, 2]$ is $\hat{f}_1(t) = -0.5 f_2(t)$.

4. **Minimum Mean-Square Error:**
   Using $\varepsilon_{\min} = \frac{1}{2}\left[\int_0^2 f_1^2(t)\,dt - c_{12}^2 \int_0^2 f_2^2(t)\,dt\right]$:
   - $\int_0^2 t^2\,dt = \left[\frac{t^3}{3}\right]_0^2 = \frac{8}{3}$
   - $c_{12}^2 \int_0^2 f_2^2(t)\,dt = (-0.5)^2 (2) = 0.5$
   - $\varepsilon_{\min} = \frac{1}{2}\left(\frac{8}{3} - \frac{1}{2}\right) = \frac{1}{2}\left(\frac{13}{6}\right) = \frac{13}{12} \approx 1.0833$.

*(Notice how fast and error-free the area method is for piecewise signals!)*

---

## 3.4 Orthogonal Vector Space

So far we approximated a vector $\mathbf{A}_1$ using *one* vector $\mathbf{A}_2$. In general, a single vector cannot represent an arbitrary vector without error. To represent any vector in an $N$-dimensional space, we need a set of $N$ **mutually orthogonal vectors**.

### Definition
A set of $N$ non-zero vectors $\{\mathbf{x}_1, \mathbf{x}_2, \ldots, \mathbf{x}_N\}$ forms an **orthogonal vector set** if every pair of distinct vectors in the set is perpendicular:

$$\mathbf{x}_m \cdot \mathbf{x}_n = \begin{cases} 0, & m \ne n \\ \|\mathbf{x}_n\|^2 = K_n, & m = n \end{cases} \qquad \text{or compactly:} \quad \mathbf{x}_m \cdot \mathbf{x}_n = K_n \delta_{mn}$$

where $\delta_{mn}$ is the **Kronecker delta** ($\delta_{mn} = 1$ if $m = n$, and $0$ if $m \ne n$).
- If $K_n = 1$ for all $n$ (every basis vector has unit length), the set is called **orthonormal**.

> **[ INSERT FIGURE HERE ]**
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

> **[ INSERT FIGURE HERE ]**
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

---

### Worked Example 3.2 (Approximating a Square Wave with Sinusoids)

Consider the odd bipolar square wave $f(t)$ over $[0, 2\pi]$:

$$f(t) = \begin{cases} +1, & 0 < t < \pi \\ -1, & \pi < t < 2\pi \end{cases}$$

Approximate $f(t)$ using the mutually orthogonal set of sine functions $\{\sin t, \sin 2t, \sin 3t, \ldots\}$ over $[0, 2\pi]$, compute the first three non-zero terms, and track the mean-square error $\varepsilon_N$.

**Solution:**

1. **Verify orthogonality and find $K_n$ on $[0, 2\pi]$:**
   For integers $m, n \ge 1$:
   $$\int_0^{2\pi} \sin(mt)\sin(nt)\,dt = \frac{1}{2}\int_0^{2\pi} \big[\cos((m-n)t) - \cos((m+n)t)\big]\,dt = \begin{cases} 0, & m \ne n \\ \pi, & m = n \end{cases}$$
   So $K_n = \pi$ for every $n \ge 1$.

2. **Compute the coefficients $c_n$:**
   $$c_n = \frac{1}{K_n} \int_0^{2\pi} f(t) \sin(nt)\,dt = \frac{1}{\pi} \left[ \int_0^\pi (+1)\sin(nt)\,dt + \int_\pi^{2\pi} (-1)\sin(nt)\,dt \right]$$
   Evaluate each integral:
   $$\int_0^\pi \sin(nt)\,dt = \left[-\frac{\cos(nt)}{n}\right]_0^\pi = \frac{1 - \cos(n\pi)}{n} = \frac{1 - (-1)^n}{n}$$
   $$\int_\pi^{2\pi} -\sin(nt)\,dt = \left[\frac{\cos(nt)}{n}\right]_\pi^{2\pi} = \frac{\cos(2n\pi) - \cos(n\pi)}{n} = \frac{1 - (-1)^n}{n}$$
   Adding both parts:
   $$c_n = \frac{2[1 - (-1)^n]}{n\pi} = \begin{cases} \dfrac{4}{n\pi}, & n \text{ odd } (1, 3, 5, \ldots) \\ 0, & n \text{ even } (2, 4, 6, \ldots) \end{cases}$$
   Specifically:
   $$c_1 = \frac{4}{\pi} \approx 1.2732, \qquad c_3 = \frac{4}{3\pi} \approx 0.4244, \qquad c_5 = \frac{4}{5\pi} \approx 0.2546$$

3. **Approximations:**
   - 1-term: $f_1(t) = \frac{4}{\pi}\sin t$
   - 2-term: $f_3(t) = \frac{4}{\pi}\sin t + \frac{4}{3\pi}\sin 3t$
   - 3-term: $f_5(t) = \frac{4}{\pi}\sin t + \frac{4}{3\pi}\sin 3t + \frac{4}{5\pi}\sin 5t$

> **[ INSERT FIGURE HERE ]**
> *Figure 3.6: Sinusoidal approximation of the bipolar square wave $f(t)$ on $[0, 2\pi]$ using 1 term ($\frac{4}{\pi}\sin t$), 2 terms ($\frac{4}{\pi}\sin t + \frac{4}{3\pi}\sin 3t$), and 3 terms ($\frac{4}{\pi}\sin t + \frac{4}{3\pi}\sin 3t + \frac{4}{5\pi}\sin 5t$), along with the corresponding error signals $e_N(t)$.*

4. **Track the Mean-Square Error $\varepsilon_N$:**
   Total energy of $f(t)$ on $[0, 2\pi]$:
   $$E_f = \int_0^{2\pi} f^2(t)\,dt = \int_0^{2\pi} 1\,dt = 2\pi$$
   Total average power: $\frac{E_f}{2\pi} = 1$.

   Using $\varepsilon_N = \frac{1}{2\pi}\left[2\pi - \sum_{n=1}^{N} c_n^2 \pi\right] = 1 - \frac{1}{2}\sum_{n=1}^{N} c_n^2$:

   - **1-term ($n=1$):**
     $$\varepsilon_1 = 1 - \frac{1}{2}\left(\frac{4}{\pi}\right)^2 = 1 - \frac{8}{\pi^2} \approx 1 - 0.8106 = 0.1894$$
     *(Just the fundamental sine wave already captures $81.06\%$ of the square wave's energy!)*
   - **2-term ($n=1, 3$):**
     $$\varepsilon_3 = 1 - \frac{8}{\pi^2}\left(1 + \frac{1}{9}\right) = 1 - \frac{80}{9\pi^2} \approx 1 - 0.9006 = 0.0994$$
   - **3-term ($n=1, 3, 5$):**
     $$\varepsilon_5 = 1 - \frac{8}{\pi^2}\left(1 + \frac{1}{9} + \frac{1}{25}\right) \approx 1 - 0.9330 = 0.0670$$

   Notice that as $N \to \infty$, Parseval's identity gives:
   $$1 - \frac{8}{\pi^2}\sum_{k=0}^\infty \frac{1}{(2k+1)^2} = 0 \implies \sum_{k=0}^\infty \frac{1}{(2k+1)^2} = 1 + \frac{1}{9} + \frac{1}{25} + \cdots = \frac{\pi^2}{8}$$
   a famous mathematical identity derived effortlessly from signal energy!

> **[ INSERT FIGURE HERE ]**
> *Figure 3.7: Mean-square error $\varepsilon_N$ versus number of sinusoidal harmonics $N$ for the square-wave approximation, showing monotonic decay from $0.1894$ ($1$ term) toward $0$ as $N \to \infty$.*

---

### Worked Example 3.3 (Approximating a Sinusoid with Walsh Functions)

Approximate $f(t) = \sin(\pi t)$ over $[0, 1]$ using the first two Walsh functions:
- $W_0(t) = 1$ for $0 \le t \le 1$
- $W_1(t) = \begin{cases} +1, & 0 \le t < 0.5 \\ -1, & 0.5 \le t \le 1 \end{cases}$

**Solution:**
1. **Check orthogonality and energy:**
   - $\int_0^1 W_0(t) W_1(t)\,dt = \int_0^{0.5} (1)\,dt + \int_{0.5}^1 (-1)\,dt = 0.5 - 0.5 = 0$ (orthogonal!).
   - $K_0 = \int_0^1 W_0^2(t)\,dt = 1$, and $K_1 = \int_0^1 W_1^2(t)\,dt = 1$ (orthonormal!).

2. **Compute coefficients:**
   - $c_0 = \int_0^1 \sin(\pi t) \cdot 1\,dt = \left[-\frac{\cos(\pi t)}{\pi}\right]_0^1 = \frac{1 - (-1)}{\pi} = \frac{2}{\pi} \approx 0.6366$
   - $c_1 = \int_0^{0.5} \sin(\pi t)\,dt - \int_{0.5}^1 \sin(\pi t)\,dt = \frac{1}{\pi} - \frac{1}{\pi} = 0$ (expected, since $\sin(\pi t)$ is even-symmetric about $t = 0.5$ while $W_1(t)$ is odd-symmetric about $t = 0.5$).

3. **Approximation and MSE:**
   - $\hat{f}(t) = \frac{2}{\pi} W_0(t) = 0.6366$ on $[0, 1]$.
   - Total energy: $\int_0^1 \sin^2(\pi t)\,dt = \frac{1}{2} = 0.5$.
   - $\varepsilon = \frac{1}{1}\left[0.5 - \left(\frac{2}{\pi}\right)^2\right] = 0.5 - \frac{4}{\pi^2} \approx 0.5 - 0.4053 = 0.0947$.

> **[ INSERT FIGURE HERE ]**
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

---

### Worked Example 3.4 (Orthogonality of Complex Exponentials)

Show that the set of complex exponential functions $\{g_n(t) = e^{jn\omega_0 t}\}_{n=-\infty}^{\infty}$ is mutually orthogonal over any interval $[t_0, t_0 + T]$ of length $T = \frac{2\pi}{\omega_0}$, and find $K_n$.

**Solution:**
Take two functions $g_m(t) = e^{jm\omega_0 t}$ and $g_n(t) = e^{jn\omega_0 t}$ from the set. Using the complex inner product:

$$\int_{t_0}^{t_0 + T} g_m(t) g_n^*(t)\,dt = \int_{t_0}^{t_0 + T} e^{jm\omega_0 t} \big(e^{jn\omega_0 t}\big)^*\,dt = \int_{t_0}^{t_0 + T} e^{jm\omega_0 t} e^{-jn\omega_0 t}\,dt = \int_{t_0}^{t_0 + T} e^{j(m-n)\omega_0 t}\,dt$$

Evaluate the two cases:
- **Case 1 ($m = n$):**
  $$\int_{t_0}^{t_0 + T} e^{j(0)\omega_0 t}\,dt = \int_{t_0}^{t_0 + T} 1\,dt = T$$
- **Case 2 ($m \ne n$):** Let $k = m - n \ne 0$ (an integer). Then:
  $$\int_{t_0}^{t_0 + T} e^{jk\omega_0 t}\,dt = \left[ \frac{e^{jk\omega_0 t}}{jk\omega_0} \right]_{t_0}^{t_0 + T} = \frac{e^{jk\omega_0 t_0} \left(e^{jk\omega_0 T} - 1\right)}{jk\omega_0}$$
  Since $\omega_0 T = 2\pi$, we have $e^{jk\omega_0 T} = e^{j 2\pi k} = \cos(2\pi k) + j\sin(2\pi k) = 1$.
  Therefore, $e^{jk\omega_0 T} - 1 = 0$, and the integral vanishes!

Combining both cases:

$$\int_{t_0}^{t_0 + T} e^{jm\omega_0 t} \big(e^{jn\omega_0 t}\big)^*\,dt = T \delta_{mn}$$

Thus, $\{e^{jn\omega_0 t}\}_{n=-\infty}^{\infty}$ is a **mutually orthogonal set** on $[t_0, t_0 + T]$ with $K_n = T$ for all $n$. This result is the direct foundation of the **Exponential Fourier Series** in Chapter 4.

> **[ INSERT FIGURE HERE ]**
> *Figure 3.9: Complex-plane (Argand) interpretation of $e^{jk\omega_0 t}$ as a phasor rotating on the unit circle. Over one fundamental period $T = 2\pi/\omega_0$, the phasor completes $|k|$ full revolutions ($k = m - n \ne 0$), so its net vector sum (integral) is zero.*

---

## Chapter 3 Summary & Key Takeaways

1. **Vector–Signal Analogy:** Inner product $\leftrightarrow \int_{t_1}^{t_2} f_1(t) f_2(t)\,dt$; squared norm $\leftrightarrow \int_{t_1}^{t_2} f^2(t)\,dt$; orthogonality $\leftrightarrow \int_{t_1}^{t_2} f_1(t) f_2(t)\,dt = 0$.
2. **Optimal Projection:** Approximating $f_1(t) \approx c_{12} f_2(t)$ minimizes the MSE when $c_{12} = \frac{\int_{t_1}^{t_2} f_1(t)f_2(t)\,dt}{\int_{t_1}^{t_2} f_2^2(t)\,dt}$, making the error $e(t)$ orthogonal to $f_2(t)$.
3. **Orthogonal Expansion:** For a mutually orthogonal set $\{g_n(t)\}$ with $\int_{t_1}^{t_2} g_m(t)g_n(t)\,dt = K_n \delta_{mn}$, each optimal coefficient is independent: $c_n = \frac{1}{K_n}\int_{t_1}^{t_2} f(t)g_n(t)\,dt$.
4. **Bessel vs. Parseval:** For any finite $N$, $\sum_{n=1}^N c_n^2 K_n \le \int_{t_1}^{t_2} f^2(t)\,dt$ (**Bessel's inequality**). If the set is complete, equality holds as $N \to \infty$: $\sum_{n=1}^\infty c_n^2 K_n = \int_{t_1}^{t_2} f^2(t)\,dt$ (**Parseval's identity**).
5. **Complex Signals:** Always conjugate the second factor in the inner product: $\int_{t_1}^{t_2} f_1(t) f_2^*(t)\,dt$, and use $|c_n|^2$ in Bessel's inequality and Parseval's identity.
