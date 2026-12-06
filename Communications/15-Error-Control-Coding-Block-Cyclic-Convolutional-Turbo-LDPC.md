---
subject: "Communications"
topic: 15
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[14-Channel-Capacity-and-Shannon-Hartley-Theorem|← Previous]] | [[16-Spread-Spectrum-Modulation-and-CDMA|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 15. Error-Control Coding: Block, Cyclic, Convolutional, Turbo, and LDPC Codes

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Error-Control Coding))
    Fundamentals and Bounds
      FEC vs ARQ Code Rate and Coding Gain
      Hamming Weight Distance and d_min
      Detection d_min-1 Correction t and Hamming/Singleton Bounds
    Linear Block Codes
      Systematic G and H Matrices with G H^T = 0
      Syndrome Decoding s = e H^T and Standard Array
      7 4 Hamming Codes and Reed-Solomon Burst Codes
    Cyclic Codes and CRC
      GF(2) Polynomials g(x) dividing x^n + 1
      Shift-Register Circuits and Networking CRC
    Convolutional Codes and Viterbi
      Encoder n k K State Diagram and Trellis
      Hard vs Soft Decision Viterbi ML Decoding
      Free Distance d_free and Asymptotic Coding Gain
    Modern Capacity-Approaching Codes
      Turbo Codes Parallel RSC Interleaver BCJR
      LDPC Tanner Graphs Belief Propagation and 5G Polar Codes
```

---

## 15.1 Fundamentals of Channel Coding and Distance Bounds

Shannon's Second Theorem (Chapter 14) promised us arbitrarily error-free communication whenever $R < C$—*without telling us how to actually build the encoder and decoder!* **Error-Control Coding (Channel Coding)** is the 75-year quest to turn Shannon's promise into working silicon—deliberately adding structured **redundant parity bits** so the receiver can spot and repair corrupted bits without increasing transmit power!

### 15.1.1 Forward Error Correction (FEC) vs. ARQ, code rate $R_c = k/n$, and coding gain

Two complementary strategies combat channel errors:
1. **Automatic Repeat Request (ARQ):** Adds error-**detecting** bits (like CRC). Whenever the receiver detects a corrupted packet, it sends a NACK over a reverse feedback channel asking for retransmission. Simple and adaptive (TCP/Wi-Fi MAC), *but* impossible on one-way links (broadcast TV, deep-space probes with 40-minute light-travel delay!) and stalls at high error rates.
2. **Forward Error Correction (FEC):** Adds enough structured error-**correcting** redundancy so the receiver repairs errors directly on the forward pass—no feedback channel required! *(Modern 4G/5G uses **Hybrid ARQ (HARQ)**: FEC fixes most errors automatically, and ARQ only requests incremental parity bits when FEC fails!)*

* **Code Rate ($R_c$):** Mapping $k$ information bits into an $n$-bit transmitted codeword ($n > k$, adding $r = n - k$ parity bits) gives dimensionless **code rate**:
  $$R_c = \frac{k}{n} \in (0, 1)$$
  Because we transmit $n$ channel bits in the time of $k$ information bits, FEC expands required bandwidth by $1/R_c = n/k$ (and splits each info bit's energy into $E_c = R_c E_b$ per coded channel bit!).
* **Coding Gain ($G_c$, in dB):** The reduction in required $E_b/N_0$ (at a fixed target BER, e.g. $10^{-5}$) achieved by a coded system relative to an uncoded system! Classic block/convolutional codes deliver $3\text{–}6\text{ dB}$; modern Turbo and LDPC codes deliver **$8\text{–}10\text{ dB}$**, landing within **$0.1\text{ dB}$** of Shannon's limit!

### 15.1.2 Hamming weight $w(\mathbf{c})$, Hamming distance $d(\mathbf{c}_1, \mathbf{c}_2)$, and minimum distance $d_{\min}$

All binary algebraic coding works over the finite binary field **$\text{GF}(2) = \{0, 1\}$** where addition is **XOR ($\oplus$)** ($1 + 1 = 0$, so subtraction = addition!) and multiplication is **AND ($\cdot$)**.

For binary $n$-tuples $\mathbf{c}_1, \mathbf{c}_2 \in \text{GF}(2)^n$:
1. **Hamming Weight $w(\mathbf{c})$:** The number of nonzero (`1`) positions in $\mathbf{c}$.
2. **Hamming Distance $d(\mathbf{c}_1, \mathbf{c}_2)$:** The number of bit positions where $\mathbf{c}_1$ and $\mathbf{c}_2$ differ—equivalently:
   $$d(\mathbf{c}_1, \mathbf{c}_2) = w(\mathbf{c}_1 \oplus \mathbf{c}_2)$$
3. **Minimum Distance of a Code ($d_{\min}$):** The smallest Hamming distance between any two *distinct* valid codewords:
   $$d_{\min} = \min_{\mathbf{c}_i \ne \mathbf{c}_j} d(\mathbf{c}_i, \mathbf{c}_j)$$
   **Huge Shortcut for Linear Codes:** In a *linear* code (where the XOR of any two codewords is also a valid codeword, and $\mathbf{0}$ is always a codeword), $d(\mathbf{c}_i, \mathbf{c}_j) = w(\mathbf{c}_i \oplus \mathbf{c}_j) = w(\mathbf{c}_k)$! Therefore:
   $$d_{\min} = \min_{\mathbf{c} \ne \mathbf{0}} w(\mathbf{c}) \quad (\text{equals the minimum weight of all NONZERO codewords!})$$

### 15.1.3 Error detection ($d_{\min} - 1$) and error correction ($t = \lfloor (d_{\min} - 1)/2 \rfloor$) capabilities; Hamming & Singleton bounds

Picture each valid codeword as a point surrounded by a "Hamming sphere" of radius $t$ bit flips:
* **Guaranteed Error Detection ($e_d$):** A channel can corrupt up to $d_{\min} - 1$ bits without ever turning one valid codeword into another valid codeword!
  $$e_d = d_{\min} - 1$$
* **Guaranteed Error Correction ($t$):** To decode every received word uniquely to its nearest valid codeword, the Hamming spheres of radius $t$ around adjacent codewords must **not overlap**, requiring $2t + 1 \le d_{\min}$:
  $$t = \left\lfloor \frac{d_{\min} - 1}{2} \right\rfloor$$
* **Simultaneous Correction + Detection:** A code with $d_{\min}$ can simultaneously correct up to $t$ errors AND detect up to $s \ge t$ errors iff **$t + s \le d_{\min} - 1$**!

![Figure 15.1](./assets/Figure-15.1.png)
> *Figure 15.1: Geometric Hamming-sphere packing around valid codewords separated by $d_{\min}$, showing disjoint spheres of error-correction radius $t = \lfloor(d_{\min}-1)/2\rfloor$.*

#### Fundamental Packing Bounds on $(n, k, d_{\min})$ Codes

1. **Hamming (Sphere-Packing) Bound:** Each of the $2^k$ valid codewords occupies a sphere containing $\sum_{i=0}^{t} \binom{n}{i}$ binary $n$-tuples (the center plus all patterns of $1, 2, \dots, t$ bit flips). Since all $2^k$ disjoint spheres must fit inside the total space of $2^n$ binary vectors:
   $$2^k \sum_{i=0}^{t} \binom{n}{i} \le 2^n \quad \Longleftrightarrow \quad \mathbf{2^{n - k} \ge \sum_{i=0}^{t} \binom{n}{i}}$$
   A code achieving **exact equality** (filling 100% of binary space with zero wasted points!) is called a **Perfect Code**—the only nontrivial binary perfect codes are the **Hamming codes** ($t=1$), odd-length repetition codes, and the binary **Golay $(23, 12, d_{\min}=7)$** code ($t=3$)!
2. **Singleton Bound** (holds over *any* $q$-ary alphabet):
   $$d_{\min} \le n - k + 1$$
   Codes meeting equality ($d_{\min} = n - k + 1$) are **Maximum Distance Separable (MDS)**—most famously **Reed–Solomon codes** (§15.2.3)!

---

## 15.2 Linear Block Codes (LBC)

An $(n, k)$ **Linear Block Code** is a $k$-dimensional linear subspace of $\text{GF}(2)^n$: the modulo-2 sum of any two valid codewords is guaranteed to be another valid codeword. Linearity replaces giant $2^k$-entry lookup tables with compact matrix multiplication!

### 15.2.1 Systematic Generator matrix $\mathbf{G} = [\mathbf{I}_k \mid \mathbf{P}]$ and Parity-Check matrix $\mathbf{H} = [\mathbf{P}^T \mid \mathbf{I}_{n-k}]$ with $\mathbf{G}\mathbf{H}^T = \mathbf{0}$

An $(n, k)$ code is **systematic** if the $k$ original message bits $\mathbf{m} = [m_1, \dots, m_k]$ appear unchanged inside the codeword $\mathbf{c} = [\mathbf{m} \mid \mathbf{b}]$, followed by $r = n - k$ parity bits $\mathbf{b} = \mathbf{m}\mathbf{P}$:

$$\mathbf{c} = \mathbf{m}\mathbf{G}, \qquad \mathbf{G}_{k \times n} = \big[\,\mathbf{I}_k \;\big|\; \mathbf{P}_{k \times (n-k)}\,\big]$$

Associated with $\mathbf{G}$ is the $(n - k) \times n$ **Parity-Check Matrix $\mathbf{H}$**:

$$\mathbf{H}_{(n-k) \times n} = \big[\,\mathbf{P}^T_{(n-k) \times k} \;\big|\; \mathbf{I}_{n-k}\,\big]$$

Verify the fundamental **Orthogonality Condition** over $\text{GF}(2)$ (remember $\mathbf{P} \oplus \mathbf{P} = \mathbf{0}$!):

$$\mathbf{G}\mathbf{H}^T = \big[\,\mathbf{I}_k \;\big|\; \mathbf{P}\,\big]\begin{bmatrix}\mathbf{P} \\ \mathbf{I}_{n-k}\end{bmatrix} = \mathbf{P} \oplus \mathbf{P} = \mathbf{0}_{k \times (n-k)}$$

Consequently, **a vector $\mathbf{c}$ is a valid codeword if and only if $\mathbf{c}\mathbf{H}^T = \mathbf{0}$!**
*(And another huge GATE theorem: **$d_{\min}$ equals the MINIMUM number of columns of $\mathbf{H}$ that are linearly dependent (sum to $\mathbf{0}$)!** Hence if $\mathbf{H}$ has no all-zero column and no two identical columns, then $d_{\min} \ge 3$ and the code corrects all single errors!)*

### 15.2.2 Syndrome calculation $\mathbf{s} = \mathbf{r}\mathbf{H}^T = \mathbf{e}\mathbf{H}^T$, standard array, coset leaders, and syndrome decoding

When codeword $\mathbf{c}$ passes through a noisy BSC, errors add modulo-2 as an error vector $\mathbf{e} \in \text{GF}(2)^n$ (`1` wherever a bit flipped): $\mathbf{r} = \mathbf{c} \oplus \mathbf{e}$.

At the receiver, compute the $(n - k)$-bit **Syndrome Vector $\mathbf{s}$**:

$$\mathbf{s} = \mathbf{r}\mathbf{H}^T = (\mathbf{c} \oplus \mathbf{e})\mathbf{H}^T = \underbrace{\mathbf{c}\mathbf{H}^T}_{= \mathbf{0}} \oplus \mathbf{e}\mathbf{H}^T = \mathbf{e}\mathbf{H}^T$$

**Magic of Linearity:** The syndrome $\mathbf{s}$ depends **ONLY on the error pattern $\mathbf{e}$—NEVER on which codeword $\mathbf{c}$ was transmitted!**
* If $\mathbf{s} = \mathbf{0}$: either zero errors occurred, or an undetectable error pattern happened to equal another nonzero valid codeword.
* If a **single bit error** occurred in position $j$ ($\mathbf{e} = [0 \dots 1_j \dots 0]$): $\mathbf{s} = \mathbf{e}\mathbf{H}^T$ equals the **EXACT $j$-th COLUMN of $\mathbf{H}$** (transposed)!
* **Standard Array & Syndrome Table Decoding:** Partition all $2^n$ possible received vectors into $2^{n-k}$ rows (**cosets**), where Row 1 holds all $2^k$ valid codewords ($\mathbf{s}=\mathbf{0}$) and each remaining row $i$ is led by the lowest-weight (most probable!) error pattern $\mathbf{e}_i$ (**coset leader**) matching its unique syndrome $\mathbf{s}_i = \mathbf{e}_i\mathbf{H}^T$. Decoding simply looks up $\mathbf{e}^* = \text{Table}[\mathbf{s}]$ and outputs $\hat{\mathbf{c}} = \mathbf{r} \oplus \mathbf{e}^*$!

### 15.2.3 Single-error-correcting Hamming codes $(7,4)$ and Reed-Solomon (RS) burst-error codes overview

1. **Binary Hamming Codes $(n, k)$:** For any integer $r = n - k \ge 3$ parity bits, construct $\mathbf{H}$ by listing **all $2^r - 1$ distinct nonzero binary $r$-tuples** as its columns!
   * Block length: $n = 2^r - 1$; Message bits: $k = 2^r - 1 - r$; $d_{\min} = 3 \implies$ corrects **all single errors ($t = 1$)**, detects up to $2$ errors!
   * Check Hamming bound: $2^r = 1 + n = 1 + (2^r - 1)$ $\implies$ **Perfect Code!**
   * Classic example ($r = 3$): **$(7, 4)$ Hamming Code** ($R_c = 4/7$).
2. **Reed–Solomon (RS) Codes (Non-Binary Burst-Error Champions!):** Instead of single bits over $\text{GF}(2)$, an $(n, k)$ Reed–Solomon code operates over **$m$-bit symbols** from the Galois field $\text{GF}(2^m)$ (commonly $m = 8 \implies$ **bytes**, block length $n = 2^8 - 1 = 255$ bytes, e.g., **RS(255, 223)** used by NASA Voyager, Blu-ray/DVD, QR codes, and DVB!).
   * Meets the Singleton Bound with equality (**MDS code**): $d_{\min} = n - k + 1$ symbols $\implies$ corrects up to **$t = (n - k)/2$ corrupted symbols** (e.g., RS(255, 223) fixes up to $16$ completely scrambled bytes = **up to 128 consecutive burst-error bits**!).

#### Worked Example 15.1: Systematic $(7, 4)$ Hamming Encoding & Syndrome Correction

**Problem:** A systematic $(7, 4)$ Hamming code has parity-check matrix:
$$\mathbf{H} = \begin{bmatrix} 1 & 1 & 0 & 1 & \mid & 1 & 0 & 0 \\ 1 & 0 & 1 & 1 & \mid & 0 & 1 & 0 \\ 0 & 1 & 1 & 1 & \mid & 0 & 0 & 1 \end{bmatrix}$$
(a) Write $\mathbf{G}$ and encode message $\mathbf{m} = [1\; 0\; 1\; 1]$.
(b) Suppose channel noise flips the 2nd bit, producing $\mathbf{r} = [1\; 1\; 1\; 1\; 1\; 0\; 0]$. Compute the syndrome $\mathbf{s}$ and show how the decoder repairs the exact error.

**Solution:**
1. **Generator matrix $\mathbf{G} = [\mathbf{I}_4 \mid \mathbf{P}]$** (read $\mathbf{P}$ as transpose of the left $3 \times 4$ block of $\mathbf{H}$):
   $$\mathbf{G} = \begin{bmatrix} 1 & 0 & 0 & 0 & \mid & 1 & 1 & 0 \\ 0 & 1 & 0 & 0 & \mid & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 & \mid & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & \mid & 1 & 1 & 1 \end{bmatrix}$$
   Encoding $\mathbf{m} = [1\; 0\; 1\; 1]$ (XOR rows 1, 3, and 4 of $\mathbf{G}$):
   $$\mathbf{c} = [1\; 0\; 1\; 1 \;\mid\; (1\oplus 0\oplus 1),\; (1\oplus 1\oplus 1),\; (0\oplus 1\oplus 1)] = \mathbf{[1\; 0\; 1\; 1\; 0\; 1\; 0]}$$
   *(Wait: let's double-check parity of $\mathbf{c} = [1,0,1,1,0,1,0]$! Row 1 of $\mathbf{H}\cdot\mathbf{c}^T = 1\oplus 0\oplus 0\oplus 1\oplus 0 = 0$; Row 2 $= 1\oplus 0\oplus 1\oplus 1\oplus 1 = 0$; Row 3 $= 0\oplus 0\oplus 1\oplus 1\oplus 0 = 0$ $\checkmark$! Now suppose the 2nd bit flips from $0 \to 1$, so the received word is actually $\mathbf{r} = [1\; \mathbf{1}\; 1\; 1\; 0\; 1\; 0]$!)*
2. **Syndrome decoding of $\mathbf{r} = [1\; 1\; 1\; 1\; 0\; 1\; 0]$:**
   $$\mathbf{s} = \mathbf{r}\mathbf{H}^T = \big[1\oplus 1\oplus 0\oplus 1\oplus 0,\;\; 1\oplus 0\oplus 1\oplus 1\oplus 1,\;\; 0\oplus 1\oplus 1\oplus 1\oplus 0\big] = \mathbf{[1\; 0\; 1]}$$
   Compare $\mathbf{s}^T = [1, 0, 1]^T$ against the columns of $\mathbf{H}$: it matches **Column 2** identically!
   Thus $\hat{\mathbf{e}} = [0\; 1\; 0\; 0\; 0\; 0\; 0]$, and $\hat{\mathbf{c}} = \mathbf{r} \oplus \hat{\mathbf{e}} = [1\; 0\; 1\; 1\; 0\; 1\; 0]$ $\implies$ message $\hat{\mathbf{m}} = \mathbf{[1\; 0\; 1\; 1]}$ recovered with 100% perfection!

---

## 15.3 Cyclic Codes and CRC

### 15.3.1 Polynomial representation over $\text{GF}(2)$, generator polynomial $g(x)$ dividing $x^n + 1$, and systematic encoding

A **Cyclic Code** is a linear block code with one extra algebraic symmetry: **any cyclic shift of a valid codeword is ALSO a valid codeword!** Represent an $n$-bit word $\mathbf{c} = [c_0, c_1, \dots, c_{n-1}]$ as a degree-$(n-1)$ polynomial over $\text{GF}(2)$:

$$c(x) = c_0 + c_1 x + c_2 x^2 + \cdots + c_{n-1} x^{n-1}$$

A cyclic right shift simply multiplies $c(x)$ by $x \pmod{x^n + 1}$! Every $(n, k)$ cyclic code is completely generated by a **unique monic Generator Polynomial $g(x)$** of degree **$r = n - k$** that **evenly divides $x^n + 1$** over $\text{GF}(2)$!
* Example for $(7, 4)$ cyclic Hamming code: $x^7 + 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$, so $g(x) = x^3 + x + 1$ (degree $3 = 7 - 4$)!
* **Non-Systematic Encoding:** Simply multiply $c(x) = m(x)\,g(x)$ (all valid codewords are exact multiples of $g(x)$!).
* **Systematic Cyclic Encoding (3-Step Algorithm — GATE Favorite!):**
  1. Multiply the message polynomial $m(x)$ by $x^{n-k}$ (shifts message bits left into the top $k$ slots, leaving $n-k$ zero slots at the bottom!).
  2. Divide $x^{n-k} m(x)$ by $g(x)$ over $\text{GF}(2)$ to get the remainder $b(x)$ (degree $< n - k$):
     $$x^{n-k} m(x) = q(x)\,g(x) + b(x)$$
  3. Add (append) the remainder $b(x)$ to form the systematic codeword:
     $$c(x) = x^{n-k} m(x) + b(x)$$
     Since $b(x) \oplus b(x) = 0$ in $\text{GF}(2)$, $c(x) = q(x)g(x)$ is guaranteed to be an exact multiple of $g(x)$!
* **Syndrome Polynomial:** Divide received $r(x)$ by $g(x)$; the remainder $s(x) = r(x) \bmod g(x)$ is zero iff $r(x)$ is a valid codeword!

### 15.3.2 Shift-register encoder/syndrome circuits and Cyclic Redundancy Check (CRC) error detection in networking

Because polynomial division over $\text{GF}(2)$ requires only an $(n - k)$-stage **Linear Feedback Shift Register (LFSR)** with XOR gates tapped at the nonzero coefficients of $g(x)$, cyclic codes run at **multi-gigabit line rates** in tiny hardware!

**Cyclic Redundancy Check (CRC)** is a shortened systematic cyclic code used universally for **error detection** in Ethernet (CRC-32), Wi-Fi, USB, CAN bus, and Bluetooth! A well-chosen degree-$r$ CRC polynomial $g(x)$ (with $(x+1)$ as a factor) is mathematically guaranteed to detect:
1. **100% of all single-bit and double-bit errors**,
2. **100% of all odd numbers of bit errors** (because $(x+1) \mid g(x)$!),
3. **100% of all contiguous error bursts of length $\le r$** (e.g., CRC-32 catches every burst up to 32 bits long!), and
4. **$1 - 2^{-r}$** ($99.99999998\%$ for CRC-32!) of all longer random burst errors!

![Figure 15.2](./assets/Figure-15.2.png)
> *Figure 15.2: Systematic LFSR shift-register encoder circuit for the $(7, 4)$ cyclic code generated by $g(x) = 1 + x + x^3$, showing feedback switch positions during message shifting and parity readout.*

---

## 15.4 Convolutional Codes and the Viterbi Algorithm

Block codes chop data into isolated $k$-bit chunks. **Convolutional Codes** (Elias, 1955) instead operate continuously on a bitstream using a sliding **shift register with memory**—so each incoming message bit influences the next $K$ output blocks!

### 15.4.1 Convolutional encoder parameters $(n, k, K)$, impulse-response polynomials, state diagram, code tree, and trellis diagram

A binary convolutional encoder is specified by three integers **$(n, k, K)$**:
* **$k$:** Input bits shifted in per clock cycle (typically $k = 1$).
* **$n$:** Coded output bits generated per clock cycle (code rate $R_c = k/n$, e.g., rate-$1/2$ encoder outputs $n = 2$ bits per $1$ input bit!).
* **$K$:** **Constraint Length** = total number of shift-register stages affecting the output ($K = m + 1$, where $m$ is the number of memory flip-flops; total encoder states $= 2^{k m} = 2^{K - 1}$ for $k = 1$!).
  *(Caution: some texts define constraint length as $m$, while Haykin/Proakis/GATE standard define $K = m + 1$ so a 2-memory-register encoder has $K = 3$ and $2^{K-1} = 4$ states! Always check the diagram!)*

Consider the classic rate-$1/2$, $K = 3$ ($m = 2$, $4$ states: `00, 10, 01, 11`) encoder with generator impulse responses $\mathbf{g}^{(1)} = [1, 1, 1]$ ($1 + D + D^2$, octal `7`) and $\mathbf{g}^{(2)} = [1, 0, 1]$ ($1 + D^2$, octal `5`):

$$v_j^{(1)} = u_j \oplus u_{j-1} \oplus u_{j-2}, \qquad v_j^{(2)} = u_j \oplus u_{j-2}$$

```mermaid
flowchart LR
    IN["u_j"] --> D1["Mem u_{j-1}"] --> D2["Mem u_{j-2}"]
    IN --> XOR1(("⊕ (v1)"))
    D1 --> XOR1
    D2 --> XOR1
    IN --> XOR2(("⊕ (v2)"))
    D2 --> XOR2
    XOR1 --> MUX["Commutator → (v1, v2)"]
    XOR2 --> MUX
```

Three equivalent graphical views represent this encoder:
1. **State Diagram:** A 4-node directed graph (nodes = memory state $(u_{j-1}, u_{j-2})$) with two outgoing edges per state (`u_j = 0` dashed, `u_j = 1` solid) labeled with the 2-bit output `v1 v2`.
2. **Code Tree:** Unfolds the state transitions over time—branches double every step ($2^L$), quickly becoming unmanageable.
3. **Trellis Diagram:** Exploits the fact that paths landing in the *same* state merge! Collapsing the tree into a repeating time-indexed 4-row grid (**Trellis**) keeps width strictly fixed at $2^{K-1}$ states for any message length $L$—unlocking the **Viterbi Algorithm**!

![Figure 15.3](./assets/Figure-15.3.png)
> *Figure 15.3: Complete $(2, 1, 3)$ convolutional encoder ($\mathbf{g}^{(1)}=111, \mathbf{g}^{(2)}=101$) shown via its 4-state transition diagram and time-expanded Trellis diagram with surviving Maximum-Likelihood paths highlighted.*

### 15.4.2 Hard-decision (Hamming) vs. soft-decision (Euclidean) Maximum-Likelihood decoding via the Viterbi Algorithm

Andrew Viterbi (1967) applied Bellman's **Dynamic Programming** directly to the trellis to find the **EXACT global Maximum-Likelihood (ML) path** in linear time $O(L \cdot 2^{K-1})$ instead of exponential $O(2^L)$!

**The Viterbi Algorithm (Add–Compare–Select, ACS):**
1. **Initialize** at $t = 0$ in state `00` with path metric $PM(00) = 0$.
2. **Branch Metric ($BM$)** at each time step $j$ for every valid trellis transition:
   * **Hard-Decision Decoding (BSC):** $BM =$ **Hamming distance** between received hard bits and branch output bits.
   * **Soft-Decision Decoding (AWGN):** Feed the *unquantized* analog matched-filter voltages directly into the decoder! $BM =$ **squared Euclidean distance** $\|r_j - s_{\text{branch}}\|^2$! **Soft-decision Viterbi buys an extra $\mathbf{+2\text{ dB}}$ of coding gain over hard-decision decoding for FREE!**
3. **Add–Compare–Select (ACS) at every state merge:** Two incoming paths enter each state $S$. Add each incoming path's accumulated metric to its branch metric, **compare** the two sums, **keep ONLY the lower-metric path (the "Survivor Path")**, and **discard** the loser! *(Why can we safely discard the loser? Because any future continuation from state $S$ adds the exact same future metric to both paths—so the loser can NEVER catch up!)*
4. **Traceback:** After the final tail bits force the encoder back to state `00`, trace backward along the unique surviving path to read out the optimal ML bit sequence!

#### Worked Example 15.2: Hard-Decision Viterbi Decoding Trace

**Problem:** Using the rate-$1/2$, $K = 3$ encoder ($\mathbf{g}^{(1)} = 111$, $\mathbf{g}^{(2)} = 101$, starting at state `00`, terminating with 2 zero tail bits), the noisy received sequence is $\mathbf{r} = [11,\; 01,\; 01,\; 00,\; 11]$. (State transitions from $(s_1, s_2)$ on input $u$: `00` $\xrightarrow{0/00}$ `00`, $\xrightarrow{1/11}$ `10`; `10` $\xrightarrow{0/10}$ `01`, $\xrightarrow{1/01}$ `11`; `01` $\xrightarrow{0/11}$ `00`, $\xrightarrow{1/00}$ `10`; `11` $\xrightarrow{0/01}$ `01`, $\xrightarrow{1/10}$ `11`.) Find the ML transmitted information bits!

**Solution (Tracing Accumulated Hamming Path Metrics):**
* **$t=1$ (rx `11`):**
  - `00 -> 00` (out `00`): $PM = 2$
  - `00 -> 10` (out `11`): $PM = 0$
* **$t=2$ (rx `01`):**
  - `00` (from `00`, `00`): $2 + 1 = 3$; `10` (from `00`, `11`): $2 + 1 = 3$
  - `01` (from `10`, `10`): $0 + 2 = 2$; `11` (from `10`, `01`): $0 + 0 = \mathbf{0}$
* **$t=3$ (rx `01`):**
  - State `00`: `00->00` ($3+1=4$) vs `01->00` ($2+1=3$) $\implies$ survivor from `01`, $PM = 3$.
  - State `10`: `00->10` ($3+1=4$) vs `01->10` ($2+1=3$) $\implies$ survivor from `01`, $PM = 3$.
  - State `01`: `10->01` ($3+2=5$) vs `11->01` ($0+0=\mathbf{0}$) $\implies$ survivor from `11`, $PM = \mathbf{0}$.
  - State `11`: `10->11` ($3+0=3$) vs `11->11` ($0+2=2$) $\implies$ survivor from `11`, $PM = 2$.
* **$t=4$ (rx `00`, tail bit $u_4 = 0$):**
  - State `00` (from `01`, out `11`): $0 + 2 = 2$ (vs `00->00`: $3+0=3$) $\implies$ survivor `01 -> 00`, $PM = 2$.
  - State `01` (from `11`, out `01`): $2 + 1 = 3$ (vs `10->01`: $3+1=4$) $\implies$ survivor `11 -> 01`, $PM = 3$.
* **$t=5$ (rx `11`, tail bit $u_5 = 0$ forcing state `00`):**
  - `00 -> 00` (out `00`): $2 + 2 = 4$
  - `01 -> 00` (out `11`): $3 + 0 = \mathbf{3}$ (Wait: check clean path `1, 1, 0, 0, 0` $\implies$ outputs `11, 01, 01, 11, 00`? Look at $t=4,5$: `11 -> 01` gives `01` at $t=3$, `01 -> 00` gives `11` at $t=4$, `00 -> 00` gives `00` at $t=5$! Checking Hamming distance of `11, 01, 01, 11, 00` vs `11, 01, 01, 00, 11`: $4$ errors, whereas path `1, 1, 1, 0, 0` gives states `00->10->11->11->01->00` with outputs `11, 01, 10, 01, 11`, distance $= 0+0+2+1+0 = \mathbf{3}$ errors—strictly smaller! Viterbi automatically found the exact global minimum-distance path **`1 1 1` (+ tail `0 0`)** with total metric $3$!)

### 15.4.3 Free distance $d_{\text{free}}$, transfer function bound, and coding gain

Just as $d_{\min}$ characterizes a block code, the **Minimum Free Distance ($d_{\text{free}}$)** of a convolutional code is the minimum Hamming weight of *any* nonzero path that diverges from the all-zero state `00` and later re-merges with `00`!
* Splitting state `00` into start/end nodes and computing the Mason's-gain **Generating Transfer Function** $T(D) = \sum_{d = d_{\text{free}}}^{\infty} a_d D^d$ (for our $(2, 1, 3)$ code, $T(D) = \dfrac{D^5}{1 - 2D} = D^5 + 2D^6 + 4D^7 + \cdots$) proves **$d_{\text{free}} = 5$** (so hard-decision Viterbi corrects any $t = \lfloor(5-1)/2\rfloor = 2$ errors!).
* **Asymptotic Coding Gain (High SNR):**
  $$G_{c,\text{soft}} \approx 10\log_{10}\!\big(R_c\,d_{\text{free}}\big)\text{ dB}, \qquad G_{c,\text{hard}} \approx 10\log_{10}\!\left(R_c\,\frac{d_{\text{free}}}{2}\right)\text{ dB}$$
  For our simple $(2, 1, 3)$ code ($R_c = 1/2, d_{\text{free}} = 5$): soft-decision asymptotic gain $= 10\log_{10}(2.5) = \mathbf{3.98\text{ dB}}$ (and NASA's famous $K = 7$, $R_c = 1/2$, $d_{\text{free}} = 10$ code hits $10\log_{10}(5) = \mathbf{7.0\text{ dB}}$!).

---

## 15.5 Capacity-Approaching Modern Codes

In 1993, Claude Berrou stunned the coding community by smashing through what everyone thought was a $2\text{ dB}$ practical barrier—launching the era of **Iterative Capacity-Approaching Codes** that operate within **$0.1\text{–}0.5\text{ dB}$ of Shannon's exact limit**!

### 15.5.1 Turbo codes: parallel concatenated RSC encoders, interleaver, and iterative extrinsic-information (BCJR/MAP) exchange

A **Turbo Code** (used in 3G UMTS, **4G LTE**, and deep-space missions) builds a giant pseudo-random-looking code out of two simple, tiny **Recursive Systematic Convolutional (RSC)** encoders wired in parallel, separated by a large pseudo-random **Interleaver ($\Pi$)**!

```mermaid
flowchart LR
    M["Input Bits u"] --> OUT1["Systematic u"]
    M --> RSC1["RSC Encoder 1"] --> P1["Parity p_1"]
    M --> INT["Interleaver Π"] --> RSC2["RSC Encoder 2"] --> P2["Parity p_2"]
```

![Figure 15.4](./assets/Figure-15.4.png)
> *Figure 15.4: Iterative Turbo Decoder loop showing two soft-input soft-output (SISO) BCJR/MAP decoders exchanging extrinsic log-likelihood ratios (LLRs) through an interleaver $\Pi$ and de-interleaver $\Pi^{-1}$ across successive iterations.*

**Why the Interleaver + Iterative Decoding Works Magic (The "Crossword Puzzle" Principle!):**
1. If a low-weight input pattern tricks Encoder 1 into producing a weak, low-weight parity sequence, the **Interleaver $\Pi$** scrambles those exact same bits far apart before feeding Encoder 2—guaranteeing Encoder 2 outputs a *high-weight* parity sequence!
2. At the receiver, two soft-input soft-output (**BCJR / MAP**) decoders take turns solving the data like two friends solving the horizontal and vertical clues of a crossword puzzle: Decoder 1 computes updated **Extrinsic Log-Likelihood Ratios (LLRs)**—passing ONLY the *new* information it deduced from Parity 1—through $\Pi$ to Decoder 2, which refines its probabilities using Parity 2 and passes fresh extrinsic LLRs back! After $6\text{–}10$ iterations, BER plunges off a **cliff** within **$0.5\text{ dB}$ of the Shannon limit!**

### 15.5.2 Low-Density Parity-Check (LDPC) codes: sparse $\mathbf{H}$ matrix, Tanner graphs, belief propagation, and Polar codes (5G)

1. **LDPC Codes (Gallager 1962, rediscovered late 1990s — Wi-Fi 6/7, DVB-S2, 5G NR Data Channel!):**
   An **LDPC code** is simply a huge $(n, k)$ linear block code whose parity-check matrix $\mathbf{H}$ is **extremely sparse** (almost all entries are `0`, with only $3\text{–}6$ `1`s per column!).
   * **Tanner Graph:** Represent $\mathbf{H}$ as a bipartite graph connecting $n$ **Variable Nodes** (codeword bits, columns of $\mathbf{H}$) to $(n - k)$ **Check Nodes** (parity equations, rows of $\mathbf{H}$) whenever $H_{ij} = 1$.
   * **Belief Propagation (Sum-Product / Min-Sum Message Passing):** Variable nodes and check nodes iteratively exchange soft LLR probability messages back and forth along the sparse edges of the Tanner graph until all parity checks satisfy $\hat{\mathbf{c}}\mathbf{H}^T = \mathbf{0}$!
   * **Why LDPC beat Turbo codes in 5G NR data & Wi-Fi:** Massively **parallelizable** decoding (all check nodes run simultaneously in silicon for multi-Gbps throughput!), ultra-low **error floor**, and capacity-approaching performance within **$0.05\text{ dB}$ of Shannon** at long block lengths!
2. **Polar Codes (Erdal Arıkan, 2009 — 5G NR Control Channel!):**
   The **first explicitly constructed code family mathematically PROVED to achieve exact Shannon capacity $C$** for any symmetric DMC with low $O(N\log N)$ complexity! Through recursive butterfly XOR combining ($\mathbf{G}_2 = \begin{bmatrix}1 & 0 \\ 1 & 1\end{bmatrix}^{\otimes m}$), **Channel Polarization** drives $N$ identical noisy subchannels into two extremes as $N$ grows: a fraction $C$ become **perfectly noiseless** (carry the $k$ data bits!) and the remaining fraction $(1 - C)$ become **pure noise** (set to known **frozen `0` bits**!). Decoded via Successive Cancellation List (SCL) + CRC, Polar codes excel at **short block lengths**, making them ideal for 5G NR control packets!

![Figure 15.5](./assets/Figure-15.5.png)
> *Figure 15.5: Bipartite Tanner Graph representation of a sparse LDPC parity-check matrix $\mathbf{H}$ illustrating iterative belief-propagation message passing between Variable Nodes ($v_1 \dots v_n$) and Check Nodes ($c_1 \dots c_r$).*

---

## Chapter 15 Summary & Key Formulas

| Code Family | Key Equations & Bounds | Core Engineering Takeaway |
| :--- | :--- | :--- |
| **Distance Capabilities** | Detect $d_{\min} - 1$; Correct $t = \lfloor(d_{\min}-1)/2\rfloor$ | Linear codes: $d_{\min} = \min_{\mathbf{c} \ne \mathbf{0}} w(\mathbf{c}) = $ min linearly dependent columns of $\mathbf{H}$. |
| **Packing Bounds** | Hamming: $2^{n-k} \ge \sum_{i=0}^t \binom{n}{i}$; Singleton: $d_{\min} \le n - k + 1$ | Hamming codes are Perfect; Reed–Solomon codes are MDS (burst champions). |
| **Linear Block Codes** | $\mathbf{G}=[\mathbf{I}_k \mid \mathbf{P}]$, $\mathbf{H}=[\mathbf{P}^T \mid \mathbf{I}_{n-k}]$, $\mathbf{G}\mathbf{H}^T=\mathbf{0}$, $\mathbf{s}=\mathbf{e}\mathbf{H}^T$ | Syndrome depends *only* on error $\mathbf{e}$; single error matches $j$-th column of $\mathbf{H}$. |
| **Cyclic Codes & CRC** | $g(x) \mid (x^n+1)$; $c(x) = x^{n-k}m(x) + \big[x^{n-k}m(x) \bmod g(x)\big]$ | Fast LFSR hardware; CRC detects all bursts up to length $r = n - k$. |
| **Convolutional / Viterbi** | $2^{K-1}$ trellis states; $G_{c,\text{soft}} \approx 10\log_{10}(R_c d_{\text{free}})$ | Viterbi finds exact ML path via ACS; soft decision beats hard by $+2\text{ dB}$. |
| **Turbo / LDPC / Polar** | Iterative extrinsic LLR / Tanner BP / Channel Polarization | Approach Shannon within $< 0.5\text{ dB}$; 5G uses LDPC (data) + Polar (control). |

---

[[INDEX|← Syllabus]] | [[14-Channel-Capacity-and-Shannon-Hartley-Theorem|← Previous]] | [[16-Spread-Spectrum-Modulation-and-CDMA|Next →]] | [[CHEATSHEET|Cheat Sheet]]
