---
subject: "Digital Electronics"
topic: 6
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[05-Combinational-Circuit-Design|← Previous]] | [[07-Latches-And-Flip-Flops|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 6. Arithmetic Circuits and the ALU

```mermaid
mindmap
  root((Arithmetic Circuits and the ALU))
    Fast Addition
      Generate and Propagate
      Carry-Lookahead Adder CLA
      Hierarchical CLA
      Carry-Skip and Carry-Select
      Conditional-Sum and Parallel-Prefix
      Carry-Save Adder CSA
    Multiplication
      Sequential Shift-and-Add
      Array Multiplier
      Signed and Booth Multiplication
      Radix-4 Modified Booth
      Wallace and Dadda Trees
      MAC Unit
    Division
      Restoring Division
      Non-Restoring Division
      SRT Division
      Iterative Convergence Methods
    Floating-Point Hardware
      FP Addition Pipeline
      FP Multiplication
      IEEE 754 Rounding Modes
      Fused Multiply-Add FMA
      Floating-Point Exceptions
    Arithmetic Logic Unit
      1-Bit and n-Bit ALU Slices
      SLT and Status Flags
      ALU Control Encoding
      74181 ALU and 74182 Lookahead
      Carry vs Borrow Conventions
      BCD and Excess-3 Subtraction
    Other Datapath Elements
      Incrementers and Decrementers
      Sign and Zero Extenders
      Saturating Arithmetic
      CORDIC Algorithm
```

## 6.1 Fast Addition

In a Ripple-Carry Adder (RCA), carry propagation delay scales linearly as $\mathcal{O}(n)$ because bit $i$ must wait for the carry-out of bit $i - 1$. High-speed adders break this sequential dependency by computing carries in parallel or speculatively in $\mathcal{O}(\log n)$ or $\mathcal{O}(\sqrt{n})$ time.

### 6.1.1 Generate and propagate

At bit position $i$, define two local signals computed simultaneously from operand bits $A_i$ and $B_i$ in a single gate delay:

1. **Carry Generate ($G_i$):** Asserted when bit $i$ generates a carry-out *unconditionally*, regardless of $C_i$:

$$G_i = A_i \cdot B_i$$

2. **Carry Propagate ($P_i$):** Asserted when bit $i$ passes an incoming carry $C_i$ directly through to $C_{i+1}$:

$$P_i = A_i \oplus B_i \quad (\text{or } A_i + B_i \text{ for carry generation alone})$$

Using $G_i$ and $P_i$, the Full Adder equations decouple into a recursive carry recurrence and a local sum equation:

$$C_{i+1} = G_i + P_i C_i, \qquad S_i = (A_i \oplus B_i) \oplus C_i$$

*(Note: Using $P_i = A_i \oplus B_i$ allows the same XOR gate to feed both the carry network and the final sum gate.)*

### 6.1.2 Carry-lookahead adder (CLA)

Unrolling the carry recurrence $C_{i+1} = G_i + P_i C_i$ recursively from $i = 0$ expresses every carry solely in terms of primary inputs $(G_k, P_k)$ and $C_0$:

$$
\begin{aligned}
C_1 &= G_0 + P_0 C_0 \\
C_2 &= G_1 + P_1 G_0 + P_1 P_0 C_0 \\
C_3 &= G_2 + P_2 G_1 + P_2 P_1 G_0 + P_2 P_1 P_0 C_0 \\
C_4 &= G_3 + P_3 G_2 + P_3 P_2 G_1 + P_3 P_2 P_1 G_0 + P_3 P_2 P_1 P_0 C_0
\end{aligned}
$$

Each carry $C_1 \dots C_4$ is evaluated in **two gate levels** (AND-OR) regardless of bit index, yielding constant $\mathcal{O}(1)$ carry delay. However, $C_n$ requires an $(n + 1)$-input OR gate and an $(n + 1)$-input AND gate, limiting flat CLA blocks to $n = 4$ bits due to physical fan-in constraints.

![Figure 6.1](./assets/Figure-6.1.png)
> *Figure 6.1: Four-bit Carry-Lookahead Adder (CLA) architecture showing the local $P_i/G_i$ generator array, two-level Carry-Lookahead Logic block, and final sum XOR gates.*

### 6.1.3 Hierarchical CLA

To build wide adders (e.g., $16$-bit or $64$-bit) without exceeding a fan-in of $4$, $4$-bit CLA blocks are arranged in a tree using **Group Generate ($G_{3:0}$)** and **Group Propagate ($P_{3:0}$)** signals:

$$P_{3:0} = P_3 P_2 P_1 P_0$$

$$G_{3:0} = G_3 + P_3 G_2 + P_3 P_2 G_1 + P_3 P_2 P_1 G_0$$

A second-level lookahead unit combines four 4-bit blocks to compute block carries $C_4, C_8, C_{12}, C_{16}$ in two additional gate levels:

$$C_4 = G_{3:0} + P_{3:0} C_0, \qquad C_8 = G_{7:4} + P_{7:4} G_{3:0} + P_{7:4} P_{3:0} C_0$$

A $k$-level hierarchical CLA adds $n$-bit operands in $\mathcal{O}(\log_4 n)$ gate delays ($4\log_4 n$ gate levels total).

### 6.1.4 Carry-skip adder

A **Carry-Skip (Carry-Bypass) Adder** partitions an $n$-bit RCA into $n / k$ blocks of $k$ bits each and adds a 2-to-1 multiplexer across each block controlled by the block propagate signal $P_{\text{block}} = \prod_{j=0}^{k-1} P_j$:

* When $P_{\text{block}} = 1$ (every bit in the block has $A_j \ne B_j$), the incoming carry $C_{\text{in, block}}$ bypasses the internal ripple chain directly through the MUX to $C_{\text{out, block}}$ in $1$ MUX delay instead of $k$ full-adder delays.
* When $P_{\text{block}} = 0$, the carry generated or absorbed inside the block ($C_{\text{ripple, out}}$) passes through the `0` input of the bypass MUX as normal.
* Worst-case delay occurs when a carry is generated in the first block, skips across the middle $(n/k - 2)$ blocks, and ripples through the last block:

$$t_{\text{skip}} = t_{\text{setup}} + (k - 1) t_{\text{carry}} + \left(\frac{n}{k} - 2\right) t_{\text{MUX}} + (k - 1) t_{\text{carry}} + t_{\text{sum}}$$

Choosing optimal block width $k \approx \sqrt{n / 2}$ yields $\mathcal{O}(\sqrt{n})$ delay with minimal hardware overhead.

### 6.1.5 Carry-select adder

A **Carry-Select Adder** trades area ($\approx 2\times$ adder cells) for speed by duplicating the upper $k$-bit adder blocks to eliminate waiting for lower-block carry propagation:

* **Speculative Path 0:** One $k$-bit adder precomputes $(S^{(0)}, C_{\text{out}}^{(0)})$ assuming $C_{\text{in}} = 0$.
* **Speculative Path 1:** A parallel duplicate $k$-bit adder precomputes $(S^{(1)}, C_{\text{out}}^{(1)})$ assuming $C_{\text{in}} = 1$.
* **Late-Arrival MUX Selection:** Once the true incoming carry $C_{\text{in}}$ arrives from the lower stage, an array of 2-to-1 multiplexers selects the correct precomputed sum and carry-out in a single MUX delay ($t_{\text{MUX}}$):

$$S = C_{\text{in}} \cdot S^{(1)} + \overline{C_{\text{in}}} \cdot S^{(0)}, \qquad C_{\text{out}} = C_{\text{in}} \cdot C_{\text{out}}^{(1)} + \overline{C_{\text{in}}} \cdot C_{\text{out}}^{(0)}$$

Using variable block sizes ($4, 4, 5, 6, 7, \dots$ bits) that match the increasing arrival time of the select carry produces a **square-root carry-select adder** with $\mathcal{O}(\sqrt{n})$ delay.

> [!important] Key Fact
> **Carry-Skip** keeps area near $\mathcal{O}(n)$ by only bypassing blocks when $P_{\text{block}} = 1$, whereas **Carry-Select** doubles adder hardware in upper blocks so *every* input combination resolves in a single $t_{\text{MUX}}$ once the lower carry arrives.

![Figure 6.9](./assets/Figure-6.9.png)
> *Figure 6.9: Architectural comparison of a $k$-bit Carry-Skip Adder block (using block-propagate bypass $P_{\text{block}}$) versus a $k$-bit Carry-Select Adder block (dual speculative $C_{\text{in}}=0/1$ adders feeding output multiplexers).*

### 6.1.6 Conditional-sum adder

A **Conditional-Sum Adder** applies the carry-select principle recursively down to individual $1$-bit cells ($\log_2 n$ levels):

* At level $0$, every bit $i$ computes two candidate pairs $(S_i^0, C_{i+1}^0)$ for $C_i = 0$ and $(S_i^1, C_{i+1}^1)$ for $C_i = 1$.

* At each level $m = 1 \dots \log_2 n$, adjacent $2^{m-1}$-bit conditional blocks merge via 2-to-1 multiplexers driven by the lower half's conditional carry-out, achieving $\mathcal{O}(\log_2 n)$ delay.

### 6.1.7 Parallel-prefix adders

**Parallel-prefix adders** (such as **Kogge-Stone**, **Brent-Kung**, and **Sklansky** trees) generalize carry lookahead using the associative **prefix operator** ($\circ$) acting on $(G, P)$ pairs:

$$(G_2, P_2) \circ (G_1, P_1) = \left(G_2 + P_2 G_1, \; P_2 P_1\right)$$

Because $\circ$ is associative (though not commutative), the prefix pairs $(G_{i:0}, P_{i:0})$ for all $i = 0 \dots n-1$ can be computed in parallel in $\lceil \log_2 n \rceil$ stages, where $C_{i+1} = G_{i:0} + P_{i:0} C_0$:

* **Kogge-Stone Tree:** Minimum logical depth ($\log_2 n$ stages) and unit fan-out per node, at the cost of dense interconnect wiring and high area.

* **Brent-Kung Tree:** Minimum wiring and gate count ($2n - 2 - \log_2 n$ prefix cells), at the cost of $2\log_2 n - 1$ logic depth.

![Figure 6.2](./assets/Figure-6.2.png)
> *Figure 6.2: Comparison of 8-bit Parallel-Prefix Adder graphs: Kogge-Stone topology (minimum depth, dense wiring) versus Brent-Kung topology (minimum area and wiring, deeper tree).*

### 6.1.8 Carry-save adder (CSA)

When adding **three or more** operands simultaneously (as in multiplication partial-product reduction), propagating carries after every addition is wasteful. A **Carry-Save Adder (CSA)** is simply $n$ independent, disconnected Full Adders that reduce **three** $n$-bit vectors $(X, Y, Z)$ into **two** $n$-bit vectors—a bitwise **Partial Sum vector ($S$)** and a shifted **Carry vector ($C$)**—in **one single Full Adder delay** ($\mathcal{O}(1)$ time independent of $n$):

$$S_i = X_i \oplus Y_i \oplus Z_i, \qquad C_{i+1} = X_i Y_i + Y_i Z_i + X_i Z_i$$

such that $X + Y + Z = S + C$ (with $C_0 = 0$). Only after a tree of CSAs reduces $k$ operands down to $2$ final vectors is a single fast Carry-Propagate Adder (CPA, such as a CLA) used at the very end.

> [!tip] Tip
> Think of a CSA as a **3:2 bit compressor**: every column computes its local sum bit and carry-out to the next-higher column independently with **zero horizontal carry propagation** between Full Adders.

![Figure 6.10](./assets/Figure-6.10.png)
> *Figure 6.10: Four-bit Carry-Save Adder (CSA) 3-to-2 reduction stage showing four disconnected Full Adders producing Sum vector $S$ and shifted Carry vector $C$ in $\mathcal{O}(1)$ time before a final Carry-Propagate Adder (CPA).*

### 6.1.9 Comparison

| Adder Architecture | Time Complexity (Delay) | Area / Gate Complexity | Fan-In / Wiring Overhead | Best Use Case | 
| ----- | ----- | ----- | ----- | ----- | 
| **Ripple-Carry (RCA)** | $\mathcal{O}(n)$ | $\mathcal{O}(n)$ | Minimal, regular | Narrow words ($n \le 8$), low-area designs | 
| **Carry-Skip** | $\mathcal{O}(\sqrt{n})$ | $\mathcal{O}(n)$ | Low overhead | Area-constrained moderate widths ($16\text{--}32$ bits) | 
| **Carry-Select** | $\mathcal{O}(\sqrt{n})$ | $\mathcal{O}(n)$ ($\approx 2\times$ RCA) | Moderate MUX fan-out | High-speed datapaths with moderate area budget | 
| **Hierarchical CLA** | $\mathcal{O}(\log_4 n)$ | $\mathcal{O}(n \log n)$ | Bounded fan-in ($\le 4$) | Standard $16$- to $64$-bit CPU ALUs | 
| **Parallel-Prefix (Kogge-Stone)** | $\mathcal{O}(\log_2 n)$ | $\mathcal{O}(n \log_2 n)$ | High wire congestion | Ultra-high-frequency $64$-bit microprocessors | 
| **Carry-Save (CSA)** | $\mathcal{O}(1)$ per stage | $\mathcal{O}(n)$ | Zero horizontal carry wires | Multi-operand addition & multiplier reduction trees | 


![Figure 6.8](./assets/Figure-6.8.png)
> *Figure 6.8: Step-by-step carry ripple propagation from LSB to MSB ($C_0 \to C_1 \to C_2 \to C_3 \to C_4$) in a 4-bit ripple-carry adder.*

## 6.2 Multiplication

Multiplying an $n$-bit multiplicand $A$ by an $m$-bit multiplier $B$ produces an $(n + m)$-bit product $P = A \times B$ by generating $m$ shifted partial products and summing them.

### 6.2.1 Sequential shift-and-add

A **sequential shift-and-add multiplier** reuses a single $n$-bit adder over $m$ clock cycles to minimize silicon area:

```mermaid
flowchart LR
    INIT["Load A, B and Clear Acc"] --> TEST{"Multiplier LSB B0 == 1?"}
    TEST -->|"Yes"| ADD["Acc = Acc + A"]
    TEST -->|"No"| SHIFT["Logical Right Shift (Cout, Acc, B)"]
    ADD --> SHIFT
    SHIFT --> CNT{"Count == m cycles?"}
    CNT -->|"No"| TEST
    CNT -->|"Yes"| DONE["Product Ready in (Acc, B)"]
```

1. Initialize an $(n + m)$-bit product register with `0` in the upper $n$ bits (Accumulator $Acc$) and the $m$-bit multiplier $B$ in the lower $m$ bits.
2. In each of the $m$ clock cycles, inspect the LSB of the multiplier register ($B_0$): if $B_0 = 1$, add multiplicand $A$ into $Acc$; if $B_0 = 0$, add $0$.
3. Shift the combined $\{C_{\text{out}}, Acc, B\}$ register **right** by $1$ bit (shifting out the used multiplier bit $B_0$ and shifting in the next partial-product bit).

### 6.2.2 Array multiplier

An **array multiplier** unrolls the $m$ sequential steps into a two-dimensional combinational grid of $n \times m$ AND gates (forming all $m$ partial products $p_{i,j} = A_i B_j$ simultaneously) and $m - 1$ rows of Carry-Save / Ripple Adders:

* **Critical Path:** Runs diagonally down the $m - 1$ partial-product carry-save rows and horizontally across the final row's $n$-bit adder, giving $\mathcal{O}(n + m)$ full-adder delays.
* **Layout Advantage:** Highly regular, rectangular VLSI floorplan with short nearest-neighbor routing, making it straightforward to insert pipeline registers between rows for single-cycle throughput.

![Figure 6.11](./assets/Figure-6.11.png)
> *Figure 6.11: Comparison of an area-efficient Sequential Shift-and-Add Multiplier datapath ($n$-bit adder reused over $m$ cycles) versus a $4 \times 4$ combinational Array Multiplier grid generating partial products $A_i B_j$ simultaneously.*

### 6.2.3 Signed multiplication

Standard unsigned multiplication fails for negative 2's complement numbers because the MSB carries negative weight $-2^{n-1}$. Three standard methods handle signed operands:

1. **Sign-Magnitude Conversion:** Record sign $S_P = A_{n-1} \oplus B_{m-1}$, take the 2's complement magnitude of negative inputs, perform unsigned multiplication, and negate the product if $S_P = 1$.

2. **Baugh-Wooley Algorithm:** Keeps operands directly in 2's complement form by complementing partial-product bits involving exactly one sign bit ($A_{n-1}\overline{B_j}$ and $\overline{A_i}B_{m-1}$) and adding correction constants $+2^{n-1} + 2^{m-1} + 2^{n+m-1}$, enabling uniform unsigned adder arrays.

3. **Booth's Algorithm:** Natively handles signed 2's complement numbers without pre- or post-negation.

### 6.2.4 Booth's algorithm

**Booth's Algorithm** accelerates multiplication by recoding consecutive runs of `1`s in the 2's complement multiplier $B$ using the algebraic identity:

$$2^k + 2^{k-1} + \dots + 2^j = 2^{k+1} - 2^j$$

Appending an implicit bit $B_{-1} = 0$ to the right of $B_0$ and scanning overlapping bit pairs $(B_i, B_{i-1})$ for $i = 0 \dots m-1$ replaces each partial product with one of three operations on multiplicand $A$:

| Current Bit ($B_i$) | Previous Bit ($B_{i-1}$) | Multiplier Transition | Recoded Digit ($d_i$) | Datapath Action Before Right Shift | 
| :---: | :---: | :---: | :---: | :--- | 
| $0$ | $0$ | Middle of a string of `0`s | $0$ | No operation ($+0$) | 
| $0$ | $1$ | End of a string of `1`s | $+1$ | Add multiplicand ($+A$) | 
| $1$ | $0$ | Start of a string of `1`s | $-1$ | Subtract multiplicand ($-A$) | 
| $1$ | $1$ | Middle of a string of `1`s | $0$ | No operation ($+0$) | 

After each cycle, the accumulator is shifted **arithmetically** right by $1$ bit (preserving the sign bit).

### 6.2.5 Radix-4 (modified) Booth

Standard Radix-2 Booth can actually *increase* additions on alternating bit patterns (`010101`). **Radix-4 Modified Booth Recoding** examines **overlapping triplets** $(B_{2i+1}, B_{2i}, B_{2i-1})$ two bits at a time, cutting the number of partial products **in half** (from $m$ down to $\lceil m / 2 \rceil$):

| $B_{2i+1}$ | $B_{2i}$ | $B_{2i-1}$ | Recoded Radix-4 Digit ($-2B_{2i+1} + B_{2i} + B_{2i-1}$) | Partial Product Generated | 
| :---: | :---: | :---: | :---: | :--- | 
| $0$ | $0$ | $0$ | $0$ | $0$ | 
| $0$ | $0$ | $1$ | $+1$ | $+A$ | 
| $0$ | $1$ | $0$ | $+1$ | $+A$ | 
| $0$ | $1$ | $1$ | $+2$ | $+2A$ (1-bit left shift of $A$) | 
| $1$ | $0$ | $0$ | $-2$ | $-2A$ (1-bit left shift + 2's complement) | 
| $1$ | $0$ | $1$ | $-1$ | $-A$ | 
| $1$ | $1$ | $0$ | $-1$ | $-A$ | 
| $1$ | $1$ | $1$ | $0$ | $0$ | 

Every required multiple ($0, \pm A, \pm 2A$) is generated purely by shifting and conditional 2's complementation without requiring a pre-adder for $3A$.

### 6.2.6 Wallace and Dadda trees

To sum $k$ partial products in logarithmic time rather than linear array time, **column-compression trees** reduce the partial-product matrix using $3:2$ compressors (Full Adders) and $2:2$ compressors (Half Adders) configured as Carry-Save Adders:

* **Wallace Tree:** Greedily compresses every column containing $3$ or more bits at the earliest possible stage, reducing $k$ rows to $2$ rows in $\mathcal{O}(\log_{3/2} k)$ levels, followed by a single fast Carry-Lookahead Adder.

* **Dadda Tree:** Delays compression until necessary, applying the minimum number of adders at each stage to match the target height sequence ($2, 3, 4, 6, 9, 13, 19, 28, \dots$, where $h_{j+1} = \lfloor 1.5 h_j \rfloor$). Achieves the exact same $\mathcal{O}(\log k)$ depth as a Wallace tree with fewer total gates and a slightly wider final CPA.

![Figure 6.3](./assets/Figure-6.3.png)
> *Figure 6.3: Block architecture of a high-speed parallel multiplier combining Radix-4 Booth partial-product generation, a Wallace/Dadda Carry-Save reduction tree, and a final Carry-Propagate Adder (CPA).*

### 6.2.7 MAC unit

A **Multiply-Accumulate (MAC)** unit computes $Acc \leftarrow Acc + (A \times B)$ in a single fused hardware block, forming the core execution engine of Digital Signal Processors (DSPs) and AI/neural-network accelerators. Rather than finishing the multiplication with a slow CPA and feeding the result into a second CPA for accumulation, a MAC injects the previous accumulator value $Acc$ directly as an extra input row into the multiplier's Carry-Save reduction tree, eliminating an entire carry-propagate delay per operation.

## 6.3 Division

Integer division computes quotient $Q$ and remainder $R$ satisfying $A = Q \cdot D + R$ ($0 \le R < D$). Unlike multiplication, division is inherently sequential because each quotient bit depends on the sign/magnitude of the preceding partial remainder.

### 6.3.1 Restoring division

For unsigned $n$-bit dividend $A$ and divisor $D$ held in an $(n + 1)$-bit remainder register $R$ initialized to $R^{(0)} = A$:

1. Shift $R$ left by $1$ bit ($2 R^{(k)}$).

2. **Trial Subtraction:** Compute $R_{\text{temp}} = 2 R^{(k)} - D$.

3. **Test Sign of $R_{\text{temp}}$:**

   * If $R_{\text{temp}} \ge 0$ (no borrow): Set quotient bit $q_{n-1-k} = 1$ and keep $R^{(k+1)} = R_{\text{temp}}$.

   * If $R_{\text{temp}} < 0$ (borrow occurred): Set quotient bit $q_{n-1-k} = 0$ and **restore** the previous remainder by adding $D$ back ($R^{(k+1)} = R_{\text{temp}} + D = 2 R^{(k)}$).

*Drawback:* Requires up to two arithmetic operations (subtract + restore add) in cycles where $q_i = 0$.

### 6.3.2 Non-restoring division

**Non-restoring division** eliminates the restoration step by recognizing that restoring $+D$, shifting left ($\times 2$), and subtracting $-D$ in the next step equals a single operation:

$$2(R_{\text{temp}} + D) - D = 2 R_{\text{temp}} + D$$

Thus, every cycle performs **strictly one** addition or subtraction based on the sign of the current partial remainder $R^{(k)}$:

* If $R^{(k)} \ge 0$: Set $q_{n-1-k} = 1$ and compute $R^{(k+1)} = 2 R^{(k)} - D$.

* If $R^{(k)} < 0$: Set $q_{n-1-k} = 0$ and compute $R^{(k+1)} = 2 R^{(k)} + D$.

* **Final Correction:** After $n$ iterations, if the final remainder $R^{(n)} < 0$, perform one final corrective addition $R^{(n)} \leftarrow R^{(n)} + D$.

### 6.3.3 SRT division

Named after **Sweeney, Robertson, and Tocher**, **SRT division** (used in modern floating-point units) accelerates division by using a **redundant signed-digit quotient set** (e.g., $q_i \in \{-1, 0, +1\}$ for Radix-2 SRT, or $\{-2, -1, 0, +1, +2\}$ for Radix-4 SRT):

* Because overlapping selection intervals allow $q_i$ to be chosen by inspecting only the **top few MSBs** of the partial remainder and divisor via a small lookup table (PLA/ROM), carry-save arithmetic can be used inside the loop without waiting for a full carry-propagate subtraction.

* When the partial remainder falls near zero, $q_i = 0$ is selected, requiring only a fast shift. A final on-the-fly converter translates the signed-digit quotient into standard 2's complement binary.

### 6.3.4 Iterative methods

High-performance FPUs compute $A / B = A \times (1 / B)$ using multiplicative convergence algorithms that leverage fast parallel multipliers rather than linear shift-and-subtract loops:

* **Newton-Raphson Iteration:** Finds the root of $f(x) = \frac{1}{x} - B = 0$ via $x_{i+1} = x_i (2 - B x_i)$. Exhibits **quadratic convergence**—doubling the number of accurate mantissa bits on every iteration (e.g., an 8-bit initial LUT seed reaches $53$-bit IEEE double precision in just $3$ iterations).

* **Goldschmidt Division:** Simultaneously multiplies numerator $N_0 = A$ and denominator $D_0 = B$ by successive factors $F_i = 2 - D_i$ so $D_i \to 1$ and $N_i \to A/B$ in parallel multiplications.


![Figure 6.6](./assets/Figure-6.6.png)
> *Figure 6.6: Iterative restoring binary divider datapath (dividend/quotient shift register, divisor register, and trial subtractor).*

## 6.4 Floating-Point Hardware

Floating-point datapaths manipulate IEEE 754 operands $(S, E, F)$ (defined in Section 1.7.2) by unpacking the implicit leading `1` into an explicit $(p + 1)$-bit significand $M = 1.F$.

### 6.4.1 Addition

Floating-point addition $V_1 + V_2 = (-1)^{S_1} M_1 2^{e_1} + (-1)^{S_2} M_2 2^{e_2}$ proceeds through a five-stage pipeline:

```mermaid
flowchart LR
    A["1. Exponent Compare and Swap"] --> B["2. Right-Shift Smaller Mantissa"]
    B --> C["3. Significand Add or Subtract"]
    C --> D["4. Leading-Zero Detect and Normalize"]
    D --> E["5. Round and Repack IEEE 754"]
```

1. **Exponent Comparison:** Compute $\Delta e = |E_1 - E_2|$ and identify the operand with the smaller exponent.

2. **Mantissa Alignment:** Right-shift the significand of the smaller-exponent operand by $\Delta e$ bits so both significands share the larger exponent $E_{\max}$ (preserving shifted-out bits in **Guard ($G$)**, **Round ($R$)**, and **Sticky ($S$)** bits).

3. **Significand Addition/Subtraction:** Add or subtract the aligned significands depending on $S_1 \oplus S_2$ (taking 2's complement if subtraction yields a negative result).

4. **Normalization:** If addition produced a carry-out (`1x.xxxx`), right-shift the significand by $1$ bit and increment $E_{\max} \leftarrow E_{\max} + 1$. If subtraction produced leading zeros (`0.001xxx`), count leading zeros via a **Leading-Zero Anticipator (LZA)**, left-shift the significand, and decrement $E_{\max}$ accordingly.

5. **Rounding & Exception Check:** Round the normalized significand to $p$ bits (re-normalizing if rounding overflows the mantissa) and check for exponent overflow ($\infty$) or underflow (subnormal/$0$).

### 6.4.2 Multiplication

Floating-point multiplication $V_1 \times V_2 = (-1)^{S_1 \oplus S_2} (M_1 \times M_2) 2^{e_1 + e_2}$ is simpler than addition because exponents add directly without mantissa alignment:

1. **Sign XOR:** $S_P = S_1 \oplus S_2$.

2. **Biased Exponent Addition:** Add biased exponents and subtract one copy of the bias $K$:

$$E_P = E_1 + E_2 - K$$

3. **Significand Multiplication:** Multiply the two $(p + 1)$-bit significands $M_1 \times M_2 \in [1, 4)$ using an integer multiplier tree to produce a $(2p + 2)$-bit product.

4. **Normalization & Rounding:** Since $1 \le M_1 < 2$ and $1 \le M_2 < 2$, the product lies in $[1, 4)$, requiring **at most a 1-bit right shift** (if bit $2p + 1$ is `1`, shift right by $1$ and increment $E_P \leftarrow E_P + 1$), followed by rounding.

### 6.4.3 Rounding

Because an arithmetic result has more fractional bits than the $p$-bit mantissa can store, IEEE 754 tracks three extra bits to the right of the LSB ($L$): **Guard ($G$)** (1st bit past LSB), **Round ($R$)** (2nd bit past LSB), and **Sticky ($S$)** (logical OR of all remaining shifted-out bits), and defines four standard rounding modes:

1. **Round to Nearest, Ties to Even (Default):** Rounds to the nearest representable value; if equidistant ($G = 1, R = 0, S = 0$), rounds so the mantissa LSB becomes `0` ($L = 0$), eliminating statistical bias. Round up iff $G \cdot (L + R + S) = 1$.

2. **Round Toward Zero (Truncate):** Discards $G, R, S$ unconditionally.

3. **Round Toward $+\infty$ (Ceiling):** Increments magnitude if positive and $(G + R + S) = 1$.

4. **Round Toward $-\infty$ (Floor):** Increments magnitude if negative and $(G + R + S) = 1$.

### 6.4.4 Fused multiply-add (FMA)

A **Fused Multiply-Add (FMA)** unit computes $D = (A \times B) + C$ in a single compound datapath with **only one rounding step** at the very end rather than rounding after $A \times B$ and again after $+ C$. FMA reduces latency (merging normalization and alignment), halves rounding error, and doubles peak FLOPS in modern CPUs and GPUs.

### 6.4.5 Exceptions

IEEE 754 defines five hardware exception status flags:

1. **Invalid Operation (`NV`):** Operations with no mathematically meaningful result ($0/0$, $\infty - \infty$, $0 \times \infty$, $\sqrt{-1}$); produces `NaN`.

2. **Division by Zero (`DZ`):** Finite non-zero number divided by $\pm 0$; produces $\pm \infty$.

3. **Overflow (`OF`):** Rounded result exceeds the maximum finite normal number; produces $\pm \infty$ (under round-to-nearest).

4. **Underflow (`UF`):** Non-zero result is smaller than the smallest normal number ($2^{1-K}$), entering the subnormal range or flushing to $\pm 0$.

5. **Inexact (`NX`):** Rounded result differs from the exact infinite-precision mathematical value (triggered whenever $G + R + S \ne 0$).


![Figure 6.5](./assets/Figure-6.5.png)
> *Figure 6.5: IEEE-754 single-precision floating-point bit layout (sign, 8-bit exponent, 23-bit mantissa) and normalized floating-point adder datapath.*

## 6.5 The Arithmetic Logic Unit

The **Arithmetic Logic Unit (ALU)** is the central combinational execution block of a processor datapath that performs arithmetic and bitwise logical operations on two $n$-bit operands $A$ and $B$ under the selection of an `ALUControl` opcode.

### 6.5.1 1-bit ALU slice

A modular **1-bit ALU slice** (for bit $i$) integrates bitwise logic gates and a 1-bit Full Adder sharing a common output multiplexer:

* **Inverter Muxes (`Ainvert`, `Binvert`):** Optionally invert $A_i$ and/or $B_i$ before the logic and arithmetic units (enabling $A - B$ via `Binvert = 1, Cin = 1`, as well as NOR via `Ainvert = 1, Binvert = 1` on the AND gate by De Morgan's law: $\overline{A_i} \cdot \overline{B_i} = \overline{A_i + B_i}$).

* **Parallel Operation Units:** Simultaneously evaluate `AND`, `OR`, `XOR`, and `Full Adder Sum` ($A_i \oplus B'_i \oplus C_i$).

* **Operation MUX (`Operation[1:0]`):** Selects which result drives output `Result_i`.

![Figure 6.4](./assets/Figure-6.4.png)
> *Figure 6.4: Gate-level schematic of a modular 1-bit ALU slice featuring programmable input inverters (`Ainvert`, `Binvert`), parallel AND/OR/Full-Adder units, and an operation output multiplexer.*

### 6.5.2 n-bit ALU

An **$n$-bit ALU** cascades $n$ modular 1-bit ALU slices horizontally by wiring carry-out $C_{i+1}$ of slice $i$ to carry-in $C_i$ of slice $i + 1$ (or replacing the ripple carry chain with hierarchical 4-bit CLA `74182` lookahead units for $\mathcal{O}(\log_4 n)$ delay):

* **Subtraction Control:** Setting `Binvert = 1` simultaneously inverts every $B_i$ bit and drives the LSB carry-in $C_0 = 1$, computing $A + \overline{B} + 1 = A - B$.
* **MSB Slice Extensions:** Slice $n - 1$ additionally computes signed overflow $V = C_n \oplus C_{n-1}$ and `Less` ($S_{n-1} \oplus V$), feeding `Less` back to slice $0$'s `Less` multiplexer input for `SLT`, while an $n$-input NOR across all result bits drives the `Zero` ($Z$) flag.

> [!warning] Common Pitfall
> Do not test signed $A < B$ using only the MSB result sign bit $S_{n-1}$: when subtraction overflows ($V = 1$), $S_{n-1}$ flips to the wrong polarity. Always use $\text{Less} = S_{n-1} \oplus V$.

### 6.5.3 Typical operations

| `ALUControl` (`Ainv`, `Binv`, `Op`) | Function Name | Boolean / Arithmetic Operation | Hardware Mechanism | 
| :---: | :--- | :--- | :--- | 
| `0_0_00` | **AND** | $A \ \& \ B$ | Bitwise AND across all slices | 
| `0_0_01` | **OR** | $A \ | \ B$ | Bitwise OR across all slices | 
| `0_0_10` | **ADD** | $A + B$ | Full adder with $C_0 = 0$ | 
| `0_1_10` | **SUB** | $A - B$ | Full adder with $\overline{B}$ and $C_0 = 1$ | 
| `0_1_11` | **SLT** | $(A < B) \ ? \ 1 : 0$ | Subtract $A - B$; route sign/overflow bit to LSB | 
| `1_1_00` | **NOR** | $\overline{A \ | \ B}$ | Bitwise $\overline{A} \ \& \ \overline{B}$ via De Morgan | 

### 6.5.4 SLT implementation

The **Set-on-Less-Than (`SLT`)** instruction sets the 32-bit output word to `0x00000001` if signed $A < B$, and `0x00000000` otherwise:

1. Configure the ALU for subtraction ($A - B$, setting `Binvert = 1, Cin = 1`).

2. If no signed overflow occurs ($V = 0$), $A < B \iff (A - B) < 0 \iff S_{n-1} = 1$. If signed overflow occurs ($V = 1$), the sign bit $S_{n-1}$ is inverted relative to the true mathematical sign. Therefore, the exact signed less-than condition for **all** 2's complement inputs is:

$$\text{Less} = S_{n-1} \oplus V$$

3. Route this single `Less` signal from the MSB slice (`slice n-1`) back to the `Less` input of the LSB slice (`slice 0`) while tying the `Less` inputs of slices $1 \dots n-1$ to constant `0`.

### 6.5.5 Status flags

Alongside the $n$-bit `Result`, the ALU generates four condition-code **status flags** (NZVC) used for conditional branching:

1. **Negative (`N`):** Mirrors the MSB of the result: $N = \text{Result}_{n-1}$ (`1` if negative in 2's complement).

2. **Zero (`Z`):** Asserted iff every bit of the result is `0`, computed by a wide $n$-input NOR gate:

$$Z = \overline{\text{Result}_{n-1} + \text{Result}_{n-2} + \dots + \text{Result}_0}$$

3. **Overflow (`V`):** Asserted iff signed 2's complement arithmetic overflow occurred: $V = C_n \oplus C_{n-1}$.

4. **Carry (`C`):** Equals the MSB carry-out $C_n$ (flagging unsigned overflow on ADD or inverted borrow on SUB).

### 6.5.6 ALU control encoding

In multi-level processor control (such as MIPS and RISC-V), control decoding is split into two stages to keep the Main Control Unit small and instruction-format-independent:

```mermaid
flowchart LR
    OP["Opcode (from Instruction)"] --> MAIN["Main Decoder"]
    MAIN -->|"2-bit ALUOp"| ALUD["ALU Decoder"]
    FN["funct3 / funct7 Fields"] --> ALUD
    ALUD -->|"ALUControl (Ainv, Binv, Op)"| ALU["n-Bit ALU"]
```

| `ALUOp` | Instruction Class | `funct` Dependence | Resulting `ALUControl` | ALU Operation |
| :---: | :--- | :--- | :---: | :--- |
| `00` | Load / Store (`lw`, `sw`) | Ignored (`X`) | `0_0_10` (`ADD`) | Base + offset address |
| `01` | Conditional Branch (`beq`, `bne`) | Ignored (`X`) | `0_1_10` (`SUB`) | Compare via `Zero` flag |
| `10` | R-Type / I-Type ALU | Decoded (`ADD`, `SUB`, `AND`, `OR`, `SLT`) | Operation-specific | Register arithmetic/logic |

![Figure 6.12](./assets/Figure-6.12.png)
> *Figure 6.12: Cascaded $n$-bit ALU datapath constructed from 1-bit slices (showing `Binvert` $\to C_0$, MSB overflow/set-less-than feedback `Less` to slice $0$, and wide NOR `Zero` detection) alongside two-level Main-to-ALU control decoding.*

### 6.5.7 74181 ALU and 74182 lookahead carry unit

The classic MSI **74181** is a 4-bit bit-slice ALU ($75$ equivalent gates) controlled by a 4-bit function select (`S3:S0`) and a Mode pin (`M`): when `M = 1`, internal carries are inhibited to perform all $16$ two-variable Boolean logic functions; when `M = 0`, it performs $16$ binary arithmetic operations ($A + B$, $A - B$, increment, decrement, shift) and outputs group Generate ($\overline{G}$) and Propagate ($\overline{P}$) pins. Pairing four `74181` chips with a single **74182 Lookahead Carry Generator** yields a fast 16-bit CLA-based ALU.

### 6.5.8 Carry vs. borrow conventions for unsigned compare

When subtracting two unsigned integers $A - B$ via 2's complement addition ($A + \overline{B} + 1$), the MSB carry-out $C_n$ satisfies:

$$A + (2^n - 1 - B) + 1 = 2^n + (A - B)$$

* If $A \ge B$: $2^n + (A - B) \ge 2^n \implies C_n = 1$ (**no borrow**).

* If $A < B$: $2^n + (A - B) < 2^n \implies C_n = 0$ (**borrow occurred**).

**Architecture Convention Split:** ARM and 6502 processors store $C_{\text{flag}} = C_n$ directly as a **not-borrow** flag ($C = 0 \implies A < B$), whereas x86 and MIPS invert $C_n$ during subtraction so $C_{\text{flag}} = \overline{C_n}$ represents a true **borrow** flag ($C = 1 \implies A < B$).

### 6.5.9 BCD and excess-3 subtraction

* **BCD Subtraction via 9's / 10's Complement:** A 9's complementer circuit converts each BCD digit $B$ into $9 - B$ by computing $\overline{B} + 1010_2$ (or dedicated K-map logic: $Y_0 = \overline{B_0}, \; Y_1 = B_1, \; Y_2 = B_2 \oplus B_1, \; Y_3 = \overline{B_3}\,\overline{B_2}\,\overline{B_1}$). Adding $A + C_9(B) + C_{\text{in}}$ inside a standard BCD adder (Section 5.2.7, with $C_0 = 1$ for 10's complement subtraction) executes decimal subtraction using the exact same BCD adder datapath.

* **Excess-3 Subtraction:** Because Excess-3 is self-complementing, forming the 9's complement of $B$ requires only **bitwise inversion** ($\overline{B}$). When adding two Excess-3 digits $(A + 3) + (B + 3) = A + B + 6$, if no decimal carry occurs ($C_n = 0$), the raw sum has an excess of $+6$ and requires subtracting $3$ (`+ 1101`); if a decimal carry occurs ($C_n = 1$), the wrap-around discards $16$ leaving $(A + B + 6) - 16 = (A + B - 10) + 0$, which requires adding $3$ (`+ 0011`) to restore Excess-3 encoding.

## 6.6 Other Datapath Elements

### 6.6.1 Incrementers/decrementers

* **Incrementer ($A + 1$):** A specialized adder with $B = 0$ and $C_0 = 1$. Since $B_i = 0$ everywhere, $G_i = 0$ and $P_i = A_i$, collapsing each Full Adder into a **Half Adder** ($S_i = A_i \oplus C_i$, $C_{i+1} = A_i \cdot C_i$), used in Program Counters (`PC + 4`).

* **Decrementer ($A - 1$):** Adds $A + \text{111...1}_2$, reducing each stage to $D_i = \overline{A_i \oplus B_{\text{in}, i}}$ and $B_{\text{out}, i+1} = \overline{A_i} \cdot B_{\text{in}, i}$.

### 6.6.2 Extenders

An **extender** widens an $n$-bit immediate constant (e.g., a 12-bit or 16-bit instruction immediate) to an $m$-bit datapath width ($m > n$, typically $32$ or $64$ bits):

* **Zero Extender:** Pads upper bits $m-1 \dots n$ with `0` (for logical immediates and unsigned offsets).

* **Sign Extender:** Replicates bit $n-1$ across upper bits $m-1 \dots n$ (for 2's complement arithmetic immediates and branch displacements).

### 6.6.3 Saturating arithmetic

Unlike standard **wrap-around (modular)** arithmetic—where overflowing $+127 + 1$ in 8-bit signed 2's complement wraps destructively to $-128$—**saturating arithmetic** clamps any overflowing result to the maximum or minimum representable boundary ($+127$ or $-128$ for signed 8-bit; $255$ or $0$ for unsigned 8-bit). Detected via the overflow/carry flags ($V, C_n$) driving an output clamp multiplexer, saturating arithmetic prevents catastrophic wrap-around distortion in audio, image, and pixel processing DSP pipelines.

### 6.6.4 CORDIC

**CORDIC (COordinate Rotation DIgital Computer)** is an iterative, multiplier-free hardware algorithm for computing trigonometric, hyperbolic, logarithmic, and square-root functions using **only bit-shifts, additions/subtractions, and a small angle lookup table**:

* To rotate a 2D vector $(x_0, y_0)$ by target angle $\theta$, CORDIC decomposes $\theta$ into a sequence of elementary micro-rotations $\alpha_i = \arctan(2^{-i})$ ($i = 0, 1, \dots, n-1$), where $\tan \alpha_i = 2^{-i}$ replaces multiplication by a simple **right shift by $i$ bits**:

$$
\begin{aligned}
x_{i+1} &= x_i - d_i \cdot (y_i \gg i) \\
y_{i+1} &= y_i + d_i \cdot (x_i \gg i) \\
z_{i+1} &= z_i - d_i \cdot \arctan(2^{-i})
\end{aligned}
$$

where $d_i = \text{sign}(z_i) \in \{-1, +1\}$ drives the residual angle $z_i \to 0$ (Rotation Mode, yielding $\cos\theta$ and $\sin\theta$) or drives $y_i \to 0$ (Vectoring Mode, yielding magnitude $\sqrt{x_0^2 + y_0^2}$ and phase $\arctan(y_0/x_0)$), scaled by a constant aggregate gain $K = \prod_{i=0}^{n-1} \sqrt{1 + 2^{-2i}} \approx 1.64676$.

---

![Figure 6.7](./assets/Figure-6.7.png)
> *Figure 6.7: Logarithmic barrel shifter (mux-stage shift-by-1/2/4) and 4-to-2 priority encoder datapath blocks.*


[[INDEX|← Syllabus]] | [[05-Combinational-Circuit-Design|← Previous]] | [[07-Latches-And-Flip-Flops|Next →]] | [[CHEATSHEET|Cheat Sheet]]
