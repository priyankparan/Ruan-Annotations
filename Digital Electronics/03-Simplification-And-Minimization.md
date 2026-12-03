---
subject: "Digital Electronics"
topic: 3
status: figures-pending
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[02-Boolean-Algebra-And-Logic-Gates|← Previous]] | [[04-Electrical-Implementation-And-Logic-Families|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 3. Simplification and Minimization

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Simplification and Minimization))
    Cost Criteria
      Gate and Literal Metrics
      Two-Level vs Multi-Level
      Area Delay Power Objectives
    Karnaugh Maps
      Gray-Code Grid Structure
      Grouping and Implicant Rules
      SOP and POS Extraction
      Dont-Cares
      5-Variable and 6-Variable Maps
      Map-Entered Variables
    Quine-McCluskey Method
      Tabular Prime Implicant Generation
      Prime Implicant Cover Chart
      Petrick Method and Dominance
    Multi-Output and Multi-Level
      Shared Product Terms
      Factoring and Kernel Extraction
      Espresso Heuristic
      Binary Decision Diagrams
      Technology Mapping
    Combinational Hazards
      Static and Dynamic Glitches
      K-Map Detection and Redundant Cover
    Alternative Gate Implementations
      Multi-Level NAND and NOR
      AOI and OAI Complex Gates
      XOR and Parity Patterns on K-Maps
```

## 3.1 Cost Criteria

Canonical Sum-of-Products (SOP) and Product-of-Sums (POS) expressions represent Boolean functions uniquely, but they are rarely optimal for physical hardware implementation because each minterm or maxterm requires a full-width $n$-input gate. **Logic minimization** transforms a Boolean specification into an algebraically equivalent expression that minimizes physical hardware cost while preserving exact input-output behavior.

### 3.1.1 Metrics

Before optimizing a logic network, the designer must define a quantitative **cost function**:

1. **Literal Count ($L$):** Total number of variable appearances (complemented or uncomplemented) across the entire expression. For example, $F = \overline{A}B + A\overline{C} + BC$ has $L = 6$ literals. Literal count directly approximates total transistor count in static CMOS (roughly $2$ transistors per literal in a single stage) and total wiring complexity.
2. **Gate Input Count ($G_{\text{in}}$):** Total number of inputs across all logic gates in the network (including inputs to the second-level collector gate and any input inverters, if counted). $G_{\text{in}}$ correlates directly with silicon area and capacitive loading.
3. **Gate Count ($G$):** Total number of discrete logic gates (critical in SSI/MSI board-level design).
4. **Logic Depth / Levels ($D$):** Maximum number of gates along any path from a primary input to a primary output. Logic depth directly bounds worst-case **propagation delay** ($t_{pd}$).

### 3.1.2 Two-level vs. multi-level

* **Two-Level Logic (SOP / POS):** Every path from primary inputs to outputs passes through at most **two** levels of gates (e.g., AND-OR, NAND-NAND, OR-AND, or NOR-NOR, assuming complemented inputs are available).
  * *Advantages:* Predictable, minimal propagation delay ($2 \, t_{pd}$); exact global minimization algorithms exist (K-maps, Quine-McCluskey).
  * *Disadvantages:* High fan-in requirements and exponential gate/literal explosion for functions such as $n$-bit parity ($2^{n-1}$ product terms in two-level SOP) or adders.
* **Multi-Level Logic:** Allows arbitrary nesting of AND, OR, NAND, NOR, and XOR stages ($D \ge 3$) via algebraic factoring and common-subexpression sharing.
  * *Advantages:* Dramatically reduces literal count, fan-in, and silicon area; fits standard-cell libraries whose single-gate fan-in is capped at $4$ or $5$.
  * *Disadvantages:* Longer critical-path delay ($D \cdot t_{pd}$) and increased vulnerability to timing hazards; exact minimization is computationally intractable ($\text{NP}$-hard), requiring heuristic CAD algorithms.

| Attribute | Two-Level Implementation | Multi-Level Implementation |
| :--- | :--- | :--- |
| **Logic Depth ($D$)** | Fixed at $2$ gate levels | Arbitrary ($D \ge 3$) |
| **Propagation Delay** | Minimum, uniform latency | Higher along critical paths |
| **Literal / Area Cost** | Often exponential for arithmetic/parity | Compact via factoring and sharing |
| **Gate Fan-In** | Unbounded (up to $n$ inputs) | Bounded (typically $\le 4$ inputs) |
| **Optimization Method** | Exact (K-Map, Quine-McCluskey) | Heuristic (Espresso, kernel extraction) |

### 3.1.3 Design objectives

Practical synthesis balances the competing **PPA (Power, Performance, Area)** triad:

* **Minimum Area:** Minimizing literal count $L$ and gate count $G$ reduces silicon die cost and static leakage power.
* **Maximum Speed (Performance):** Minimizing logic depth $D$ and fan-out along the critical path maximizes clock frequency.
* **Minimum Power / Energy:** Reducing total switched capacitance ($\alpha C_L V_{DD}^2 f$) by minimizing gate count and eliminating glitching transitions (hazards).

---

## 3.2 Karnaugh Maps

Introduced by Maurice Karnaugh in 1953 (extending Edward Veitch's 1952 charts), a **Karnaugh Map (K-map)** is a two-dimensional topological reorganization of a truth table that exploits human visual pattern recognition to apply the Boolean adjacency theorem ($XY + X\overline{Y} = X$) geometrically.

### 3.2.1 Structure

An $n$-variable K-map contains $2^n$ cells, one corresponding to each minterm $m_i$ ($0 \le i \le 2^n - 1$). Crucially, rows and columns are indexed using **Gray code** (`00, 01, 11, 10`) rather than standard binary counting order:

* **Geometric Adjacency Property:** Any two cells sharing a common edge (horizontally or vertically), as well as cells on opposite outer edges (**toroidal wrap-around**: top row adjacent to bottom row, leftmost column adjacent to rightmost column), differ in **strictly one input variable**.
* Combining two adjacent `1`-cells eliminates the single variable that changes between them, reducing a product term from $n$ literals to $n - 1$ literals.

![Figure 3.1](./assets/Figure-3.1.png)
> *Figure 3.1: Cell layouts and minterm index assignments for 2-variable ($2 \times 2$), 3-variable ($2 \times 4$), and 4-variable ($4 \times 4$) Karnaugh maps showing Gray-code axis ordering and edge wrap-around adjacency.*

### 3.2.2 Grouping rules

To obtain a valid, minimal SOP expression from a K-map, rectangular groups (**loops**) of `1`-cells must obey five strict rules:

1. **Power-of-Two Group Sizes:** Every loop must contain exactly $2^k$ cells ($1, 2, 4, 8, 16, \dots$). A group of size $2^k$ in an $n$-variable map eliminates $k$ variables and yields a product term of $n - k$ literals.
2. **Rectangular / Hypercube Geometry:** Groups must be rectangular (or square) blocks of cells; diagonal or L-shaped groupings are invalid because they do not correspond to single product terms.
3. **Wrap-Around Allowed:** Loops may wrap across the top/bottom edges, left/right edges, and all four corners simultaneously (e.g., the four corner cells of a 4-variable map form a valid group of $4$ cells corresponding to $\overline{B}\,\overline{D}$).
4. **Maximal Loop Size:** Always make each loop as **large** as possible ($2^k$ maximized) to eliminate the maximum number of literals per product term.
5. **Minimum Loop Count & Complete Coverage:** Every `1`-cell in the ON-set must be covered by at least one loop, no `0`-cell may ever be included, and the total number of loops must be minimized (overlapping loops are permitted whenever they enable a larger group).

### 3.2.3 Implicant terminology

Formal minimization theory defines a precise hierarchy of product terms (cubes) for a Boolean function $f$:

* **Implicant ($P$):** Any single product term $P$ such that $P = 1 \implies f = 1$ (i.e., every minterm covered by $P$ belongs to the ON-set or DC-set of $f$; $P$ covers zero `0`-cells). Every individual `1`-cell and every valid K-map loop is an implicant.
* **Prime Implicant (PI):** An implicant $P$ that **cannot be combined** with any other implicant to eliminate another literal (geometrically, a K-map loop that is **not completely contained** inside any single larger valid loop).
* **Essential Prime Implicant (EPI):** A prime implicant that covers **at least one ON-set minterm** $m^*$ that is **not covered by any other prime implicant**. Every EPI **must** be included in *every* minimal two-level SOP cover of $f$.
* **Redundant (Non-Essential) Prime Implicant:** A prime implicant whose covered minterms are all already covered by other selected prime implicants; it is omitted from the minimal cover.
* **Selective (Secondary) Prime Implicant:** A non-essential prime implicant needed to cover residual minterms not covered by the EPIs (often presenting two or more equally minimal tie-breaking choices).

### 3.2.4 Procedure

1. Plot `1`s for all ON-set minterms, `X` (or `d`) for all don't-care minterms, and `0`s in all remaining cells.
2. Identify **all** Prime Implicants (all maximal valid $2^k$-cell rectangles containing `1`s and `X`s, with at least one `1`).
3. Scan every ON-set `1`-cell: if a `1`-cell belongs to **only one** Prime Implicant, mark that PI as an **Essential Prime Implicant (EPI)** and select it immediately.
4. Select the minimum number of remaining Prime Implicants required to cover any `1`-cells not yet covered by the EPIs.
5. For each selected loop, write its product term by retaining only those variables that remain **constant** across all cells in the loop (`1` $\to$ uncomplemented variable $x_i$, `0` $\to$ complemented variable $\overline{x_i}$), and sum (OR) all selected product terms.

### 3.2.5 POS from K-map

A minimal **Product-of-Sums (POS)** expression is obtained directly from the same K-map by grouping the **`0`-cells (OFF-set)** instead of the `1`-cells:

1. Form maximal $2^k$-cell loops covering all `0`-cells (using `X`s if they enlarge a loop of `0`s) to obtain a minimal SOP expression for the complemented function $\overline{f}$.
2. Apply **De Morgan's Law** to complement $\overline{f}$ back to $f = \overline{(\overline{f})}$: each product term of `0`s becomes a **sum term** in which a variable constant at `0` appears **uncomplemented** ($x_i$) and a variable constant at `1` appears **complemented** ($\overline{x_i}$), and all sum terms are multiplied (ANDed) together.

### 3.2.6 Don't-cares

Don't-care cells (`X`) act as wildcards during K-map grouping:

* Include an `X` inside a loop **if and only if** doing so increases the loop size to a larger power of two ($2^k \to 2^{k+1}$), thereby eliminating an additional literal.
* **Never** form a loop consisting *exclusively* of `X` cells (which would add an unnecessary gate without covering any required `1`-cell).
* An `X` covered by a selected loop is effectively assigned `1` in SOP (or `0` in POS); any uncovered `X` defaults to `0` in SOP (or `1` in POS).

### 3.2.7 5- and 6-variable maps

Because a two-dimensional plane supports direct edge adjacency in at most four variables ($2 \times 2$ per axis), higher-variable K-maps use **stacked planes**:

* **5-Variable K-Map ($2^5 = 32$ cells):** Drawn as **two side-by-side $4 \times 4$ maps**—one layer for $A = 0$ (minterms $0$–$15$) and one layer for $A = 1$ (minterms $16$–$31$). Two cells are adjacent if they are adjacent within the same $4 \times 4$ plane **or** occupy the exact same row-column coordinate in both planes (eliminating variable $A$).
* **6-Variable K-Map ($2^6 = 64$ cells):** Drawn as a **$2 \times 2$ grid of four $4 \times 4$ maps** indexed by $(A, B) \in \{00, 01, 11, 10\}$ in Gray-code order. Cells at identical $(C, D, E, F)$ coordinates across horizontally or vertically adjacent planes are adjacent.

![Figure 3.2](./assets/Figure-3.2.png)
> *Figure 3.2: 5-variable Karnaugh map represented as two stacked $4 \times 4$ planes ($A = 0$ and $A = 1$), illustrating inter-plane vertical adjacency between corresponding coordinates.*

### 3.2.8 Map-entered variables (MEV)

**Map-Entered Variables (MEV)** compress an $(n + k)$-variable function onto a smaller $n$-variable K-map by allowing cell entries to contain expressions of the remaining $k$ variables (`0`, `1`, `X`, $V$, $\overline{V}$) rather than purely constants (`0`, `1`, `X`). This technique applies Shannon's expansion directly inside K-map cells:

1. **SOP Extraction via MEV:**
   * **Pass 1 (Constants):** Set all map-entered variables to `0` and group all `1`-cells (treating `X` as don't-care) to extract product terms independent of the entered variables.
   * **Pass 2 (Entered Literals):** For each map-entered literal $V_j$ (and $\overline{V_j}$), group cells containing $V_j$ together with existing `1`-cells and `X`-cells (treating already-covered `1`-cells as don't-cares `X`), and multiply the resulting loop's product term by $V_j$.


---

## 3.3 Quine-McCluskey Method

### 3.3.1 Why it exists

Karnaugh maps rely on visual geometric adjacency and become impractical beyond $5$ or $6$ variables. Developed by Willard Quine (1952) and Edward McCluskey (1956), the **Quine-McCluskey (Q-M) tabular method** is an exact, algorithmic, computer-executable procedure that finds **all Prime Implicants** and an **exact minimal two-level cover** for an arbitrary number of variables $n$.

### 3.3.2 Step 1: group minterms

List all ON-set minterms and DC-set minterms in binary form, and partition them into groups sorted by their **Hamming weight** (index $w =$ number of `1`s in the binary representation, from $w = 0$ up to $w = n$). Because two cubes can combine iff they differ in **exactly one bit position**, comparisons are needed **only between adjacent weight groups** ($w$ and $w + 1$).

### 3.3.3 Step 2: combine terms

1. Compare every term in group $w$ with every term in group $w + 1$.
2. Whenever two terms match in all positions except one (one has `0` and the other has `1` in bit position $k$), combine them into a new cube in the next column with a dash `-` (don't-care literal) at position $k$, and place a checkmark (`✓`) next to both parent terms.
3. Repeat this pairwise matching on the newly generated cubes (requiring dashes `-` to align in identical bit positions and differing in exactly one remaining `0`/`1` bit) until no further combinations are possible.
4. Every term across all columns that remains **unchecked** is a **Prime Implicant (PI)**.

### 3.3.4 Step 3: prime implicant chart

Construct a two-dimensional **Prime Implicant Chart**:

* **Rows:** All Prime Implicants discovered in Step 2.
* **Columns:** **Only the ON-set minterms** of $f$ (don't-care minterms are excluded from the columns because they do not need to be covered).
* Place an `×` at row $P_i$, column $m_j$ if Prime Implicant $P_i$ covers minterm $m_j$.
* **Extract Essential Prime Implicants:** Any column containing a **single `×`** identifies an **Essential Prime Implicant (EPI)** in that row. Select all EPIs and cross out every column they cover.

### 3.3.5 Step 4: cover the rest

If uncovered columns remain after selecting all EPIs, reduce the residual chart iteratively:

1. **Row Dominance:** If row $P_a$ covers every remaining column covered by row $P_b$ (and $P_a$ has equal or lower literal cost than $P_b$), $P_a$ **dominates** $P_b$; eliminate the dominated row $P_b$.
2. **Column Dominance:** If column $m_x$ has `×`s in a superset of the rows containing `×`s for column $m_y$, covering $m_y$ automatically covers $m_x$; eliminate the dominating column $m_x$.
3. **Cyclic Charts (Petrick's Method):** If a cyclic chart remains with no essential rows and no dominance reductions, express the covering requirement as a POS Boolean formula $P = \prod_{j} \left(\sum_{i \text{ covers } m_j} P_i\right) = 1$, expand into SOP using Boolean distributivity and absorption ($X + XY = X$), and select the product term with the fewest PIs and lowest total literal count.

### 3.3.6 Don't-cares

In the Quine-McCluskey method, don't-care minterms are handled cleanly in two phases:

* **Included in Step 1 & Step 2:** Treated identically to ON-set minterms so they merge with ON-set cubes to form larger Prime Implicants with fewer literals.
* **Excluded from Step 3:** Omitted from the columns of the Prime Implicant Chart so the cover algorithm never wastes gates covering don't-care minterms.

---


![Figure 3.6](./assets/Figure-3.6.png)
> *Figure 3.6: Quine-McCluskey tabular prime-implicant reduction and prime-implicant selection chart.*

## 3.4 Multi-Output and Multi-Level Optimization

Real digital circuits compute multiple outputs simultaneously ($F_1, F_2, \dots, F_m$) and use multi-level logic networks rather than flat two-level PLA structures.

### 3.4.1 Multi-output minimization

Minimizing each output function $F_1, \dots, F_m$ independently fails to exploit **shared product terms** that can be generated once and fanned out to multiple output OR gates.

* **Multi-Output Prime Implicants (MOPIs):** For $m$ outputs, a valid shared product term for a subset of outputs $\mathcal{S} \subseteq \{F_1, \dots, F_m\}$ must be an implicant of the product $\prod_{k \in \mathcal{S}} F_k$.
* In K-map design, a loop that is *not* a prime implicant of $F_1$ alone or $F_2$ alone may still reduce total gate count if it is identical across both maps and eliminates two separate AND gates.

### 3.4.2 Factoring

**Algebraic factoring** converts a flat two-level SOP expression into a compact parenthesized multi-level form using the distributive law $AB + AC = A(B + C)$:

* Example: $F = AC + AD + BC + BD$ requires $4$ AND gates, $1$ OR gate, and $L = 8$ literals in two-level form; factoring yields $F = (A + B)(C + D)$, requiring only $2$ OR gates, $1$ AND gate, and $L = 4$ literals.

### 3.4.3 Decomposition and kernel extraction

For large circuits with dozens of variables, logic synthesis tools (such as Berkeley SIS and ABC) perform **algebraic division** and **kernel extraction**:

* **Cube-Free Expression:** An algebraic SOP expression $K$ in which no single literal or cube divides every term of $K$ (e.g., $A + BC$ is cube-free, whereas $AB + AC$ is not because $A$ divides both terms).
* **Kernel:** A cube-free quotient $K = F / c$ obtained by dividing a Boolean expression $F$ by a non-trivial product term (co-kernel) $c$.
* **Common Subexpression Extraction:** By computing the kernels of all logic functions in a design and intersecting them, the synthesis engine detects shared multi-literal subfunctions across the entire netlist, extracts them as intermediate nodes, and substitutes them back into all parent equations.

### 3.4.4 Espresso

Because exact Quine-McCluskey minimization has worst-case exponential memory and runtime complexity ($\mathcal{O}(3^n / n)$ prime implicants), industrial CAD tools use **Espresso**, a fast heuristic two-level logic minimizer that iteratively applies three core operations to an initial cover $\mathcal{F}$ without generating all prime implicants:

```mermaid
flowchart LR
    A["Initial SOP Cover"] --> B["EXPAND: Grow Cubes to Prime Implicants"]
    B --> C["IRREDUNDANT: Drop Redundant Cubes"]
    C --> D["REDUCE: Shrink Cubes to Escape Local Minima"]
    D --> E{"Cost Improved?"}
    E -- "Yes" --> B
    E -- "No" --> F["Near-Minimal SOP Cover"]
```

1. **EXPAND:** Enlarges each implicant cube to a prime implicant by removing literals while avoiding the OFF-set, absorbing smaller cubes contained within it.
2. **IRREDUNDANT:** Extracts an irredundant minimal subset of cubes from the expanded cover (analogous to solving the Prime Implicant Chart).
3. **REDUCE:** Shrinks non-essential cubes to the smallest sub-cubes that still preserve complete ON-set coverage, allowing a subsequent `EXPAND` pass to grow them in a different direction and escape local minima.

### 3.4.5 Binary Decision Diagrams

A **Reduced Ordered Binary Decision Diagram (ROBDD)** is a canonical, directed acyclic graph (DAG) representation of a Boolean function derived by recursively applying **Shannon's expansion** under a fixed variable ordering $(x_1 < x_2 < \dots < x_n)$:

* Each non-terminal vertex represents a decision variable $x_i$ with two outgoing edges: a dashed **low (0-cofactor)** edge for $x_i = 0$ and a solid **high (1-cofactor)** edge for $x_i = 1$.
* Two terminal leaf nodes represent constants `0` and `1`.
* **Reduction Rules:** (1) Merge all isomorphic subgraphs into a single shared node; (2) eliminate any vertex whose `0`-edge and `1`-edge point to the exact same child node.
* **Canonicity Property:** For a fixed variable ordering, every Boolean function has a **unique** ROBDD. Consequently, checking equivalence of two complex circuits ($F \equiv G$) reduces to checking whether their ROBDD root pointers are identical ($\mathcal{O}(1)$ time), making ROBDDs foundational in formal verification.

![Figure 3.3](./assets/Figure-3.3.png)
> *Figure 3.3: Construction of a Reduced Ordered Binary Decision Diagram (ROBDD) from a full binary Shannon decision tree by merging isomorphic subtrees and eliminating redundant decision nodes.*

### 3.4.6 Technology mapping

**Technology mapping** transforms a technology-independent optimized Boolean network (represented as an And-Inverter Graph, AIG) into an interconnected netlist of physical gates available in a target library:

* **ASIC Standard-Cell Mapping:** Covers the subject DAG with tree/DAG patterns matching cells in the foundry library (`NAND2`, `NOR3`, `AOI21`, `OAI22`, `MUX2`) to minimize area and delay.
* **FPGA LUT Mapping:** Partitions the network into $k$-input single-output cones (typically $k = 4$ or $k = 6$) and packs each cone into a single $2^k$-bit SRAM Look-Up Table (LUT).

---

## 3.5 Hazards in Combinational Circuits

Boolean algebra describes only the **steady-state** behavior of logic circuits. Because physical gates have finite, unequal propagation delays, changing a single input can produce momentary unwanted output pulses called **hazards** (or **glitches**).

### 3.5.1 Origin

A hazard occurs when a single input variable $x_i$ propagates along **two or more reconvergent paths** with unequal propagation delays to a downstream gate. When $x_i$ toggles, the fast path updates before the slow path, creating a brief transient state in which the circuit evaluates an unintended intermediate input combination before settling to its correct steady-state value.

### 3.5.2 Types

Hazards are classified by the expected steady-state transition of the output when a single input changes:

![Figure 3.4](./assets/Figure-3.4.png)
> *Figure 3.4: Timing waveforms illustrating Static-1 hazard (momentary `1 -> 0 -> 1` dip), Static-0 hazard (momentary `0 -> 1 -> 0` pulse), and Dynamic hazard (multiple `0 -> 1 -> 0 -> 1` transitions).*

1. **Static-1 Hazard:** The output is supposed to remain constant at logic `1` across a single-input transition, but momentarily dips to `0` (`1 -> 0 -> 1`). Characteristic of two-level SOP (AND-OR) networks.
2. **Static-0 Hazard:** The output is supposed to remain constant at logic `0` across a single-input transition, but momentarily spikes to `1` (`0 -> 1 -> 0`). Characteristic of two-level POS (OR-AND) networks.
3. **Dynamic Hazard:** The output is supposed to change state **once** (`0 -> 1` or `1 -> 0`), but instead oscillates **three or more times** (`0 -> 1 -> 0 -> 1` or `1 -> 0 -> 1 -> 0`) before settling. Dynamic hazards occur only in multi-level circuits ($D \ge 3$) containing three or more paths of unequal delay from the changing input.

### 3.5.3 Detection on K-map

In a two-level SOP circuit, a **Static-1 hazard** occurs whenever:

* Two **adjacent `1`-cells** on the K-map (differing in one variable $x_i$) are covered by **two different product-term loops**, and
* **No single loop** covers both adjacent `1`-cells simultaneously.

Algebraically, when the remaining variables hold the circuit at that boundary, the function reduces to $F = x_i + \overline{x_i}$. If the inverter generating $\overline{x_i}$ delays the rising edge of $\overline{x_i}$ relative to the falling edge of $x_i$, both terms momentarily equal `0`, causing $F$ to glitch to `0`. (Dually, a **Static-0 hazard** in POS occurs between two adjacent `0`-cells not enclosed by a common sum-term loop, reducing locally to $x_i \cdot \overline{x_i}$.)

### 3.5.4 Fix

* **Eliminating Static-1 Hazards (SOP):** Add **redundant consensus prime implicant loops** on the K-map bridging every pair of adjacent `1`-cells that are not already covered by a common loop. By the Consensus Theorem ($XY + \overline{X}Z + YZ = XY + \overline{X}Z$), the added consensus term $YZ$ stays held at steady logic `1` throughout the transition of $X$, masking the glitch without altering the steady-state Boolean function.
* **Eliminating Static-0 Hazards (POS):** Add redundant consensus sum terms bridging every pair of adjacent `0`-cells on the K-map.
* **Eliminating Dynamic Hazards:** Convert the multi-level network into a hazard-free two-level SOP/POS form (or ensure no variable fans out along paths with differing inversion parities).

![Figure 3.5](./assets/Figure-3.5.png)
> *Figure 3.5: Karnaugh map for $F = AB + \overline{B}C$ showing the uncovered adjacency boundary between $m_3$ and $m_7$ causing a Static-1 hazard, and its elimination by adding the redundant consensus loop $AC$.*

### 3.5.5 When hazards matter

* **Synchronous Systems (Registers/Flip-Flops):** Combinational glitches on data inputs (`D`) are harmless as long as all glitches die out before the flip-flop setup window ($t_{su}$) prior to the active clock edge.
* **Critical Cases Where Hazards Are Fatal:**
  1. **Clock Gating and Asynchronous Controls:** A glitch feeding a clock pin, asynchronous `PRESET`/`CLEAR`, or latch `ENABLE` triggers false state transitions.
  2. **Asynchronous Sequential Circuits:** Feedback paths immediately latch transient pulses into erroneous next states.
  3. **Primary Outputs Driving External Actuators or Edge-Sensitive Interrupts:** Glitches cause spurious interrupts or mechanical/analog chatter.

---

## 3.6 Multi-Level and Alternative Gate Implementations

### 3.6.1 NAND/NOR multi-level implementation

Converting an arbitrary multi-level AND/OR Boolean expression into an all-**NAND** or all-**NOR** network uses systematic **level-by-level bubble insertion**:

1. Draw the multi-level circuit using standard AND and OR gates, designating the output gate as **Level 1** and numbering backward toward the primary inputs.
2. **For All-NAND Implementation:**
   * Replace every AND gate at any level with a NAND gate.
   * Replace every OR gate at any level with a NAND gate whose inputs are inverted (De Morgan bubble pushing).
   * Whenever two inversion bubbles appear on the same wire, cancel both; wherever a single unmatched bubble remains on a primary input literal $x_i$, complement that input to $\overline{x_i}$ (or insert a 1-input NAND inverter).
3. **For All-NOR Implementation:**
   * Replace every OR gate with a NOR gate, replace every AND gate with a bubbled-input NOR gate, cancel paired bubbles along internal wires, and complement any primary input carrying a single unmatched bubble.

### 3.6.2 AND-OR-INVERT (AOI) and OR-AND-INVERT (OAI) forms

In CMOS integrated circuits, a single non-inverting AND or OR gate actually requires two stages (NAND + NOT or NOR + NOT), whereas inverting complex gates execute two levels of logic in **one single CMOS transistor stage** with lower delay and transistor count:

* **AND-OR-INVERT (AOI):** Directly implements the complement of an SOP expression:

$$F_{\text{AOI}} = \overline{A \cdot B + C \cdot D}$$

  * Built in CMOS using parallel pull-down NMOS branches (for the OR) composed of series NMOS transistors (for the ANDs), and a dual pull-up PMOS network. An $\text{AOI22}$ gate requires only $8$ transistors (versus $18$ transistors for discrete `AND2` + `AND2` + `OR2`).
* **OR-AND-INVERT (OAI):** Directly implements the complement of a POS expression:

$$F_{\text{OAI}} = \overline{(A + B) \cdot (C + D)}$$

### 3.6.3 Exclusive-OR functions on K-maps

Because XOR ($A \oplus B = A\overline{B} + \overline{A}B$) and XNOR ($A \odot B = AB + \overline{A}\,\overline{B}$) represent odd and even parity, their `1`-cells never form adjacent horizontal or vertical pairs on a K-map; instead, they appear as **diagonal checkerboard patterns**:

* **2-Variable Checkerboard:** Two diagonally opposite `1`-cells correspond to $A \oplus B$ (cells $m_1, m_2$) or $A \odot B$ (cells $m_0, m_3$).
* **3-Variable / 4-Variable Offset Checkerboards:** Diagonal `1`-patterns offset by one row or column reveal factored XOR/XNOR expressions (e.g., $F = \overline{C}(A \oplus B) + C(A \odot B) = A \oplus B \oplus C$), which compress multi-term SOP expressions into compact XOR trees.

### 3.6.4 Parity function simplification

An $n$-variable odd-parity function $P_{\text{odd}} = x_1 \oplus x_2 \oplus \dots \oplus x_n$ has $2^{n-1}$ minterms, **none of which are adjacent** (every pair of minterms in $P_{\text{odd}}$ has Hamming distance $\ge 2$). Consequently:

* Every single minterm is an **Essential Prime Implicant** of $n$ literals.
* Two-level SOP/POS minimization yields **zero reduction** ($2^{n-1}$ gates of fan-in $n$).
* Multi-level **balanced binary XOR tree** decomposition reduces the circuit to $n - 1$ two-input XOR gates with logarithmic logic depth $D = \lceil \log_2 n \rceil$ gates.

---


![Figure 3.7](./assets/Figure-3.7.png)
> *Figure 3.7: Multi-level factored gate network versus two-level SOP implementation showing reduced fan-in and gate count.*

[[INDEX|← Syllabus]] | [[02-Boolean-Algebra-And-Logic-Gates|← Previous]] | [[04-Electrical-Implementation-And-Logic-Families|Next →]] | [[CHEATSHEET|Cheat Sheet]]
