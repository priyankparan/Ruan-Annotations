---
subject: "Digital Electronics"
topic: 2
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[01-Number-Systems-And-Codes|← Previous]] | [[03-Simplification-And-Minimization|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 2. Boolean Algebra and Logic Gates

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Boolean Algebra and Logic Gates))
    Axiomatic Foundations
      Huntington Postulates
      Switching Algebra
      Principle of Duality
      Operator Precedence
    Basic Operations and Gates
      Buffer and Tri-State Buffer
      Open-Drain and Open-Collector
      IEEE and Distinctive Symbols
      Multi-Input Gates
      Fan-In and Fan-Out
    Theorems and Identities
      De Morgan Generalization
      Bubble Pushing
      Shannon Expansion
      Proof Techniques
    Boolean Functions
      Truth Tables and Terms
      Canonical SOP and POS
      Counting Functions
      Complementing and Dont-Cares
      Threshold Functions
    Functional Completeness
      NAND and NOR Universality
      Two-Level NAND-NAND
      Mixed-Logic Design
      Complete Operator Sets
    Other Operations
      XOR and XNOR Identities
      Implication and Inhibition
      Boolean Difference
    Integrated Circuits and Notation
      SSI to VLSI Classification
      7400 and 5400 Series
      Gate-Level HDL Primitives
      Timing and Propagation Delay
```

## 2.1 Axiomatic Foundations

In 1854, George Boole introduced an algebraic formalism for propositional logic, which Claude Shannon proved in 1938 could directly model two-state relay and switching circuits. Modern digital logic rests on this axiomatic structure.

### 2.1.1 Huntington postulates

In 1904, E. V. Huntington formulated a minimal set of independent postulates defining a general **Boolean Algebra** $\langle B, +, \cdot, \overline{(\cdot)}, 0, 1 \rangle$, consisting of a set $B$ (with at least two distinct elements $0, 1 \in B$), two closed binary operators ($+$ logical OR / join, and $\cdot$ logical AND / meet), and one unary complementation operator $\overline{(\cdot)}$:

1. **Closure:** For all $x, y \in B$, both $x + y \in B$ and $x \cdot y \in B$.
2. **Identity Elements:** There exist distinct elements $0 \in B$ (additive identity) and $1 \in B$ (multiplicative identity) such that for every $x \in B$:

$$x + 0 = x \qquad \text{and} \qquad x \cdot 1 = x$$

3. **Commutativity:** For all $x, y \in B$:

$$x + y = y + x \qquad \text{and} \qquad x \cdot y = y \cdot x$$

4. **Distributivity:** Each binary operator distributes over the other for all $x, y, z \in B$:

$$x \cdot (y + z) = (x \cdot y) + (x \cdot z) \qquad \text{and} \qquad x + (y \cdot z) = (x + y) \cdot (x + z)$$

   *(Note: The second identity—distributivity of $+$ over $\cdot$—holds in Boolean algebra but does **not** hold in ordinary real-number algebra.)*

5. **Complement:** For every $x \in B$, there exists an element $\overline{x} \in B$ such that:

$$x + \overline{x} = 1 \qquad \text{and} \qquad x \cdot \overline{x} = 0$$

6. **Cardinality (Non-triviality):** There exist at least two elements $x, y \in B$ such that $x \ne y$ (guaranteeing $0 \ne 1$).

*(Associativity is not listed as a separate Huntington postulate because it is provable directly from Postulates 1–5.)*

### 2.1.2 Two-valued Boolean algebra (switching algebra)

Specializing Huntington's axioms to the binary set $B = \{0, 1\}$ yields **two-valued Boolean algebra**, also called **switching algebra**. The three fundamental operators are defined completely by exhaustive evaluation on $\{0, 1\}$:

| $x$ | $y$ | NOT ($\overline{x}$) | AND ($x \cdot y$) | OR ($x + y$) |
| :---: | :---: | :---: | :---: | :---: |
| $0$ | $0$ | $1$ | $0$ | $0$ |
| $0$ | $1$ | $1$ | $0$ | $1$ |
| $1$ | $0$ | $0$ | $0$ | $1$ |
| $1$ | $1$ | $0$ | $1$ | $1$ |

Verification of Huntington's postulates on $B = \{0, 1\}$ is immediate by inspection of the truth tables: $0 \ne 1$ (Postulate 6), symmetry of the AND/OR tables establishes commutativity (Postulate 3), row $x=0$ for OR and row $x=1$ for AND confirm the identity elements (Postulate 2), $0 + 1 = 1$ and $0 \cdot 1 = 0$ confirm complements (Postulate 5), and truth-table exhaustion confirms both distributive laws (Postulate 4).

### 2.1.3 Duality

Every Huntington postulate is paired with a symmetric counterpart obtained by swapping the binary operators and identity elements. This symmetry gives rise to the **Principle of Duality**:

> **Principle of Duality:** If a Boolean equation or theorem $E$ is valid in Boolean algebra, then its **dual** $E^D$—obtained by simultaneously replacing every $+$ with $\cdot$, every $\cdot$ with $+$, every $0$ with $1$, and every $1$ with $0$ (while leaving variables and complement bars untouched)—is also valid.

Formally, for any Boolean expression $f(x_1, \dots, x_n, +, \cdot, 0, 1)$:

$$f^D(x_1, \dots, x_n) = f(x_1, \dots, x_n, \cdot, +, 1, 0)$$

**Key Distinction (Dual vs. Complement):** Taking the **dual** $f^D$ swaps operators and constants *without* complementing literals, whereas taking the **complement** $\overline{f}$ swaps operators and constants *and* complements every literal:

$$\overline{f}(x_1, x_2, \dots, x_n) = f^D(\overline{x_1}, \overline{x_2}, \dots, \overline{x_n})$$

### 2.1.4 Precedence

To write Boolean expressions unambiguously without excessive parentheses, operators follow a strict descending hierarchy of precedence:

1. **Parentheses** `( )` — evaluated innermost first.
2. **Complement / NOT** ($\overline{x}$, $x'$) — highest operator precedence (binds tightly to its operand; an overbar spanning an entire subexpression acts simultaneously as grouping parentheses and inversion).
3. **AND** ($\cdot$, or implicit juxtaposition $xy$) — evaluated before OR.
4. **XOR / XNOR** ($\oplus$, $\odot$) — intermediate precedence (explicit parentheses are standard practice to avoid ambiguity).
5. **OR** ($+$) — lowest operator precedence.

Thus, $A + B \cdot \overline{C}$ is parsed as $A + \left(B \cdot (\overline{C})\right)$.

---

## 2.2 Basic Operations and Gates

A **logic gate** is a physical electronic circuit that implements an elementary Boolean operator on voltage-encoded binary inputs.

### 2.2.1 Buffer and tri-state buffer

* **Non-Inverting Buffer ($Y = A$):** Performs the identity Boolean function $Y = A$. Although logically transparent, buffers provide **current amplification (drive strength)** to drive high-capacitance loads or long interconnects, and restore degraded logic voltage levels.
* **Tri-State Buffer:** Adds a control input called **Enable** ($EN$, active-high or active-low $\overline{EN}$) to a standard buffer, allowing the output to assume **three electrical states**:
  1. Logic `0` (low-impedance path to $\text{GND}$).
  2. Logic `1` (low-impedance path to $V_{DD}$).
  3. **High-Impedance (`Hi-Z` / `Z`):** The output is electrically disconnected from the circuit (an open switch), drawing negligible leakage current.

| $EN$ (Active-High) | Input $A$ | Output $Y$ | Electrical Output State |
| :---: | :---: | :---: | :--- |
| $0$ | $0$ | `Z` | High-impedance (disconnected) |
| $0$ | $1$ | `Z` | High-impedance (disconnected) |
| $1$ | $0$ | $0$ | Actively driven LOW |
| $1$ | $1$ | $1$ | Actively driven HIGH |

![Figure 2.1](./assets/Figure-2.1.png)
> *Figure 2.1: Schematic symbol and internal switch-equivalent model of active-high and active-low tri-state buffers, plus a shared tri-state bus where mutually exclusive enable signals prevent bus contention.*

**Bus Contention Warning:** Multiple tri-state outputs may share a single wire (bus) *only* if at most one driver is enabled at any instant. If two enabled drivers simultaneously assert `1` and `0`, a low-resistance short circuit forms between $V_{DD}$ and $\text{GND}$ (**bus contention**), causing indeterminate logic voltages and potential thermal damage.

### 2.2.2 Open-drain/open-collector

An **open-drain** (MOSFET) or **open-collector** (BJT) output omits the active pull-up transistor to $V_{DD}$ and contains only an active pull-down transistor to $\text{GND}$:

* When the input turns the pull-down transistor **ON**, the output is actively pulled to logic `0`.
* When the input turns the pull-down transistor **OFF**, the output floats in a high-impedance (`Hi-Z`) state; an external **pull-up resistor** $R_P$ connected to $V_{DD}$ pulls the line passively to logic `1`.

Connecting $k$ open-drain outputs together to a single shared pull-up resistor $R_P$ produces a **Wired-AND** function in positive logic without any risk of bus contention:

$$Y = \overline{A_1} \cdot \overline{A_2} \cdots \overline{A_k} = \overline{A_1 + A_2 + \dots + A_k}$$

If *any* open-drain driver pulls the line LOW, the shared node drops to `0`; the node rises to `1` only when *all* drivers release the line. This topology underpins standard buses such as $\text{I}^2\text{C}$ and active-low interrupt lines.

### 2.2.3 Symbols

Digital schematics use two standardized graphic conventions defined in **IEEE Std 91 / IEC 60617**:

1. **Distinctive-Shape Symbols:** Traditional curved/pointed shapes universally used in circuit schematics (inverter triangle with bubble, flat-backed AND, curved-backed OR, double-curved XOR).
2. **Rectangular-Outline Symbols (Dependency Notation):** Uniform rectangular boxes containing qualifying symbols (`1` for buffer, `&` for AND, `>=1` for OR, `=1` for XOR) with small circles or polarity wedges indicating inversion.

![Figure 2.2](./assets/Figure-2.2.png)
> *Figure 2.2: Complete comparison chart of standard logic gates (Buffer, NOT, AND, OR, NAND, NOR, XOR, XNOR, Tri-State Buffer) showing Distinctive-Shape symbols, IEEE/IEC Rectangular symbols, algebraic expressions, and truth tables.*

### 2.2.4 Multi-input gates

Because AND and OR are associative and commutative, their definitions extend unambiguously to $n$ inputs ($n \ge 2$):

* **$n$-Input AND:** $Y = x_1 \cdot x_2 \cdots x_n = 1$ iff **all** inputs are `1`.
* **$n$-Input OR:** $Y = x_1 + x_2 + \dots + x_n = 1$ iff **at least one** input is `1`.
* **$n$-Input NAND:** $Y = \overline{x_1 \cdot x_2 \cdots x_n} = 0$ iff **all** inputs are `1`. *(Note: NAND is **not** associative: $\overline{(\overline{xy})z} \ne \overline{x(\overline{yz})}$.)*
* **$n$-Input NOR:** $Y = \overline{x_1 + x_2 + \dots + x_n} = 1$ iff **all** inputs are `0`. *(Note: NOR is also **not** associative.)*
* **$n$-Input XOR (Odd-Parity Function):** $Y = x_1 \oplus x_2 \oplus \dots \oplus x_n = 1$ iff an **odd** number of inputs are `1`.
* **$n$-Input XNOR:** $Y = \overline{x_1 \oplus x_2 \oplus \dots \oplus x_n} = 1$ iff an **even** number of inputs are `1` (for even $n$) or odd (for odd $n$); note that for $n \ge 3$, $n$-input XNOR is the complement of $n$-input XOR, **not** an all-inputs-equal detector.

### 2.2.5 Fan-in and fan-out

* **Fan-In:** The number of physical inputs to a single logic gate (e.g., a 4-input NAND gate has a fan-in of $4$). High fan-in increases series transistor stack height in CMOS, degrading propagation delay quadratically with fan-in; practical standard-cell libraries limit single-gate fan-in to $4$ or $5$.
* **Fan-Out:** The maximum number of standard gate inputs that a single gate output can reliably drive without violating guaranteed logic voltage thresholds ($V_{OH}, V_{OL}$) or maximum switching delay limits:
  * **DC Fan-Out (bipolar/TTL):** Determined by current sourcing/sinking ratios:

$$\text{Fan-Out}_{\text{DC}} = \min\left(\left\lfloor \frac{I_{OH,\max}}{I_{IH,\max}} \right\rfloor, \; \left\lfloor \frac{I_{OL,\max}}{I_{IL,\max}} \right\rfloor\right)$$

  * **AC Fan-Out (CMOS):** Because CMOS gate inputs draw virtually zero static DC current, DC fan-out is practically unlimited; instead, **AC fan-out** is bounded by total capacitive loading $C_{\text{load}} = N \cdot C_{\text{in}} + C_{\text{wire}}$ and the maximum allowable rise/fall propagation delay $t_{pd}$.

---

## 2.3 Theorems and Identities [Key]

All algebraic simplifications in switching algebra derive from Huntington's postulates. Every theorem below is presented in **dual pairs**.

| Theorem / Law Name | Primary Form | Dual Form |
| :--- | :--- | :--- |
| **Identity** | $x + 0 = x$ | $x \cdot 1 = x$ |
| **Null / Dominance** | $x + 1 = 1$ | $x \cdot 0 = 0$ |
| **Idempotence** | $x + x = x$ | $x \cdot x = x$ |
| **Involution (Double Negation)** | $\overline{(\overline{x})} = x$ | — |
| **Complementarity** | $x + \overline{x} = 1$ | $x \cdot \overline{x} = 0$ |
| **Commutativity** | $x + y = y + x$ | $x \cdot y = y \cdot x$ |
| **Associativity** | $(x + y) + z = x + (y + z)$ | $(x \cdot y) \cdot z = x \cdot (y \cdot z)$ |
| **Distributivity** | $x(y + z) = xy + xz$ | $x + yz = (x + y)(x + z)$ |
| **Absorption** | $x + xy = x$ | $x(x + y) = x$ |
| **Simplification (Adjacency)** | $xy + x\overline{y} = x$ | $(x + y)(x + \overline{y}) = x$ |
| **Elimination (Redundancy)** | $x + \overline{x}y = x + y$ | $x(\overline{x} + y) = xy$ |
| **Consensus** | $xy + \overline{x}z + yz = xy + \overline{x}z$ | $(x + y)(\overline{x} + z)(y + z) = (x + y)(\overline{x} + z)$ |
| **De Morgan's Laws** | $\overline{x + y} = \overline{x} \cdot \overline{y}$ | $\overline{x \cdot y} = \overline{x} + \overline{y}$ |

### 2.3.1 De Morgan generalization

By mathematical induction, De Morgan's laws extend from two variables to any $n$ variables ($n \ge 2$):

$$\overline{x_1 + x_2 + \dots + x_n} = \overline{x_1} \cdot \overline{x_2} \cdots \overline{x_n}$$

$$\overline{x_1 \cdot x_2 \cdots x_n} = \overline{x_1} + \overline{x_2} + \dots + \overline{x_n}$$

**Generalized De Morgan Theorem (Shannon's Complementation Theorem):** For *any* arbitrary Boolean expression $f(x_1, x_2, \dots, x_n, +, \cdot)$ constructed from variables, complements, $+$, and $\cdot$, its complement $\overline{f}$ is obtained by interchanging all $+$ and $\cdot$ operators (and $0 \leftrightarrow 1$) while complementing every literal:

$$\overline{f(x_1, x_2, \dots, x_n, +, \cdot)} = f(\overline{x_1}, \overline{x_2}, \dots, \overline{x_n}, \cdot, +)$$

### 2.3.2 Bubble pushing

**Bubble pushing** is the graphical schematic equivalent of De Morgan's laws. An inversion bubble at a gate terminal represents logical complementation ($\overline{X}$). Pushing a bubble across a gate body converts the gate between AND and OR while transferring the bubble to all opposite terminals:

* **NAND $\equiv$ Negative-Input OR:** $\overline{A \cdot B} = \overline{A} + \overline{B}$ (an AND gate with an output bubble equals an OR gate with input bubbles).
* **NOR $\equiv$ Negative-Input AND:** $\overline{A + B} = \overline{A} \cdot \overline{B}$ (an OR gate with an output bubble equals an AND gate with input bubbles).
* **Bubble Cancellation:** Two inversion bubbles placed in series along the same wire cancel algebraically by the Involution law ($\overline{\overline{X}} = X$).

![Figure 2.3](./assets/Figure-2.3.png)
> *Figure 2.3: Graphical De Morgan equivalences (Bubble Pushing) showing NAND $\leftrightarrow$ bubbled-input OR, NOR $\leftrightarrow$ bubbled-input AND, and wire bubble cancellation.*

### 2.3.3 Shannon expansion

**Shannon's Expansion Theorem** (also called Boole's expansion) decomposes any $n$-variable Boolean function $f(x_1, x_2, \dots, x_n)$ around a selected splitting variable $x_i$ into two $(n-1)$-variable **cofactors**:

$$f(x_1, \dots, x_i, \dots, x_n) = x_i \cdot f(x_1, \dots, 1, \dots, x_n) + \overline{x_i} \cdot f(x_1, \dots, 0, \dots, x_n)$$

Its dual (product) form is:

$$f(x_1, \dots, x_i, \dots, x_n) = \left[x_i + f(x_1, \dots, 0, \dots, x_n)\right] \cdot \left[\overline{x_i} + f(x_1, \dots, 1, \dots, x_n)\right]$$

where $f_{x_i} = f(\dots, 1, \dots)$ is the **positive cofactor** (evaluated at $x_i = 1$) and $f_{\overline{x_i}} = f(\dots, 0, \dots)$ is the **negative cofactor** (evaluated at $x_i = 0$).

**Hardware Significance:** Shannon expansion proves directly that any $n$-variable Boolean function can be implemented using a **2-to-1 Multiplexer** controlled by select line $x_i$ whose data inputs are $f_{\overline{x_i}}$ and $f_{x_i}$. Recursively expanding across all $n$ variables yields a multiplexer tree, a $2^n$-entry Look-Up Table (LUT), or a Binary Decision Diagram (BDD).

### 2.3.4 Proof techniques

Boolean identities are proven rigorously using one of three standard methods:

1. **Axiomatic / Algebraic Deduction:** Starting from one side of the identity and applying Huntington's postulates and previously proven theorems step by step until reaching the other side.
2. **Perfect Induction (Exhaustive Truth Table):** Evaluating both sides of an $n$-variable identity across all $2^n$ possible binary input combinations and verifying identical outputs in every row. Because switching algebra is finite ($|B| = 2$), exhaustive enumeration constitutes a complete mathematical proof.
3. **Shannon Cofactor Induction:** Splitting both sides with respect to one variable $x_1$ (checking $x_1 = 0$ and $x_1 = 1$) to reduce an $n$-variable proof to two $(n-1)$-variable proofs.


---

## 2.4 Boolean Functions

An $n$-variable **Boolean function** is a deterministic mapping $f: \{0, 1\}^n \to \{0, 1\}$ that assigns a single binary output value to every $n$-tuple of binary input variables $(x_{n-1}, \dots, x_1, x_0)$.

### 2.4.1 Truth tables

A **truth table** completely specifies an $n$-variable Boolean function by listing all $2^n$ distinct input combinations in ascending binary counting order from $0$ (`00...0`) to $2^n - 1$ (`11...1`), alongside the corresponding output value $f \in \{0, 1\}$ for each row. Two Boolean expressions represent the exact same Boolean function if and only if they produce identical truth tables.

### 2.4.2 Terms

* **Literal:** A single Boolean variable in either uncomplemented ($x_i$) or complemented ($\overline{x_i}$) form. An $n$-variable function has $2n$ possible literals.
* **Product Term (Cube):** A logical AND ($\cdot$) of one or more literals (e.g., $x_2 \overline{x_1} x_0$). A product term evaluates to `1` for a specific subspace of input combinations.
* **Sum Term (Clause):** A logical OR ($+$) of one or more literals (e.g., $x_2 + \overline{x_1} + x_0$). A sum term evaluates to `0` for a specific subspace of input combinations.
* **Minterm ($m_i$):** A **standard product term** containing **all $n$ variables**, each appearing exactly once (either complemented or uncomplemented). Minterm $m_i$ evaluates to `1` for **strictly one** input row $i$ and `0` for all other $2^n - 1$ rows.
* **Maxterm ($M_i$):** A **standard sum term** containing **all $n$ variables**, each appearing exactly once. Maxterm $M_i$ evaluates to `0` for **strictly one** input row $i$ and `1` for all other $2^n - 1$ rows.

### 2.4.3 Minterm/maxterm numbering

For row index $i \in \{0, 1, \dots, 2^n - 1\}$ with binary representation $(b_{n-1} b_{n-2} \dots b_1 b_0)_2$:

* **Minterm $m_i$:** Variable $x_k$ appears **uncomplemented** ($x_k$) if $b_k = 1$, and **complemented** ($\overline{x_k}$) if $b_k = 0$.
* **Maxterm $M_i$:** Variable $x_k$ appears **uncomplemented** ($x_k$) if $b_k = 0$, and **complemented** ($\overline{x_k}$) if $b_k = 1$.

By De Morgan's theorem, minterm $m_i$ and maxterm $M_i$ are exact logical complements for every index $i$:

$$M_i = \overline{m_i} \qquad \text{and} \qquad m_i = \overline{M_i}$$

| Row Index ($i$) | $A$ | $B$ | $C$ | Minterm ($m_i$) | Maxterm ($M_i$) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $0$ | $0$ | $0$ | $0$ | $m_0 = \overline{A}\,\overline{B}\,\overline{C}$ | $M_0 = A + B + C$ |
| $1$ | $0$ | $0$ | $1$ | $m_1 = \overline{A}\,\overline{B}\,C$ | $M_1 = A + B + \overline{C}$ |
| $2$ | $0$ | $1$ | $0$ | $m_2 = \overline{A}\,B\,\overline{C}$ | $M_2 = A + \overline{B} + C$ |
| $3$ | $0$ | $1$ | $1$ | $m_3 = \overline{A}\,B\,C$ | $M_3 = A + \overline{B} + \overline{C}$ |
| $4$ | $1$ | $0$ | $0$ | $m_4 = A\,\overline{B}\,\overline{C}$ | $M_4 = \overline{A} + B + C$ |
| $5$ | $1$ | $0$ | $1$ | $m_5 = A\,\overline{B}\,C$ | $M_5 = \overline{A} + B + \overline{C}$ |
| $6$ | $1$ | $1$ | $0$ | $m_6 = A\,B\,\overline{C}$ | $M_6 = \overline{A} + \overline{B} + C$ |
| $7$ | $1$ | $1$ | $1$ | $m_7 = A\,B\,C$ | $M_7 = \overline{A} + \overline{B} + \overline{C}$ |

### 2.4.4 Canonical SOP and POS

Every Boolean function can be written in two unique, standardized **canonical forms**:

1. **Canonical Sum-of-Products (SOP) / Disjunctive Normal Form (DNF):** The logical OR of all minterms $m_i$ for which $f = 1$ (the **ON-set**):

$$f(x_{n-1}, \dots, x_0) = \sum_{i \in \text{ON}} m_i = \sum m(i_1, i_2, \dots, i_k)$$

2. **Canonical Product-of-Sums (POS) / Conjunctive Normal Form (CNF):** The logical AND of all maxterms $M_i$ for which $f = 0$ (the **OFF-set**):

$$f(x_{n-1}, \dots, x_0) = \prod_{j \in \text{OFF}} M_j = \prod M(j_1, j_2, \dots, j_{2^n - k})$$

*(Note: A general SOP or POS expression need not contain every variable in every term; it is **canonical** only when every product term is a full minterm or every sum term is a full maxterm.)*

### 2.4.5 Conversions

Because the ON-set and OFF-set partition the universal index set $U = \{0, 1, \dots, 2^n - 1\}$:

1. **Canonical SOP $\leftrightarrow$ Canonical POS:** Replace $\sum m(\mathcal{S})$ with $\prod M(U \setminus \mathcal{S})$ (and vice versa).
2. **Non-Canonical SOP $\to$ Canonical SOP:** For any product term missing variable $x_k$, multiply the term by $(x_k + \overline{x_k}) = 1$ and expand distributively until every term contains all $n$ variables; remove duplicate minterms via idempotence ($m_i + m_i = m_i$).
3. **Non-Canonical POS $\to$ Canonical POS:** For any sum term missing variable $x_k$, add $(x_k \cdot \overline{x_k}) = 0$ and apply $A + BC = (A + B)(A + C)$ until every sum term contains all $n$ variables; remove duplicate maxterms via $M_i \cdot M_i = M_i$.

### 2.4.6 Counting functions

An $n$-variable truth table has $N = 2^n$ distinct rows. Because each row can independently be assigned an output of either `0` or `1`, the total number of distinct Boolean functions of $n$ variables is:

$$|\mathcal{F}_n| = 2^{2^n}$$

| Number of Variables ($n$) | Truth Table Rows ($2^n$) | Total Distinct Boolean Functions ($2^{2^n}$) |
| :---: | :---: | :---: |
| $1$ | $2$ | $2^2 = 4$ |
| $2$ | $4$ | $2^4 = 16$ |
| $3$ | $8$ | $2^8 = 256$ |
| $4$ | $16$ | $2^{16} = 65{,}536$ |
| $5$ | $32$ | $2^{32} = 4{,}294{,}967{,}296$ |

* **Self-Dual Functions:** A function satisfying $f^D = f$ has symmetric complementary pairs of rows ($f(x) = \overline{f(\overline{x})}$), leaving $2^{n-1}$ independent choices; thus there are $2^{2^{n-1}}$ self-dual functions of $n$ variables.

### 2.4.7 Complementing a function

Taking the logical complement $\overline{f}$ swaps the ON-set and OFF-set of $f$:

$$\text{If } f = \sum m(\mathcal{S}), \quad \text{then } \overline{f} = \sum m(U \setminus \mathcal{S}) = \prod M(\mathcal{S})$$

In algebraic form, $\overline{f}$ is formed directly by taking the dual of $f$ and complementing every literal (Section 2.3.1).

### 2.4.8 Don't-cares

In practical systems, certain input combinations either **never occur** (e.g., invalid BCD codes `1010`–`1111`) or occur only when the circuit's output is **ignored** by downstream logic. Such input rows form the **DC-set (Don't-Care set)**, denoted $d(\dots)$ or $X$ in truth tables:

$$f = \sum m(\text{ON-set}) + \sum d(\text{DC-set})$$

During logic synthesis, the designer may assign each don't-care row independently to either `0` or `1`—whichever yields a simpler, lower-cost gate network.

### 2.4.9 Logic synthesis from a truth table

Synthesizing a gate-level circuit from a behavioral specification follows a systematic pipeline:

```mermaid
flowchart LR
    A["Behavioral Specification"] --> B["Truth Table ON OFF DC Sets"]
    B --> C["Canonical SOP or POS"]
    C --> D["Boolean Simplification"]
    D --> E["Technology Gate Mapping"]
```

1. Identify all input variables and output variables, and construct the truth table.
2. Express each output in canonical SOP (if the ON-set is smaller) or canonical POS (if the OFF-set is smaller).
3. Simplify the canonical expression using Boolean theorems, K-maps, or CAD algorithms.
4. Implement the minimized equation using available physical logic gates.

### 2.4.10 Majority and threshold functions

* **Majority Function ($\text{MAJ}_n$):** For an odd number of variables $n = 2k + 1$, $\text{MAJ}_n(x_1, \dots, x_n) = 1$ if and only if at least $k + 1$ inputs are `1`. For $n = 3$:

$$\text{MAJ}_3(A, B, C) = AB + BC + AC$$

  *(Used directly as the carry-out function of a 1-bit full adder and in Triple Modular Redundancy fault-tolerant voting circuits.)*

* **Threshold Function:** A general $n$-variable Boolean function is a **linear threshold function** if there exist real weights $w_1, \dots, w_n$ and a threshold $T$ such that:

$$f(x_1, \dots, x_n) = 1 \iff \sum_{i=1}^{n} w_i x_i \ge T$$

  Every threshold function is **unate** (monotonically non-decreasing or non-increasing in each variable); functions such as XOR ($A \oplus B$) are **not** linearly separable and therefore cannot be realized as a single threshold gate.

---


![Figure 2.6](./assets/Figure-2.6.png)
> *Figure 2.6: Canonical Sum-of-Products (minterm $m_i$) and Product-of-Sums (maxterm $M_i$) two-level gate realizations derived directly from a truth table.*

## 2.5 Functional Completeness and Universal Gates

A set of logical operators $\mathcal{G}$ is **functionally complete** (or **universal**) if *every* Boolean function of any number of variables can be constructed using only gates from $\mathcal{G}$.

### 2.5.1 NAND and NOR are universal

Since every Boolean function has a canonical SOP expression built purely from $\{\text{AND}, \text{OR}, \text{NOT}\}$, proving that a single gate type can synthesize NOT, AND, and OR proves its universality:

1. **NAND Universality:**
   * **NOT:** $\overline{A} = \overline{A \cdot A} = \text{NAND}(A, A)$ (tie inputs together, or tie one input to `1`).
   * **AND:** $A \cdot B = \overline{\overline{A \cdot B}} = \text{NAND}\big(\text{NAND}(A, B), \, \text{NAND}(A, B)\big)$.
   * **OR:** $A + B = \overline{\overline{A} \cdot \overline{B}} = \text{NAND}\big(\text{NAND}(A, A), \, \text{NAND}(B, B)\big)$.

2. **NOR Universality:**
   * **NOT:** $\overline{A} = \overline{A + A} = \text{NOR}(A, A)$ (tie inputs together, or tie one input to `0`).
   * **OR:** $A + B = \overline{\overline{A + B}} = \text{NOR}\big(\text{NOR}(A, B), \, \text{NOR}(A, B)\big)$.
   * **AND:** $A \cdot B = \overline{\overline{A} + \overline{B}} = \text{NOR}\big(\text{NOR}(A, A), \, \text{NOR}(B, B)\big)$.

![Figure 2.4](./assets/Figure-2.4.png)
> *Figure 2.4: Synthesis of NOT, AND, and OR primitives using only 2-input NAND gates (top row) and only 2-input NOR gates (bottom row).*

### 2.5.2 Two-level NAND-NAND

Any minimized **SOP** expression $F = P_1 + P_2 + \dots + P_k$ maps directly to a **two-level NAND-NAND** network with no increase in gate levels by applying double involution and De Morgan's law:

$$F = P_1 + P_2 + \dots + P_k = \overline{\overline{P_1 + P_2 + \dots + P_k}} = \overline{\overline{P_1} \cdot \overline{P_2} \cdots \overline{P_k}}$$

Each product term $P_j$ becomes a first-level NAND gate ($\overline{P_j}$), and the final OR gate becomes a second-level NAND gate. Any single-literal product term $x_i$ enters the second-level NAND gate complemented as $\overline{x_i}$.

*(Dually, any minimized **POS** expression $F = S_1 \cdot S_2 \cdots S_k = \overline{\overline{S_1} + \overline{S_2} + \dots + \overline{S_k}}$ maps directly to a **two-level NOR-NOR** network.)*

### 2.5.3 Mixed-logic design

**Mixed-logic design** separates the **functional logic specification** (AND/OR/NOT operations) from the **physical signal assertion polarity** (active-high vs. active-low wires):

* Signals are labeled with polarity suffixes (e.g., `RESET_H` for active-high, `RESET_L` for active-low).
* Gates are drawn using the distinctive shape (AND or OR) that matches the designer's conceptual Boolean operation, placing inversion bubbles wherever signal polarities mismatch.
* By De Morgan's bubble-pushing rules (Section 2.3.2), every physical NAND/NOR gate is read directly as either an active-high or active-low AND/OR gate without algebraic re-derivation.

### 2.5.4 Complete operator sets

By **Post's Functional Completeness Theorem**, a set of Boolean functions $\mathcal{G}$ is functionally complete if and only if $\mathcal{G}$ contains at least one function outside each of Post's five maximal clones:

1. **Truth-preserving ($0$-falsifying):** Does not map all-`1`s to `1` ($f(1,\dots,1) = 0$).
2. **Falsity-preserving ($0$-preserving):** Does not map all-`0`s to `0` ($f(0,\dots,0) = 1$).
3. **Linear (affine):** Cannot be written as $c_0 \oplus c_1 x_1 \oplus \dots \oplus c_n x_n$.
4. **Monotone:** Not monotonically non-decreasing ($x \le y \implies f(x) \le f(y)$).
5. **Self-dual:** $f^D \ne f$.

| Operator Set | Functionally Complete? | Reason (Post's Criterion) |
| :--- | :---: | :--- |
| $\{\text{AND}, \text{OR}, \text{NOT}\}$ | **Yes** | Standard universal basis |
| $\{\text{AND}, \text{NOT}\}$ | **Yes** | Generates OR via De Morgan |
| $\{\text{OR}, \text{NOT}\}$ | **Yes** | Generates AND via De Morgan |
| $\{\text{NAND}\}$ or $\{\text{NOR}\}$ | **Yes** | Violates all 5 clones individually (sole 2-input universal gates) |
| $\{\text{AND}, \text{XOR}, 1\}$ | **Yes** | Algebraic Normal Form (Zhegalkin polynomials) |
| $\{\text{2:1 MUX}\}$ | **Yes** | Implements Shannon expansion directly (with constants $0, 1$) |
| $\{\text{AND}, \text{OR}\}$ | **No** | Both preserve $0$, preserve $1$, and are monotone (cannot invert) |
| $\{\text{XOR}, \text{NOT}\}$ | **No** | Both are linear (affine); cannot generate non-linear AND |

---


![Figure 2.7](./assets/Figure-2.7.png)
> *Figure 2.7: Beginner gate reference showing IEEE symbol, Boolean expression, truth table, and input/output timing waveform side-by-side for NOT, AND, OR, NAND, NOR, XOR, and XNOR.*

## 2.6 Other Operations

Out of the $2^{2^2} = 16$ distinct two-variable Boolean functions, several specialized binary operators play essential roles in arithmetic, parity, and formal verification.

### 2.6.1 XOR/XNOR identities

* **Exclusive-OR (XOR, $\oplus$):** Evaluates to `1` iff its inputs differ:

$$x \oplus y = x\overline{y} + \overline{x}y = (x + y)(\overline{x} + \overline{y})$$

* **Exclusive-NOR (XNOR / Equivalence, $\odot$):** Evaluates to `1` iff its inputs are equal:

$$x \odot y = \overline{x \oplus y} = xy + \overline{x}\,\overline{y} = (x + \overline{y})(\overline{x} + y)$$

#### Fundamental XOR / XNOR Algebraic Identities

1. **Identity & Null:** $x \oplus 0 = x$, $\quad x \oplus 1 = \overline{x}$ (controllable inverter).
2. **Self-Inverse & Nilpotence:** $x \oplus x = 0$, $\quad x \oplus \overline{x} = 1$.
3. **Commutativity & Associativity:** $x \oplus y = y \oplus x$, $\quad (x \oplus y) \oplus z = x \oplus (y \oplus z)$.
4. **Distributivity of AND over XOR:** $x \cdot (y \oplus z) = (x \cdot y) \oplus (x \cdot z)$.
5. **Complementation:** $\overline{x \oplus y} = \overline{x} \oplus y = x \oplus \overline{y} = x \odot y$.
6. **Cancellation:** $x \oplus y = x \oplus z \implies y = z$.

### 2.6.2 Applications

* **Binary Addition:** Half-adder sum $S = A \oplus B$; full-adder sum $S = A \oplus B \oplus C_{\text{in}}$.
* **Parity Generation & Checking:** Cascaded XOR trees compute odd/even parity across multi-bit data buses.
* **Equality Comparators:** Two $n$-bit words $A$ and $B$ are equal iff $\text{EQ} = \prod_{i=0}^{n-1} (A_i \odot B_i) = 1$.
* **Programmable Inversion & Encryption:** In a 2's complement adder/subtractor, $B_i \oplus \text{SUB}$ passes $B_i$ unchanged when $\text{SUB}=0$ and inverts $B_i$ when $\text{SUB}=1$. In stream ciphers and LFSRs, XOR provides reversible bitwise mixing.

### 2.6.3 Implication and inhibition

* **Implication ($x \to y$):** Evaluates to `0` iff $x = 1$ and $y = 0$:

$$x \to y = \overline{x} + y$$

  *(Note: Implication is neither commutative nor associative; $\{\to, 0\}$ is functionally complete.)*

* **Inhibition ($x \not\leftarrow y$):** Evaluates to `1` iff $x = 1$ and $y = 0$ (input $y$ *inhibits* output $x$):

$$f(x, y) = x \cdot \overline{y}$$

### 2.6.4 Boolean difference

The **Boolean difference** (or **Boolean derivative**) of a function $f(x_1, \dots, x_i, \dots, x_n)$ with respect to variable $x_i$ measures the sensitivity of $f$ to a transition in $x_i$:

$$\frac{\partial f}{\partial x_i} = f(x_1, \dots, 0, \dots, x_n) \oplus f(x_1, \dots, 1, \dots, x_n) = f_{\overline{x_i}} \oplus f_{x_i}$$

* $\frac{\partial f}{\partial x_i} = 1$ for those input assignments of the remaining variables where toggling $x_i$ causes output $f$ to toggle (**sensitized path**).
* $\frac{\partial f}{\partial x_i} = 0$ where $f$ is independent of $x_i$ (**masked path**).
* **Application:** Forms the mathematical basis of **Automatic Test Pattern Generation (ATPG)** and stuck-at fault propagation in VLSI testing (Chapter 19).

---

## 2.7 Integrated Circuits and Logic Notation

Physical logic gates are fabricated on monolithic silicon **Integrated Circuits (ICs)** and modeled across schematic, timing, and hardware description levels.

### 2.7.1 SSI, MSI, LSI, VLSI classification

Integrated circuits are historically classified by transistor/gate integration density per die:

| Integration Scale | Acronym | Approximate Gate Count | Representative Components |
| :--- | :--- | :--- | :--- |
| **Small-Scale Integration** | **SSI** | $1$ to $10$ gates | Basic logic gates (`7400` quad NAND, `7404` hex inverter), single flip-flops |
| **Medium-Scale Integration** | **MSI** | $10$ to $100$ gates | Decoders (`74138`), multiplexers (`74151`), 4-bit adders (`7483`), counters (`74163`) |
| **Large-Scale Integration** | **LSI** | $100$ to $10{,}000$ gates | Small memories, ALUs (`74181`), early 8-bit microprocessors (`8080`, `6502`) |
| **Very Large-Scale Integration** | **VLSI** | $10^4$ to $10^7$ gates | 32-bit CPUs, DSPs, early FPGAs |
| **Ultra Large-Scale Integration** | **ULSI / SoC** | $> 10^7$ gates ($> 10^9$ transistors) | Modern multi-core processors, GPUs, System-on-Chip devices |

### 2.7.2 7400/5400 series numbering

The industry-standard **7400/5400 logic series** follows a structured part-numbering convention: `Prefix + Temperature Prefix + Subfamily Code + Function Code + Package Suffix` (e.g., `SN74HC00N`):

1. **Temperature Grade Prefix:**
   * **`74`:** Commercial grade ($0^\circ\text{C}$ to $+70^\circ\text{C}$, $V_{CC} = 5.0\text{ V} \pm 5\%$ for TTL).
   * **`54`:** Military / aerospace grade ($-55^\circ\text{C}$ to $+125^\circ\text{C}$, $V_{CC} = 5.0\text{ V} \pm 10\%$, ceramic hermetic packaging).
2. **Logic Subfamily Code:**
   * *(None)*: Standard original bipolar TTL (`7400`).
   * `LS`: Low-Power Schottky TTL (`74LS00`).
   * `HC` / `HCT`: High-Speed CMOS / TTL-compatible input thresholds (`74HC00`, `74HCT00`).
   * `AC` / `ACT`: Advanced High-Speed CMOS (`74AC00`).
   * `LVC` / `AHC`: Low-Voltage CMOS ($1.65\text{ V}$–$3.6\text{ V}$, `74LVC00`).
3. **Function Number (Common SSI Pinouts):**
   * `00`: Quad 2-input NAND
   * `02`: Quad 2-input NOR
   * `04`: Hex Inverter (NOT)
   * `08`: Quad 2-input AND
   * `32`: Quad 2-input OR
   * `86`: Quad 2-input XOR

### 2.7.3 Gate-level HDL primitives

Hardware Description Languages (Verilog / SystemVerilog) provide built-in **gate-level primitives** whose first port is always the output (or outputs, for `buf`/`not`), followed by one or more input ports:

```verilog
// Built-in structural gate primitives in Verilog/SystemVerilog
and  u_and  (y_and,  a, b, c);   // 3-input AND:  y_and  = a & b & c
or   u_or   (y_or,   a, b);      // 2-input OR:   y_or   = a | b
nand u_nand (y_nand, a, b);      // 2-input NAND: y_nand = ~(a & b)
nor  u_nor  (y_nor,  a, b);      // 2-input NOR:  y_nor  = ~(a | b)
xor  u_xor  (y_xor,  a, b);      // 2-input XOR:  y_xor  = a ^ b
xnor u_xnor (y_xnor, a, b);      // 2-input XNOR: y_xnor = ~(a ^ b)
not  u_not  (y_inv,  a);         // Inverter:     y_inv  = ~a
bufif1 u_tri (bus,   data, en);  // Tri-state buffer (active-high enable)
```

### 2.7.4 Timing diagrams of gates

An ideal Boolean gate responds instantaneously to input changes. In physical hardware, waveforms are plotted against time on a **timing diagram** showing causal transitions, propagation delays, and finite rise/fall slopes.

![Figure 2.5](./assets/Figure-2.5.png)
> *Figure 2.5: Gate timing diagram showing input waveform $A(t)$ and delayed, finite-slope inverter output waveform $Y(t)$ with $50\%$ voltage crossing points defining $t_{pHL}$ and $t_{pLH}$, as well as $10\%\text{--}90\%$ rise ($t_r$) and fall ($t_f$) transition times.*

### 2.7.5 Gate propagation delay (introduction)

**Propagation delay** ($t_{pd}$) is the finite time interval required for a change at a gate's input to produce a valid corresponding change at its output, measured between the **$50\%$ voltage transition points** of the input and output waveforms:

* **$t_{pHL}$ (High-to-Low Propagation Delay):** Time from the $50\%$ point of the triggering input transition to the $50\%$ point of the output falling from HIGH to LOW.
* **$t_{pLH}$ (Low-to-High Propagation Delay):** Time from the $50\%$ point of the triggering input transition to the $50\%$ point of the output rising from LOW to HIGH.
* **Average Propagation Delay ($t_{pd}$):**

$$t_{pd} = \frac{t_{pHL} + t_{pLH}}{2}$$

Because physical pull-up (PMOS) and pull-down (NMOS) drive strengths differ, $t_{pHL}$ and $t_{pLH}$ are generally unequal. Finite gate propagation delays govern the maximum operating clock frequency of synchronous systems and create transient glitches (**hazards**) in combinational circuits (examined in Chapters 3 and 5).

---

[[INDEX|← Syllabus]] | [[01-Number-Systems-And-Codes|← Previous]] | [[03-Simplification-And-Minimization|Next →]] | [[CHEATSHEET|Cheat Sheet]]
