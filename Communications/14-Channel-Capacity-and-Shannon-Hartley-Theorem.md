---
subject: "Communications"
topic: 14
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[13-Information-Theory-Entropy-and-Source-Coding|← Previous]] | [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 14. Channel Capacity, Shannon–Hartley Theorem, and Power–Bandwidth Trade-Offs

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Channel Capacity and Shannon-Hartley))
    Discrete Memoryless Channels
      Transition Matrix and Capacity C = max I(X;Y)
      Lossless Deterministic and Noiseless Channels
      BSC C = 1 - H_b(p)
      BEC C = 1 - epsilon and Symmetric Channels
      Shannon Second Noisy-Channel Coding Theorem
    Differential Entropy and AWGN Capacity
      Differential Entropy h(X) and Gaussian Maximization
      Shannon-Hartley Theorem C = B log_2(1 + S/N_0 B)
      Bandwidth-Limited vs Power-Limited and C_inf
    Shannon Limit and Water-Filling
      Ultimate Shannon Limit E_b/N_0 = -1.59 dB
      Spectral-Efficiency Plane eta vs E_b/N_0
      Water-Filling for Parallel and Colored Channels
```

---

## 14.1 Discrete Memoryless Channels (DMC) and Channel Capacity

Before 1948, every electrical engineer believed an intuitive "common-sense" law: *in any noisy channel, the only way to drive the bit-error rate to zero is to drive the transmission speed to zero (or transmit power to infinity)*. Claude Shannon shattered that belief forever by proving that every noisy channel possesses a sharp, strictly positive speed limit called its **Channel Capacity $C$**—below $C$, arbitrarily error-free communication is possible with finite power!

### 14.1.1 Channel transition probability matrix $P(Y|X)$ and formal definition of capacity $C = \max_{P(X)} I(X; Y)$

A **Discrete Memoryless Channel (DMC)** takes discrete input symbols $X \in \{x_1, \dots, x_m\}$ and produces discrete output symbols $Y \in \{y_1, \dots, y_n\}$, where each output depends *only* on the current input (memoryless). The channel is completely specified by its $m \times n$ **Channel Transition Probability Matrix** $\mathbf{P} = [p_{ij}]$ with $p_{ij} = P(Y = y_j \mid X = x_i)$:
* Every entry satisfies $p_{ij} \ge 0$, and **every ROW sums to $1$**: $\sum_{j=1}^{n} p_{ij} = 1$.

Notice that mutual information $I(X; Y)$ depends on **two** things: the fixed physical channel $P(Y \mid X)$ *and* our choice of input symbol probabilities $P(X)$! Maximizing $I(X; Y)$ over all valid input distributions defines the **Channel Capacity** (in bits per channel use):

$$C \equiv \max_{P(X)} I(X; Y) \qquad (\text{bits/channel use})$$

If the channel is used at rate $r_s$ symbols/sec, the capacity in bits/second is $C_t = r_s C\text{ bps}$. Because $I(X; Y)$ is a **concave function** of $P(X)$ for a fixed channel, the optimization always has a clean global maximum!

### 14.1.2 Lossless, deterministic, and noiseless channel capacities

Three degenerate special cases build razor-sharp intuition:

| Channel Type | Structure of Matrix $P(Y \mid X)$ | Conditional Entropies | Capacity $C$ |
| :--- | :--- | :--- | :--- |
| **Lossless Channel** | Every **column** has only ONE nonzero entry (knowing $Y$ uniquely determines $X$) | $H(X \mid Y) = 0$ | $C = \max H(X) = \mathbf{\log_2 m}$ |
| **Deterministic Channel** | Every **row** has a single `1` and all other entries `0` (knowing $X$ uniquely fixes $Y$) | $H(Y \mid X) = 0$ | $C = \max H(Y) = \mathbf{\log_2 n}$ |
| **Noiseless Channel** | Both lossless AND deterministic (square $m \times m$ permutation/identity matrix) | $H(X \mid Y) = H(Y \mid X) = 0$ | $C = \mathbf{\log_2 m = \log_2 n}$ |
| **Useless (Zero-Cap.) Channel** | All rows identical ($Y$ independent of $X$) | $H(Y \mid X) = H(Y)$ | $C = \mathbf{0}$ |

### 14.1.3 Binary Symmetric Channel (BSC): exact derivation of $C_{\text{BSC}} = 1 - H_b(p)$

In a **Binary Symmetric Channel (BSC)** with bit-flip (crossover) probability $p \in [0, 1]$:
$$\mathbf{P}_{\text{BSC}} = \begin{bmatrix} 1 - p & p \\ p & 1 - p \end{bmatrix}$$

```mermaid
flowchart LR
    X0["X = 0"] -->|"1 - p"| Y0["Y = 0"]
    X0 -->|"p"| Y1["Y = 1"]
    X1["X = 1"] -->|"p"| Y0
    X1 -->|"1 - p"| Y1
```

Let us compute $I(X; Y) = H(Y) - H(Y \mid X)$ step by step!
1. **Conditional noise entropy $H(Y \mid X)$:**
   For *both* $X = 0$ and $X = 1$, the output distribution is $\{1 - p, p\}$, so:
   $$H(Y \mid X = 0) = H(Y \mid X = 1) = H_b(p) \implies H(Y \mid X) = P(X=0)H_b(p) + P(X=1)H_b(p) = H_b(p)$$
   Remarkably, $H(Y \mid X) = H_b(p)$ is **completely independent of the input distribution $P(X)$!**
2. **Maximizing $H(Y)$:** Since $Y$ is binary, $H(Y) \le \log_2 2 = 1\text{ bit}$, achieved with equality when $P(Y=0) = P(Y=1) = \frac{1}{2}$—which occurs when the inputs are **equiprobable** ($P(X=0) = P(X=1) = \frac{1}{2}$)!
3. **Exact BSC Capacity:**
   $$C_{\text{BSC}} = \mathbf{1 - H_b(p)} = 1 + p\log_2 p + (1 - p)\log_2(1 - p) \qquad (\text{bits/use})$$

**Physical Sanity Checks:**
* **$p = 0$ (noiseless wire):** $H_b(0) = 0 \implies C = 1\text{ bit/use}$.
* **$p = 0.5$ (pure coin flip—output independent of input):** $H_b(0.5) = 1 \implies C = \mathbf{0}$!
* **$p = 1$ (perfect inverter—flips EVERY bit!):** $H_b(1) = 0 \implies C = \mathbf{1\text{ bit/use}}$! Why? Because the receiver simply puts a NOT gate at the output and recovers 100% of bits error-free!

### 14.1.4 Binary Erasure Channel (BEC): exact derivation of $C_{\text{BEC}} = 1 - \epsilon$ and symmetric/cascaded channels

In a **Binary Erasure Channel (BEC)**, bits are *never* silently flipped—instead, with probability $\epsilon$, a bit is wiped out into a known **erasure symbol `?`** (e.g., dropped Ethernet packets or deep-fade flags!):

$$\mathbf{P}_{\text{BEC}} = \begin{bmatrix} 1 - \epsilon & \epsilon & 0 \\ 0 & \epsilon & 1 - \epsilon \end{bmatrix} \qquad (\text{outputs } Y \in \{0, ?, 1\})$$

Compute $I(X; Y) = H(X) - H(X \mid Y)$ directly:
* If $Y = 0$ or $Y = 1$: we know $X$ with $100\%$ certainty $\implies H(X \mid Y = 0) = H(X \mid Y = 1) = 0$!
* If $Y = ?$ (occurs with probability $P(Y = ?) = \epsilon$): we learned *nothing* about $X$, so $H(X \mid Y = ?) = H(X)$!
* Therefore:
  $$H(X \mid Y) = \epsilon\,H(X) \implies I(X; Y) = H(X) - \epsilon\,H(X) = (1 - \epsilon)H(X)$$
* Maximizing over $P(X)$ sets $H(X) = 1\text{ bit}$ (equiprobable inputs), yielding:

$$C_{\text{BEC}} = \mathbf{1 - \epsilon} \qquad (\text{bits/use})$$

> [!tip] BSC vs. BEC Insight!
> At $\epsilon = p = 0.5$, the **BSC has ZERO capacity** ($C_{\text{BSC}} = 0$), whereas the **BEC still has $C_{\text{BEC}} = 0.5\text{ bits/use}$**! Knowing *where* your errors happened (erasures) is vastly more valuable than silent unknown bit flips!

#### General Symmetric DMC & Cascaded Channels

* **Symmetric Channel Rule (GATE Shortcut!):** A DMC is **symmetric** if every row of $\mathbf{P}$ is a permutation of the first row $\mathbf{r} = [r_1, \dots, r_n]$ AND every column is a permutation of every other column. For **any** symmetric DMC, uniform inputs achieve capacity directly:
  $$C_{\text{sym}} = \log_2 n - H(\mathbf{r}) = \log_2 n + \sum_{j=1}^{n} r_j\log_2 r_j$$
* **Cascaded BSCs:** Cascading two independent BSCs with crossover probabilities $p_1$ and $p_2$ forms one equivalent BSC with crossover probability $p_{\text{eq}} = p_1(1 - p_2) + (1 - p_1)p_2$, whose capacity is strictly $\le \min(C_1, C_2)$ (confirming the Data Processing Inequality!).

![Figure 14.1](./assets/Figure-14.1.png)
> *Figure 14.1: Comparison of Binary Symmetric Channel capacity $C_{\text{BSC}} = 1 - H_b(p)$ vs. Binary Erasure Channel capacity $C_{\text{BEC}} = 1 - \epsilon$, illustrating why knowing error locations preserves $50\%$ capacity even at $\epsilon = 0.5$.*

### 14.1.5 Shannon's Second (Noisy-Channel Coding) Theorem: reliable communication iff $R < C$

> **Shannon's Noisy-Channel Coding Theorem (1948):**
> Consider a discrete memoryless channel of capacity $C$ (bits/use) and a source of entropy/rate $R$ (bits/use):
> 1. **Achievability ($R < C$):** For *any* rate $R < C$ and *any* arbitrarily tiny target error probability $\delta > 0$ (say $10^{-15}$!), there exists a channel code of sufficiently long block length $N$ whose decoding error probability satisfies $P_e < \delta$!
> 2. **Converse ($R > C$):** If $R > C$, it is **mathematically impossible** to achieve arbitrarily low error probability—$P_e$ is strictly bounded away from zero no matter how complex your encoder/decoder is!

**Shannon's Source–Channel Separation Theorem:** A source of entropy rate $R_{\text{src}} = r_s H(X)$ can be reliably transmitted over a channel of capacity $C_t$ (bps) iff $R_{\text{src}} < C_t$—and you lose ZERO optimality by separating design into two independent boxes: (1) an optimal **Source Coder** (compress to $H(X)$) followed by (2) an optimal **Channel Coder** (Chapter 15)!

---

## 14.2 Differential Entropy and the AWGN Channel Capacity

Real radio, copper, optical, and satellite channels carry **continuous-amplitude voltages** corrupted by continuous **AWGN**—not discrete binary symbols. How do we lift Shannon's capacity theorem into the continuous AWGN world?

### 14.2.1 Continuous (differential) entropy $h(X)$ and proof that Gaussian maximizes $h(X)$ for fixed variance $\sigma^2$

For a continuous random variable $X$ with PDF $f_X(x)$, define the **Differential Entropy** $h(X)$ (in bits):

$$h(X) = -\int_{-\infty}^{\infty} f_X(x)\log_2 f_X(x)\,dx$$

> [!warning] Crucial Subtlety: Differential Entropy Can Be NEGATIVE!
> Unlike discrete entropy $H(X) \ge 0$, differential entropy $h(X)$ can be positive, zero, OR **negative**! For example, $X \sim \operatorname{Uniform}(0, a)$ has $h(X) = \log_2 a$, which is $-1\text{ bit}$ when $a = 0.5$! Also, scaling $Y = aX$ shifts $h(aX) = h(X) + \log_2|a|$. However, **Mutual Information** $I(X; Y) = h(Y) - h(Y \mid X)$ is a *difference* of two differential entropies, so all scale shifts cancel and $I(X; Y) \ge 0$ ALWAYS remains exact and non-negative!

#### Exact Differential Entropy of a Gaussian RV $X \sim \mathcal{N}(\mu, \sigma^2)$

Substitute $f_X(x) = \frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$ into $h(X) = -E[\log_2 f_X(X)]$:

$$h(X) = \log_2\!\big(\sqrt{2\pi\sigma^2}\big) + (\log_2 e)\,\frac{E[(X - \mu)^2]}{2\sigma^2} = \frac{1}{2}\log_2(2\pi\sigma^2) + \frac{1}{2}\log_2 e = \mathbf{\frac{1}{2}\log_2\!\big(2\pi e \sigma^2\big)}$$

#### Proof That Gaussian Maximizes Differential Entropy for Fixed Variance $\sigma^2$

Let $X$ be *any* continuous zero-mean RV with variance $E[X^2] = \sigma^2$ and PDF $p(x)$, and let $g(x) = \mathcal{N}(0, \sigma^2)$ be the Gaussian PDF with the exact same variance $\sigma^2$. By Gibbs' continuous inequality $D_{\text{KL}}(p \| g) \ge 0$:

$$0 \le \int_{-\infty}^{\infty} p(x)\log_2\!\left(\frac{p(x)}{g(x)}\right)dx = -h(X) - \int_{-\infty}^{\infty} p(x)\log_2 g(x)\,dx$$

Because $\log_2 g(x) = -\frac{1}{2}\log_2(2\pi\sigma^2) - \frac{x^2}{2\sigma^2}\log_2 e$ depends on $x$ *only* through $x^2$, and $\int x^2 p(x)\,dx = \sigma^2 = \int x^2 g(x)\,dx$, the second integral equals $+h(G) = \frac{1}{2}\log_2(2\pi e\sigma^2)$! Therefore:

$$h(X) \le \frac{1}{2}\log_2(2\pi e \sigma^2) \qquad (\text{equality iff } X \sim \mathcal{N}(0, \sigma^2)!)$$

**Double Physical Meaning:** (1) For a fixed transmit power $S$, the **best input waveform** to maximize information rate is **Gaussian**! (2) Conversely, for a fixed noise power $N$, **Gaussian noise is the WORST possible additive noise** nature can throw at a communication link!

### 14.2.2 Exact derivation of the Shannon–Hartley Capacity Theorem: $C = B \log_2\left(1 + \frac{S}{N_0 B}\right)$

Now consider a continuous-time channel strictly bandlimited to **$B\text{ Hz}$**, with average transmit signal power constraint **$E[X^2(t)] \le S$** and additive white Gaussian noise of two-sided PSD $N_0/2$ (so total in-band noise power is **$N = N_0 B$**).

1. **Discrete-Time Conversion via Nyquist Sampling:** By the Nyquist–Shannon sampling theorem (§8.1.1), any signal strictly bandlimited to $B\text{ Hz}$ is completely represented by **$2B$ independent samples per second**!
2. **Per-Sample AWGN Model:** Each sample obeys $Y_k = X_k + Z_k$, where $E[X_k^2] \le S$, noise samples are i.i.d. $Z_k \sim \mathcal{N}(0, N)$ (with $N = N_0 B$) independent of $X_k$, so output variance is $\operatorname{Var}(Y_k) = S + N$.
3. **Maximize Mutual Information Per Sample:**
   $$I(X_k; Y_k) = h(Y_k) - h(Y_k \mid X_k) = h(Y_k) - h(Z_k)$$
   * Noise differential entropy is fixed: $h(Z_k) = \dfrac{1}{2}\log_2(2\pi e N)$.
   * By §14.2.1, $h(Y_k)$ is maximized when $Y_k$ is Gaussian (achieved by making input $X_k \sim \mathcal{N}(0, S)$!), giving $h_{\max}(Y_k) = \dfrac{1}{2}\log_2\!\big(2\pi e(S + N)\big)$!
   * Subtracting yields the exact capacity **per sample (per real dimension)**:
     $$C_{\text{sample}} = \frac{1}{2}\log_2\!\big(2\pi e(S + N)\big) - \frac{1}{2}\log_2(2\pi e N) = \frac{1}{2}\log_2\!\left(1 + \frac{S}{N}\right) \qquad (\text{bits/sample})$$
4. **Multiply by $2B$ Samples per Second** to get the celebrated **Shannon–Hartley Channel Capacity Theorem**:

$$C = 2B \cdot \frac{1}{2}\log_2\!\left(1 + \frac{S}{N}\right) = \mathbf{B\,\log_2\!\left(1 + \frac{S}{N}\right) = B\,\log_2\!\left(1 + \frac{S}{N_0 B}\right)} \qquad (\text{bits/sec})$$

### 14.2.3 Bandwidth-limited vs. power-limited regimes and infinite-bandwidth limit $C_\infty = 1.44 \frac{S}{N_0}$

Look closely at what happens to $C = B\log_2\!\left(1 + \dfrac{S}{N_0 B}\right)$ at the two extremes of bandwidth $B$ (holding transmit power $S$ and noise density $N_0$ fixed!):

1. **Bandwidth-Limited Regime (High SNR: $S/(N_0 B) \gg 1$):**
   * Doubling transmit power ($+3\text{ dB}$) adds only **$1\text{ bit/s/Hz}$** (logarithmic growth—diminishing returns!).
   * Doubling bandwidth $B$ nearly **doubles** capacity $C$ linearly!
   * *Engineering strategy:* Use high-order constellations ($64\text{-QAM}$, $256\text{-QAM}$) + high-rate codes ($R_c = 3/4, 5/6$).
2. **Power-Limited Regime (Low SNR / Infinite Bandwidth: $B \to \infty$):**
   What happens if we buy **INFINITE bandwidth** ($B \to \infty$) for fixed power $S$? Does capacity $C$ go to infinity?! **NO!** Because widening $B$ lets in *more* total noise $N = N_0 B \to \infty$, driving $\text{SNR} = S/(N_0 B) \to 0$!
   Apply the exact Taylor limit $\ln(1 + x) \approx x$ as $x = \dfrac{S}{N_0 B} \to 0$:
   $$C_\infty = \lim_{B \to \infty} B\,\log_2\!\left(1 + \frac{S}{N_0 B}\right) = \lim_{B \to \infty} B\cdot(\log_2 e)\cdot\frac{S}{N_0 B} = \mathbf{\frac{S}{N_0}\log_2 e \approx 1.4427\,\frac{S}{N_0}} \qquad (\text{bits/sec})$$

![Figure 14.2](./assets/Figure-14.2.png)
> *Figure 14.2: AWGN channel capacity $C$ versus bandwidth $B$ for fixed signal power $S$ and noise PSD $N_0$, illustrating linear growth in the bandwidth-limited zone saturating smoothly to the hard asymptote $C_\infty = 1.443\,S/N_0$ as $B \to \infty$.*

**Profound Reality Check:** Even with **infinite free spectrum**, a transmitter with fixed power $S$ and thermal noise floor $N_0$ can **NEVER** exceed $1.443\,S/N_0\text{ bps}$!

---

## 14.3 The Ultimate Shannon Limit and Spectral-Efficiency Plane

### 14.3.1 Derivation of the Shannon Limit $\left(\frac{E_b}{N_0}\right)_{\min} = \ln 2 \approx 0.693 = -1.59\text{ dB}$ as $B \to \infty$

Suppose we operate right at the Shannon capacity boundary ($R_b = C$), where average signal power is $S = E_b R_b = E_b C$. Define the **Bandwidth (Spectral) Efficiency**:

$$\eta = \frac{R_b}{B} = \frac{C}{B} \qquad (\text{bits/sec/Hz})$$

Substitute $S = E_b C$ into the Shannon–Hartley formula $C = B\log_2\!\left(1 + \dfrac{S}{N_0 B}\right)$:

$$\frac{C}{B} = \log_2\!\left(1 + \frac{E_b}{N_0}\cdot\frac{C}{B}\right) \implies \eta = \log_2\!\left(1 + \eta\,\frac{E_b}{N_0}\right)$$

Solve explicitly for the **minimum required $E_b/N_0$** to reliably transmit at spectral efficiency $\eta$:

$$\mathbf{\frac{E_b}{N_0} \ge \frac{2^\eta - 1}{\eta}}$$

Now let bandwidth grow arbitrarily large so $\eta = C/B \to 0^+$ (using $2^\eta = e^{\eta\ln 2} \approx 1 + \eta\ln 2$):

$$\left(\frac{E_b}{N_0}\right)_{\min} = \lim_{\eta \to 0^+} \frac{2^\eta - 1}{\eta} = \mathbf{\ln 2 \approx 0.6931} \implies 10\log_{10}(\ln 2) = \mathbf{-1.59\text{ dB!}}$$

> [!tip] The Absolute Speed of Light of Communications: $-1.59\text{ dB}$!
> No modulation scheme, no error-correcting code, and no computer in the universe can achieve reliable communication over an AWGN channel if $E_b/N_0 < -1.59\text{ dB}$! (Check specific points on the curve $\frac{2^\eta - 1}{\eta}$: at $\eta = 1\text{ bps/Hz}$, minimum $E_b/N_0 = 1 = \mathbf{0\text{ dB}}$; at $\eta = 2\text{ bps/Hz}$, minimum $E_b/N_0 = 1.5 = \mathbf{+1.76\text{ dB}}$; at $\eta = 4\text{ bps/Hz}$, minimum $E_b/N_0 = 15/4 = 3.75 = \mathbf{+5.74\text{ dB}}$!)

### 14.3.2 Bandwidth efficiency diagram ($\eta = R_b/B$ vs. $E_b/N_0$): plotting BPSK, QPSK, M-QAM, M-FSK against the Shannon boundary

Plotting $\eta = R_b/B$ (on a log scale) against $E_b/N_0$ (in dB) creates the famous **Bandwidth-Efficiency Plane**—the master map of *all* digital communication systems!

![Figure 14.3](./assets/Figure-14.3.png)
> *Figure 14.3: The Bandwidth-Efficiency Plane ($\eta = R_b/B$ vs. $E_b/N_0$ in dB) displaying the Shannon Capacity Boundary $\frac{E_b}{N_0} = (2^\eta - 1)/\eta$, the vertical $-1.59\text{ dB}$ wall, the unattainable region, and uncoded modulation operating points ($P_b = 10^{-5}$) showing the $8\text{–}9\text{ dB}$ gap closed by Turbo/LDPC codes.*

Look at what the map reveals instantly:
* **Unattainable Region (Left of the Curve):** Physically impossible for any system.
* **Uncoded BPSK / QPSK** at $P_b = 10^{-5}$ sit at $E_b/N_0 = 9.6\text{ dB}$—a huge **$7.8\text{–}9.6\text{ dB}$ gap** to the right of the Shannon boundary!
* **How do we move left toward Shannon's boundary?** **Channel Coding (Chapter 15)**—Turbo, LDPC, and Polar codes push practical systems to within **$0.1\text{–}0.5\text{ dB}$** of the exact Shannon curve!
* **Direction of $M$:** Increasing $M$ in **$M$-QAM / $M$-PSK** moves **up and right** (trading power to save bandwidth); increasing $M$ in **$M$-FSK** moves **down and left** straight toward the $-1.59\text{ dB}$ wall (trading bandwidth to save power!).

#### Worked Example 14.1: Shannon–Hartley Capacity, $C_\infty$, and Coding Gap (GATE Classic)

**Problem:** An AWGN channel has bandwidth $B = 4\text{ kHz}$ and received signal-to-noise ratio $\text{SNR} = S / (N_0 B) = 15$ ($11.76\text{ dB}$).
(a) Compute the exact Shannon capacity $C$ in kbps.
(b) Keeping $S$ and $N_0$ fixed, what is the maximum capacity if the bandwidth is expanded to $B \to \infty$?
(c) If we transmit at $R_b = 8\text{ kbps}$ ($\eta = 2\text{ bps/Hz}$) across the $4\text{ kHz}$ channel, find the actual $E_b/N_0$ (in dB) and compare it with the Shannon minimum $E_b/N_0$ for $\eta = 2\text{ bps/Hz}$.

**Solution:**
1. **Capacity at $B = 4\text{ kHz}$:**
   $$C = B\log_2(1 + \text{SNR}) = 4000\,\log_2(1 + 15) = 4000 \times 4 = \mathbf{16\text{ kbps}}$$
2. **Infinite-bandwidth limit $C_\infty$:**
   First find $S/N_0 = B \cdot \text{SNR} = 4000 \times 15 = 60{,}000\text{ Hz}$. Then:
   $$C_\infty = 1.4427 \times \frac{S}{N_0} = 1.4427 \times 60{,}000 = \mathbf{86.56\text{ kbps}}$$
3. **Comparing actual vs. minimum $E_b/N_0$ at $R_b = 8\text{ kbps}$:**
   * Actual $E_b/N_0 = \dfrac{S / N_0}{R_b} = \dfrac{60{,}000}{8000} = 7.5 \implies 10\log_{10}(7.5) = \mathbf{8.75\text{ dB}}$.
   * Shannon minimum for $\eta = 2\text{ bps/Hz}$: $\dfrac{2^2 - 1}{2} = 1.5 \implies 10\log_{10}(1.5) = \mathbf{1.76\text{ dB}}$.
   * Since $8.75\text{ dB} > 1.76\text{ dB}$ (equivalently $R_b = 8\text{ kbps} < C = 16\text{ kbps}$), reliable communication is guaranteed—with a **$6.99\text{ dB}$ margin** above the Shannon limit!

### 14.3.3 Water-filling capacity allocation for parallel/colored-noise Gaussian channels

What if our channel does **not** have flat white noise—for example, a broadband DSL telephone line, an OFDM subchannel bank (Chapter 18), or a MIMO eigen-channel bank with $K$ parallel independent subchannels of bandwidth $B_i$ and *different* noise powers $N_i$ (or channel gains $|H_i|^2$)? How should we divide a fixed total transmit power budget $\sum_{i=1}^K P_i = P_{\text{total}}$ across the $K$ subchannels to **maximize total capacity**?

Form the constrained optimization problem:

$$\max_{P_i \ge 0} \sum_{i=1}^{K} \log_2\!\left(1 + \frac{P_i |H_i|^2}{N_i}\right) \qquad \text{subject to} \qquad \sum_{i=1}^{K} P_i = P_{\text{total}}$$

Setting up the Lagrangian $\mathcal{L} = \sum_i \log_2\!\left(1 + \frac{P_i}{\sigma_i^2}\right) - \lambda\left(\sum_i P_i - P_{\text{total}}\right)$ (where $\sigma_i^2 = N_i / |H_i|^2$ is the effective normalized noise floor of subchannel $i$) and differentiating $\frac{\partial \mathcal{L}}{\partial P_i} = 0$ with KKT condition $P_i \ge 0$ yields the legendary **Water-Filling (Water-Pouring) Algorithm**:

$$P_i^* = \left(\mu - \frac{N_i}{|H_i|^2}\right)^+ = \max\!\left(0,\; \mu - \frac{N_i}{|H_i|^2}\right)$$

where the constant **"water level" $\mu$** is chosen so that $\sum_{i=1}^{K} P_i^* = P_{\text{total}}$!

![Figure 14.4](./assets/Figure-14.4.png)
> *Figure 14.4: Geometric Water-Filling interpretation—pouring total power $P_{\text{total}}$ like water into a vessel whose uneven bottom height equals the effective noise floor $N_i / |H_i|^2$; deep clean subchannels receive the most power while noisy subchannels above the water level $\mu$ receive zero power.*

**Counterintuitive Engineering Genius:** Beginners often guess *"give MORE power to weak, noisy channels to help them out!"* Shannon's water-filling proves the **exact opposite**: **pour MORE power into the CLEANEST, STRONGEST subchannels** (where each watt buys the most extra bits/sec), and **turn OFF ($P_i = 0$)** subchannels whose noise floor sits above the water line $\mu$! (In continuous colored noise $S_N(f)$ across a channel $H(f)$, the exact continuous capacity is $C = \int_{\mathcal{B}} \log_2\!\left(\frac{\mu |H(f)|^2}{S_N(f)}\right)df$!)

---

## Chapter 14 Summary & Key Formulas

| Concept | Key Formula | Core Engineering Takeaway |
| :--- | :--- | :--- |
| **DMC Capacity** | $C = \max_{P(X)} I(X; Y)$ (bits/channel use) | Symmetric DMC: $C = \log_2 n - H(\text{row})$, achieved by uniform inputs. |
| **BSC & BEC Capacity** | $C_{\text{BSC}} = 1 - H_b(p)$; $\;C_{\text{BEC}} = 1 - \epsilon$ | Knowing error locations (BEC) retains capacity even at $\epsilon = 0.5$. |
| **Gaussian Diff. Entropy** | $h(X) \le \dfrac{1}{2}\log_2(2\pi e \sigma^2)$ (equality iff Gaussian) | Gaussian input maximizes rate; Gaussian noise is the worst possible noise. |
| **Shannon–Hartley Theorem** | $C = B\log_2\!\left(1 + \dfrac{S}{N_0 B}\right)$ (bps) | Reliable error-free communication exists iff $R_b < C$. |
| **Infinite-BW Limit** | $C_\infty = \dfrac{S}{N_0}\log_2 e \approx 1.443\,\dfrac{S}{N_0}$ | Infinite bandwidth cannot give infinite capacity at finite power $S$! |
| **Ultimate Shannon Limit** | $\dfrac{E_b}{N_0} \ge \dfrac{2^\eta - 1}{\eta} \xrightarrow{\eta \to 0} \ln 2 = \mathbf{-1.59\text{ dB}}$ | Hard physical wall for reliable AWGN communication at any code/modulation. |
| **Water-Filling Allocation** | $P_i^* = \max\!\left(0,\; \mu - \dfrac{N_i}{|H_i|^2}\right)$, $\;\sum P_i^* = P_{\text{tot}}$ | Allocate more power to cleaner subchannels; zero power to hopeless subchannels. |

---

[[INDEX|← Syllabus]] | [[13-Information-Theory-Entropy-and-Source-Coding|← Previous]] | [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC|Next →]] | [[CHEATSHEET|Cheat Sheet]]
