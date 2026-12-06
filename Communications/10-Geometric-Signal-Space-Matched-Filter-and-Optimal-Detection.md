---
subject: "Communications"
topic: 10
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization|← Previous]] | [[11-Digital-Passband-Modulation-Coherent-and-Non-Coherent|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 10. Geometric Signal-Space Representation, Matched Filter, and Optimal MAP/ML Detection

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Signal Space Matched Filter and Optimal Detection))
    Geometric Signal Space
      Inner Product Norm Energy Euclidean Distance
      Gram-Schmidt Orthogonalization Procedure
      AWGN in Signal Space and Theorem of Irrelevance
    Matched Filter and Correlator
      Cauchy-Schwarz Proof h_opt = k s(T-t)
      Peak SNR_max = 2E/N_0 Shape Independence
      Matched Filter Bank vs Correlation Receiver
      Integrate-and-Dump and Colored-Noise Whitening
    Optimal MAP and ML Detection
      Minimum P_e Criterion and MAP Rule
      ML Rule and Minimum Euclidean Distance
      Voronoi Cells Unequal-Prior Threshold and Binary P_e
      Exact M-ary P_e Union Bound and Nearest Neighbors
```

---

## 10.1 Geometric Representation of Signals (Signal Space)

Suppose a digital transmitter picks one of $M$ possible finite-energy waveforms $s_1(t), s_2(t), \dots, s_M(t)$ over a symbol interval $[0, T]$ and sends it through an AWGN channel, so the receiver observes $r(t) = s_i(t) + w(t)$. How do we design the **mathematically best possible receiver**—one that achieves the lowest possible error probability allowed by physics?

Vladimir Kotelnikov (1947) and Claude Shannon discovered a breathtaking simplification: **every set of $M$ continuous-time waveforms behaves identically to $M$ ordinary geometric points (vectors) in an $N$-dimensional Euclidean space ($N \le M$), and AWGN behaves like a symmetric spherical cloud of Gaussian noise around each point!** Once you see signals as arrows in 2D or 3D space, every digital modulation scheme in Chapter 11 becomes high-school geometry!

### 10.1.1 Inner product, norm, signal energy, Euclidean distance, and $N$-dimensional vector space intuition

Let $\{s_1(t), s_2(t), \dots, s_M(t)\}$ be real-valued finite-energy waveforms defined on $[0, T]$. Suppose we possess an **orthonormal basis** of $N \le M$ waveforms $\{\phi_1(t), \phi_2(t), \dots, \phi_N(t)\}$ satisfying:

$$\int_{0}^{T} \phi_j(t)\,\phi_k(t)\,dt = \delta_{jk} = \begin{cases} 1, & j = k \quad (\text{unit energy}) \\ 0, & j \ne k \quad (\text{mutually orthogonal}) \end{cases}$$

Then every signal $s_i(t)$ is uniquely represented as a linear combination of the basis waveforms:

$$s_i(t) = \sum_{j=1}^{N} s_{ij}\,\phi_j(t), \qquad \text{where } s_{ij} = \langle s_i, \phi_j \rangle = \int_{0}^{T} s_i(t)\,\phi_j(t)\,dt$$

Collecting the $N$ projection coordinates into a column vector $\mathbf{s}_i = [s_{i1}, s_{i2}, \dots, s_{iN}]^T \in \mathbb{R}^N$ maps each waveform $s_i(t)$ one-to-one onto a **signal constellation point** $\mathbf{s}_i$! Crucially, this mapping is an **isometry**—it preserves *every* inner product, energy, and distance identically:

1. **Inner Product (Cross-Correlation):**
   $$\langle s_i, s_k \rangle = \int_{0}^{T} s_i(t)\,s_k(t)\,dt = \mathbf{s}_i^T \mathbf{s}_k = \sum_{j=1}^{N} s_{ij} s_{kj}$$
2. **Signal Energy (Squared Euclidean Norm):**
   $$E_i = \int_{0}^{T} s_i^2(t)\,dt = \|\mathbf{s}_i\|^2 = \sum_{j=1}^{N} s_{ij}^2$$
   *(The distance of point $\mathbf{s}_i$ from the origin is literally $\sqrt{E_i}$!)*
3. **Squared Euclidean Distance Between Two Signals:**
   $$d_{ik}^2 = \|\mathbf{s}_i - \mathbf{s}_k\|^2 = \int_{0}^{T} \big[s_i(t) - s_k(t)\big]^2\,dt = E_i + E_k - 2\mathbf{s}_i^T \mathbf{s}_k = E_i + E_k - 2\rho_{ik}\sqrt{E_i E_k}$$
   where $\rho_{ik} = \dfrac{\mathbf{s}_i^T \mathbf{s}_k}{\sqrt{E_i E_k}} \in [-1, +1]$ is the normalized correlation coefficient between $s_i(t)$ and $s_k(t)$. Look immediately at the maximum possible distance for equal-energy signals ($E_1 = E_2 = E$):
   * **Orthogonal ($\rho = 0$):** $d_{12} = \sqrt{2E}$ (e.g., BFSK).
   * **Antipodal ($\rho = -1$, i.e. $s_2(t) = -s_1(t)$):** $d_{12} = 2\sqrt{E} = \sqrt{4E}$ (e.g., BPSK—maximum possible separation for a fixed energy $E$, yielding a $3\text{ dB}$ gain over orthogonal!).

### 10.1.2 Gram–Schmidt Orthogonalization Procedure (GSOP): full step-by-step algorithm and basis synthesis

Given any arbitrary set of $M$ finite-energy signals $\{s_1(t), s_2(t), \dots, s_M(t)\}$, how do we systematically construct the orthonormal basis $\{\phi_1(t), \dots, \phi_N(t)\}$? By the **Gram–Schmidt Orthogonalization Procedure (GSOP)**:

* **Step 1 (Normalize the first nonzero signal):**
  $$E_1 = \int_{0}^{T} s_1^2(t)\,dt, \qquad \phi_1(t) = \frac{s_1(t)}{\sqrt{E_1}}$$
  Thus $s_1(t) = \sqrt{E_1}\,\phi_1(t) \implies \mathbf{s}_1 = [\sqrt{E_1}, 0, \dots, 0]^T$.
* **Step 2 (Subtract projection of $s_2(t)$ onto $\phi_1(t)$ and normalize):**
  $$s_{21} = \int_{0}^{T} s_2(t)\,\phi_1(t)\,dt, \qquad g_2(t) = s_2(t) - s_{21}\phi_1(t)$$
  If $g_2(t) \not\equiv 0$, set $\phi_2(t) = \dfrac{g_2(t)}{\sqrt{\int_0^T g_2^2(t)\,dt}}$. (If $g_2(t) \equiv 0$, $s_2(t)$ is linearly dependent on $\phi_1(t)$, so no new basis vector is created!)
* **General Step $k$ ($k = 2, \dots, M$):** Subtract the projections of $s_k(t)$ onto *all* previously found basis functions $\phi_1, \dots, \phi_r$:
  $$g_k(t) = s_k(t) - \sum_{j=1}^{r} s_{kj}\phi_j(t), \qquad s_{kj} = \int_{0}^{T} s_k(t)\,\phi_j(t)\,dt$$
  If $E_{g_k} = \int_0^T g_k^2(t)\,dt > 0$, define the next orthonormal basis function:
  $$\phi_{r+1}(t) = \frac{g_k(t)}{\sqrt{E_{g_k}}}$$

The final number of basis functions $N \le M$ is the **dimensionality of the signal space** (for example, 4-symbol QPSK lives in $N = 2$ dimensions; $M$-ary orthogonal FSK requires $N = M$ dimensions!).

![Figure 10.1](./assets/Figure-10.1.png)
> *Figure 10.1: Step-by-step Gram–Schmidt Orthogonalization Procedure transforming three pulse waveforms $\{s_1(t), s_2(t), s_3(t)\}$ into a two-dimensional orthonormal basis $\{\phi_1(t), \phi_2(t)\}$ and their corresponding 2D signal-space constellation.*

#### Worked Example 10.1: Gram–Schmidt Orthogonalization (GATE Classic)

**Problem:** Find an orthonormal basis $\{\phi_j(t)\}$ and signal vectors $\{\mathbf{s}_i\}$ for three waveforms on $[0, 3]$:
* $s_1(t) = 2$ on $[0, 2]$ and $0$ elsewhere;
* $s_2(t) = 2$ on $[1, 3]$ and $0$ elsewhere;
* $s_3(t) = 2$ on $[0, 1]$, $-2$ on $[1, 2]$, and $0$ on $[2, 3]$.

**Solution:**
1. **Basis $\phi_1(t)$ from $s_1(t)$:**
   $E_1 = \int_0^2 2^2\,dt = 8 \implies \phi_1(t) = \dfrac{s_1(t)}{\sqrt{8}} = \dfrac{1}{\sqrt{2}}$ on $[0, 2]$ ($0$ elsewhere).
   So $\mathbf{s}_1 = \big[2\sqrt{2},\; 0,\; 0\big]^T$.
2. **Basis $\phi_2(t)$ from $s_2(t)$:**
   * Projection: $s_{21} = \int_1^2 (2)\left(\frac{1}{\sqrt{2}}\right)dt = \sqrt{2}$.
   * Residual: $g_2(t) = s_2(t) - \sqrt{2}\phi_1(t) = \begin{cases} -1, & 0 \le t < 1 \\ +1, & 1 \le t < 2 \\ +2, & 2 \le t < 3 \end{cases}$.
   * Energy: $E_{g_2} = (-1)^2(1) + 1^2(1) + 2^2(1) = 6$.
   * Normalize: $\phi_2(t) = \dfrac{1}{\sqrt{6}}g_2(t)$, giving $s_{22} = \sqrt{6} \implies \mathbf{s}_2 = \big[\sqrt{2},\; \sqrt{6},\; 0\big]^T$. (Check: $\|\mathbf{s}_2\|^2 = 2 + 6 = 8 = E_2$ $\checkmark$.)
3. **Basis $\phi_3(t)$ from $s_3(t)$:**
   * $s_{31} = \int_0^1 (2)\frac{1}{\sqrt{2}}dt + \int_1^2 (-2)\frac{1}{\sqrt{2}}dt = \sqrt{2} - \sqrt{2} = 0$.
   * $s_{32} = \int_0^1 (2)\frac{-1}{\sqrt{6}}dt + \int_1^2 (-2)\frac{1}{\sqrt{6}}dt = -\frac{4}{\sqrt{6}} = -\frac{2\sqrt{6}}{3}$.
   * Residual $g_3(t) = s_3(t) - s_{32}\phi_2(t)$ has energy $E_{g_3} = E_3 - s_{31}^2 - s_{32}^2 = 8 - 0 - \frac{24}{9} = \frac{16}{3} > 0 \implies s_{33} = \frac{4}{\sqrt{3}}$, $\phi_3(t) = \frac{\sqrt{3}}{4}g_3(t)$.
   * Thus $N = 3$ and $\mathbf{s}_3 = \big[0,\; -\frac{2\sqrt{6}}{3},\; \frac{4}{\sqrt{3}}\big]^T$.

### 10.1.3 Representing AWGN in signal space: Theorem of Irrelevance (orthogonal noise components carry zero information)

Now feed $r(t) = s_i(t) + w(t)$ (where $w(t)$ is zero-mean AWGN with PSD $N_0/2$) into a **bank of $N$ correlators** projecting $r(t)$ onto each basis function $\phi_1(t), \dots, \phi_N(t)$:

$$r_j = \int_{0}^{T} r(t)\,\phi_j(t)\,dt = s_{ij} + n_j, \qquad \text{where } n_j = \int_{0}^{T} w(t)\,\phi_j(t)\,dt \quad (j = 1, \dots, N)$$

Compute the exact statistics of the $N$ noise projections $\mathbf{n} = [n_1, \dots, n_N]^T$:
1. **Zero Mean:** $E[n_j] = \int_0^T E[w(t)]\phi_j(t)\,dt = 0$.
2. **Covariance & Variance:**
   $$E[n_j n_k] = \int_{0}^{T}\int_{0}^{T} \underbrace{E[w(t)w(\tau)]}_{\frac{N_0}{2}\delta(t - \tau)}\phi_j(t)\phi_k(\tau)\,dt\,d\tau = \frac{N_0}{2}\int_{0}^{T} \phi_j(t)\phi_k(t)\,dt = \frac{N_0}{2}\delta_{jk}$$
3. **i.i.d. Spherical Gaussian Noise Vector!** Because $w(t)$ is Gaussian and linear integration preserves Gaussianity, **$n_1, n_2, \dots, n_N$ are mutually INDEPENDENT $\mathcal{N}\!\left(0, \dfrac{N_0}{2}\right)$ random variables!**

Wait: $w(t)$ also contains an infinite-dimensional **remainder noise** $w_{\perp}(t) = w(t) - \sum_{j=1}^{N} n_j\phi_j(t)$ orthogonal to the entire signal space! Could throwing away $w_{\perp}(t)$ lose any useful information?
* Check its correlation with every $n_j$: $E[w_{\perp}(t)\,n_j] = 0$ for all $t$ and all $j$!
* Since both are jointly Gaussian, **$w_{\perp}(t)$ is statistically INDEPENDENT of the transmitted symbol $s_i$ AND independent of $\mathbf{r} = [r_1, \dots, r_N]^T$!**

> **Theorem of Irrelevance:** In AWGN, the projection vector $\mathbf{r} = \mathbf{s}_i + \mathbf{n} \in \mathbb{R}^N$ is a **sufficient statistic** for optimal detection. All noise components orthogonal to the signal space carry **strictly zero information** and can be discarded without any loss in optimality!

---

## 10.2 Matched Filter and Correlation Receiver

Before deciding among $M$ vectors, let us solve a crisp, foundational question: **Given a known finite-energy pulse $s(t)$ on $[0, T]$ corrupted by AWGN ($S_W(f) = N_0/2$), what linear filter $h(t)$ MAXIMIZES the instantaneous output Signal-to-Noise Ratio at the exact sampling instant $t = T$?**

### 10.2.1 Maximizing output SNR at sampling instant $T$: Cauchy–Schwarz derivation of $h_{\text{opt}}(t) = k\,s(T - t)$

Let $r(t) = s(t) + w(t)$ pass through an LTI filter $h(t) \leftrightarrow H(f)$, producing output $y(t) = s_o(t) + n_o(t)$.
1. **Output Signal Sample at $t = T$:**
   $$s_o(T) = \int_{-\infty}^{\infty} S(f)H(f)\,e^{j2\pi f T}\,df$$
2. **Output Noise Power (Variance):**
   $$N_o = E\big[n_o^2(T)\big] = \frac{N_0}{2}\int_{-\infty}^{\infty} |H(f)|^2\,df$$
3. **Output SNR at $t = T$:**
   $$\left(\frac{S}{N}\right)_{t=T} = \frac{|s_o(T)|^2}{N_o} = \frac{\left|\displaystyle\int_{-\infty}^{\infty} H(f)\,\big[S(f)e^{j2\pi f T}\big]\,df\right|^2}{\dfrac{N_0}{2}\displaystyle\int_{-\infty}^{\infty} |H(f)|^2\,df}$$
4. **Apply the Cauchy–Schwarz Inequality** $\left|\int A(f)B(f)\,df\right|^2 \le \left(\int |A(f)|^2 df\right)\left(\int |B(f)|^2 df\right)$ with $A(f) = H(f)$ and $B(f) = S(f)e^{j2\pi f T}$:
   $$\left(\frac{S}{N}\right)_{t=T} \le \frac{\left(\displaystyle\int_{-\infty}^{\infty} |H(f)|^2 df\right)\left(\displaystyle\int_{-\infty}^{\infty} |S(f)|^2 df\right)}{\dfrac{N_0}{2}\displaystyle\int_{-\infty}^{\infty} |H(f)|^2 df} = \frac{2}{N_0}\int_{-\infty}^{\infty} |S(f)|^2\,df = \mathbf{\frac{2E}{N_0}}$$
5. **Exact Condition for Equality (Maximum SNR!):** Cauchy–Schwarz holds with equality iff $A(f) = k\,B^*(f)$ for any nonzero real scaling constant $k$:
   $$H_{\text{opt}}(f) = k\,S^*(f)\,e^{-j2\pi f T}$$
   Taking the inverse Fourier transform (remembering $S^*(f) \leftrightarrow s(-t)$ for real $s(t)$ and $e^{-j2\pi f T}$ shifts right by $T$) yields the iconic **Matched Filter Impulse Response**:

$$h_{\text{opt}}(t) = k\,s(T - t)$$

**Physical Picture:** To build the matched filter for *any* pulse $s(t)$ on $[0, T]$, simply **time-reverse** $s(t)$ and **shift it right by $T$** (making it causal!). Notice that if $s(t)$ starts at $t = 0$ and ends at $t = T$, then $h_{\text{opt}}(t) = k\,s(T - t)$ is also strictly supported on $[0, T]$—100% **causal and physically realizable!**

![Figure 10.2](./assets/Figure-10.2.png)
> *Figure 10.2: Construction of a Matched Filter $h_{\text{opt}}(t) = s(T - t)$ (time-reversed and shifted copy of a ramp pulse $s(t)$), and its symmetric autocorrelation output $s_o(t)$ peaking sharply to value $E$ at the exact sampling instant $t = T$.*

### 10.2.2 Key properties of matched filters: peak $\text{SNR}_{\max} = 2E/N_0$ depends ONLY on signal energy $E$ (not pulse shape!)

Four astonishing properties of the Matched Filter appear constantly in GATE and graduate exams:

1. **Maximum Output SNR Depends ONLY on Energy $E$, NOT Pulse Shape!**
   $$\text{SNR}_{\max} = \frac{2E}{N_0}$$
   Whether $s(t)$ is a rectangular pulse, a triangular pulse, a Gaussian wavelet, or a wildly chirped radar waveform—if they all carry the exact same energy $E$, their matched filters achieve the **EXACT SAME peak SNR $2E/N_0$!** (Of course, pulse shape *does* still matter for bandwidth, ISI, and radar timing resolution!)
2. **Output Signal Is the Autocorrelation Function of $s(t)$:**
   With $k = 1$, $s_o(t) = s(t) * s(T - t) = \int_{-\infty}^{\infty} s(\tau)\,s(\tau + T - t)\,d\tau = R_s(t - T)$, which is **even-symmetric around $t = T$** and peaks at $s_o(T) = R_s(0) = E$!
3. **Binary Difference Matched Filter:** For detecting between two arbitrary binary pulses $s_1(t)$ and $s_2(t)$, the optimal single matched filter is matched to their **difference waveform** $h_{\text{opt}}(t) = s_1(T - t) - s_2(T - t)$, giving peak output SNR for separation:
   $$\text{SNR}_{\text{diff}} = \frac{\int_0^T [s_1(t) - s_2(t)]^2 dt}{N_0 / 2} \implies \frac{\Delta s_o(T)}{\sigma_{\text{diff}}} = \frac{d_{12}}{\sqrt{N_0/2}}$$
   *(Wait—check the factor of 2 carefully: $\Delta s_o(T) = d_{12}^2$ and noise variance is $\sigma_{\text{diff}}^2 = \frac{N_0}{2} d_{12}^2$, so the decision distance-to-noise ratio is $\frac{d_{12}^2 / 2}{\sqrt{\frac{N_0}{2} d_{12}^2}} = \frac{d_{12}}{\sqrt{2N_0}}$, directly giving $P_e = Q\!\left(\frac{d_{12}}{\sqrt{2N_0}}\right)$ in §10.3.3!)*
4. **Scale Invariance:** Multiplying $h_{\text{opt}}(t)$ by any constant $k$ scales signal voltage by $k$ and noise voltage by $k$, leaving SNR completely unchanged.

### 10.2.3 Exact equivalence between the Matched Filter bank and the Correlation Receiver

How does the Matched Filter connect back to the Signal-Space **Correlation Receiver** from §10.1.3? Compare their outputs at the **exact sampling instant $t = T$**:

* **Matched Filter** ($h_j(t) = \phi_j(T - t)$) sampled at $t = T$:
  $$y_j(T) = \big[r(t) * h_j(t)\big]_{t=T} = \int_{0}^{T} r(\tau)\,h_j(T - \tau)\,d\tau = \int_{0}^{T} r(\tau)\,\phi_j(\tau)\,d\tau$$
* **Correlator** (multiply $r(t)$ by $\phi_j(t)$ and integrate from $0$ to $T$):
  $$r_j = \int_{0}^{T} r(\tau)\,\phi_j(\tau)\,d\tau$$

**They are MATHEMATICALLY IDENTICAL at $t = T$!**
*(Subtle practical note: their waveforms for $t < T$ look completely different—only at the exact instant $t = T$ do they meet! Also, the correlator must be reset to zero at the start of every symbol via a reset switch, whereas a continuous matched filter runs freely and is simply sampled every $T$ seconds!)*

```mermaid
flowchart LR
    R["Received r(t)"] --> M1["h_1(t) = φ_1(T-t)"] --> S1["Sample t = T"] --> R1["r_1"]
    R --> M2["h_2(t) = φ_2(T-t)"] --> S2["Sample t = T"] --> R2["r_2"]
    R --> MN["h_N(t) = φ_N(T-t)"] --> SN["Sample t = T"] --> RN["r_N"]
    R1 --> DEC["Minimum-Distance / MAP Decision Device → m̂"]
    R2 --> DEC
    RN --> DEC
```

![Figure 10.3](./assets/Figure-10.3.png)
> *Figure 10.3: Side-by-side schematic equivalence of the $N$-branch Correlation Receiver (multiply by $\phi_j(t)$ + integrate over $[0, T]$) and the $N$-branch Matched Filter Bank ($h_j(t) = \phi_j(T - t)$ sampled at $t = T$).*

### 10.2.4 Integrate-and-Dump filter for rectangular pulses and matched filtering in colored noise (whitening filter)

1. **Integrate-and-Dump Filter:** For a rectangular NRZ pulse $s(t) = A\operatorname{rect}\!\left(\frac{t - T/2}{T}\right)$, its time-reversed shifted copy $h(t) = s(T - t)$ is simply a constant rectangular window of height $A$ on $[0, T]$. Convolving with a rectangular window of duration $T$ is simply **integrating** $r(t)$ from $0$ to $T$, sampling at $t = T$, and instantly **dumping (discharging)** the integrator capacitor back to zero before the next bit begins!
2. **Matched Filtering in Colored (Non-White) Noise:** What if the channel noise is **colored** with non-flat PSD $S_N(f) \ne \text{const}$? Simply cascade TWO stages:
   * **Stage 1 — Whitening Filter $H_w(f)$:** Choose $|H_w(f)| = \dfrac{1}{\sqrt{S_N(f)}}$ so the output noise becomes flat **white** noise ($S_{N_w}(f) = |H_w(f)|^2 S_N(f) = 1$)! Meanwhile, the signal transforms to $S_w(f) = H_w(f)S(f)$.
   * **Stage 2 — Ordinary White-Noise Matched Filter** matched to $S_w(f)$: $H_m(f) = S_w^*(f)e^{-j2\pi f T} = H_w^*(f)S^*(f)e^{-j2\pi f T}$.
   * **Combined Colored-Noise Matched Filter:**
     $$H_{\text{opt, colored}}(f) = H_w(f)\,H_m(f) = \frac{S^*(f)\,e^{-j2\pi f T}}{S_N(f)}$$
     Its peak output SNR is $\text{SNR}_{\max} = \int_{-\infty}^{\infty} \dfrac{|S(f)|^2}{S_N(f)}\,df$ (clearly reducing to $2E/N_0$ when $S_N(f) = N_0/2$!).

---

## 10.3 Optimal Hypothesis Testing: MAP and ML Receivers

Now that the matched-filter/correlator front-end has compressed the noisy waveform $r(t)$ into the sufficient statistic vector $\mathbf{r} = \mathbf{s}_i + \mathbf{n} \in \mathbb{R}^N$, how should the **decision stage** pick which of the $M$ symbols $m_1, \dots, m_M$ was transmitted?

### 10.3.1 Minimum-probability-of-error criterion and derivation of the Maximum A Posteriori (MAP) decision rule

The decision rule partitions $\mathbb{R}^N$ into $M$ disjoint **decision regions** $\mathcal{R}_1, \mathcal{R}_2, \dots, \mathcal{R}_M$: if $\mathbf{r} \in \mathcal{R}_k$, decide $\hat{m} = m_k$. To **minimize** the average probability of error $P_e = 1 - P_c$, we equivalently **maximize** the probability of a correct decision $P_c$:

$$P_c = \sum_{k=1}^{M} \int_{\mathcal{R}_k} P(m_k \mid \mathbf{r})\,f_{\mathbf{R}}(\mathbf{r})\,d\mathbf{r}$$

Because $f_{\mathbf{R}}(\mathbf{r}) \ge 0$ everywhere, every point $\mathbf{r} \in \mathbb{R}^N$ MUST be assigned to the region $\mathcal{R}_k$ whose **a posteriori probability** $P(m_k \mid \mathbf{r})$ is **largest**! This is the **Maximum A Posteriori (MAP) Decision Rule**:

$$\hat{m}_{\text{MAP}} = \arg\max_{1 \le k \le M} P(m_k \mid \mathbf{r})$$

Applying Bayes' Rule $P(m_k \mid \mathbf{r}) = \dfrac{f_{\mathbf{R}|m_k}(\mathbf{r} \mid m_k)\,P(m_k)}{f_{\mathbf{R}}(\mathbf{r})}$ and dropping the common positive denominator $f_{\mathbf{R}}(\mathbf{r})$ gives the operational MAP rule:

$$\hat{m}_{\text{MAP}} = \arg\max_{1 \le k \le M} \Big[f_{\mathbf{R}|m_k}(\mathbf{r} \mid m_k)\,P(m_k)\Big]$$

In AWGN, since $n_1, \dots, n_N \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, N_0/2)$, the conditional likelihood PDF given $m_k$ was sent is a symmetric $N$-dimensional Gaussian bell centered at $\mathbf{s}_k$:

$$f_{\mathbf{R}|m_k}(\mathbf{r} \mid m_k) = \frac{1}{(\pi N_0)^{N/2}}\exp\!\left(-\frac{\|\mathbf{r} - \mathbf{s}_k\|^2}{N_0}\right)$$

Taking the natural logarithm $\ln(\cdot)$ (monotonically increasing!) and multiplying by $-N_0$ transforms MAP into an extraordinarily clean geometric rule:

$$\hat{m}_{\text{MAP}} = \arg\min_{1 \le k \le M} \Big[\|\mathbf{r} - \mathbf{s}_k\|^2 - N_0 \ln P(m_k)\Big]$$

### 10.3.2 Maximum Likelihood (ML) rule for equiprobable symbols and Minimum Euclidean Distance geometry

When all $M$ symbols are **equally likely** ($P(m_k) = 1/M$ for all $k$), the prior term $-N_0\ln(1/M)$ is an identical constant for every $k$ and drops out completely! The MAP rule simplifies directly to the **Maximum Likelihood (ML) Receiver**:

$$\hat{m}_{\text{ML}} = \arg\max_{k} f_{\mathbf{R}|m_k}(\mathbf{r} \mid m_k) = \arg\min_{1 \le k \le M} \|\mathbf{r} - \mathbf{s}_k\|^2$$

**Geometric Revelation:** In AWGN with equiprobable symbols, **the mathematically optimal receiver in the universe simply picks the constellation point $\mathbf{s}_k$ with the MINIMUM EUCLIDEAN DISTANCE to the received point $\mathbf{r}$!**

Expanding $\|\mathbf{r} - \mathbf{s}_k\|^2 = \|\mathbf{r}\|^2 - 2\mathbf{r}^T\mathbf{s}_k + E_k$ and dropping $\|\mathbf{r}\|^2$ (independent of $k$) gives the equivalent **Correlation Metric**:

$$\hat{m}_{\text{ML}} = \arg\max_{1 \le k \le M} \left(\mathbf{r}^T \mathbf{s}_k - \frac{1}{2}E_k\right)$$
*(Notice the bias term $-\frac{1}{2}E_k$! If all symbols have equal energy—like BPSK, QPSK, $M$-PSK, $M$-FSK—you can drop $-\frac{1}{2}E_k$ too and simply pick the largest correlator output $\mathbf{r}^T\mathbf{s}_k$! For unequal-energy schemes like OOK or 16-QAM, keeping $-\frac{1}{2}E_k$ is mandatory!)*

### 10.3.3 Decision regions (Voronoi cells), optimal threshold shift for unequal priors, and binary error probability $P_e = Q\left(\frac{d_{12}}{2\sqrt{N_0/2}}\right)$

#### 1. Decision Regions (Voronoi Cells)

For equiprobable symbols, the boundary separating any two adjacent points $\mathbf{s}_i$ and $\mathbf{s}_k$ is the **perpendicular bisector** of the line segment joining $\mathbf{s}_i$ and $\mathbf{s}_k$. Intersecting all perpendicular-bisector half-spaces partitions $\mathbb{R}^N$ into convex polygons called **Voronoi cells** ($\mathcal{R}_1, \dots, \mathcal{R}_M$).

![Figure 10.4](./assets/Figure-10.4.png)
> *Figure 10.4: 2D signal-space Voronoi decision regions formed by perpendicular bisectors around a 4-point constellation, alongside 1D Gaussian likelihood PDFs illustrating the optimal MAP threshold shift $\gamma_{\text{opt}}$ when $P(m_1) \ne P(m_2)$.*

#### 2. Optimal Binary MAP Threshold for Unequal Priors

Consider two 1D scalar constellation points $s_1 > s_2$ (distance $d_{12} = s_1 - s_2$) with unequal priors $P(m_1)$ and $P(m_2)$ in AWGN of variance $\sigma^2 = N_0/2$. Setting the MAP metrics equal at the decision threshold $\gamma_{\text{opt}}$:

$$(r - s_1)^2 - N_0\ln P(m_1) = (r - s_2)^2 - N_0\ln P(m_2)$$

Expanding and solving for $r = \gamma_{\text{opt}}$ gives the famous **MAP Optimal Threshold Formula**:

$$\gamma_{\text{opt}} = \frac{s_1 + s_2}{2} + \frac{N_0}{2(s_1 - s_2)}\ln\!\left(\frac{P(m_2)}{P(m_1)}\right)$$

**Intuition Check:** If $m_2$ is *more likely* than $m_1$ ($P(m_2) > P(m_1)$), then $\ln(P(m_2)/P(m_1)) > 0$, so the threshold $\gamma_{\text{opt}}$ shifts **upward toward $s_1$**—giving the more probable symbol $m_2$ a **bigger** decision region! Conversely, when $P(m_1) = P(m_2) = 0.5$, $\ln(1) = 0$ and $\gamma_{\text{opt}} = (s_1 + s_2)/2$ sits dead in the middle!

#### 3. Universal Binary Error Probability Formula in AWGN (Master Formula of Digital Comms!)

For **ANY** two equiprobable binary signals $\mathbf{s}_1, \mathbf{s}_2 \in \mathbb{R}^N$ separated by Euclidean distance $d_{12} = \|\mathbf{s}_1 - \mathbf{s}_2\|$, rotate axes so the line joining $\mathbf{s}_1$ and $\mathbf{s}_2$ is the first axis! An error occurs iff the 1D noise projection $n \sim \mathcal{N}(0, N_0/2)$ along that axis exceeds half the distance, $d_{12}/2$:

$$P_e = P\!\left(n > \frac{d_{12}}{2}\right) = Q\!\left(\frac{d_{12}/2}{\sqrt{N_0 / 2}}\right) = \mathbf{Q\!\left(\frac{d_{12}}{\sqrt{2 N_0}}\right)}$$

Memorize this single universal formula—it derives the exact BER of **OOK, BPSK, BFSK, and QPSK** in two lines each in Chapter 11!
* **Antipodal (BPSK, Polar NRZ):** $d_{12} = 2\sqrt{E_b} \implies P_e = Q\!\left(\sqrt{\dfrac{2E_b}{N_0}}\right)$.
* **Orthogonal (Coherent BFSK):** $d_{12} = \sqrt{2E_b} \implies P_e = Q\!\left(\sqrt{\dfrac{E_b}{N_0}}\right)$.
* **On–Off Keying (Unipolar OOK):** $s_1 = \sqrt{2E_b}, s_2 = 0 \implies d_{12} = \sqrt{2E_b} \implies P_e = Q\!\left(\sqrt{\dfrac{E_b}{N_0}}\right)$.

### 10.3.4 Exact $P_e$ vs. Union Bound and Nearest-Neighbor Approximation for $M$-ary constellations

For an $M$-ary constellation ($M > 2$) with irregular polygonal Voronoi regions, integrating the $N$-dimensional Gaussian PDF over $\mathcal{R}_k^c$ exactly is often intractable. Instead, apply Boole's **Union Bound** (§5.1.1)!

Given $\mathbf{s}_i$ was transmitted, an error happens if $\mathbf{r}$ lands closer to *at least one* other symbol $\mathbf{s}_k$ ($k \ne i$). Since the pairwise error probability between $\mathbf{s}_i$ and $\mathbf{s}_k$ is $Q\!\left(\frac{d_{ik}}{\sqrt{2N_0}}\right)$:

$$P(e \mid m_i) = P\!\left(\bigcup_{k \ne i} \big\{\|\mathbf{r} - \mathbf{s}_k\| < \|\mathbf{r} - \mathbf{s}_i\|\big\}\right) \le \sum_{\substack{k=1 \\ k \ne i}}^{M} Q\!\left(\frac{d_{ik}}{\sqrt{2 N_0}}\right)$$

Averaging over all $M$ equiprobable symbols yields the **Union Bound on Symbol Error Probability $P_s$**:

$$P_s \le \frac{1}{M}\sum_{i=1}^{M}\sum_{\substack{k=1 \\ k \ne i}}^{M} Q\!\left(\frac{d_{ik}}{\sqrt{2 N_0}}\right)$$

#### Nearest-Neighbor Approximation (High-SNR Power Tool!)

Because $Q(x) \sim e^{-x^2/2}$ decays **super-exponentially** with distance, at moderate-to-high SNR the Union Bound sum is completely dominated by the **minimum Euclidean distance** $d_{\min} = \min_{i \ne k} d_{ik}$! Let $\bar{N}_{\min}$ be the average number of nearest neighbors at distance $d_{\min}$ per constellation point. Dropping all farther terms yields the amazingly accurate **Nearest-Neighbor Approximation**:

$$P_s \approx \bar{N}_{\min}\,Q\!\left(\frac{d_{\min}}{\sqrt{2 N_0}}\right)$$

![Figure 10.5](./assets/Figure-10.5.png)
> *Figure 10.5: Geometric interpretation of the Union Bound on a 2D constellation showing pairwise error half-planes overlapping in the corners (explaining why the Union Bound is slightly conservative, yet asymptotically tight at high SNR).*

#### Worked Example 10.2: MAP Threshold Shift & Exact Binary Error Probability (GATE Classic)

**Problem:** A binary communication system transmits $s_1(t) = +2\text{ V}$ with prior probability $P(m_1) = 0.75$ and $s_2(t) = -2\text{ V}$ with $P(m_2) = 0.25$ over duration $T = 1\text{ ms}$ through an AWGN channel with $N_0/2 = 10^{-3}\text{ W/Hz}$.
(a) Find the signal energies $E_1, E_2$, basis function $\phi_1(t)$, and scalar coordinates $s_1, s_2$.
(b) Find the optimal MAP decision threshold $\gamma_{\text{opt}}$ and the resulting exact minimum probability of error $P_{e,\text{MAP}}$. Compare with the ML threshold ($\gamma = 0$).

**Solution:**
1. **Signal-space coordinates:**
   * $E_1 = E_2 = \int_0^{10^{-3}} 2^2\,dt = 4 \times 10^{-3}\text{ J}$.
   * Basis $\phi_1(t) = \frac{1}{\sqrt{T}} = \sqrt{1000}$ on $[0, 1\text{ ms}]$.
   * Coordinates: $s_1 = +\sqrt{E_1} = +\sqrt{4 \times 10^{-3}} = +0.06325$, $s_2 = -0.06325$ (distance $d_{12} = 2\sqrt{E} = 0.12649$).
   * Noise variance per dimension: $\sigma^2 = N_0/2 = 10^{-3} \implies \sigma = \sqrt{10^{-3}} = 0.03162$.
   * Notice $s_1/\sigma = \sqrt{4 \times 10^{-3} / 10^{-3}} = \mathbf{2.0}$!
2. **Optimal MAP threshold:**
   $$\gamma_{\text{opt}} = \frac{s_1 + s_2}{2} + \frac{\sigma^2}{s_1 - s_2}\ln\!\left(\frac{P(m_2)}{P(m_1)}\right) = 0 + \frac{10^{-3}}{0.12649}\ln\!\left(\frac{0.25}{0.75}\right) = (7.906 \times 10^{-3})(-1.0986) = \mathbf{-0.00869}$$
   (Normalized to $\sigma$: $\gamma_{\text{opt}}/\sigma = -\frac{1}{4}\ln 3 \approx -0.2747$—shifted toward the less likely symbol $s_2$!)
3. **Exact MAP vs. ML error probability:**
   * **MAP:**
     $$P_{e,\text{MAP}} = P(m_1)\,Q\!\left(\frac{s_1 - \gamma_{\text{opt}}}{\sigma}\right) + P(m_2)\,Q\!\left(\frac{\gamma_{\text{opt}} - s_2}{\sigma}\right)$$
     $$= 0.75\,Q(2 + 0.2747) + 0.25\,Q(2 - 0.2747) = 0.75\,Q(2.275) + 0.25\,Q(1.725)$$
     $$= 0.75(0.01145) + 0.25(0.04226) = 0.00859 + 0.01057 = \mathbf{0.01916}$$
   * **ML ($\gamma = 0$):** $P_{e,\text{ML}} = Q(2.0) = \mathbf{0.02275}$! MAP clearly achieves lower error probability whenever priors are unequal!

---

## Chapter 10 Summary & Key Formulas

| Concept | Key Formula | Core Engineering Takeaway |
| :--- | :--- | :--- |
| **Signal-Space Isometry** | $E_i = \|\mathbf{s}_i\|^2$, $\;d_{ik}^2 = \|\mathbf{s}_i - \mathbf{s}_k\|^2 = E_i + E_k - 2\rho_{ik}\sqrt{E_i E_k}$ | Turns continuous waveforms into $N$-D Euclidean points ($N \le M$). |
| **AWGN Noise Projections** | $n_j = \int_0^T w(t)\phi_j(t)\,dt \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}\!\left(0, \dfrac{N_0}{2}\right)$ | Theorem of Irrelevance: noise outside signal space carries zero info. |
| **Matched Filter** | $h_{\text{opt}}(t) = k\,s(T - t)$, $\;\text{SNR}_{\max} = \dfrac{2E}{N_0}$ | Peak SNR depends *only* on energy $E$; identical to correlator at $t = T$. |
| **Colored-Noise MF** | $H_{\text{opt}}(f) = \dfrac{S^*(f)e^{-j2\pi f T}}{S_N(f)}$ | Cascade of whitening filter ($1/\sqrt{S_N}$) + white matched filter. |
| **MAP vs. ML Rule** | MAP: $\min_k\big[\|\mathbf{r}-\mathbf{s}_k\|^2 - N_0\ln P(m_k)\big]$; ML: $\min_k \|\mathbf{r}-\mathbf{s}_k\|^2$ | ML = Minimum Euclidean Distance (Voronoi cells) when symbols are equiprobable. |
| **Unequal-Prior Threshold** | $\gamma_{\text{opt}} = \dfrac{s_1 + s_2}{2} + \dfrac{N_0}{2(s_1 - s_2)}\ln\dfrac{P(m_2)}{P(m_1)}$ | Expands decision region of the more probable symbol. |
| **Universal Binary $P_e$** | $P_e = Q\!\left(\dfrac{d_{12}}{\sqrt{2N_0}}\right)$; $M$-ary: $P_s \approx \bar{N}_{\min} Q\!\left(\dfrac{d_{\min}}{\sqrt{2N_0}}\right)$ | Single master equation governing all coherent modulations in Chapter 11! |

---

[[INDEX|← Syllabus]] | [[09-Baseband-Pulse-Transmission-Line-Coding-ISI-and-Equalization|← Previous]] | [[11-Digital-Passband-Modulation-Coherent-and-Non-Coherent|Next →]] | [[CHEATSHEET|Cheat Sheet]]
