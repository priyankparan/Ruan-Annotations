---
subject: "Digital Electronics"
topic: 1
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | ← Start | [[02-Boolean-Algebra-And-Logic-Gates|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 1. Number Systems and Codes

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Number Systems and Codes))
    Digital vs Analog
      Signals and Noise Margin
      Logic Levels
      Digital System Block View
      Why Binary
      Abstraction Hierarchy
      Binary Storage Units
    Positional Number Systems
      General Radix-r Form
      Common Bases
      Powers of Two
      Radix Fractions
    Base Conversion
      Decimal to Binary Integer
      Decimal to Binary Fraction
      Binary Octal Hex Grouping
      Arbitrary Base Conversion
      Non-Terminating Fractions
    Binary Arithmetic
      Addition and Subtraction
      Multiplication and Division
      Overflow vs Carry
    Signed Representations
      Sign-Magnitude
      1s and 2s Complement
      General Radix Complements
      Overflow Rule and Sign Extension
      Excess-K Representation
      9s and 10s Complements
      Self-Complementing Codes
    Binary Codes
      BCD 8421 and Weighted Codes
      Gray Code
      Character Codes
      Parity and Hamming Codes
      Hamming Distance
      CRC and Checksums
      State Encodings
    Fixed and Floating Point
      Fixed-Point Representation
      IEEE 754 Layout and Formula
      Special Values
      Fixed-Point Arithmetic
      Fixed to Floating Conversion
```

## 1.1 Digital vs. Analog

Physical quantities in nature—such as temperature, pressure, acoustic waves, and continuous electrical voltages—vary smoothly over an unbroken continuum of values and time. Engineering systems process information by representing these physical quantities either in **analog** form or in **digital** form.

### 1.1.1 Signals and noise margin

An **analog signal** $x(t)$ is continuous in both time and amplitude: for every instant $t \in \mathbb{R}$, $x(t)$ can take any real value within a continuous interval $[V_{\min}, V_{\max}]$. Because every infinitesimal voltage perturbation alters the represented value, analog circuits are directly susceptible to thermal noise, power-supply ripple, component tolerances, and crosstalk.

A **digital signal** represents information using a finite, discrete set of symbols (most commonly two binary symbols, `0` and `1`). Rather than mapping each symbol to an exact voltage point, a digital circuit assigns a wide **band of voltages** to each logic symbol and leaves a forbidden transition zone between them.

![Figure 1.1](./assets/Figure-1.1.png)
> *Figure 1.1: Comparison of continuous analog waveform versus discrete-level digital waveform, alongside voltage transfer bands showing $V_{OH}$, $V_{IH}$, $V_{IL}$, $V_{OL}$, the forbidden transition region, and high/low noise margins ($NM_H$ and $NM_L$).*

To guarantee reliable communication between a driving logic gate (output) and a receiving logic gate (input) in the presence of electrical noise, four threshold voltages are specified for a logic family:

* $V_{OH}$: Minimum guaranteed output voltage when the driver outputs a logic `1`.
* $V_{OL}$: Maximum guaranteed output voltage when the driver outputs a logic `0`.
* $V_{IH}$: Minimum input voltage guaranteed to be recognized by the receiver as a logic `1`.
* $V_{IL}$: Maximum input voltage guaranteed to be recognized by the receiver as a logic `0`.

For valid noise immunity, the thresholds must satisfy the strict ordering:

$$V_{OL} < V_{IL} < V_{IH} < V_{OH}$$

The **Noise Margin** quantifies the maximum external noise voltage $V_{\text{noise}}$ that can be superimposed on a signal wire without causing the receiver to misinterpret the logic state:

$$NM_H = V_{OH} - V_{IH} \quad (\text{High-state noise margin})$$

$$NM_L = V_{IL} - V_{OL} \quad (\text{Low-state noise margin})$$

The region $[V_{IL}, V_{IH}]$ is the **forbidden (undefined) region**. A digital signal must transition through this band rapidly and must never settle inside it during steady-state operation. Because each logic gate restores an attenuated or noisy valid input back to a clean voltage near $V_{DD}$ or $0\text{ V}$, digital systems exhibit **signal restoration**, preventing noise accumulation across cascaded stages.

### 1.1.2 Logic levels

A **logic level** maps physical electrical states (voltage, current, charge, or optical intensity) onto abstract binary truth values (`HIGH`/`LOW` or `1`/`0`). Two conventions exist:

1. **Positive Logic Convention:** The more positive voltage band ($[V_{IH}, V_{OH}]$) represents logic `1` (`TRUE`), and the lower voltage band ($[V_{OL}, V_{IL}]$) represents logic `0` (`FALSE`).
2. **Negative Logic Convention:** The more positive voltage band represents logic `0`, and the lower voltage band represents logic `1`.

| Logic Convention | High Voltage Band ($V_H$) | Low Voltage Band ($V_L$) | Typical Usage |
| :--- | :--- | :--- | :--- |
| **Positive Logic** | Logic `1` (`TRUE`) | Logic `0` (`FALSE`) | Standard default in digital design |
| **Negative Logic** | Logic `0` (`FALSE`) | Logic `1` (`TRUE`) | Active-low control signals (e.g., $\overline{\text{RESET}}$, $\overline{\text{CS}}$) |

Unless explicitly stated otherwise, positive logic is assumed throughout digital electronics.

### 1.1.3 Block view of a digital system

A complete digital processing system typically interfaces with an analog physical environment through transducers and data converters.

![Figure 1.2](./assets/Figure-1.2.png)
> *Figure 1.2: End-to-end block diagram of a mixed-signal/digital processing system showing physical sensor input, anti-aliasing filter, Sample-and-Hold, ADC, Digital Processing Core (Datapath + Control Unit + Memory), DAC, reconstruction filter, and actuator.*

```mermaid
flowchart LR
    A["Physical Sensor"] --> B["Signal Conditioning and ADC"]
    B --> C["Digital Processing Core"]
    C --> D["DAC and Reconstruction Filter"]
    D --> E["Physical Actuator"]
    F["Clock and Reset Generator"] --> C
    G["Memory Subsystem"] <--> C
```

1. **Input Transducer & Conditioning:** Converts a physical variable into an electrical voltage and band-limits it via an anti-aliasing low-pass filter.
2. **Analog-to-Digital Converter (ADC):** Performs sampling in time and quantization in amplitude to produce a stream of $n$-bit binary words.
3. **Digital Processing Core:** Executes arithmetic, logical, and control algorithms using combinational logic, sequential registers, and memory units governed by a periodic system clock.
4. **Digital-to-Analog Converter (DAC) & Reconstruction:** Converts processed binary words back into a continuous-time electrical signal to drive an actuator.

### 1.1.4 Why binary

While positional arithmetic can theoretically be implemented in any radix $r \ge 2$ (such as ternary $r=3$ or decimal $r=10$), modern electronic hardware overwhelmingly uses **radix-2 (binary)** for fundamental physical and mathematical reasons:

* **Maximum Noise Margin:** Partitioning a fixed supply voltage $V_{DD}$ into only two bands maximizes $NM_H$ and $NM_L$. An $r$-valued logic system divides $V_{DD}$ into $r$ bands and $r-1$ forbidden thresholds, shrinking noise margins by roughly a factor of $(r-1)$.
* **Natural Device Physics:** Transistors (MOSFETs and BJTs) operate most reliably and efficiently in two extreme states: **cutoff** (open switch, zero static current) and **saturation/triode** (closed switch, minimal voltage drop). Operating in intermediate linear states dissipates continuous static power.
* **Algebraic Simplicity:** Two-valued switching algebra (Boolean algebra) reduces addition and multiplication tables to four entries each, simplifying gate topologies and verification.

### 1.1.5 Levels of abstraction in computing systems

Modern digital systems contain billions of transistors and cannot be designed by reasoning about device physics alone. Complexity is managed through a strict hierarchy of **abstraction layers**, where each layer hides the implementation details of the layer below it:

```mermaid
flowchart TD
    L7["Application Software and Algorithms"]
    L6["Operating System and Compilers"]
    L5["Instruction Set Architecture ISA"]
    L4["Microarchitecture and Register Transfer Level RTL"]
    L3["Logic Gates and Sequential Elements"]
    L2["Transistor Circuits CMOS Switches"]
    L1["Semiconductor Device Physics"]
    L7 --> L6 --> L5 --> L4 --> L3 --> L2 --> L1
```

* **Physics / Device Layer:** Carrier transport, $p$-$n$ junctions, and MOSFET channel inversion.
* **Circuit Layer:** Analog behavior of transistors arranged as switches (inverters, NAND/NOR gates, transmission gates).
* **Gate / Logic Layer:** Boolean functions, truth tables, combinational blocks, and flip-flops abstracted from continuous voltages.
* **Register-Transfer Level (RTL) / Microarchitecture:** Registers, ALUs, multiplexers, and finite state machines moving multi-bit words per clock cycle.
* **Instruction Set Architecture (ISA):** The hardware-software contract defining machine instructions, registers, and memory addressing.
* **System Software & Application Layer:** Operating systems, compilers, and high-level user programs.

### 1.1.6 Binary storage: bit, nibble, byte, word

Digital hardware organizes binary digits into standardized hierarchical groupings:

| Storage Unit | Size in Bits | Number of Distinct States ($2^n$) | Unsigned Integer Range ($0$ to $2^n - 1$) |
| :--- | :--- | :--- | :--- |
| **Bit** (`b`) | $1$ | $2^1 = 2$ | $0$ to $1$ |
| **Nibble** | $4$ | $2^4 = 16$ | $0$ to $15$ |
| **Byte** (`B`) | $8$ | $2^8 = 256$ | $0$ to $255$ |
| **Half-word** | $16$ | $2^{16} = 65{,}536$ | $0$ to $65{,}535$ |
| **Word** (32-bit arch.) | $32$ | $2^{32} \approx 4.29 \times 10^9$ | $0$ to $4{,}294{,}967{,}295$ |
| **Double-word** | $64$ | $2^{64} \approx 1.84 \times 10^{19}$ | $0$ to $2^{64}-1$ |

* **Least Significant Bit (LSB):** The rightmost bit in standard positional notation, carrying weight $2^0 = 1$.
* **Most Significant Bit (MSB):** The leftmost bit in an $n$-bit vector, carrying weight $2^{n-1}$ (or indicating the sign in signed representations).
* **Word Size:** Architecture-dependent native register width (commonly $8$, $16$, $32$, or $64$ bits) processed in a single ALU operation.

---

## 1.2 Positional Number Systems

A **positional (weighted) number system** assigns a value to a string of symbols based not only on the value of each symbol (digit), but also on its position relative to a separating **radix point**.

### 1.2.1 General radix-r form

Let $r \in \mathbb{Z}$ with $r \ge 2$ denote the **radix** (or **base**) of the number system. A positional number system requires an alphabet of exactly $r$ distinct digit symbols:

$$\Sigma_r = \{0, 1, 2, \dots, r - 1\}$$

A general number $N_r$ having $n$ integer digits and $m$ fractional digits is written as:

$$N_r = (d_{n-1} d_{n-2} \dots d_1 d_0 \, . \, d_{-1} d_{-2} \dots d_{-m})_r$$

where each digit satisfies $d_i \in \{0, 1, \dots, r-1\}$. The decimal (polynomial) value of $N_r$ is defined by the power series:

$$V(N_r) = \sum_{i = -m}^{n - 1} d_i \, r^i = d_{n-1}r^{n-1} + \dots + d_1 r^1 + d_0 r^0 + d_{-1}r^{-1} + \dots + d_{-m}r^{-m}$$

* **Radix Point:** Separates non-negative powers of $r$ ($i \ge 0$, integer part) from negative powers of $r$ ($i < 0$, fractional part).
* **Most Significant Digit (MSD):** $d_{n-1}$ (leftmost non-zero digit).
* **Least Significant Digit (LSD):** $d_{-m}$ (rightmost digit).

### 1.2.2 Common bases

Four bases dominate digital engineering and computer architecture:

| Number System | Radix ($r$) | Valid Digit Set ($\Sigma_r$) | Radix Point Name | Primary Role in Digital Systems |
| :--- | :--- | :--- | :--- | :--- |
| **Binary** | $2$ | $\{0, 1\}$ | Binary point | Native hardware representation |
| **Octal** | $8$ | $\{0, 1, 2, 3, 4, 5, 6, 7\}$ | Octal point | Compact grouping of 3 bits |
| **Decimal** | $10$ | $\{0, 1, 2, 3, 4, 5, 6, 7, 8, 9\}$ | Decimal point | Human interface, financial/BCD logic |
| **Hexadecimal** | $16$ | $\{0\text{--}9, \text{A}, \text{B}, \text{C}, \text{D}, \text{E}, \text{F}\}$ | Hexadecimal point | Compact grouping of 4 bits (addresses, opcodes) |

In hexadecimal ($r = 16$), the letters $\text{A}$ through $\text{F}$ represent decimal values $10$ through $15$, respectively.

### 1.2.3 Powers of two

Because binary memory capacities, address spaces, and data widths scale exponentially with bit count $n$, powers of $2$ govern digital system sizing. For large powers, binary prefixes standardized by the IEC distinguish exact powers of $2$ from decimal SI prefixes ($10^3$):

| $n$ | $2^n$ (Exact Value) | IEC Binary Prefix | Decimal Approximation |
| :--- | :--- | :--- | :--- |
| $0$ | $1$ | — | $1$ |
| $4$ | $16$ | — | $16$ |
| $8$ | $256$ | — | $256$ |
| $10$ | $1{,}024$ | $1\text{ Ki}$ (kibi) | $\approx 10^3$ ($1\text{ k}$) |
| $16$ | $65{,}536$ | $64\text{ Ki}$ | $\approx 6.55 \times 10^4$ |
| $20$ | $1{,}048{,}576$ | $1\text{ Mi}$ (mebi) | $\approx 10^6$ ($1\text{ M}$) |
| $30$ | $1{,}073{,}741{,}824$ | $1\text{ Gi}$ (gibi) | $\approx 10^9$ ($1\text{ G}$) |
| $32$ | $4{,}294{,}967{,}296$ | $4\text{ Gi}$ | $\approx 4.29 \times 10^9$ |
| $40$ | $1{,}099{,}511{,}627{,}776$ | $1\text{ Ti}$ (tebi) | $\approx 10^{12}$ ($1\text{ T}$) |

### 1.2.4 Fractions in other bases

A pure radix fraction $F_r = (0.d_{-1}d_{-2}\dots d_{-m})_r$ has the exact rational value:

$$F = \sum_{i=1}^{m} d_{-i} r^{-i} = \frac{d_{-1}}{r} + \frac{d_{-2}}{r^2} + \dots + \frac{d_{-m}}{r^m}$$

For an $m$-bit pure binary fraction ($r = 2$), the smallest non-zero step size (resolution) is $2^{-m}$, and the maximum representable value is:

$$F_{\max} = \sum_{i=1}^{m} 2^{-i} = 1 - 2^{-m}$$

---


![Figure 1.8](./assets/Figure-1.8.png)
> *Figure 1.8: Positional radix-weight expansion ($d_n r^n + \\dots + d_0 r^0 + d_{-1} r^{-1}$) and repeated-division / repeated-multiplication base conversion diagram.*

## 1.3 Base Conversion

Converting a number between base $r_1$ and base $r_2$ preserves its underlying numerical value while rewriting its polynomial expansion in powers of the target radix.

### 1.3.1 Decimal to binary (integer)

To convert a positive decimal integer $I_{10}$ into its $n$-bit binary representation $(b_{n-1}b_{n-2}\dots b_1 b_0)_2$, express $I_{10}$ in polynomial form and factor out $2$ repeatedly:

$$I_{10} = b_{n-1}2^{n-1} + \dots + b_1 2^1 + b_0 = 2\left(b_{n-1}2^{n-2} + \dots + b_1\right) + b_0$$

Dividing $I_{10}$ by $2$ yields an integer quotient $Q_0 = b_{n-1}2^{n-2} + \dots + b_1$ and remainder $R_0 = b_0 \in \{0, 1\}$. Repeating this Euclidean division on each successive quotient extracts the bits from **LSB to MSB**:

$$Q_k = 2 Q_{k+1} + b_k, \quad b_k = Q_k \bmod 2, \quad Q_{k+1} = \left\lfloor \frac{Q_k}{2} \right\rfloor$$

The algorithm terminates when $Q_{n} = 0$. Reading the remainders in reverse order of generation ($b_{n-1} \dots b_1 b_0$) yields the exact binary integer.

### 1.3.2 Decimal to binary (fraction)

To convert a decimal fraction $F_{10} \in (0, 1)$ into binary $(0.b_{-1}b_{-2}b_{-3}\dots)_2$, write its series expansion and multiply by $2$:

$$F_{10} = b_{-1}2^{-1} + b_{-2}2^{-2} + b_{-3}2^{-3} + \dots$$

$$2 F_{10} = b_{-1} + \left(b_{-2}2^{-1} + b_{-3}2^{-2} + \dots\right)$$

Because the parenthesized sum is strictly less than $1$, the integer part of $2F_{10}$ equals $b_{-1}$, and the remaining fractional part is $F^{(1)} = 2F_{10} - b_{-1}$. Iterating this **successive multiplication by $2$** extracts fractional bits from **MSB to LSB**:

$$b_{-k} = \left\lfloor 2 F^{(k-1)} \right\rfloor, \quad F^{(k)} = 2 F^{(k-1)} - b_{-k}$$

The process terminates if $F^{(k)} = 0$, or is truncated once the desired precision $m$ is reached.

### 1.3.3 Binary <-> octal/hex

Because $8 = 2^3$ and $16 = 2^4$, conversions between binary and octal or hexadecimal require no arithmetic—only direct **digit grouping** outward from the radix point.

Proof for hexadecimal ($r = 16$): Partitioning a binary polynomial into groups of four adjacent terms yields:

$$\sum_{k} \left(b_{4k+3}2^3 + b_{4k+2}2^2 + b_{4k+1}2^1 + b_{4k}2^0\right) (2^4)^k = \sum_{k} H_k \, 16^k$$

where each 4-bit group $(b_{4k+3}b_{4k+2}b_{4k+1}b_{4k})_2$ maps uniquely to one hexadecimal digit $H_k \in \{0\text{--}\text{F}\}$.

![Figure 1.3](./assets/Figure-1.3.png)
> *Figure 1.3: Bit-grouping mapping between binary, octal (3-bit groups), and hexadecimal (4-bit groups) around the radix point, showing zero-padding on the outer ends.*

* **Binary $\to$ Octal:** Partition bits into groups of $3$ moving left and right from the binary point; pad outer incomplete groups with leading/trailing `0`s.
* **Binary $\to$ Hexadecimal:** Partition bits into groups of $4$ moving left and right from the binary point; pad outer incomplete groups with leading/trailing `0`s.
* **Octal/Hex $\to$ Binary:** Expand each octal digit into its exact $3$-bit binary equivalent, or each hex digit into its exact $4$-bit binary equivalent.

### 1.3.4 Arbitrary base

To convert a number $N_{r_1}$ from an arbitrary source radix $r_1$ to an arbitrary target radix $r_2$:

1. **Any Base $r_1 \to$ Decimal ($r = 10$):** Evaluate the positional polynomial $V(N_{r_1}) = \sum_{i=-m}^{n-1} d_i r_1^i$ using decimal arithmetic (or Horner's nested multiplication method: $(\dots((d_{n-1}r_1 + d_{n-2})r_1 + d_{n-3})\dots)r_1 + d_0$).
2. **Decimal ($r = 10$) $\to$ Any Base $r_2$:** Split $N_{10} = I_{10} + F_{10}$ at the decimal point:
   * Apply repeated division by $r_2$ to the integer part $I_{10}$ (collecting remainders from LSD to MSD).
   * Apply repeated multiplication by $r_2$ to the fractional part $F_{10}$ (collecting integer parts from MSB to LSD).

```mermaid
flowchart LR
    A["Number in Base r1"] --> B["Polynomial Expansion in Decimal"]
    B --> C["Split Integer and Fraction"]
    C --> D["Integer Part: Repeated Division by r2"]
    C --> E["Fractional Part: Repeated Multiplication by r2"]
    D --> F["Combine at Radix Point in Base r2"]
    E --> F
```

### 1.3.5 Non-terminating fractions

A reduced rational fraction $\frac{p}{q}$ (where $\gcd(p, q) = 1$) has a **terminating** representation in base $r$ if and only if every prime factor of the denominator $q$ also divides the radix $r$.

* **In Decimal ($r = 10 = 2 \times 5$):** $\frac{p}{q}$ terminates iff $q = 2^a 5^b$ for non-negative integers $a, b$.
* **In Binary ($r = 2$):** $\frac{p}{q}$ terminates iff $q = 2^a$ (a pure power of $2$).

**Key Fact:** Simple terminating decimal fractions such as $(0.1)_{10} = \frac{1}{10} = \frac{1}{2 \times 5}$ or $(0.2)_{10} = \frac{1}{5}$ contain the prime factor $5$ in their denominator and therefore become **infinite repeating fractions** in binary:

$$(0.1)_{10} = (0.0001100110011\dots)_2 = (0.0\overline{0011})_2$$

Truncating a non-terminating binary fraction to $m$ bits introduces a finite **quantization (representation) error** bounded by $0 \le \epsilon < 2^{-m}$.

---

## 1.4 Binary Arithmetic

Arithmetic operations in binary follow the exact same positional carry and borrow mechanics as decimal arithmetic, governed by radix $r = 2$.

### 1.4.1 Addition

At bit position $i$, adding two operand bits $A_i, B_i$ and an incoming carry $C_i$ produces a sum bit $S_i$ and an outgoing carry $C_{i+1}$ according to:

$$A_i + B_i + C_i = 2 C_{i+1} + S_i$$

| $A_i$ | $B_i$ | $C_i$ | $A_i + B_i + C_i$ (Decimal) | Carry Out ($C_{i+1}$) | Sum ($S_i$) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $0$ | $0$ | $1$ | $1$ | $0$ | $1$ |
| $0$ | $1$ | $0$ | $1$ | $0$ | $1$ |
| $0$ | $1$ | $1$ | $2$ | $1$ | $0$ |
| $1$ | $0$ | $0$ | $1$ | $0$ | $1$ |
| $1$ | $0$ | $1$ | $2$ | $1$ | $0$ |
| $1$ | $1$ | $0$ | $2$ | $1$ | $0$ |
| $1$ | $1$ | $1$ | $3$ | $1$ | $1$ |

### 1.4.2 Subtraction

At bit position $i$, subtracting subtrahend bit $B_i$ and incoming borrow $B_{\text{in}, i}$ from minuend bit $A_i$ yields a difference bit $D_i$ and an outgoing borrow $B_{\text{out}, i+1}$ (which borrows a weight of $2$ from position $i+1$):

$$A_i - B_i - B_{\text{in}, i} = D_i - 2 B_{\text{out}, i+1}$$

| $A_i$ | $B_i$ | $B_{\text{in}, i}$ | Difference ($D_i$) | Borrow Out ($B_{\text{out}, i+1}$) |
| :---: | :---: | :---: | :---: | :---: |
| $0$ | $0$ | $0$ | $0$ | $0$ |
| $0$ | $0$ | $1$ | $1$ | $1$ |
| $0$ | $1$ | $0$ | $1$ | $1$ |
| $0$ | $1$ | $1$ | $0$ | $1$ |
| $1$ | $0$ | $0$ | $1$ | $0$ |
| $1$ | $0$ | $1$ | $0$ | $0$ |
| $1$ | $1$ | $0$ | $0$ | $0$ |
| $1$ | $1$ | $1$ | $1$ | $1$ |

### 1.4.3 Multiplication

Binary multiplication reduces to conditional copying and shifting because the multiplier bits $B_j \in \{0, 1\}$ satisfy $A \times 0 = 0$ and $A \times 1 = A$. For an $n$-bit multiplicand $A$ and an $m$-bit multiplier $B = \sum_{j=0}^{m-1} B_j 2^j$:

$$P = A \times B = \sum_{j=0}^{m-1} (A \cdot B_j) \, 2^j$$

Each partial product $(A \cdot B_j)2^j$ is formed by bitwise ANDing $A$ with $B_j$ and shifting left by $j$ bit positions. The final product $P$ requires at most $n + m$ bits because $(2^n - 1)(2^m - 1) = 2^{n+m} - 2^n - 2^m + 1 < 2^{n+m}$.

### 1.4.4 Division

Binary integer division determines a quotient $Q$ and remainder $R$ for dividend $A$ and divisor $D \ne 0$ satisfying the Euclidean division identity:

$$A = Q \cdot D + R, \quad 0 \le R < D$$

Using shift-and-subtract long division from MSB to LSB: at each step $k$, the partial remainder is shifted left by $1$ bit (bringing down the next bit of $A$) and compared against $D$. If the shifted partial remainder is $\ge D$, the quotient bit is set to $q_k = 1$ and $D$ is subtracted; otherwise $q_k = 0$ and the partial remainder is unchanged.

### 1.4.5 Overflow vs. carry

In fixed-width $n$-bit registers, **carry** and **overflow** are distinct hardware conditions that must not be conflated:

* **Carry ($C_n$):** The carry-out bit generated from the MSB ($i = n-1$) during addition (or inverted borrow-out during subtraction). For **unsigned** $n$-bit integers (range $[0, 2^n - 1]$), $C_n = 1$ directly indicates that the true sum $\ge 2^n$, which is **unsigned overflow**.
* **Overflow ($V$):** An arithmetic error occurring when the true mathematical result falls outside the representable range of the chosen number format. For **signed** numbers, $C_n = 1$ is *not* an error by itself (e.g., adding $+5$ and $-3$ in 2's complement generates $C_n = 1$, which is discarded while the sum $+2$ is completely valid).

---


![Figure 1.9](./assets/Figure-1.9.png)
> *Figure 1.9: 4-bit two's-complement number wheel showing wrap-around arithmetic and signed overflow detection when carry-in differs from carry-out of the MSB.*

## 1.5 Signed Number Representation

Because digital hardware stores only `0`s and `1`s without external `+` or `-` symbols, negative integers must be encoded within a fixed $n$-bit word.

### 1.5.1 Sign-magnitude

In **sign-magnitude** representation, the MSB ($b_{n-1}$) encodes the algebraic sign (`0` for positive, `1` for negative), while the remaining $n-1$ bits encode the unsigned magnitude $|N|$:

$$V_{\text{SM}}(b_{n-1}b_{n-2}\dots b_0) = (-1)^{b_{n-1}} \sum_{i=0}^{n-2} b_i 2^i$$

* **Symmetric Range:** $\left[-(2^{n-1} - 1), \; +(2^{n-1} - 1)\right]$.
* **Drawbacks:**
  1. **Dual Zero:** Both `000...0` ($+0$) and `100...0` ($-0$) exist, wasting one bit pattern and complicating zero-equality comparators.
  2. **Complex Arithmetic:** Addition requires inspecting both sign bits, comparing magnitudes, swapping operands if needed, and running either an adder or a subtractor.

### 1.5.2 1's complement

In **1's complement** (diminished radix complement for $r = 2$), a negative number $-X$ ($X > 0$) is formed by subtracting $X$ from $2^n - 1$, which is equivalent to **bitwise inversion** ($\overline{X}$) of every bit of $X$:

$$[-X]_{1\text{'s}} = (2^n - 1) - X = \overline{X}$$

The value formula for an $n$-bit 1's complement vector is:

$$V_{1\text{'s}}(b_{n-1}b_{n-2}\dots b_0) = -b_{n-1}(2^{n-1} - 1) + \sum_{i=0}^{n-2} b_i 2^i$$

* **Symmetric Range:** $\left[-(2^{n-1} - 1), \; +(2^{n-1} - 1)\right]$.
* **Drawbacks:** Still suffers from **dual zero** (`000...0` for $+0$ and `111...1` for $-0$), and addition requires an **end-around carry** (feeding $C_n$ back into the LSB carry-in $C_0$).

### 1.5.3 2's complement

In **2's complement** (radix complement for $r = 2$), a negative number $-X$ is defined modulo $2^n$:

$$[-X]_{2\text{'s}} = 2^n - X = \left[(2^n - 1) - X\right] + 1 = \overline{X} + 1$$

Equivalently, $-X$ is formed by inverting all bits of $X$ and adding $1$ (or scanning from LSB to MSB, keeping all trailing `0`s and the first `1` unchanged, and inverting all subsequent bits).

The polynomial value of an $n$-bit 2's complement vector is identical to standard unsigned binary except that the MSB carries a **negative weight** $-2^{n-1}$:

$$V_{2\text{'s}}(b_{n-1}b_{n-2}\dots b_0) = -b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i$$

![Figure 1.4](./assets/Figure-1.4.png)
> *Figure 1.4: Number-circle representation of 4-bit 2's complement arithmetic modulo $2^4 = 16$, illustrating the continuous wrap-around from $-8$ (`1000`) through $-1$ (`1111`), $0$ (`0000`), up to $+7$ (`0111`), and the overflow boundary between `0111` and `1000`.*

* **Asymmetric Range:** $\left[-2^{n-1}, \; +(2^{n-1} - 1)\right]$.
* **Key Advantages:**
  1. **Unique Zero:** `000...0` is the sole representation of $0$.
  2. **Unified Addition/Subtraction:** Both signed and unsigned binary addition use the exact same binary adder circuit with no end-around carry.
  3. **Edge Case:** The most negative value $-2^{n-1}$ (`100...0`) has no positive counterpart in $n$-bit 2's complement; negating it overflows back to $-2^{n-1}$.

| Representation ($n$-bit) | Positive Range | Negative Range | Zero Encoding(s) | Negation Operation |
| :--- | :--- | :--- | :--- | :--- |
| **Sign-Magnitude** | $0$ to $+(2^{n-1}-1)$ | $-(2^{n-1}-1)$ to $0$ | `00...0` and `10...0` | Flip MSB |
| **1's Complement** | $0$ to $+(2^{n-1}-1)$ | $-(2^{n-1}-1)$ to $0$ | `00...0` and `11...1` | Bitwise invert ($\overline{X}$) |
| **2's Complement** | $0$ to $+(2^{n-1}-1)$ | $-2^{n-1}$ to $-1$ | `00...0` only | Bitwise invert + $1$ ($\overline{X} + 1$) |

### 1.5.4 General complements

For any positive $n$-digit number $N$ in an arbitrary radix $r$, two complement forms are formally defined:

1. **Diminished Radix Complement ($(r - 1)$'s Complement):**

$$C_{r-1}(N) = (r^n - 1) - N$$

Since $r^n - 1$ consists of $n$ copies of the maximum digit $(r-1)$, $C_{r-1}(N)$ is computed digit-by-digit without borrows by subtracting each digit $d_i$ from $(r-1)$.

2. **Radix Complement ($r$'s Complement):**

$$C_r(N) = \begin{cases} r^n - N, & N \ne 0 \\ 0, & N = 0 \end{cases}$$

Relating the two definitions gives:

$$C_r(N) = C_{r-1}(N) + 1 \pmod{r^n}$$

### 1.5.5 Subtraction via complement

To compute $A - B$ for $n$-digit numbers without dedicated borrow circuitry, add the complement of $B$ to $A$:

1. **Using Radix ($r$'s) Complement:**

$$A + C_r(B) = A + (r^n - B) = r^n + (A - B)$$

* If $A \ge B$: The sum equals $r^n + (A - B) \ge r^n$, generating an end carry $C_n = 1$. Discarding $r^n$ (ignoring $C_n$) leaves the positive result $+(A - B)$.
* If $A < B$: The sum equals $r^n - (B - A) < r^n$, generating $C_n = 0$. The result is already in valid $r$'s complement form representing $-(B - A)$.

2. **Using Diminished Radix ($(r-1)$'s) Complement:**

$$A + C_{r-1}(B) = A + (r^n - 1 - B) = r^n - 1 + (A - B)$$

* If $A \ge B$: An end carry $C_n = 1$ is produced; adding this **end-around carry** ($+1$) yields $(r^n - 1 + A - B) - r^n + 1 = +(A - B)$.
* If $A < B$: $C_n = 0$, and the result is in $(r-1)$'s complement form representing $-(B - A)$.

### 1.5.6 Signed overflow rule

In $n$-bit 2's complement addition $S = A + B$, overflow occurs **if and only if** two operands of the **same sign** produce a sum with the **opposite sign**:

* Adding two positive numbers ($A_{n-1} = 0, B_{n-1} = 0$) yields a negative sum ($S_{n-1} = 1$).
* Adding two negative numbers ($A_{n-1} = 1, B_{n-1} = 1$) yields a non-negative sum ($S_{n-1} = 0$).

In Boolean form, the signed overflow flag $V$ is expressed in two algebraically equivalent ways:

$$V = \overline{A_{n-1}}\,\overline{B_{n-1}}\,S_{n-1} + A_{n-1}\,B_{n-1}\,\overline{S_{n-1}}$$

$$V = C_n \oplus C_{n-1}$$

where $C_{n-1}$ is the carry *into* the sign bit (MSB) and $C_n$ is the carry *out of* the sign bit. Proof: if $A_{n-1} = B_{n-1} = 0$, then $C_n = 0$ and $S_{n-1} = C_{n-1}$, so $C_n \oplus C_{n-1} = 0 \oplus S_{n-1} = S_{n-1}$; if $A_{n-1} = B_{n-1} = 1$, then $C_n = 1$ and $S_{n-1} = C_{n-1}$, so $C_n \oplus C_{n-1} = 1 \oplus C_{n-1} = \overline{S_{n-1}}$.

### 1.5.7 Sign extension

**Sign extension** widens an $n$-bit signed 2's complement number to an $m$-bit register ($m > n$) while preserving its exact numerical value. This is achieved by replicating the original sign bit $b_{n-1}$ into all newly added upper bit positions $b_n, b_{n+1}, \dots, b_{m-1}$.

**Proof:** Replicating $b_{n-1}$ into the $(n)$-th position changes the value contribution of the upper bits from $-b_{n-1}2^{n-1}$ to:

$$-b_{n-1}2^n + b_{n-1}2^{n-1} = b_{n-1}(-2^n + 2^{n-1}) = -b_{n-1}2^{n-1}$$

By induction, replicating $b_{n-1}$ across any number of upper bits leaves the algebraic value completely invariant. (For unsigned numbers, **zero extension** pads the upper bits with `0`.)

### 1.5.8 Biased (excess-K) representation

In **biased** (or **excess-$K$**) representation, a signed integer $X$ is stored as an unsigned binary integer $U$ obtained by adding a fixed positive constant **bias** $K$:

$$U = X + K \iff X = U - K$$

* For an $n$-bit field, standard choices of bias are $K = 2^{n-1}$ (excess-$2^{n-1}$, range $[-2^{n-1}, 2^{n-1}-1]$) or $K = 2^{n-1} - 1$ (used in IEEE 754 floating-point exponents).
* **Primary Advantage:** Ordering of bit patterns is strictly monotonic with numerical value—the most negative number maps to `000...0` and the most positive number maps to `111...1`—allowing two biased numbers to be compared using a simple **unsigned magnitude comparator**.

### 1.5.9 9's complement (decimal)

For an $n$-digit decimal integer $N$ ($r = 10$), the **9's complement** is the diminished radix complement:

$$C_9(N) = (10^n - 1) - N$$

Each decimal digit $d_i \in \{0, \dots, 9\}$ is replaced by $9 - d_i$.

### 1.5.10 10's complement (decimal)

For an $n$-digit decimal integer $N$, the **10's complement** is the radix complement:

$$C_{10}(N) = 10^n - N = C_9(N) + 1 \pmod{10^n}$$

It is formed by taking the 9's complement of $N$ and adding $1$ to the least significant digit (or keeping trailing `0`s unchanged, subtracting the rightmost non-zero digit from $10$, and subtracting all digits to its left from $9$).

### 1.5.11 Decimal subtraction using 9's and 10's complements

Decimal subtraction $A - B$ for $n$-digit operands follows the general radix complement rules from Section 1.5.5:

* **Using 10's Complement:** Compute $S = A + C_{10}(B)$. If an end carry ($10^n$) occurs ($A \ge B$), discard it to obtain $+(A - B)$. If no end carry occurs ($A < B$), the result is in 10's complement form representing $-(B - A)$.
* **Using 9's Complement:** Compute $S = A + C_9(B)$. If an end carry occurs ($A \ge B$), add the end-around carry ($+1$) to obtain $+(A - B)$. If no end carry occurs ($A < B$), the result is in 9's complement form representing $-(B - A)$.

### 1.5.12 9's complement in BCD and excess-3 (self-complementing codes)

A 4-bit decimal code is **self-complementing** if the 9's complement of any decimal digit $d$ is obtained directly by **bitwise logical inversion** (1's complement) of its 4-bit codeword:

$$\text{Code}(9 - d) = \overline{\text{Code}(d)}$$

* **Standard 8421 BCD is NOT self-complementing:** For example, $d = 2$ is `0010`, whose bitwise inverse is `1101` ($13$), which is invalid in BCD rather than $9 - 2 = 7$ (`0111`). Forming the 9's complement in 8421 BCD requires subtracting each nibble from `1001` ($9$), i.e., adding `1010` ($10$) to the bitwise complement $\overline{d}$ (since $\overline{d} + 10 = (15 - d) + 10 \equiv 9 - d \pmod{16}$).
* **Excess-3 Code IS self-complementing:** Each decimal digit $d$ is encoded as the 4-bit binary value of $d + 3$. Taking the bitwise complement yields:

$$\overline{(d + 3)} = 15 - (d + 3) = 12 - d = (9 - d) + 3 = \text{Excess-3}(9 - d)$$

A necessary condition for any weighted 4-bit code $(w_3, w_2, w_1, w_0)$ to be self-complementing is that the sum of its weights equals $9$: $w_3 + w_2 + w_1 + w_0 = 9$ (e.g., `2421` code and `8 4 -2 -1` code).

---


![Figure 1.10](./assets/Figure-1.10.png)
> *Figure 1.10: 3-bit and 4-bit Gray code single-bit transition wheel showing why adjacent codes differ by only one bit to prevent multi-bit switching glitches.*

## 1.6 Binary Codes

A **binary code** is a deterministic mapping from a discrete set of symbols (numbers, characters, machine states) to fixed- or variable-length binary strings (**codewords**).

### 1.6.1 BCD (8421)

**Binary-Coded Decimal (BCD)** encodes each individual decimal digit $d \in \{0, 1, \dots, 9\}$ separately into its standard 4-bit binary equivalent with positional weights $8, 4, 2, 1$:

| Decimal Digit | 8421 BCD | Excess-3 | 2421 | 8 4 -2 -1 | 2-out-of-5 |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $0$ | `0000` | `0011` | `0000` | `0000` | `00011` |
| $1$ | `0001` | `0100` | `0001` | `0111` | `00101` |
| $2$ | `0010` | `0101` | `0010` | `0110` | `00110` |
| $3$ | `0011` | `0110` | `0011` | `0101` | `01001` |
| $4$ | `0100` | `0111` | `0100` | `0100` | `01010` |
| $5$ | `0101` | `1000` | `1011` | `1011` | `01100` |
| $6$ | `0110` | `1001` | `1100` | `1010` | `10001` |
| $7$ | `0111` | `1010` | `1101` | `1001` | `10010` |
| $8$ | `1000` | `1011` | `1110` | `1000` | `10100` |
| $9$ | `1001` | `1100` | `1111` | `1111` | `11000` |

* **Invalid BCD States:** Out of $2^4 = 16$ possible 4-bit patterns, the six states `1010` through `1111` ($10$ to $15$) are invalid in BCD.
* **Storage Efficiency:** Representing an $m$-digit decimal number requires $4m$ bits in BCD versus $\lceil m \log_2 10 \rceil \approx 3.32m$ bits in pure binary. BCD eliminates binary-to-decimal conversion rounding errors in financial and display systems.

### 1.6.2 Other weighted/unweighted codes

* **Weighted Codes:** Each bit position $i$ has a fixed arithmetic weight $w_i$ such that $d = \sum_{i=0}^{3} b_i w_i$. Examples include `8421`, `2421` (self-complementing), `5211`, and negative-weight codes such as `8 4 -2 -1`.
* **Unweighted Codes:** Bit positions do not carry fixed positional weights; instead, codewords satisfy structural or distance properties. Examples include **Excess-3** (obtained by adding `0011` to 8421 BCD), **Gray code**, and **2-out-of-5 code** (a 5-bit code in which every valid digit has exactly two `1`s and three `0`s, enabling single-error detection).

### 1.6.3 Gray code

A **Gray code** (reflected binary code) is an unweighted cyclic binary code in which **any two adjacent codewords differ in exactly one bit position** (unit Hamming distance).

#### Binary-to-Gray and Gray-to-Binary Conversions

Let $B = (b_{n-1} b_{n-2} \dots b_1 b_0)_2$ be an $n$-bit standard binary number and $G = (g_{n-1} g_{n-2} \dots g_1 g_0)_{\text{Gray}}$ be its corresponding Gray codeword:

1. **Binary $\to$ Gray:**

$$g_{n-1} = b_{n-1}, \qquad g_i = b_{i+1} \oplus b_i \quad \text{for } i = n-2, \dots, 0$$

2. **Gray $\to$ Binary:**

$$b_{n-1} = g_{n-1}, \qquad b_i = b_{i+1} \oplus g_i = \bigoplus_{k=i}^{n-1} g_k \quad \text{for } i = n-2, \dots, 0$$

![Figure 1.5](./assets/Figure-1.5.png)
> *Figure 1.5: Optical rotary shaft encoder comparing standard binary encoding (showing multi-bit transition race ambiguity at boundary `011` to `100`) against 3-bit Gray code encoding (where every sector boundary changes only a single bit).*

* **Applications:** Rotary/linear optical shaft encoders (eliminating multi-bit transition glitches when a sensor straddles a boundary), Karnaugh map axis labeling, and asynchronous FIFO pointer synchronization across clock domains.

### 1.6.4 Character codes

Alphanumeric text and control symbols are represented using standardized character encodings:

* **ASCII (American Standard Code for Information Interchange):** A 7-bit code defining $2^7 = 128$ characters (`0x00` to `0x7F`), including $33$ non-printing control characters (`0x00`–`0x1F` and `0x7F`), digits `'0'`–`'9'` (`0x30`–`0x39`), uppercase `'A'`–`'Z'` (`0x41`–`0x5A`), and lowercase `'a'`–`'z'` (`0x61`–`0x7A`). Usually stored in an 8-bit byte with MSB `0` (or used as a parity bit).
* **Unicode & UTF-8:** Assigns a unique 21-bit scalar **code point** (`U+0000` to `U+10FFFF`) to over $1.1$ million characters across all world scripts. **UTF-8** encodes Unicode points into $1$ to $4$ bytes while remaining 100% backward-compatible with 7-bit ASCII for bytes `0x00`–`0x7F`.

### 1.6.5 Parity

A **parity bit** $P$ is a single redundant check bit appended to an $m$-bit data word $(d_{m-1}\dots d_0)$ to detect single-bit transmission or storage errors:

* **Even Parity:** $P_{\text{even}}$ is chosen so that the total count of `1`s in the $(m+1)$-bit codeword is **even**:

$$P_{\text{even}} = d_{m-1} \oplus d_{m-2} \oplus \dots \oplus d_0$$

* **Odd Parity:** $P_{\text{odd}}$ is chosen so that the total count of `1`s in the $(m+1)$-bit codeword is **odd**:

$$P_{\text{odd}} = \overline{d_{m-1} \oplus d_{m-2} \oplus \dots \oplus d_0}$$

* **Capability:** Detects any **odd** number of bit flips ($1, 3, 5, \dots$), cannot detect an **even** number of bit flips ($2, 4, \dots$), and cannot locate which bit flipped.

### 1.6.6 Hamming codes

Invented by Richard Hamming, a **Hamming code** is a linear block error-correcting code capable of **Single-Error Correction (SEC)** (and **Double-Error Detection (SECDED)** when extended with an overall parity bit).

#### Parity Bit Count Requirement

To encode $m$ data bits using $r$ check (parity) bits into a total codeword of length $n = m + r$ bits, the $r$ syndrome bits must distinguish $n$ single-bit error locations plus $1$ no-error state:

$$2^r \ge m + r + 1$$

For example, $m = 4$ data bits require $r = 3$ parity bits, yielding the classic **Hamming $(7, 4)$** code ($2^3 = 8 \ge 4 + 3 + 1$).

#### Bit Positioning and Syndrome Decoding

In standard Hamming numbering (1-indexed from $1$ to $n$):

1. Bit positions that are powers of two ($1, 2, 4, 8, \dots, 2^{r-1}$) are assigned as **parity bits** $p_1, p_2, p_4, p_8, \dots$.
2. All remaining bit positions ($3, 5, 6, 7, 9, \dots$) hold the **data bits**.
3. Parity bit $p_{2^k}$ covers all bit positions $j \in \{1, \dots, n\}$ whose binary index has a `1` in bit position $k$ (i.e., $(j \text{ AND } 2^k) \ne 0$).
4. At the receiver, recomputing each parity check produces an $r$-bit **syndrome vector** $S = (s_{r-1} \dots s_1 s_0)_2$. If $S = 0$, no error occurred; if $S \ne 0$, the integer value of $S$ equals the exact 1-based index of the corrupted bit, which is inverted to restore the original codeword.

![Figure 1.6](./assets/Figure-1.6.png)
> *Figure 1.6: Venn diagram representation of the Hamming $(7,4)$ code showing three intersecting parity circles ($p_1, p_2, p_4$) enclosing data bits ($d_1, d_2, d_3, d_4$) such that every bit position lies in a unique subset of parity circles.*

### 1.6.7 Hamming distance

The **Hamming distance** $d(X, Y)$ between two $n$-bit binary words $X$ and $Y$ is the number of bit positions in which they differ, computed as the Hamming weight (population count of `1`s) of their bitwise XOR:

$$d(X, Y) = w_H(X \oplus Y) = \sum_{i=0}^{n-1} (x_i \oplus y_i)$$

The **minimum Hamming distance** $d_{\min}$ of a block code $\mathcal{C}$ is the smallest Hamming distance between any two distinct valid codewords $X \ne Y \in \mathcal{C}$:

$$d_{\min} = \min_{X \ne Y \in \mathcal{C}} d(X, Y)$$

**Fundamental Error-Control Theorem:**

1. A code with minimum distance $d_{\min}$ can **detect** up to $t_d$ bit errors if and only if:

$$d_{\min} \ge t_d + 1 \iff t_d = d_{\min} - 1$$

2. A code with minimum distance $d_{\min}$ can **correct** up to $t_c$ bit errors if and only if:

$$d_{\min} \ge 2t_c + 1 \iff t_c = \left\lfloor \frac{d_{\min} - 1}{2} \right\rfloor$$

| Code Type | $d_{\min}$ | Max Errors Detected ($t_d$) | Max Errors Corrected ($t_c$) |
| :--- | :---: | :---: | :---: |
| Uncoded binary | $1$ | $0$ | $0$ |
| Single parity bit | $2$ | $1$ | $0$ |
| Hamming $(7,4)$ SEC | $3$ | $2$ (if no correction attempted) | $1$ |
| Extended Hamming $(8,4)$ SECDED | $4$ | $2$ (simultaneously with 1-bit correction) | $1$ |

### 1.6.8 CRC and checksums

For multi-byte frames, packets, and storage blocks, burst-error detection uses arithmetic or polynomial redundancy:

* **Checksum:** Treats a block of data as a sequence of $w$-bit integers, computes their modular sum (or 1's complement sum, as in IPv4/TCP headers), and appends the negated sum. At the receiver, summing all words including the checksum must yield `0`. Checksums are fast in software but vulnerable to compensating multi-bit errors (e.g., adding $+1$ to one word and $-1$ to another).
* **Cyclic Redundancy Check (CRC):** Treats an $m$-bit message as the coefficients of a polynomial $M(x)$ over the Galois field $\text{GF}(2)$ (where addition and subtraction are both bitwise XOR without carry). Given a standardized **generator polynomial** $G(x)$ of degree $r$, the transmitter appends $r$ zero bits ($x^r M(x)$), divides by $G(x)$ using modulo-2 polynomial division, and appends the $r$-bit remainder $R(x)$:

$$T(x) = x^r M(x) + R(x), \quad \text{where } R(x) = \left[x^r M(x)\right] \bmod G(x)$$

Because $T(x)$ is an exact multiple of $G(x)$ in $\text{GF}(2)$, any received frame $\tilde{T}(x) = T(x) + E(x)$ yields a non-zero remainder whenever the error polynomial $E(x)$ is not divisible by $G(x)$. CRCs detect all single-bit errors, all double-bit errors, any odd number of errors (if $(x+1)$ divides $G(x)$), and all burst errors of length $\le r$.

### 1.6.9 State encodings

In sequential digital circuits (Finite State Machines), a system with $S$ distinct states requires assigning a unique binary codeword to each state:

| Encoding Style | Flip-Flops Required for $S$ States | Hamming Distance Between Transitions | Hardware Trade-off |
| :--- | :--- | :--- | :--- |
| **Binary (Sequential)** | $\lceil \log_2 S \rceil$ | Arbitrary ($1$ to $\lceil \log_2 S \rceil$) | Minimum register area; complex next-state/output decoding logic |
| **Gray** | $\lceil \log_2 S \rceil$ | $1$ for adjacent sequential steps | Minimum switching power and glitch reduction for sequential counters |
| **One-Hot** | $S$ | $2$ (one bit clears, one bit sets) | Maximum flip-flop count; fastest, simplest next-state and output logic (preferred in FPGAs) |

---

## 1.7 Fixed-Point and Floating-Point Preview

Representing real numbers (integers plus fractional parts) in finite-width hardware requires choosing between a stationary radix point (**fixed-point**) and a dynamically scaled radix point (**floating-point**).

### 1.7.1 Fixed point

An $n$-bit **fixed-point** format partitions a register into $I$ integer bits and $F$ fractional bits ($n = I + F$), written in **Q-notation** as $\text{Q}I.F$ (unsigned) or $\text{SQ}I.F$ (signed 2's complement, where $I$ includes the sign bit).

The hardware stores a raw $n$-bit integer $M$, and the represented real number $X$ is implicitly scaled by $2^{-F}$:

$$X = M \cdot 2^{-F}$$

* **Unsigned $\text{Q}I.F$:** Range $\left[0, \; 2^I - 2^{-F}\right]$, uniform resolution $\Delta = 2^{-F}$.
* **Signed 2's Complement $\text{SQ}I.F$:** Range $\left[-2^{I-1}, \; 2^{I-1} - 2^{-F}\right]$, uniform resolution $\Delta = 2^{-F}$.
* **Trade-off:** Increasing $F$ improves precision ($\Delta$ shrinks), while increasing $I$ expands dynamic range; with fixed word length $n = I + F$, range and precision trade off directly.

### 1.7.2 IEEE 754 layout

To represent numbers spanning dozens of orders of magnitude without excessive word widths, the **IEEE 754 Standard** stores numbers in scientific notation using three fields: a 1-bit **Sign** ($S$), a $w$-bit **Biased Exponent** ($E$), and a $p$-bit **Fraction / Mantissa** ($F$).

![Figure 1.7](./assets/Figure-1.7.png)
> *Figure 1.7: Bit-field layout of IEEE 754 Single Precision (32-bit: 1 sign bit, 8 exponent bits, 23 fraction bits) and Double Precision (64-bit: 1 sign bit, 11 exponent bits, 52 fraction bits).*

| Format | Total Bits | Sign ($S$) | Exponent ($E$) | Fraction ($F$) | Exponent Bias ($K$) | Normal Exponent Range |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Half (binary16)** | $16$ | $1$ | $5$ | $10$ | $15$ | $-14$ to $+15$ |
| **Single (binary32)** | $32$ | $1$ | $8$ | $23$ | $127$ | $-126$ to $+127$ |
| **Double (binary64)** | $64$ | $1$ | $11$ | $52$ | $1023$ | $-1022$ to $+1023$ |

### 1.7.3 Value formula

For all **normal** numbers ($0 < E < 2^w - 1$), IEEE 754 exploits binary normalization: because the leading non-zero bit of any normalized binary significand is always `1`, it is **implicit (hidden)** and not stored in the $F$ field, gaining one extra bit of precision.

The exact value $V$ of a normalized IEEE 754 floating-point number is:

$$V = (-1)^S \times \left(1 + \sum_{i=1}^{p} f_{-i} 2^{-i}\right) \times 2^{E - K} = (-1)^S \times (1.F)_2 \times 2^{E - K}$$

where $K = 2^{w-1} - 1$ is the exponent bias ($127$ for single precision, $1023$ for double precision).

### 1.7.4 Special values

The extreme biased exponent encodings $E = 0$ (`00...0`) and $E = 2^w - 1$ (`11...1`) are reserved for special numerical and exceptional conditions:

| Biased Exponent ($E$) | Fraction ($F$) | Interpretation | Mathematical Value / Meaning |
| :--- | :--- | :--- | :--- |
| $E = 0$ | $F = 0$ | **Signed Zero** ($\pm 0$) | $(-1)^S \times 0$ (`+0.0` and `-0.0` compare equal) |
| $E = 0$ | $F \ne 0$ | **Subnormal (Denormal)** | $(-1)^S \times (0.F)_2 \times 2^{1 - K}$ (gradual underflow near zero; implicit bit is `0`) |
| $0 < E < 2^w - 1$ | Any $F$ | **Normalized Number** | $(-1)^S \times (1.F)_2 \times 2^{E - K}$ |
| $E = 2^w - 1$ | $F = 0$ | **Signed Infinity** ($\pm \infty$) | $(-1)^S \times \infty$ (overflow or division by zero) |
| $E = 2^w - 1$ | $F \ne 0$ | **NaN** (Not a Number) | Invalid operation result (e.g., $0/0$, $\infty - \infty$, $\sqrt{-1}$) |

### 1.7.5 Fixed-point arithmetic operations

Fixed-point arithmetic uses standard integer ALU hardware while tracking the implicit radix-point position $F$:

1. **Addition / Subtraction:** Both operands **must** be aligned to the same fractional bit width $F$ before adding or subtracting:

$$(M_A \cdot 2^{-F}) \pm (M_B \cdot 2^{-F}) = (M_A \pm M_B) \cdot 2^{-F}$$

2. **Multiplication:** Multiplying a $\text{Q}I_1.F_1$ operand by a $\text{Q}I_2.F_2$ operand produces a full-precision product in $\text{Q}(I_1 + I_2).(F_1 + F_2)$ format:

$$(M_A \cdot 2^{-F_1}) \times (M_B \cdot 2^{-F_2}) = (M_A \cdot M_B) \cdot 2^{-(F_1 + F_2)}$$

To return the product to the original $F_1$ fractional precision, the raw integer product is right-shifted by $F_2$ bits (with rounding or truncation).

3. **Division:** Dividing a $\text{Q}I_1.F_1$ dividend by a $\text{Q}I_2.F_2$ divisor requires pre-shifting the dividend left by $F_2$ bits prior to integer division to maintain $F_1$ fractional bits in the quotient:

$$\frac{M_A \cdot 2^{F_2}}{M_B} \cdot 2^{-F_1} = \left(\frac{M_A}{M_B}\right) 2^{-(F_1 - F_2)}$$

### 1.7.6 Fixed-point to floating-point conversion

Converting a signed fixed-point value $X = M \cdot 2^{-F}$ into IEEE 754 normalized floating-point $(S, E, F_{\text{mant}})$ proceeds in four deterministic steps:

1. **Extract Sign ($S$):** Set $S = 1$ if $M < 0$ (and take the two's complement magnitude $|M|$); otherwise set $S = 0$. If $|M| = 0$, return signed zero (`E = 0, F = 0`).
2. **Find Leading One (Priority Encode):** Locate the bit index $k$ of the most significant `1` in $|M|$ so that $|M| = 2^k \times (1.f)_2$.
3. **Compute Biased Exponent ($E$):** Since $X = (-1)^S \cdot |M| \cdot 2^{-F} = (-1)^S \cdot (1.f)_2 \cdot 2^{k - F}$, the unbiased exponent is $e = k - F$, giving:

$$E = (k - F) + K$$

4. **Normalize and Round Mantissa ($F_{\text{mant}}$):** Shift $|M|$ left or right to drop the leading `1` at bit $k$, align the remaining fractional bits into the $p$-bit mantissa field, and apply the active IEEE 754 rounding mode (round-to-nearest-even by default).

---

[[INDEX|← Syllabus]] | ← Start | [[02-Boolean-Algebra-And-Logic-Gates|Next →]] | [[CHEATSHEET|Cheat Sheet]]
