---
subject: "Digital Electronics"
status: complete
tags:
  - ec
  - digital-electronics
  - cheatsheet
---

[[INDEX|← Syllabus]] | [[01-Number-Systems-And-Codes|Chapter 1]] | [[19-Implementation-Verification-And-Test|Chapter 19]]

# Digital Electronics — Master Cheatsheet

---

## 1. Number Systems, Codes & Arithmetic

- **Base-$r$ Conversion:**
  $$N = \sum_{i=-m}^{n-1} d_i r^i$$
- **Signed Integer Ranges ($n$-bit):**
  - Sign-Magnitude / 1's Complement: $-(2^{n-1}-1)$ to $+(2^{n-1}-1)$ (two zeros)
  - 2's Complement: $-2^{n-1}$ to $+(2^{n-1}-1)$ (unique zero; negate via invert + 1)
- **2's-Complement Overflow:** Occurs when adding two numbers of the same sign gives the opposite sign, or equivalently:
  $$\text{Overflow} = C_n \oplus C_{n-1} \qquad (C_n = \text{MSB carry-out},\; C_{n-1} = \text{MSB carry-in})$$
- **Gray Code (Binary $\leftrightarrow$ Gray):**
  - Binary $b_{n-1}\dots b_0 \to$ Gray: $g_{n-1} = b_{n-1},\quad g_i = b_{i+1} \oplus b_i$
  - Gray $\to$ Binary: $b_{n-1} = g_{n-1},\quad b_i = b_{i+1} \oplus g_i$
- **BCD Addition:** Add two 4-bit BCD digits; if sum $> 9$ or $C_{\text{out}} = 1$, add $0110_2$ ($6$) to correct.

---

## 2. Boolean Algebra & Logic Gates

| Law | AND Form | OR Form |
|---|---|---|
| Identity | $A \cdot 1 = A$ | $A + 0 = A$ |
| Null / Domination | $A \cdot 0 = 0$ | $A + 1 = 1$ |
| Idempotent | $A \cdot A = A$ | $A + A = A$ |
| Complement | $A \cdot \overline{A} = 0$ | $A + \overline{A} = 1$ |
| Absorption | $A(A + B) = A$ | $A + AB = A$ |
| Redundancy / Simplification | $A(\overline{A} + B) = AB$ | $A + \overline{A}B = A + B$ |
| Consensus | $(A+B)(\overline{A}+C)(B+C) = (A+B)(\overline{A}+C)$ | $AB + \overline{A}C + BC = AB + \overline{A}C$ |
| **De Morgan's** | $\overline{A \cdot B} = \overline{A} + \overline{B}$ | $\overline{A + B} = \overline{A} \cdot \overline{B}$ |

- **Universal Gates:** Both **NAND** and **NOR** are functionally complete (any Boolean function can be built using only NAND or only NOR).
- **SOP vs. POS:**
  - Minterm $m_i$: product term equal to $1$ for row $i$; SOP = $\sum m(\dots)$
  - Maxterm $M_i$: sum term equal to $0$ for row $i$; POS = $\prod M(\dots)$
  - Conversion: $\overline{\sum m(S)} = \prod M(S)$

---

## 3. Logic Families & Electrical Parameters

- **Noise Margins:**
  $$NM_H = V_{OH} - V_{IH}, \qquad NM_L = V_{IL} - V_{OL}$$
- **CMOS Dynamic Power:**
  $$P_{\text{dyn}} = \alpha C_L V_{DD}^2 f_{\text{clk}}$$
  where $\alpha$ is the activity factor, $C_L$ is load capacitance, and $f_{\text{clk}}$ is clock frequency.
- **Propagation Delay & Contamination Delay:**
  - $t_{pd}$ (worst-case longest path), $t_{cd}$ (best-case shortest path).
- **Fan-out:** Maximum number of standard gate inputs driven by one output without violating $V_{OH}/V_{OL}$.

---

## 4. Combinational Building Blocks

- **2:1 MUX:** $Y = \overline{S}I_0 + SI_1$ (a $2^n:1$ MUX can implement any $(n+1)$-variable Boolean function).
- **$n$-to-$2^n$ Decoder:** Activates exactly one output minterm $m_i$ (useful with OR gates to build any SOP).
- **Half Adder:** $S = A \oplus B$, $C = AB$.
- **Full Adder:** $S = A \oplus B \oplus C_{\text{in}}$, $C_{\text{out}} = AB + C_{\text{in}}(A \oplus B)$.
- **Carry-Lookahead Adder:** $G_i = A_i B_i$ (generate), $P_i = A_i \oplus B_i$ (propagate), $C_{i+1} = G_i + P_i C_i$.

---

## 5. Latches, Flip-Flops & Excitation Tables

| Flip-Flop | Characteristic Equation $Q^+$ | Excitation ($Q \to Q^+$) |
|---|---|---|
| **SR** | $Q^+ = S + \overline{R}Q \quad (SR = 0)$ | $0\to0: S=0,R=X;\; 0\to1: S=1,R=0;\; 1\to0: S=0,R=1;\; 1\to1: S=X,R=0$ |
| **D** | $Q^+ = D$ | $D = Q^+$ |
| **JK** | $Q^+ = J\overline{Q} + \overline{K}Q$ | $0\to0: J=0,K=X;\; 0\to1: J=1,K=X;\; 1\to0: J=X,K=1;\; 1\to1: J=X,K=0$ |
| **T** | $Q^+ = T \oplus Q$ | $T = Q \oplus Q^+$ |

---

## 6. Sequential Timing, Counters & FSMs

- **Max Clock Frequency (Setup Constraint):**
  $$T_{\text{clk}} \ge t_{pcq} + t_{pd,\text{comb}} + t_{su} - t_{\text{skew}}$$
- **Hold Constraint (Clock-Skew Safe):**
  $$t_{ccq} + t_{cd,\text{comb}} \ge t_h + t_{\text{skew}}$$
- **Mod-$N$ Counters:** Requires $n = \lceil \log_2 N \rceil$ flip-flops.
  - Ring counter ($n$ FFs): Mod-$n$
  - Johnson counter ($n$ FFs): Mod-$2n$
- **Moore vs. Mealy FSM:**
  - **Moore:** Output depends *only* on current state; glitch-free, changes synchronously on clock edge (often needs 1 extra state).
  - **Mealy:** Output depends on current state *and* current inputs; reacts immediately within the same cycle, fewer states, sensitive to input glitches.
- **Metastability:** Use a **2-FF synchronizer** when crossing asynchronous clock domains.

---

## 7. Memory, Caches & CPU Architecture

- **Memory Capacity:** $2^A \times D$ bits ($A$ address lines, $D$-bit word width).
- **Cache Address Fields:** $\text{Address} = \text{Tag} \mid \text{Index} \mid \text{Block Offset}$.
  - Block offset bits $= \log_2(\text{Block Size in bytes})$
  - Index bits $= \log_2(\text{Number of Sets})$
  - Tag bits $= \text{Address Width} - \text{Index} - \text{Offset}$
- **Average Memory Access Time (AMAT):**
  $$\text{AMAT} = \text{Hit Time} + (\text{Miss Rate} \times \text{Miss Penalty})$$
- **CPU Performance Equation:**
  $$\text{CPU Time} = \text{IC} \times \text{CPI} \times T_{\text{clk}}$$
- **5-Stage RISC Pipeline:** `IF` → `ID` → `EX` → `MEM` → `WB` (mitigate data hazards with forwarding/bypassing and load-use stalls; control hazards with branch prediction).
