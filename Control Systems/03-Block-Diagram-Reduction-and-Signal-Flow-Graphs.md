---
subject: "Control Systems"
topic: 3
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[02-Mathematical-Modeling-of-Physical-Systems|← Previous]] | [[04-Time-Domain-Analysis-of-Control-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 3. Block Diagram Reduction and Signal Flow Graphs

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Block Diagrams and Signal Flow Graphs))
    Block Diagram Fundamentals
      Functional Blocks Summing and Take-Off Points
      Canonical Feedback Loop
      Error Ratio and Feedback Ratio
      Loading Effects and Isolation
    Block Diagram Algebra
      Series Parallel and Feedback Loops
      Moving Summing Points
      Moving Take-Off Points
      Multi-Input Superposition
    Signal Flow Graphs
      Nodes Branches and Transmittances
      Forward Paths Feedback and Self-Loops
      Non-Touching Loop Sets
    Masons Gain Formula
      Graph Determinant Delta
      Path Cofactors Delta_k
      Block Diagram to SFG Conversion
      Method Trade-Offs
```

---

## 3.1 Block Diagram Fundamentals

Real engineering systems—like an aircraft autopilot or a robotic actuator—consist of dozens of interconnected amplifiers, motors, gears, and sensors. Writing one giant differential equation for the entire machine quickly becomes unreadable. **Block diagrams** act as an architectural map of cause and effect, letting you see how signals flow, split, combine, and feed back—and letting you collapse complex interconnected loops into a single overall transfer function $T(s) = C(s)/R(s)$.

### 3.1.1 Functional blocks, summing points, and take-off (branch) points

Every linear block diagram is assembled from exactly three graphical primitives:

1. **Functional Block:** A rectangle representing a unilateral transfer function $G(s)$ that multiplies its incoming signal $X(s)$ to produce output $Y(s) = G(s)X(s)$. Arrows show strict **unilateral cause-to-effect direction** (signal flows only along the arrow).
2. **Summing Point (Comparator):** A circle marked with $\otimes$ or $\oplus$ where two or more incoming signals add or subtract according to explicit $+$ or $-$ signs next to each arrowhead, producing a single outgoing algebraic sum:
   $$Y(s) = X_1(s) + X_2(s) - X_3(s)$$
   *(Only signals sharing identical physical units may be summed.)*
3. **Take-Off (Branch / Pick-Off) Point:** A solid junction dot from which the **same signal** $X(s)$ is tapped simultaneously into two or more downstream branches without altering or attenuating $X(s)$ (zero loading assumption).

![Figure 3.1](./assets/Figure-3.1.png)
> *Figure 3.1: The three atomic building blocks of control block diagrams: (a) unilateral functional block $Y(s) = G(s)X(s)$, (b) multi-input summing junction with signed arrowheads, and (c) ideal zero-loading take-off (branch) point.*

### 3.1.2 Canonical form of a closed-loop feedback control system

Any single-loop feedback system can be reduced to the **canonical closed-loop form** consisting of a single forward-path transfer function $G(s)$ and a single feedback-path transfer function $H(s)$ connected around an input summing junction.

![Figure 3.2](./assets/Figure-3.2.png)
> *Figure 3.2: Canonical form of a feedback control system showing reference input $R(s)$, actuating error $E(s)$, forward path $G(s)$, controlled output $C(s)$, feedback path $H(s)$, and feedback signal $B(s)$ with negative/positive sign $\mp$ at the summing junction.*

### 3.1.3 Closed-loop transfer function, error ratio, and primary feedback ratio

From Figure 3.2 with negative feedback ($-$ sign at the summing point) or positive feedback ($+$ sign):

$$E(s) = R(s) \mp B(s), \qquad B(s) = H(s)C(s), \qquad C(s) = G(s)E(s)$$

Four standard ratios characterize every canonical loop:

1. **Open-Loop Transfer Function (Loop Gain):**
   $$L(s) = \frac{B(s)}{E(s)} = G(s)H(s)$$
2. **Closed-Loop Transfer Function (Control Ratio):**
   $$T(s) = \frac{C(s)}{R(s)} = \frac{G(s)}{1 \pm G(s)H(s)}$$
   *(Note the universal sign flip: **negative feedback** gives **$1 + GH$** in the denominator; **positive feedback** gives **$1 - GH$**.)*
3. **Actuating Error Ratio:**
   $$\frac{E(s)}{R(s)} = \frac{1}{1 \pm G(s)H(s)}$$
4. **Primary Feedback Ratio:**
   $$\frac{B(s)}{R(s)} = \frac{G(s)H(s)}{1 \pm G(s)H(s)}$$

### 3.1.4 Loading effects and conditions for non-interacting cascaded blocks

Multiplying two cascaded transfer functions $G_{\text{total}}(s) = G_1(s)G_2(s)$ assumes **zero loading**—meaning connecting block 2 to the output of block 1 draws negligible current/power and does not alter block 1's unloaded transfer function.

* **Classic Counterexample (Two Cascaded Passive RC Sections):**
  A single unloaded $RC$ low-pass section has $G_1(s) = \frac{1}{1 + sRC}$. If a second identical $RC$ section is connected directly to the first without an op-amp buffer, the second stage draws current from the first capacitor, changing the combined transfer function to:
  $$\frac{V_o(s)}{V_i(s)} = \frac{1}{(sRC)^2 + 3sRC + 1} \ne \left(\frac{1}{1 + sRC}\right)^2 = \frac{1}{(sRC)^2 + 2sRC + 1}$$
* **Rule:** Only treat cascaded blocks as $G_1(s)G_2(s)$ when an isolating buffer (such as a unity-gain op-amp follower) separates them, or derive the loaded network as one coupled block.

---

## 3.2 Block Diagram Algebra and Reduction Rules

Block diagram reduction works just like simplifying an algebraic expression: every graphical move is strictly legal if and only if **every external input-to-output signal equation remains unchanged** before and after the move.

![Figure 3.3](./assets/Figure-3.3.png)
> *Figure 3.3: Complete visual reference of block diagram reduction equivalences: (a) cascade and parallel blocks, (b) feedback loop elimination, (c) moving a summing point before/after a block, and (d) moving a take-off point before/after a block.*

### 3.2.1 Cascaded (series) and parallel block combinations

* **Series (Cascade) Blocks:** Two non-loading blocks in series multiply:
  $$G_{\text{eq}}(s) = G_1(s)\, G_2(s)$$
* **Parallel Blocks:** Two blocks sharing the same input and feeding into a summing point add/subtract algebraically:
  $$G_{\text{eq}}(s) = G_1(s) \pm G_2(s)$$

### 3.2.2 Eliminating a feedback loop (negative and positive feedback)

Replacing a canonical feedback loop $(G, H)$ with a single forward block eliminates the loop cleanly:

$$G_{\text{eq}}(s) = \frac{G(s)}{1 + G(s)H(s)} \quad (\text{negative feedback}), \qquad G_{\text{eq}}(s) = \frac{G(s)}{1 - G(s)H(s)} \quad (\text{positive feedback})$$

### 3.2.3 Moving a summing point ahead of and behind a block

Suppose signal $X_1$ passes through block $G$ and then sums with $X_2$: $Y = G X_1 \pm X_2$.

1. **Moving a Summing Point *Ahead of* (Left of) Block $G$:**
   Factor $G$ out: $Y = G\left(X_1 \pm \frac{1}{G} X_2\right)$. Insert **$1/G$** into the secondary input branch $X_2$ so that passing through $G$ restores $\pm X_2$.
2. **Moving a Summing Point *Behind* (Right of) Block $G$:**
   If originally $Y = G(X_1 \pm X_2) = G X_1 \pm G X_2$, moving the summing junction past $G$ requires inserting **$G$** into the secondary input branch $X_2$.

### 3.2.4 Moving a take-off point ahead of and behind a block

Suppose a take-off taps a signal either before or after block $G$:

1. **Moving a Take-Off Point *Ahead of* (Left of) Block $G$:**
   Originally the tapped branch carried $G X$. Moving the tap before $G$ taps bare $X$, so insert **$G$** into the tapped branch to preserve $G X$.
2. **Moving a Take-Off Point *Behind* (Right of) Block $G$:**
   Originally the tapped branch carried bare $X$. Moving the tap after $G$ taps $G X$, so insert **$1/G$** into the tapped branch to restore $X$.

> [!tip] Tip
> **Zero-Memorization Sanity Check:** Never memorize which move needs $G$ vs. $1/G$ blindly! Simply write the signal value at every exit wire **before** the move and confirm every exit wire still equals the exact same product **after** the move.

### 3.2.5 Splitting, combining, and interchanging summing points

* **Associativity & Commutativity:** Adjacent summing points with no intervening take-off points or blocks can be merged into one multi-input summing point, split into two sequential summing points, or reordered freely because addition is associative and commutative: $(X_1 + X_2) - X_3 = (X_1 - X_3) + X_2$.
* **Warning:** Never swap a **summing point** directly past a **take-off point** without adjusting the tapped branch, because one side sees the pre-sum signal while the other sees the post-sum signal!

### 3.2.6 Systematic procedure for multi-loop block diagram reduction

1. Combine all obvious **series** (cascaded) blocks.
2. Combine all obvious **parallel** blocks.
3. Eliminate all innermost **minor feedback loops** cleanly.
4. Shift summing points to the left and take-off points to the right (or untangle intersecting loops by shifting one branch point across a block) to expose new series/parallel/feedback structures.
5. Repeat Steps 1–4 until a single transfer block $T(s) = C(s)/R(s)$ remains.

### 3.2.7 Superposition for multiple-input systems (reference and disturbance inputs)

For a linear system driven simultaneously by reference $R(s)$ and disturbance $D(s)$:

1. Set $D(s) = 0$ (replace its summing input with zero) and reduce the diagram to find $T_R(s) = \left.\frac{C(s)}{R(s)}\right|_{D=0}$.
2. Set $R(s) = 0$ (keep any negative sign on the remaining feedback arrow!) and reduce the diagram to find $T_D(s) = \left.\frac{C(s)}{D(s)}\right|_{R=0}$.
3. Sum the individual responses by linear superposition:
   $$C(s) = T_R(s)\, R(s) + T_D(s)\, D(s)$$

---

## 3.3 Signal Flow Graphs (SFG)

When a multi-loop control system has three or four tightly intertwined feedback paths, shifting take-off points and summing junctions by hand becomes tedious and error-prone. Samuel J. Mason introduced **Signal Flow Graphs (SFGs)** to strip a block diagram down to pure directed graph topology—nodes for signals and weighted arrows for gains—so you can read the exact closed-loop transfer function **directly in one pass** without redrawing the diagram!

![Figure 3.4](./assets/Figure-3.4.png)
> *Figure 3.4: Signal Flow Graph (SFG) anatomy illustrating input (source) node $R(s)$, mixed nodes $X_1\text{–}X_4$, output (sink) node $C(s)$, directed branch transmittances, a forward path, a feedback loop, a self-loop, and two non-touching loops.*

### 3.3.1 Signal flow graph definition and relation to linear algebraic equations

A **Signal Flow Graph (SFG)** is a directed weighted graph representing a system of linear algebraic cause-and-effect equations:

$$x_j = \sum_{i} t_{ij}\, x_i$$

Every node $x_j$ acts simultaneously as a **summing point** (summing all incoming weighted branches) and a **take-off point** (broadcasting its value $x_j$ unchanged onto every outgoing branch).

### 3.3.2 SFG terminology: input (source) node, output (sink) node, mixed node, branch transmittance

* **Node:** Represents a system variable or signal ($R(s), X_1(s), C(s)$).
* **Branch:** A directed line segment connecting node $i$ to node $j$, labeled with its **transmittance (branch gain)** $t_{ij}$ indicating the signal multiplies by $t_{ij}$ along the arrow.
* **Input (Source) Node:** A node with **only outgoing branches** (represents an independent input such as $R(s)$).
* **Output (Sink) Node:** A node with **only incoming branches** (represents a dependent output such as $C(s)$). If a desired output node has outgoing feedback arrows, append a dummy unity-gain branch ($1$) leading to a clean sink node.
* **Mixed (Chain) Node:** A node having both incoming and outgoing branches.

### 3.3.3 Forward path, path gain, feedback loop, self-loop, and loop gain

* **Path:** Any continuous traversal of branches strictly following arrow directions.
* **Forward Path ($P_k$):** A directed path from the input (source) node to the output (sink) node along which **no node is visited more than once**. Its **forward path gain** $P_k$ is the product of all branch transmittances along the path.
* **Feedback Loop ($L_i$):** A closed directed path that starts and ends at the same node without visiting any other node more than once. Its **loop gain** $L_i$ is the product of all branch transmittances around the loop (including minus signs!).
* **Self-Loop:** A single feedback branch starting and ending on the exact same node ($t_{ii}$).

### 3.3.4 Non-touching loops and $m$-th order non-touching loop combinations

Two loops are **non-touching** if they share **zero common nodes** (and therefore zero common branches).

* **2nd-order non-touching loop combination ($L_i L_j$):** Product of the loop gains of any pair of loops that share no common node.
* **3rd-order non-touching loop combination ($L_i L_j L_k$):** Product of three mutually non-touching loops (no two share any node), and so on for higher orders.

### 3.3.5 Properties of signal flow graphs and equivalent branch transformations

1. **Validity:** Applies strictly to linear algebraic (or Laplace-transformed LTI) systems.
2. **Non-Uniqueness:** A single set of linear equations can be drawn as several different SFGs depending on how equations are ordered, yet all yield the identical overall transfer function.
3. **Self-Loop Elimination Rule:** A node $x_j$ with incoming branch $a x_i$ and self-loop $L_s$ obeys $x_j = a x_i + L_s x_j \implies x_j = \frac{a}{1 - L_s} x_i$. Eliminating the self-loop divides every incoming branch gain into that node by $(1 - L_s)$ (note that Mason's formula handles self-loops automatically without eliminating them first!).

---

## 3.4 Mason's Gain Formula

Mason's Gain Formula is the crown jewel of signal-flow analysis—a closed-form topological determinant that produces the exact overall transfer function of arbitrarily complex multi-loop networks in a single equation.

### 3.4.1 Statement and structural meaning of Mason's gain formula

For any SFG with $N$ distinct forward paths from source node $R(s)$ to sink node $C(s)$, the overall transfer function $T(s)$ is:

$$T(s) = \frac{C(s)}{R(s)} = \frac{1}{\Delta} \sum_{k=1}^{N} P_k \, \Delta_k$$

where:
* $N$ = total number of forward paths from $R(s)$ to $C(s)$,
* $P_k$ = transmittance (gain) of the $k$-th forward path,
* $\Delta$ = **graph determinant**,
* $\Delta_k$ = **cofactor** of the $k$-th forward path.

### 3.4.2 Graph determinant ($\Delta$) and forward-path cofactors ($\Delta_k$)

1. **Graph Determinant ($\Delta$):**
   $$\Delta = 1 - \sum_{i} L_i + \sum_{i,j} L_i L_j - \sum_{i,j,k} L_i L_j L_k + \cdots$$
   In words:
   $$\Delta = 1 - (\text{sum of all individual loop gains}) + (\text{sum of gain products of all pairs of non-touching loops}) - (\text{sum of gain products of all triples of non-touching loops}) + \cdots$$
   Notice the strictly **alternating signs**: $+1$, $-$, $+$, $-$, $\dots$.

2. **Forward-Path Cofactor ($\Delta_k$):**
   $\Delta_k$ is computed using the exact same formula as $\Delta$, **after deleting all loops that touch (share at least one node with) the $k$-th forward path $P_k$**:
   $$\Delta_k = \left.\Delta\right|_{\text{all loops touching } P_k \text{ set to } 0}$$
   If every loop in the graph touches $P_k$, then $\Delta_k = 1$.

> [!warning] Common Pitfall
> **Negative Signs on Feedback Loops:** In Mason's formula, the minus sign of a negative-feedback summing junction MUST be embedded inside the feedback branch transmittance (e.g., $-H_1$). Because $\Delta = 1 - \sum L_i + \dots$, a negative-feedback loop with $L_1 = -G_1 H_1$ produces $1 - (-G_1 H_1) = 1 + G_1 H_1$ automatically! Forgetting the negative sign on feedback branches is the #1 mistake in GATE SFG problems.

### 3.4.3 Handling self-loops and multi-input / multi-output SFGs

* **Self-Loops:** Count every self-loop as a legitimate individual feedback loop $L_i$ in $\Delta$, and check whether its single node lies on $P_k$ (if it does, it touches $P_k$ and is excluded from $\Delta_k$; if not, it stays in $\Delta_k$).
* **Multi-Input SFGs:** Apply **linear superposition**—activate one input source at a time (setting all other independent source nodes to zero) and apply Mason's formula for each input-to-output pair. Notice that the **denominator $\Delta$ is identical** for every input-output pair of the same graph!

### 3.4.4 Direct conversion from block diagrams and differential equations to SFGs

Converting any block diagram directly into an SFG takes four mechanical steps:

1. Assign a **node** to the reference input, the controlled output, every **summing point**, and every **take-off point** (note: if a summing point immediately precedes a take-off point with no block in between, they represent the exact same signal and merge into a single node; if a take-off point precedes a summing point, keep them as two separate nodes connected by a unity-gain branch $1$!).
2. Connect consecutive nodes with directed arrows carrying each block's transfer function $G_i(s)$ or $H_i(s)$.
3. Attach the exact $+$ or $-$ sign of every summing-junction input directly onto the corresponding incoming branch transmittance.
4. Ensure the reference input has only outgoing arrows (source) and the controlled output has only incoming arrows (sink), adding unity-gain dummy branches if needed.

![Figure 3.5](./assets/Figure-3.5.png)
> *Figure 3.5: Direct side-by-side conversion of a multi-loop control block diagram (with overlapping inner feedback loops and a feedforward path) into its topologically equivalent Signal Flow Graph ready for Mason's Gain Formula.*

```mermaid
flowchart TD
    BD["Multi-Loop Control System"] --> Q{"Simple nested loops or heavily intersecting loops?"}
    Q -- "Simple nested loops" --> BDR["Block Diagram Reduction (Series, Parallel, Loop Elimination)"]
    Q -- "Intersecting or 3+ loops" --> SFG["Convert Directly to Signal Flow Graph"]
    SFG --> P["Enumerate All Forward Paths P_k"]
    P --> L["Enumerate All Individual Loops L_i and Non-Touching Sets"]
    L --> D["Compute Graph Determinant Delta and Cofactors Delta_k"]
    D --> M["Evaluate T(s) = Sum(P_k * Delta_k) / Delta"]
```

### 3.4.5 Comparison of block diagram reduction vs. signal flow graph methods

| Criterion | Block Diagram Reduction | Signal Flow Graph (Mason's Formula) |
| :--- | :--- | :--- |
| **Visual Physical Clarity** | High; shows hardware subsystems and error detectors clearly | Abstract; strips physical blocks into nodes and arrows |
| **Effort on Multi-Loop Intersecting Systems** | High; requires repeated diagram redrawing and branch shifts | Low; single-pass formula with zero redrawing |
| **Error Risk** | Easy to drop a factor ($G$ vs. $1/G$) during repeated shifts | Only requires careful enumeration of all paths and loops |
| **Best Exam / Engineering Use** | Conceptual system architecture & simple 1–2 loop plants | Rapid, exact transfer functions of complex 3+ loop networks |

---

[[INDEX|← Syllabus]] | [[02-Mathematical-Modeling-of-Physical-Systems|← Previous]] | [[04-Time-Domain-Analysis-of-Control-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]
