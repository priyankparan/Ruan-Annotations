---
subject: "Communications"
topic: 13
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[12-Synchronization-and-RF-Link-Budget-Fundamentals|← Previous]] | [[14-Channel-Capacity-and-Shannon-Hartley-Theorem|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 13. Information Theory: Entropy, Mutual Information, and Source Coding

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Information Theory and Source Coding))
    Information and Entropy
      Self-Information Surprise -log_2 P(x_i)
      Entropy H(X) Bounds and Binary H_b(p)
      DMS n-th Extension and Markov Sources
    Joint Conditional and Mutual Info
      Joint H(X,Y) Equivocation H(X|Y) Chain Rule
      Mutual Information I(X;Y) and Venn Diagram
      KL Divergence Gibbs and Data Processing Inequality
    Lossless Source Coding
      Fixed vs Variable Prefix-Free Codes
      Kraft-McMillan Inequality and Code Trees
      Shannon First Theorem Efficiency Redundancy
      Shannon-Fano vs Optimal Huffman Coding
      Lempel-Ziv LZ77 LZ78 LZW and Arithmetic Coding
```

---

## 13.1 Information Measure and Source Entropy

In 1948, Claude Shannon published *"A Mathematical Theory of Communication"*—arguably the single greatest engineering paper of the 20th century—answering two breathtaking questions:
1. **How tightly can we compress a message without losing a single bit of data?** (Source Coding — this chapter!)
2. **How fast can we transmit data across a noisy channel with arbitrarily close to ZERO errors?** (Channel Capacity & Error-Control Coding — Chapters 14 & 15!)

Everything starts by defining **information** mathematically—stripped of human semantics and measured purely through **uncertainty (surprise)**!

### 13.1.1 Physical intuition of surprise/uncertainty and axiomatic derivation of self-information $I(x_i) = -\log_2 P(x_i)$

Suppose a weather sensor sends you one of two messages:
* Message A: *"The sun rose in the east today"* ($P(A) = 0.999999$) $\implies$ zero surprise, zero information!
* Message B: *"A magnitude-7 earthquake just struck"* ($P(B) = 0.0001$) $\implies$ huge surprise, huge information!

What mathematical function $I(p)$ of an event's probability $p = P(x_i) \in (0, 1]$ satisfies our three physical axioms of **Self-Information**?
1. **Certainty carries zero information:** $I(1) = 0$.
2. **Rarer events carry strictly more information:** $p_1 < p_2 \implies I(p_1) > I(p_2)$ (monotonically decreasing).
3. **Additivity for independent events:** Learning two independent events $x_i$ and $y_j$ (joint probability $p_1 p_2$) must supply the *sum* of their individual informations:
   $$I(p_1 p_2) = I(p_1) + I(p_2)$$

The **unique** continuous solution to Cauchy's functional equation $I(p_1 p_2) = I(p_1) + I(p_2)$ is the logarithm:

$$I(x_i) = -\log_b P(x_i) = \log_b\!\left(\frac{1}{P(x_i)}\right)$$

The base $b$ simply sets the unit of information:
* **$b = 2$ $\implies$ bits** (Shannon's standard unit: 1 fair coin flip has $I = -\log_2(1/2) = \mathbf{1\text{ bit}}$!).
* **$b = e$ $\implies$ nats** ($1\text{ nat} = \log_2 e \approx 1.4427\text{ bits}$).
* **$b = 10$ $\implies$ Hartleys / bans** ($1\text{ Hartley} = \log_2 10 \approx 3.322\text{ bits}$).

### 13.1.2 Source entropy $H(X)$, bounds $0 \le H(X) \le \log_2 M$, binary entropy function $H_b(p)$, and source information rate $R = r_s H(X)$

Consider a **Discrete Memoryless Source (DMS)** $X$ that emits statistically independent symbols from an alphabet $\mathcal{X} = \{x_1, x_2, \dots, x_M\}$ with probabilities $\{p_1, p_2, \dots, p_M\}$ ($\sum_{i=1}^M p_i = 1$). The **average self-information per symbol**—called the **Source Entropy $H(X)$**—is the expectation of $I(x_i)$:

$$H(X) = E\big[I(X)\big] = -\sum_{i=1}^{M} p_i \log_2 p_i = \sum_{i=1}^{M} p_i \log_2\!\left(\frac{1}{p_i}\right) \qquad (\text{bits/symbol})$$
*(By continuity, $0\log_2 0 \equiv 0$, because an impossible symbol never occurs and adds zero uncertainty.)*

#### Fundamental Bounds on $H(X)$

$$0 \le H(X) \le \log_2 M$$

* **Lower Bound ($H(X) = 0$):** Achieved iff the source is completely deterministic ($p_k = 1$ for one symbol, $0$ for all others)—zero uncertainty!
* **Upper Bound ($H(X) = \log_2 M$):** Achieved **iff all $M$ symbols are equiprobable** ($p_i = 1/M$ for all $i$)! *(Proved cleanly in §13.2.3 via Gibbs' inequality!)*

#### Binary Entropy Function $H_b(p)$

For a binary source $\{0, 1\}$ with probabilities $(p, 1 - p)$:

$$H_b(p) = -p\log_2 p - (1 - p)\log_2(1 - p)$$

* Strictly concave, symmetric around $p = 0.5$: $H_b(p) = H_b(1 - p)$.
* $H_b(0) = H_b(1) = 0$; peaks at $H_b(0.5) = \mathbf{1\text{ bit/symbol}}$!

![Figure 13.1](./assets/Figure-13.1.png)
> *Figure 13.1: Binary entropy function $H_b(p)$ vs. symbol probability $p \in [0, 1]$ illustrating strict concavity, symmetry $H_b(p) = H_b(1-p)$, zero uncertainty at deterministic endpoints, and maximum uncertainty $1\text{ bit}$ at $p = 0.5$.*

#### Source Information Rate ($R$)

If the DMS emits symbols at rate $r_s$ symbols/second, its **average information rate** is:

$$R = r_s\,H(X) \qquad (\text{bits/sec})$$

### 13.1.3 Extension of a Discrete Memoryless Source (DMS) and Markov source entropy

1. **$n$-th Extension of a DMS ($X^n$):** Instead of coding one symbol at a time, group $n$ consecutive independent symbols into a single super-symbol block $(x_{i_1}, x_{i_2}, \dots, x_{i_n})$ drawn from an alphabet of size $M^n$. Because symbols are independent, $P(x_{i_1}, \dots, x_{i_n}) = \prod_{k=1}^n p_{i_k}$, and entropy scales **strictly linearly**:
   $$H(X^n) = n\,H(X)$$
   *(Why bother grouping blocks if entropy per symbol stays $H(X)$? Because Shannon's First Theorem §13.3.3 shrinks the $+1$-bit rounding overhead to $+1/n$ bits/symbol!)*
2. **Markov Source (Memory / Inter-Symbol Correlation):** Real English text (`q` is almost always followed by `u`!) and video pixels are NOT memoryless—the probability of the next symbol depends on the current state $S_i$! For a stationary ergodic first-order Markov source with steady-state state probabilities $\{\pi_i\}$ and transition probabilities $p_{ij} = P(S_j \mid S_i)$, the **entropy rate** is the state-averaged conditional entropy:
   $$H_{\text{Markov}} = \sum_{i} \pi_i H(S \mid S_i) = -\sum_{i} \pi_i \sum_{j} p_{ij}\log_2 p_{ij} \le H_{\text{DMS}}$$
   **Key insight:** Memory (correlation) **ALWAYS reduces entropy**, enabling far greater compression!

---

## 13.2 Joint Entropy, Conditional Entropy, and Mutual Information

When a source $X$ transmits symbols across a noisy channel and a receiver observes output $Y$, how much uncertainty remains about $X$ after seeing $Y$, and how many bits of information actually survived the noisy channel?

### 13.2.1 Joint entropy $H(X, Y)$, conditional entropy (equivocation) $H(X|Y)$, and chain rule $H(X,Y) = H(X) + H(Y|X)$

Given a joint PMF $p(x, y) = P(X=x, Y=y)$:

1. **Joint Entropy $H(X, Y)$:** Total average uncertainty of the pair $(X, Y)$:
   $$H(X, Y) = -\sum_{x \in \mathcal{X}}\sum_{y \in \mathcal{Y}} p(x, y)\log_2 p(x, y)$$
2. **Conditional Entropy $H(X \mid Y)$ (Equivocation):** The average uncertainty *still remaining* about the transmitted input $X$ *after* observing the noisy output $Y$:
   $$H(X \mid Y) = -\sum_{x}\sum_{y} p(x, y)\log_2 p(x \mid y) = \sum_{y} p(y)\,H(X \mid Y = y)$$
   Similarly, **$H(Y \mid X)$** is the **channel noise entropy**—the average uncertainty in output $Y$ when we know input $X$ (purely caused by channel noise!).
3. **Chain Rule for Entropy:** Since $p(x, y) = p(x)p(y \mid x) = p(y)p(x \mid y)$:
   $$H(X, Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)$$
   * **Conditioning NEVER increases entropy:** $0 \le H(X \mid Y) \le H(X)$, with equality $H(X \mid Y) = H(X)$ iff $X$ and $Y$ are **independent** (so $H(X, Y) \le H(X) + H(Y)$)!

### 13.2.2 Mutual information $I(X; Y) = H(X) - H(X|Y) = H(Y) - H(Y|X)$ and Venn diagram representation

**Mutual Information $I(X; Y)$** is the exact reduction in uncertainty about $X$ gained by observing $Y$—i.e., **the exact average number of bits of information successfully transferred across the channel per symbol use!**

$$I(X; Y) = H(X) - H(X \mid Y) = H(Y) - H(Y \mid X) = H(X) + H(Y) - H(X, Y)$$

Writing directly in terms of PMFs:

$$I(X; Y) = \sum_{x \in \mathcal{X}}\sum_{y \in \mathcal{Y}} p(x, y)\log_2\!\left(\frac{p(x, y)}{p(x)\,p(y)}\right)$$

**Four Golden Properties of Mutual Information:**
1. **Non-Negativity:** $I(X; Y) \ge 0$, with equality iff $X$ and $Y$ are statistically **independent** (broken channel!).
2. **Symmetry:** $I(X; Y) = I(Y; X)$.
3. **Self-Information Consistency:** $I(X; X) = H(X) - H(X \mid X) = H(X)$.
4. **Upper Bound:** $I(X; Y) \le \min\big(H(X), H(Y)\big)$.

![Figure 13.2](./assets/Figure-13.2.png)
> *Figure 13.2: Information-theoretic Venn diagram visually unifying $H(X)$, $H(Y)$, joint entropy $H(X, Y)$, equivocation $H(X \mid Y)$, noise entropy $H(Y \mid X)$, and their overlap—mutual information $I(X; Y)$.*

### 13.2.3 Kullback–Leibler divergence $D_{\text{KL}}(P \| Q) \ge 0$, Gibbs' inequality, and Data Processing Inequality

How "far apart" are two probability distributions $P(x)$ and $Q(x)$ on the same alphabet? Define the **Kullback–Leibler (KL) Divergence (Relative Entropy)**:

$$D_{\text{KL}}(P \,\|\, Q) = \sum_{x \in \mathcal{X}} P(x)\log_2\!\left(\frac{P(x)}{Q(x)}\right)$$
*(Warning: $D_{\text{KL}}(P \| Q)$ is NOT symmetric—$D_{\text{KL}}(P \| Q) \ne D_{\text{KL}}(Q \| P)$ in general!)*

#### Proof of Gibbs' Inequality ($D_{\text{KL}}(P \| Q) \ge 0$)

Using the elementary tangent inequality $\ln u \le u - 1$ (valid for all $u > 0$, with equality iff $u = 1$):

$$-D_{\text{KL}}(P \,\|\, Q) = \frac{1}{\ln 2}\sum_{x} P(x)\ln\!\left(\frac{Q(x)}{P(x)}\right) \le \frac{1}{\ln 2}\sum_{x} P(x)\left(\frac{Q(x)}{P(x)} - 1\right) = \frac{1}{\ln 2}\left(\sum_x Q(x) - \sum_x P(x)\right) = 0$$

Hence **$D_{\text{KL}}(P \,\|\, Q) \ge 0$**, with equality **iff $P(x) = Q(x)$ everywhere**!

**Three Massive Corollaries Follow Instantly from Gibbs' Inequality:**
1. **Maximum Entropy Proof:** Let $Q(x) = 1/M$ (uniform). Then $0 \le D_{\text{KL}}(P \| U) = \log_2 M - H(X) \implies \mathbf{H(X) \le \log_2 M}$!
2. **Non-Negativity of Mutual Information:** Notice $I(X; Y) = D_{\text{KL}}\big(P(X,Y) \,\|\, P(X)P(Y)\big) \ge 0$!
3. **Data Processing Inequality (DPI):** If $X \to Y \to Z$ forms a **Markov chain** ($Z$ is produced solely by processing the noisy observation $Y$, with no direct access to $X$), then:
   $$I(X; Z) \le I(X; Y)$$
   **Profound Physical Law:** *No amount of clever DSP, filtering, or machine learning applied to a received signal $Y$ can EVER create new information about the original message $X$ that was already lost in the channel!* The best any processor can do is preserve $I(X; Y)$ (via a sufficient statistic like our Chapter 10 matched filter!).

---

## 13.3 Lossless Source Coding (Data Compression)

Why waste bandwidth sending common letters like `e` and `t` with the exact same 8-bit ASCII length as rare letters like `q` and `z`? **Lossless Source Coding** assigns **short codewords** to high-probability symbols and **longer codewords** to rare symbols—shrinking average file size down to the ultimate entropy floor $H(X)$ while guaranteeing **100% bit-exact reconstruction**!

### 13.3.1 Fixed-length vs. variable-length codes, uniquely decodable codes, and prefix-free (instantaneous) codes

Classify binary (or $D$-ary) symbol-to-codeword mappings into a nested hierarchy:

```mermaid
flowchart LR
    ALL["All Codes"] --> NS["Non-Singular (Distinct codewords)"]
    NS --> UD["Uniquely Decodable (UD) (Unambiguous bitstreams)"]
    UD --> PF["Prefix-Free / Instantaneous (No codeword is prefix of another)"]
    PF --> FL["Fixed-Length Codes (All l_i equal)"]
```

1. **Non-Singular:** Every source symbol gets a distinct codeword, *yet* concatenated streams can be ambiguous (e.g., `0`, `1`, `01` $\implies$ `01` could be $x_3$ OR $x_1 x_2$!).
2. **Uniquely Decodable (UD):** Every finite concatenated bitstream decodes into a *unique* sequence of source symbols—though decoding might require waiting until the end of the file (look-ahead delay).
3. **Prefix-Free (Instantaneous) Code:** **NO codeword is the prefix (starting bits) of ANY other codeword!**
   * Example: $\{0,\; 10,\; 110,\; 111\}$ is prefix-free! The moment the decoder finishes reading `10`, it outputs $x_2$ **instantly** without peeking at the next bit!
   * Geometrically, a code is prefix-free iff all codewords sit strictly at the **leaves** of a $D$-ary **code tree** (never at internal branch nodes!).

### 13.3.2 Kraft–McMillan inequality $\sum D^{-l_i} \le 1$ and binary code trees

Given desired codeword lengths $\{l_1, l_2, \dots, l_M\}$ over a $D$-ary code alphabet ($D = 2$ for binary), **does a prefix-free (or uniquely decodable) code with those exact lengths even exist?**

> **Kraft–McMillan Theorem:**
> 1. **Kraft Inequality (Prefix-Free Codes):** A $D$-ary **prefix-free** code with lengths $l_1, \dots, l_M$ exists **if and only if**:
>    $$\sum_{i=1}^{M} D^{-l_i} \le 1$$
> 2. **McMillan Theorem (Uniquely Decodable Codes):** **Every** uniquely decodable code MUST *also* satisfy the exact same inequality $\sum_{i=1}^{M} D^{-l_i} \le 1$!

**Stunning Implication:** Allowing non-instantaneous look-ahead codes buys you **ZERO extra compression** over instantaneous prefix-free codes! Prefix-free codes are already globally optimal!

![Figure 13.3](./assets/Figure-13.3.png)
> *Figure 13.3: Binary code tree representation of a prefix-free code $\{0, 10, 110, 111\}$ showing every codeword terminating strictly at leaf nodes and satisfying Kraft's sum $2^{-1} + 2^{-2} + 2^{-3} + 2^{-3} = 1$.*

### 13.3.3 Shannon's First (Source Coding) Theorem: $H(X) \le \bar{L} < H(X) + 1$, coding efficiency $\eta$, and redundancy

Define the **average codeword length** $\bar{L} = \sum_{i=1}^{M} p_i l_i$ (code symbols per source symbol).

> **Shannon's Source Coding Theorem (Noiseless Coding Theorem):**
> 1. **Converse (Hard Compression Limit):** For *any* uniquely decodable $D$-ary code of DMS $X$, the average length can **NEVER** beat the source entropy:
>    $$\bar{L} \ge \frac{H(X)}{\log_2 D} \qquad (\text{for binary } D=2: \quad \mathbf{\bar{L} \ge H(X)})$$
>    *(Proof: Set $q_i = D^{-l_i}/K$ where $K = \sum D^{-l_i} \le 1$; Gibbs' inequality $D_{\text{KL}}(p \| q) \ge 0$ directly yields $\bar{L}\log_2 D - H(X) \ge -\log_2 K \ge 0$! Equality $\bar{L} = H(X)$ holds iff $p_i = 2^{-l_i}$, i.e., **dyadic probabilities**!)*
> 2. **Achievability:** Choosing Shannon lengths $l_i = \lceil -\log_D p_i \rceil$ satisfies Kraft's inequality ($\sum D^{-l_i} \le \sum p_i = 1$) and gives:
>    $$\frac{H(X)}{\log_2 D} \le \bar{L} < \frac{H(X)}{\log_2 D} + 1$$
> 3. **Block Extension ($X^n$) Approaching 100% Efficiency:** Coding $n$ symbols at once gives $H(X) \le \dfrac{\bar{L}_n}{n} < H(X) + \dfrac{1}{n} \xrightarrow{n \to \infty} \mathbf{H(X)}$!

**Coding Efficiency ($\eta$) and Redundancy ($\gamma$):**

$$\eta = \frac{H(X)}{\bar{L}\log_2 D} \times 100\% \le 100\%, \qquad \text{Redundancy} = 1 - \eta$$

### 13.3.4 Shannon–Fano coding vs. Huffman coding (optimal prefix code construction and variance minimization)

1. **Shannon–Fano Coding (Top-Down, Suboptimal):** Sort symbols by decreasing probability, repeatedly partition the list into two groups whose probability sums are as equal as possible, assigning `0` to the upper group and `1` to the lower group. Easy, *but* not guaranteed to minimize $\bar{L}$!
2. **Huffman Coding (Bottom-Up, Mathematically OPTIMAL Prefix Code!):** David Huffman (1952, as a grad-student term paper!) proved that building the tree **bottom-up** always yields the **absolute minimum possible average codeword length $\bar{L}$** for any discrete source:
   * **Step 1:** Sort all symbols in descending order of probability.
   * **Step 2:** Merge the **two lowest-probability** symbols into a single parent node whose probability is their sum; label one branch `0` and the other `1`.
   * **Step 3:** Re-insert the merged parent into the sorted list and repeat until only one root node (probability $1.0$) remains.
   * **Step 4:** Read each symbol's codeword from the **root down to its leaf**.
   * **Minimum-Variance Tie-Breaking Rule (GATE Classic!):** Whenever a newly merged parent has the *same* probability as an existing unmerged symbol, placing the merged node **as HIGH as possible** in the sorted list produces the exact same minimum $\bar{L}$ **with strictly smaller codeword-length variance** $\sigma_L^2 = \sum p_i (l_i - \bar{L})^2$ (making receiver buffer overflow far less likely!).
   * **$D$-ary Huffman Coding:** Combine the $D$ lowest-probability symbols at each step; if $(M - 1)$ is not divisible by $(D - 1)$, pad with dummy zero-probability symbols so $(M_{\text{pad}} - 1) \equiv 0 \pmod{D - 1}$!

#### Worked Example 13.1: Binary Huffman Tree, Efficiency, and Variance (GATE Classic)

**Problem:** A DMS emits 5 symbols with probabilities $P = [0.40,\; 0.20,\; 0.20,\; 0.10,\; 0.10]$.
(a) Calculate the source entropy $H(X)$.
(b) Construct an optimal **minimum-variance** binary Huffman code.
(c) Compute the average codeword length $\bar{L}$, coding efficiency $\eta$, redundancy, and codeword-length variance $\sigma_L^2$.

**Solution:**
1. **Source Entropy $H(X)$:**
   $$H(X) = -0.4\log_2(0.4) - 2(0.2\log_2 0.2) - 2(0.1\log_2 0.1)$$
   $$= 0.5288 + 0.9288 + 0.6644 = \mathbf{2.1219\text{ bits/symbol}}$$
2. **Minimum-Variance Huffman Reduction (place merged sum as HIGH as possible on ties!):**
   * Start: `[0.40 (x1), 0.20 (x2), 0.20 (x3), 0.10 (x4), 0.10 (x5)]`
   * Merge `x4(0.10) + x5(0.10) = 0.20` $\to$ tie with `x2, x3`, so place **above** `x2`:
     `[0.40 (x1), 0.20 (x4+x5), 0.20 (x2), 0.20 (x3)]`
   * Merge `x2(0.20) + x3(0.20) = 0.40` $\to$ tie with `x1`, place **above** `x1`:
     `[0.40 (x2+x3), 0.40 (x1), 0.20 (x4+x5)]`
   * Merge `x1(0.40) + (x4+x5)(0.20) = 0.60`:
     `[0.60 (x1+x4+x5), 0.40 (x2+x3)]` $\to$ Root `1.00`.
   * Reading codewords root-to-leaf:
     - $x_1$ ($0.40$): `00` ($l_1 = 2$)
     - $x_2$ ($0.20$): `10` ($l_2 = 2$)
     - $x_3$ ($0.20$): `11` ($l_3 = 2$)
     - $x_4$ ($0.10$): `010` ($l_4 = 3$)
     - $x_5$ ($0.10$): `011` ($l_5 = 3$)
   *(Verify Kraft's sum: $3(2^{-2}) + 2(2^{-3}) = 0.75 + 0.25 = 1.0$ $\checkmark$!)*
3. **Metrics:**
   * Average length: $\bar{L} = 0.4(2) + 0.2(2) + 0.2(2) + 0.1(3) + 0.1(3) = \mathbf{2.20\text{ bits/symbol}}$.
   * Efficiency: $\eta = \dfrac{2.1219}{2.20} \times 100\% = \mathbf{96.45\%}$; Redundancy $= \mathbf{3.55\%}$.
   * Variance: $\sigma_L^2 = 0.8(2 - 2.2)^2 + 0.2(3 - 2.2)^2 = 0.032 + 0.128 = \mathbf{0.16\text{ bits}^2}$! *(Notice: if we had placed ties at the bottom instead, lengths would have been $[1, 2, 3, 4, 4]$—exact same $\bar{L} = 2.20$, but massive variance $\sigma_L^2 = 1.36\text{ bits}^2$, $8.5\times$ worse!)*

![Figure 13.4](./assets/Figure-13.4.png)
> *Figure 13.4: Comparison of the minimum-variance Huffman tree (lengths $2,2,2,3,3$; $\sigma_L^2 = 0.16$) vs. bottom-tie Huffman tree (lengths $1,2,3,4,4$; $\sigma_L^2 = 1.36$) for the exact same probability distribution.*

### 13.3.5 Dictionary-based universal compression: Lempel–Ziv (LZ77/LZ78/LZW) and Arithmetic Coding overview

Huffman coding has two practical limitations: (1) it requires knowing source probabilities $\{p_i\}$ in advance, and (2) single-symbol Huffman wastes up to $+1\text{ bit/symbol}$ when one symbol has $p \approx 0.99$! Two modern families solve both:

1. **Arithmetic Coding:** Instead of assigning an integer number of bits to each symbol, Arithmetic Coding maps an **entire message file** onto a single high-precision sub-interval inside $[0, 1)$, narrowing the interval width proportionally to each symbol's probability $p_i$. Because it uses *fractional* bits per symbol, it achieves $\bar{L} \approx H(X)$ within $2$ bits over the *entire* file—powering **JPEG2000, H.264/H.265 CABAC video, and AV1**!
2. **Lempel–Ziv Universal Compression (LZ77, LZ78, LZW):** Requires **NO prior knowledge of source statistics**! Both encoder and decoder adaptively build a shared **dictionary** of recurring phrases on the fly and replace repeated substrings with compact dictionary pointers:
   * **LZ77 (Sliding-Window Dictionary):** Replaces repeated strings with `(distance, length)` backward pointers into a sliding history buffer—powering **`gzip`, `DEFLATE`, `ZIP`, and `PNG`**!
   * **LZ78 / LZW (Welch Variant):** Parses the input into shortest unseen phrases, appends each new phrase to an indexed dictionary table, and outputs fixed/growing dictionary indices—powering **`GIF`, `TIFF`, and Unix `compress`**. Asymptotically **universal**: for *any* stationary ergodic source, Lempel–Ziv converges to the exact entropy rate $H_{\text{rate}}$ without ever knowing the source PDF!

---

## Chapter 13 Summary & Key Formulas

| Concept | Key Formula | Core Engineering Takeaway |
| :--- | :--- | :--- |
| **Self-Information & Entropy** | $I(x_i) = -\log_2 p_i$; $\;H(X) = -\sum p_i\log_2 p_i$ | $0 \le H(X) \le \log_2 M$; maximized by uniform distribution; $R = r_s H(X)$. |
| **Chain Rule & Mutual Info** | $H(X,Y) = H(X) + H(Y\mid X)$; $\;I(X;Y) = H(X) - H(X\mid Y)$ | $I(X;Y) \ge 0$ is bits/symbol reliably conveyed; conditioning never increases entropy. |
| **Gibbs' & Data Processing** | $D_{\text{KL}}(P\|Q) \ge 0$; $X \to Y \to Z \implies I(X;Z) \le I(X;Y)$ | Post-processing cannot invent lost information; optimal receiver preserves $I(X;Y)$. |
| **Kraft–McMillan Inequality** | $\sum_{i=1}^M D^{-l_i} \le 1$ | Necessary & sufficient for prefix-free codes; necessary for all UD codes. |
| **Shannon's First Theorem** | $\dfrac{H(X)}{\log_2 D} \le \bar{L} < \dfrac{H(X)}{\log_2 D} + 1$; $\;\eta = \dfrac{H(X)}{\bar{L}\log_2 D}$ | $H(X)$ is the absolute lossless compression floor; achievable via block coding or arithmetic coding. |
| **Huffman & Lempel–Ziv** | Bottom-up optimal prefix code; ties HIGH $\implies \min \sigma_L^2$ | Huffman minimizes $\bar{L}$ given $\{p_i\}$; LZ77/LZW achieves $H_{\text{rate}}$ universally without knowing $\{p_i\}$. |

---

[[INDEX|← Syllabus]] | [[12-Synchronization-and-RF-Link-Budget-Fundamentals|← Previous]] | [[14-Channel-Capacity-and-Shannon-Hartley-Theorem|Next →]] | [[CHEATSHEET|Cheat Sheet]]
