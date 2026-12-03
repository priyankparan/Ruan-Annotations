---
subject: "Digital Electronics"
topic: 5
status: figures-pending
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[04-Electrical-Implementation-And-Logic-Families|← Previous]] | [[06-Arithmetic-Circuits-And-The-ALU|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 5. Combinational Circuit Design

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Combinational Circuit Design))
    Design and Analysis
      Top-Down Design Flow
      Gate-Level Analysis
      Code Converters
      Practical Dont-Cares
    Adders and Subtractors
      Half and Full Adders
      Ripple-Carry Adder
      Half and Full Subtractors
      2s Complement Adder-Subtractor
      Overflow Flag Logic
      BCD Adder
    Magnitude Comparators
      1-Bit Comparator
      n-Bit Comparator Equations
      Cascading Comparators
    Decoders and Encoders
      Binary Decoders and Trees
      Minterm Generation and Address Decoding
      BCD-to-7-Segment Decoder
      Standard and Priority Encoders
    Multiplexers and Demultiplexers
      MUX Structures and Trees
      Universal Function Generator
      DEMUX and Bus MUXes
    Error-Checking Circuits
      Parity Generator and Checker
      Hamming Encoder and Decoder
    Shifters
      Logical Arithmetic Rotate
      Barrel Shifter
      Funnel Shifter
    Timing and Modularity
      Delay and Critical Path
      Hierarchical and Bit-Slice Design
      Fixed-Priority Arbiters
      Combinational HDL and Tri-State Buses
```

## 5.1 Design and Analysis Procedure

A **combinational logic circuit** consists of interconnected logic gates whose outputs at any instant $t$ are a pure Boolean function of the **present inputs** at instant $t$ alone—containing no feedback loops and no memory elements.

### 5.1.1 Design flow

Synthesizing a combinational subsystem from an engineering specification follows a structured six-step methodology:

```mermaid
flowchart LR
    A["1. Problem Specification"] --> B["2. Assign Input and Output Signals"]
    B --> C["3. Derive Truth Table"]
    C --> D["4. Extract Minimized Equations"]
    D --> E["5. Map to Logic Diagram"]
    E --> F["6. Verify Function and Timing"]
```

1. **Specification:** Define the exact behavioral relationship, bit widths, active polarities, and invalid/unused input conditions.
2. **Interface Definition:** Assign symbolic names to all $n$ inputs and $m$ outputs.
3. **Truth Table Construction:** Tabulate all $2^n$ input combinations and determine the required output value (`0`, `1`, or `X` don't-care) for each output column.
4. **Boolean Minimization:** Simplify each output function using K-maps, Quine-McCluskey, or CAD synthesis, exploiting shared subexpressions across multiple outputs.
5. **Technology Implementation:** Draw the gate-level or MSI-block schematic obeying fan-in, fan-out, and polarity constraints.
6. **Verification:** Confirm logical equivalence against the truth table and verify that worst-case critical-path propagation delay satisfies timing budgets.

### 5.1.2 Analysis

**Combinational analysis** is the reverse process: determining the exact Boolean function and truth table of an existing gate-level schematic:

1. Label all primary inputs and verify the circuit is **acyclic** (contains no feedback loops).
2. Assign intermediate wire labels ($T_1, T_2, \dots$) to the outputs of gates driven directly by primary inputs (**Level 1**), and write their Boolean expressions.
3. Proceed level by level toward the primary outputs, substituting intermediate expressions until each primary output $F_k$ is expressed solely in terms of primary inputs.
4. Expand to canonical form or evaluate across all $2^n$ input rows to construct the complete truth table.

### 5.1.3 Code converters

A **code converter** is a multi-output combinational circuit that translates $n$-bit input words encoded in Code $A$ into $m$-bit output words encoded in Code $B$. Standard examples include **BCD-to-Excess-3**, **Binary-to-Gray** ($g_i = b_{i+1} \oplus b_i$), **Gray-to-Binary** ($b_i = \bigoplus_{k=i}^{n-1} g_k$), and **BCD-to-Binary** converters. When the input code uses fewer than $2^n$ combinations (such as 4-bit BCD using only $10$ of $16$ states), the remaining $2^n - 10$ states enter the truth table as don't-cares.

### 5.1.4 Don't-cares in practice

In practical MSI/ASIC design, don't-cares arise from two physical sources:

1. **Input-Space Constraints:** Input combinations guaranteed never to occur due to upstream encoding (e.g., `1010`–`1111` on a valid BCD bus, or mutually exclusive one-hot select lines).
2. **Output-Masking Conditions:** Input states during which downstream registers ignore the combinational output (e.g., ALU result bits when the opcode is `NOP` or `BRANCH`).

*Caution:* Assigning a don't-care to `1` fixes a deterministic hardware behavior; verify that fault-recovery or illegal-opcode states cannot cause unsafe outputs when an unused input pattern occurs due to a transient glitch.

---

## 5.2 Adders and Subtractors

Binary addition and subtraction form the arithmetic core of every processor datapath.

### 5.2.1 Half adder

A **Half Adder (HA)** adds two 1-bit binary operands $A$ and $B$ (with no carry input) to produce a 1-bit **Sum** ($S$) and a 1-bit **Carry-Out** ($C_{\text{out}}$):

$$S = A \oplus B = A\overline{B} + \overline{A}B$$

$$C_{\text{out}} = A \cdot B$$

| $A$ | $B$ | Carry-Out ($C_{\text{out}}$) | Sum ($S$) |
| :---: | :---: | :---: | :---: |
| $0$ | $0$ | $0$ | $0$ |
| $0$ | $1$ | $0$ | $1$ |
| $1$ | $0$ | $0$ | $1$ |
| $1$ | $1$ | $1$ | $0$ |

### 5.2.2 Full adder

A **Full Adder (FA)** adds three 1-bit inputs—two operand bits $A, B$ and an incoming carry $C_{\text{in}}$—to produce a 1-bit **Sum** ($S$) and a 1-bit **Carry-Out** ($C_{\text{out}}$):

$$S = A \oplus B \oplus C_{\text{in}}$$

$$C_{\text{out}} = AB + BC_{\text{in}} + AC_{\text{in}} = AB + C_{\text{in}}(A \oplus B)$$

The second expression for $C_{\text{out}}$ shows that a Full Adder can be constructed hierarchically from **two Half Adders and one OR gate**:

* First HA computes $P = A \oplus B$ (propagate) and $G = A \cdot B$ (generate).
* Second HA computes $S = P \oplus C_{\text{in}}$ and intermediate carry $P \cdot C_{\text{in}}$.
* Final OR gate combines carries: $C_{\text{out}} = G + P \cdot C_{\text{in}}$.

![Figure 5.1](./assets/Figure-5.1.png)
> *Figure 5.1: Gate-level schematics of a Half Adder (XOR + AND) and a Full Adder constructed hierarchically from two Half Adders and an OR gate.*

### 5.2.3 Ripple-carry adder (RCA)

An $n$-bit **Ripple-Carry Adder (RCA)** cascades $n$ Full Adders in series by connecting the carry-out $C_{i+1}$ of stage $i$ directly to the carry-in of stage $i+1$, with $C_0 = 0$:

* **Area:** Linear in bit width, requiring $n$ Full Adders ($\mathcal{O}(n)$ gates).
* **Worst-Case Propagation Delay:** A carry generated at bit $0$ must propagate sequentially through all $n$ stages to reach $C_n$ and $S_{n-1}$:

$$t_{\text{RCA}} = t_{\text{setup}}(P_0, G_0) + (n - 1) \, t_{\text{carry}} + t_{\text{sum}}$$

Because delay grows linearly ($\mathcal{O}(n)$) with word width, RCAs are compact for small widths ($n \le 8$) but become a speed bottleneck for $32$-bit or $64$-bit words (motivating Carry-Lookahead and Parallel-Prefix adders in Chapter 6).

### 5.2.4 Subtractors

* **Half Subtractor (HS):** Computes $A - B$ without an incoming borrow, yielding **Difference** ($D$) and **Borrow-Out** ($B_{\text{out}}$):

$$D = A \oplus B, \qquad B_{\text{out}} = \overline{A} \cdot B$$

* **Full Subtractor (FS):** Computes $A - B - B_{\text{in}}$ across three inputs:

$$D = A \oplus B \oplus B_{\text{in}}, \qquad B_{\text{out}} = \overline{A}B + \overline{A}B_{\text{in}} + B B_{\text{in}} = \overline{A}B + B_{\text{in}}(\overline{A \oplus B})$$

In modern hardware, standalone subtractors are rarely built because 2's complement subtraction reuses a standard binary adder.

### 5.2.5 Adder/subtractor

Using 2's complement arithmetic ($A - B = A + \overline{B} + 1$), a single $n$-bit Ripple-Carry Adder performs both addition and subtraction under the control of a mode signal $M$ (`M = 0` for $A + B$, `M = 1` for $A - B$):

1. Feed each bit $B_i$ through a 2-input XOR gate controlled by $M$: $B'_i = B_i \oplus M$.
   * When $M = 0$: $B'_i = B_i \oplus 0 = B_i$.
   * When $M = 1$: $B'_i = B_i \oplus 1 = \overline{B_i}$ (1's complement of $B$).
2. Connect $M$ directly to the LSB carry-in $C_0 = M$:
   * When $M = 0$: Output $= A + B + 0 = A + B$.
   * When $M = 1$: Output $= A + \overline{B} + 1 = A - B$.

![Figure 5.2](./assets/Figure-5.2.png)
> *Figure 5.2: Four-bit 2's complement Adder/Subtractor circuit using XOR gates on operand* $B$*, mode control* $M$ *wired to* $C_0$*, and an XOR gate between* $C_3$ *and* $C_4$ *generating the signed overflow flag* $V$*.*

### 5.2.6 Overflow flag

For an $n$-bit 2's complement Adder/Subtractor, the signed **Overflow flag** ($V$) is generated directly by XORing the carry-in and carry-out of the MSB Full Adder stage (proven in Section 1.5.6):

$$V = C_n \oplus C_{n-1}$$

For **unsigned** arithmetic:
* During addition ($M = 0$): Unsigned overflow occurs iff $C_n = 1$.
* During subtraction ($M = 1$): An unsigned borrow ($A < B$) occurs iff $C_n = 0$ (i.e., $\overline{C_n} = 1$).

### 5.2.7 BCD adder

A **BCD Adder** adds two 4-bit valid BCD digits $A, B \in [0, 9]$ plus a carry-in $C_{\text{in}} \in \{0, 1\}$, producing a 4-bit valid BCD sum digit $S \in [0, 9]$ and a decimal carry-out $C_{\text{out}} \in \{0, 1\}$.

1. **First Stage (4-Bit Binary Adder):** Computes the raw 5-bit binary sum $(K, Z_3, Z_2, Z_1, Z_0)_2 = A + B + C_{\text{in}} \in [0, 19]$.
2. **Correction Detection Logic:** If the raw sum $\le 9$, $(Z_3 Z_2 Z_1 Z_0)$ is already valid BCD and $C_{\text{out}} = 0$. If the raw sum $> 9$ (values $10$ through $19$), a decimal carry $C_{\text{out}} = 1$ must be generated and `0110` ($+6$) must be added to skip the six invalid states (`1010`–`1111`):

$$C_{\text{out}} = K + Z_3 Z_2 + Z_3 Z_1$$

3. **Second Stage (Correction Adder):** Adds `(0, C_out, C_out, 0)` (which equals `0110` when $C_{\text{out}} = 1$ and `0000` when $C_{\text{out}} = 0$) to $(Z_3 Z_2 Z_1 Z_0)$ using a second 4-bit binary adder to yield the final corrected BCD digit $(S_3 S_2 S_1 S_0)$.

![Figure 5.3](./assets/Figure-5.3.png)
> *Figure 5.3: Single-digit BCD Adder block diagram consisting of an initial 4-bit binary adder, decimal carry detection logic (*$C_{\text{out}} = K + Z_3 Z_2 + Z_3 Z_1$*), and a second 4-bit correction adder adding* $+6$*.*

---

## 5.3 Magnitude Comparators

A **magnitude comparator** compares two $n$-bit unsigned binary numbers $A = (A_{n-1}\dots A_0)_2$ and $B = (B_{n-1}\dots B_0)_2$ and asserts one of three mutually exclusive status outputs: $(A > B)$, $(A = B)$, or $(A < B)$.

### 5.3.1 1-bit comparator

For two single bits $A_i$ and $B_i$, define the bitwise equality signal $x_i$:

$$x_i = A_i \odot B_i = A_i B_i + \overline{A_i}\,\overline{B_i}$$

The three comparison outputs for a single bit position are:

$$(A_i = B_i) = x_i, \qquad (A_i > B_i) = A_i \overline{B_i}, \qquad (A_i < B_i) = \overline{A_i} B_i$$

### 5.3.2 n-bit comparator

Comparing $n$-bit numbers proceeds lexicographically from MSB ($n-1$) down to LSB ($0$). $A$ equals $B$ iff **all** bit pairs are equal; $A$ exceeds $B$ iff at the most significant bit position where $A$ and $B$ differ, $A_i = 1$ and $B_i = 0$:

$$(A = B) = \prod_{i=0}^{n-1} x_i = x_{n-1} x_{n-2} \cdots x_1 x_0$$

$$(A > B) = A_{n-1}\overline{B_{n-1}} + x_{n-1} A_{n-2}\overline{B_{n-2}} + \dots + \left(\prod_{k=1}^{n-1} x_k\right) A_0 \overline{B_0}$$

$$(A < B) = \overline{A_{n-1}}B_{n-1} + x_{n-1} \overline{A_{n-2}}B_{n-2} + \dots + \left(\prod_{k=1}^{n-1} x_k\right) \overline{A_0} B_0$$

*(Note: Once any two of the three outputs are computed, the third can alternatively be derived via NOR:* $(A < B) = \overline{(A > B) + (A = B)}$*.)*

### 5.3.3 Cascading (7485 style)

MSI comparators such as the **7485** (4-bit magnitude comparator) provide three cascading inputs—$I_{A>B}$, $I_{A=B}$, and $I_{A<B}$—that accept the comparison results from the next less-significant 4-bit slice:

* For the **least-significant** 4-bit stage, tie $I_{A=B} = 1$ and $I_{A>B} = I_{A<B} = 0$.
* Each higher-order stage evaluates its own 4-bit slice $(A_{\text{slice}}, B_{\text{slice}})$ and forwards the incoming cascading signals **only** when its own 4 bits are all equal ($x_3 x_2 x_1 x_0 = 1$):

$$O_{A>B} = (A_{\text{slice}} > B_{\text{slice}}) + (A_{\text{slice}} = B_{\text{slice}}) \cdot I_{A>B}$$

$$O_{A=B} = (A_{\text{slice}} = B_{\text{slice}}) \cdot I_{A=B}$$

$$O_{A<B} = (A_{\text{slice}} < B_{\text{slice}}) + (A_{\text{slice}} = B_{\text{slice}}) \cdot I_{A<B}$$

---


![Figure 5.7](./assets/Figure-5.7.png)
> *Figure 5.7: 4-bit magnitude comparator logic diagram generating $A > B$, $A = B$, and $A < B$ outputs.*

## 5.4 Decoders and Encoders

### 5.4.1 Binary decoders

An **$n$-to-$2^n$ binary decoder** accepts an $n$-bit binary address $(A_{n-1}\dots A_0)_2$ and asserts **strictly one** of its $2^n$ output lines ($Y_0$ through $Y_{2^n - 1}$) corresponding to the decimal index $i$ of the input word. Commercial decoders (such as the `74138` 3-to-8 decoder) include an **Enable** input ($EN$ or active-low $\overline{EN}$) and frequently provide **active-low outputs** ($\overline{Y_i}$) implemented directly with NAND gates:

$$Y_i = EN \cdot m_i \quad (\text{active-high}), \qquad \overline{Y_i} = \overline{EN \cdot m_i} \quad (\text{active-low})$$

### 5.4.2 Decoder trees

Larger decoders are built hierarchically from smaller decoders by routing upper address bits to the **Enable** pins of lower-stage decoders:

* **Building a 4-to-16 Decoder from Two 3-to-8 Decoders:** Connect the lower three bits $(A_2, A_1, A_0)$ in parallel to both `74138` decoders. Route the MSB $A_3$ directly to the active-low enable $\overline{E_1}$ of the first decoder (decoding outputs $Y_0\text{--}Y_7$ when $A_3 = 0$) and via an inverter (or directly to an active-high enable $E_3$) to the second decoder (decoding outputs $Y_8\text{--}Y_{15}$ when $A_3 = 1$).
* **Building a 4-to-16 Decoder from Five 2-to-4 Decoders:** One top-level 2-to-4 decoder decodes $(A_3, A_2)$ to drive the Enable pins of four leaf 2-to-4 decoders decoding $(A_1, A_0)$.

![Figure 5.4](./assets/Figure-5.4.png)
> *Figure 5.4: Hierarchical 4-to-16 binary decoder tree constructed using five 2-to-4 decoders with enable inputs.*

### 5.4.3 Decoder as minterm generator

Because an active-high $n$-to-$2^n$ decoder generates all $2^n$ minterms $m_0, m_1, \dots, m_{2^n - 1}$ simultaneously, **any** $n$-variable Boolean function $F = \sum m(i_1, i_2, \dots, i_k)$ can be implemented directly by connecting the corresponding decoder outputs to an external **OR** gate (or to a **NAND** gate if the decoder has active-low outputs $\overline{m_i}$, since $\overline{\overline{m_{i_1}} \cdot \overline{m_{i_2}} \cdots} = m_{i_1} + m_{i_2} + \dots$).

### 5.4.4 Address decoding

In microprocessor and memory systems (Chapter 10), binary decoders partition a processor's linear address space among multiple memory and peripheral chips. Upper address lines ($A_{31}\dots A_k$) feed an address decoder whose outputs connect to the **Chip Select** ($\overline{\text{CS}}$) pins of individual RAM, ROM, and I/O devices, guaranteeing that at most one device drives the shared data bus during any bus cycle.

### 5.4.5 BCD-to-7-segment

A **BCD-to-7-segment decoder** (such as the `7447` active-low or `7448` active-high) translates a 4-bit BCD digit $(D_3 D_2 D_1 D_0)$ into seven segment drive signals $(a, b, c, d, e, f, g)$ illuminating a 7-segment LED display:

* **Common-Anode Display:** All LED anodes tie to $+V_{CC}$; segments illuminate when driven LOW (`0`, active-low decoder).
* **Common-Cathode Display:** All LED cathodes tie to $\text{GND}$; segments illuminate when driven HIGH (`1`, active-high decoder).
* Because input codes `1010`–`1111` are invalid BCD digits, their seven output rows are treated as don't-cares during K-map minimization (or decoded to blank the display).

### 5.4.6 Encoders

A **$2^n$-to-$n$ binary encoder** performs the inverse operation of a decoder: given $2^n$ mutually exclusive (one-hot) input lines $D_0, \dots, D_{2^n - 1}$, it outputs the $n$-bit binary index of the single active input line. For an 8-to-3 encoder:

$$Y_2 = D_4 + D_5 + D_6 + D_7, \qquad Y_1 = D_2 + D_3 + D_6 + D_7, \qquad Y_0 = D_1 + D_3 + D_5 + D_7$$

*Limitation:* A simple encoder fails if **zero** inputs are active (producing `000`, indistinguishable from $D_0 = 1$) or if **two or more** inputs are active simultaneously.

### 5.4.7 Priority encoders (74148)

A **priority encoder** resolves simultaneous active inputs by assigning a strict priority ordering (typically highest index $D_{2^n - 1}$ has highest priority) and adds a **Valid (`V` / `GS`)** status flag indicating whether *any* input is currently asserted:

| $D_3$ | $D_2$ | $D_1$ | $D_0$ | $Y_1$ | $Y_0$ | Valid ($V$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $0$ | $0$ | $0$ | $0$ | `X` | `X` | $0$ |
| $0$ | $0$ | $0$ | $1$ | $0$ | $0$ | $1$ |
| $0$ | $0$ | $1$ | `X` | $0$ | $1$ | $1$ |
| $0$ | $1$ | `X` | `X` | $1$ | $0$ | $1$ |
| $1$ | `X` | `X` | `X` | $1$ | $1$ | $1$ |

For a 4-to-2 priority encoder (highest priority on $D_3$):

$$Y_1 = D_3 + D_2, \qquad Y_0 = D_3 + \overline{D_2} D_1, \qquad V = D_3 + D_2 + D_1 + D_0$$

The commercial **74148** (8-to-3 priority encoder) provides active-low inputs/outputs along with **Enable Input (`EI`)**, **Enable Output (`EO`)**, and **Group Signal (`GS`)** pins to cascade multiple chips into 16-to-4 or 64-to-6 interrupt controllers.

---

## 5.5 Multiplexers and Demultiplexers

### 5.5.1 MUX

A **$2^n$-to-1 Multiplexer (MUX)** is a digital data selector that routes one of $2^n$ data inputs ($I_0, I_1, \dots, I_{2^n - 1}$) onto a single output line $Y$ according to the binary value of $n$ **select lines** $(S_{n-1}\dots S_0)$:

$$Y = \sum_{i=0}^{2^n - 1} m_i(S_{n-1}, \dots, S_0) \cdot I_i$$

For a 4-to-1 MUX:

$$Y = \overline{S_1}\,\overline{S_0} I_0 + \overline{S_1} S_0 I_1 + S_1 \overline{S_0} I_2 + S_1 S_0 I_3$$

### 5.5.2 Building large MUXes

A $2^n$-to-1 MUX can be constructed hierarchically from smaller $2^k$-to-1 MUXes in a tree structure:
* **Building an 8-to-1 MUX from Two 4-to-1 MUXes and One 2-to-1 MUX:** Connect $(S_1, S_0)$ to the select pins of both 4-to-1 MUXes (handling $I_0\text{--}I_3$ and $I_4\text{--}I_7$, respectively), and connect their two outputs to a final 2-to-1 MUX controlled by MSB $S_2$.

![Figure 5.5](./assets/Figure-5.5.png)
> *Figure 5.5: Construction of an 8-to-1 multiplexer using two 4-to-1 multiplexers and one 2-to-1 multiplexer, alongside a 4-to-1 MUX configured as a universal 3-variable Boolean function generator.*

### 5.5.3 Function generator

By **Shannon's Expansion Theorem** (Section 2.3.3), a multiplexer is a universal combinational logic block:

1. **Direct Lookup ($2^n$-to-1 MUX for $n$ variables):** Connect the $n$ variables $(x_{n-1}\dots x_0)$ to the select lines and tie each data input $I_i$ permanently to constant `0` or `1` matching row $i$ of the truth table.
2. **Compressed Implementation ($2^{n-1}$-to-1 MUX for $n$ variables):** Connect $n - 1$ variables $(x_{n-1}\dots x_1)$ to the select lines. Partition the truth table into pairs of adjacent rows $(2i, 2i+1)$ where $x_0 \in \{0, 1\}$, and drive each data input $I_i$ with one of the four single-variable functions $\{0, \; 1, \; x_0, \; \overline{x_0}\}$. This halves MUX size with zero extra gates.

### 5.5.4 DEMUX

A **1-to-$2^n$ Demultiplexer (DEMUX)** performs the inverse routing operation: it accepts a single data input $D$ and routes it onto **one** of $2^n$ output lines ($Y_0, \dots, Y_{2^n - 1}$) selected by $(S_{n-1}\dots S_0)$, while holding all unselected outputs at `0`:

$$Y_i = D \cdot m_i(S_{n-1}, \dots, S_0)$$

Comparing this equation with Section 5.4.1 reveals that a **1-to-$2^n$ DEMUX is hardware-identical to an $n$-to-$2^n$ Binary Decoder** when the decoder's `Enable` input is used as the `Data` input $D$.

### 5.5.5 Bus MUXes

To select between two or more $w$-bit multi-bit data buses (e.g., selecting between two 32-bit ALU operands), $w$ identical 2-to-1 MUXes are instantiated in parallel sharing a common select signal `SEL` (such as the quad 2-to-1 MUX `74157`).

---

## 5.6 Parity and Error-Checking Circuits

### 5.6.1 Parity generator/checker

An $n$-bit **Even Parity Generator** computes $P_{\text{even}} = D_{n-1} \oplus D_{n-2} \oplus \dots \oplus D_0$ using a balanced binary tree of $n - 1$ two-input XOR gates with logarithmic delay $\lceil \log_2 n \rceil \, t_{\text{XOR}}$.

At the receiver, the exact same XOR tree—now spanning all $n + 1$ received bits $(D_{n-1}\dots D_0, P_{\text{even}})$—serves as an **Even Parity Checker**:

$$E = D_{n-1} \oplus \dots \oplus D_0 \oplus P_{\text{even}}$$

$E = 0$ indicates no odd-bit error; $E = 1$ flags an error (used in MSI chips like the `74180` 9-bit parity generator/checker).

### 5.6.2 Hamming encoder/decoder

For a Hamming $(7, 4)$ SEC code protecting 4 data bits $(d_1, d_2, d_3, d_4)$ at bit positions $(3, 5, 6, 7)$ with 3 parity bits $(p_1, p_2, p_4)$ at positions $(1, 2, 4)$:

* **Encoder Combinational Logic:** Three 3-input XOR gates generate the parity bits:

$$p_1 = d_1 \oplus d_2 \oplus d_4, \qquad p_2 = d_1 \oplus d_3 \oplus d_4, \qquad p_4 = d_2 \oplus d_3 \oplus d_4$$

* **Decoder / Corrector Combinational Logic:**
  1. Three 4-input XOR gates compute the 3-bit **syndrome** $(s_4 s_2 s_1)_2$:

$$s_1 = p_1 \oplus d_1 \oplus d_2 \oplus d_4, \qquad s_2 = p_2 \oplus d_1 \oplus d_3 \oplus d_4, \qquad s_4 = p_4 \oplus d_2 \oplus d_3 \oplus d_4$$

  2. A **3-to-8 binary decoder** decodes $(s_4 s_2 s_1)$ into one-hot error-mask bits $E_1, \dots, E_7$ (where $E_0$ denotes no error).
  3. Four 2-input **XOR corrector gates** invert the corrupted data bit if its error mask is asserted: $d'_{k} = d_k \oplus E_{\text{pos}(k)}$.

---


![Figure 5.8](./assets/Figure-5.8.png)
> *Figure 5.8: Even/odd parity generator and checker circuit constructed from a cascaded XOR gate tree.*

## 5.7 Shifters

Shifters reposition bits within an $n$-bit word by $k$ bit positions in a single clock cycle, supporting multiplication/division by $2^k$, bit-field extraction, and floating-point mantissa alignment.

### 5.7.1 Shift types

For an $n$-bit operand $A = (a_{n-1} a_{n-2} \dots a_1 a_0)$ shifted by $k$ positions ($0 \le k < n$):

| Shift Operation | Direction | Vacated Bit Positions Filled With | Discarded Bits | Arithmetic Meaning |
| :--- | :--- | :--- | :--- | :--- |
| **Logical Shift Left (`SLL`)** | Left ($\leftarrow$) | `0`s on the right (LSB) | $k$ MSBs | Unsigned multiply by $2^k$ |
| **Logical Shift Right (`SRL`)** | Right ($\rightarrow$) | `0`s on the left (MSB) | $k$ LSBs | Unsigned divide by $2^k$ |
| **Arithmetic Shift Left (`SLA`)** | Left ($\leftarrow$) | `0`s on the right (LSB) | $k$ MSBs | Signed multiply by $2^k$ (overflow if sign bit changes) |
| **Arithmetic Shift Right (`SRA`)** | Right ($\rightarrow$) | Replicated sign bit $a_{n-1}$ on the left | $k$ LSBs | Signed 2's complement floor divide by $2^k$ ($\lfloor A / 2^k \rfloor$) |
| **Rotate Left (`ROL`)** | Left ($\leftarrow$) | Wrapped-around $k$ MSBs on the right | None (cyclic) | Circular bit permutation |
| **Rotate Right (`ROR`)** | Right ($\rightarrow$) | Wrapped-around $k$ LSBs on the left | None (cyclic) | Circular bit permutation |

### 5.7.2 Barrel shifter

A **barrel shifter** is a pure combinational circuit that shifts or rotates an $n$-bit word by any programmable shift amount $k \in \{0, 1, \dots, n - 1\}$ in **constant $\mathcal{O}(\log_2 n)$ gate delay** rather than $k$ sequential clock cycles:

* **Logarithmic MUX Cascade:** Built from $\log_2 n$ stages of $n$ parallel 2-to-1 multiplexers. Stage $m$ ($m = 0, 1, \dots, \log_2 n - 1$) is controlled by shift-amount bit $k_m$ and either passes the word unchanged ($k_m = 0$) or shifts it by $2^m$ bit positions ($k_m = 1$).
* For $n = 32$ bits, only $5$ stages of 2-to-1 MUXes are required to perform any shift from $0$ to $31$ bits.

![Figure 5.6](./assets/Figure-5.6.png)
> *Figure 5.6: Four-bit logarithmic barrel shifter built from two stages of 2-to-1 multiplexers controlled by shift-amount bits* $k_0$ *(shift by 1) and* $k_1$ *(shift by 2).*

### 5.7.3 Funnel shifter

A **funnel shifter** unifies all six shift and rotate operations (left/right, logical/arithmetic/rotate) into a single regular hardware array:

1. Constructs a $(2n - 1)$-bit (or $2n$-bit) concatenated vector $Z = \{X_{\text{upper}}, X_{\text{lower}}\}$ according to the operation mode (e.g., $\{A, A\}$ for rotation, $\{A, 0\}$ for left shift, $\{0, A\}$ for logical right shift, $\{\text{sign-ext}, A\}$ for arithmetic right shift).
2. Extracts an $n$-bit contiguous window from $Z$ starting at offset $s$ using a single array of $n$ $n$-to-1 multiplexers (or logarithmic 2-to-1 MUX tree).

---

## 5.8 Timing of Combinational Blocks

### 5.8.1 Delay definitions

To bound both earliest and latest signal arrival times across a combinational logic block, static timing analysis defines two distinct delay parameters:

1. **Propagation Delay (**$t_{pd}$**):** The **maximum (worst-case)** time from any input transition until **all** outputs settle to their final valid steady-state values. Governs the maximum clock frequency ($T_{\text{clk}} \ge t_{pd} + \dots$).
2. **Contamination Delay (**$t_{cd}$**):** The **minimum (best-case)** time from any input transition until **any** output first begins to change (becoming invalid/contaminated). Governs the hold-time constraint ($t_{cd}$ prevents new data from racing through and corrupting the previous cycle's flip-flop capture).

Always: $t_{cd} \le t_{pd}$.

### 5.8.2 Critical path

A combinational network is modeled as a weighted Directed Acyclic Graph (DAG) of gates:

* **Critical Path:** The topological path from any primary input to any primary output having the **maximum cumulative propagation delay**:

$$
t_{pd,\text{circuit}} = \max_{\text{all paths } P} \left(\sum_{g \in P} t_{pd, g}\right)
$$

* **Shortest (Fast) Path:** The path having the **minimum cumulative contamination delay**, determining $t_{cd,\text{circuit}} = \min_P \sum_{g \in P} t_{cd, g}$.

### 5.8.3 Reducing delay

When a combinational circuit violates its $t_{pd}$ timing budget, four structural optimizations reduce critical-path latency:

1. **Tree Restructuring (Associative Balancing):** Convert linear chains of associative gates (e.g., an 8-input parity chain of depth $7$) into balanced binary trees of depth $\lceil \log_2 8 \rceil = 3$.
2. **Speculative / Parallel Prefix Computation:** Precompute both possible outcomes in parallel and select via a fast final MUX (e.g., Carry-Select Adders and Shannon cofactoring) rather than waiting for slow control signals.
3. **Gate Sizing & Buffer Insertion:** Upsize transistors along the critical path to lower $R_{\text{on}}$ and insert buffers to isolate high-fan-out branches from the critical path.
4. **Logic Restructuring / Retiming:** Collapse multi-level critical cones into flatter two-level or AOI/OAI cells, or relocate pipeline registers across combinational boundaries (Chapter 9).

---


![Figure 5.9](./assets/Figure-5.9.png)
> *Figure 5.9: Static-1 and static-0 combinational logic hazards (glitches) caused by unequal path delays and elimination via redundant consensus prime implicants.*

## 5.9 Hierarchical and Modular Design

### 5.9.1 Hierarchical design and reuse

Large digital systems (millions of gates) are decomposed recursively into well-defined, reusable modules (`half_adder` $\to$ `full_adder` $\to$ `rca_4bit` $\to$ `alu_32bit`). Each module is verified once against its interface specification and instantiated multiple times, eliminating repetitive schematic work and isolating bugs.

### 5.9.2 Bit-slice design

**Bit-slice design** partitions an $n$-bit datapath operation into $n$ identical 1-bit (or 4-bit) modular slices arranged side by side, with local horizontal carry/status wires connecting adjacent slices (e.g., ripple-carry adders, cascading magnitude comparators, and classic `74181` 4-bit ALU slices). Bit-slice regularity simplifies VLSI physical layout and scales seamlessly to arbitrary word widths.

### 5.9.3 Fixed-priority arbiters

When $n$ requesters $(R_0, R_1, \dots, R_{n-1})$ compete simultaneously for a single shared resource (such as a memory bus or DMA channel), a **fixed-priority arbiter** grants access to at most one requester ($G_0, G_1, \dots, G_{n-1}$, one-hot) according to a fixed priority order (e.g., $R_0$ highest, $R_{n-1}$ lowest):

$$
G_0 = R_0
$$

$$
G_1 = \overline{R_0} \cdot R_1
$$

$$
G_i = \left(\prod_{j=0}^{i-1} \overline{R_j}\right) \cdot R_i = P_i \cdot R_i
$$

where the cascading "no higher request" signal propagates via $P_0 = 1$ and $P_{i+1} = P_i \cdot \overline{R_i}$.

### 5.9.4 Combinational logic in HDL (dataflow, behavioral)

In Verilog / SystemVerilog, combinational hardware is described cleanly at two abstraction levels above gate primitives:

```verilog
// 1. Dataflow modeling (continuous assignment)
assign sum  = a ^ b ^ cin;
assign cout = (a & b) | (cin & (a ^ b));

// 2. Behavioral modeling (always_comb guarantees pure combinational logic)
always_comb begin
    y = 4'b0000;          // Default assignment prevents unintended latches
    if (en)
        y[sel] = 1'b1;    // 2-to-4 decoder behavior
end
```

### 5.9.5 Tri-state and bus-oriented design

Multiple peripheral and memory modules commonly share a bidirectional multi-bit data bus (`DATA[n-1:0]`). Each module drives the bus through an $n$-bit **tri-state buffer bank** gated by a mutually exclusive output-enable signal (`OE_k`) generated by a central address decoder or bus arbiter:

$$\text{BUS} = \begin{cases} \text{SRC}_k, & \text{when } \text{OE}_k = 1 \text{ (all other } \text{OE}_j = 0\text{)} \\ \text{Weak Pull-Up / Keeper}, & \text{when all } \text{OE}_j = 0 \end{cases}$$

*(Note: While tri-state buses are standard on external PCB interconnects and I/O pads, modern on-chip ASIC and FPGA interiors replace internal tri-state buses with **multiplexer trees** to eliminate bus contention risks, floating nodes, and scan-testing complications.)*

---

[[INDEX|← Syllabus]] | [[04-Electrical-Implementation-And-Logic-Families|← Previous]] | [[06-Arithmetic-Circuits-And-The-ALU|Next →]] | [[CHEATSHEET|Cheat Sheet]]
