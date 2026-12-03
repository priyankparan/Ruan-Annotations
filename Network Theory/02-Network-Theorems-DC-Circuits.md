---
subject: "Network Theory"
topic: 2
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[01-Basic-Network-Concepts|← Previous]] | [[03-Single-Phase-AC-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 2. Network Theorems (DC Circuits)

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Network Theorems DC Circuits))
    Foundations of Linearity
      Homogeneity and Additivity
      Domain of Validity
    Superposition Theorem
      Independent Source Decomposition
      Dependent Source Retention
      Non-Superposability of Power
    Thevenin and Norton Equivalents
      Vth and Rth Determination
      Dependent Sources and Test Source Method
      Source-Free Networks
      Norton IN and Source Equivalence
    Maximum Power Transfer
      Resistive Load Matching RL eq Rth
      50 Percent Efficiency Limit
      Dependent Source Networks
    Reciprocity Substitution Millman
      Bilateral Single-Source Reciprocity
      Branch Substitution Theorem
      Millmans Parallel Source Reduction
    Compensation Tellegen Miller
      Impedance Perturbation Compensation
      Tellegens Topological Power Conservation
      Millers Feedback Impedance Splitting
```

---

## 2.1 Introduction to Network Theorems

Network theorems provide systematic shortcuts for reducing complex multi-source linear circuits into simple two-terminal equivalents, isolating individual source contributions, or optimizing power delivery to a load without solving large systems of simultaneous mesh or nodal equations from scratch.

### 2.1.1 Linearity and superposition principle

A network is **linear** if it is composed exclusively of linear passive elements ($R, L, C$), independent sources, and linearly controlled dependent sources. By the **Principle of Superposition**, the response $y$ (any branch voltage or branch current) of a relaxed linear network driven by $k$ independent excitations $x_1, x_2, \dots, x_k$ equals the linear combination of the responses to each excitation acting individually:

$$y = \mathcal{L}\left(\sum_{i=1}^{k} \alpha_i x_i\right) = \sum_{i=1}^{k} \alpha_i \mathcal{L}(x_i)$$

### 2.1.2 Domain of validity of theorems

* **Superposition, Thévenin, Norton, Maximum Power Transfer, Millman, and Compensation Theorems:** Require **linearity** (and time-invariance for constant-parameter formulations); valid with both independent and linearly controlled dependent sources.
* **Reciprocity Theorem:** Requires **linearity AND bilateral passivity** (valid for linear $R, L, C$ and transformers; **invalid** in networks containing dependent sources, transistors, or nonlinear diodes).
* **Substitution Theorem:** Valid for **any** network (linear or nonlinear) that possesses a unique solution.
* **Tellegen's Theorem:** The most general theorem in circuit theory—valid for **any** lumped network (linear or nonlinear, time-invariant or time-variant, active or passive) obeying KCL and KVL.

---

## 2.2 Superposition Theorem

### 2.2.1 Statement and proof

* **Statement:** In any linear network containing multiple independent voltage and/or current sources, the voltage across (or current through) any element equals the algebraic sum of the voltages across (or currents through) that element caused by **each independent source acting alone**, with all other independent sources set to zero (**deactivated / killed**):
  * **Deactivating an independent voltage source ($V_s = 0$):** Replace it with an ideal **short circuit**.
  * **Deactivating an independent current source ($I_s = 0$):** Replace it with an ideal **open circuit**.
* **Proof:** Write the nodal conductance matrix equation $\mathbf{G}_{\text{node}}\mathbf{V} = \mathbf{I}_s$, where the source vector decomposes into individual independent source contributions $\mathbf{I}_s = \mathbf{I}_{s}^{(1)} + \mathbf{I}_{s}^{(2)} + \dots + \mathbf{I}_{s}^{(k)}$. Assuming $\mathbf{G}_{\text{node}}$ is invertible (unique solution):
  $$\mathbf{V} = \mathbf{G}_{\text{node}}^{-1}\mathbf{I}_s = \sum_{j=1}^{k} \mathbf{G}_{\text{node}}^{-1}\mathbf{I}_{s}^{(j)} = \sum_{j=1}^{k} \mathbf{V}^{(j)}$$
  Hence, every node voltage—and by Ohm's law every branch current—is the exact algebraic sum of individual source responses.


![Figure 2.4](./assets/Figure-2.4.png)
> *Figure 2.4: Superposition theorem circuit decomposition splitting a multi-source DC network into single-source sub-circuits by shorting independent voltage sources and opening independent current sources.*

### 2.2.2 Handling dependent sources

> [!warning] Common Pitfall
> **Never deactivate (kill) dependent sources during superposition!** Dependent sources are controlled by circuit variables ($v_x$ or $i_x$) and represent active feedback/gain elements of the network itself, not external excitations. Every dependent source must remain **active and intact** in every sub-circuit while independent sources are turned on one at a time.

### 2.2.3 Limitations: power is not superposable

Because instantaneous and average power in a resistor are **quadratic** functions of current and voltage ($P = I^2 R = V^2 / R$), power is nonlinear and **does NOT obey superposition**:

$$P_{\text{total}} = (I_1 + I_2)^2 R = I_1^2 R + I_2^2 R + 2 I_1 I_2 R = P_1 + P_2 + 2 I_1 I_2 R \ne P_1 + P_2$$

Always compute total current $I = \sum I_j$ or total voltage $V = \sum V_j$ first via superposition, and calculate power $P = I^2 R$ only at the very end. *(Exception: orthogonal sinusoids at different frequencies have zero average cross-power over a common period, so average power adds across distinct frequencies.)*

---

## 2.3 Thevenin's Theorem

Formulated by Léon Charles Thévenin in 1883 (and earlier by Hermann von Helmholtz in 1853), **Thévenin's Theorem** replaces an entire complex linear two-terminal network with a single voltage source in series with a single resistor.

### 2.3.1 Statement and proof

* **Statement:** Any linear two-terminal network $\mathcal{N}_A$ (containing independent sources, dependent sources, and linear resistors) connected at terminals $a\text{-}b$ to an arbitrary load network $\mathcal{N}_B$ can be replaced by an **equivalent circuit** consisting of an ideal independent voltage source $V_{\text{Th}}$ in series with an equivalent resistance $R_{\text{Th}}$, where:
  1. $V_{\text{Th}}$ is the **open-circuit voltage** $v_{ab,\text{oc}}$ measured across terminals $a\text{-}b$ when the load $\mathcal{N}_B$ is disconnected.
  2. $R_{\text{Th}}$ is the **equivalent input resistance** looking into terminals $a\text{-}b$ when all independent sources inside $\mathcal{N}_A$ are deactivated (dependent sources remain active).
* **Proof (via Superposition & Substitution):** Disconnect load $\mathcal{N}_B$ and replace it by an external test current source $i$ injected into terminal $a$ (leaving terminal $b$). By linearity and superposition, the resulting terminal voltage $v_{ab}$ across $a\text{-}b$ is the sum of two responses:
  1. The voltage with $i = 0$ (open circuit) and all internal independent sources active: $v_{ab}^{(1)} = v_{ab,\text{oc}} \equiv V_{\text{Th}}$.
  2. The voltage with all internal independent sources deactivated ($V_s = 0,\ I_s = 0$) and external current $i$ active: $v_{ab}^{(2)} = R_{\text{Th}}\, i$, where $R_{\text{Th}}$ is the driving-point resistance of the deadened network.
  Adding both components yields the exact terminal $v\text{-}i$ relation of a Thévenin source:
  $$v_{ab} = V_{\text{Th}} + R_{\text{Th}}\, i$$
  (or $v_{ab} = V_{\text{Th}} - R_{\text{Th}}\, i_L$ when load current $i_L = -i$ leaves terminal $a$).

![Figure 2.1](./assets/Figure-2.1.png)
> *Figure 2.1: Thévenin and Norton equivalence at terminals $a\text{-}b$: (a) general linear two-terminal network $\mathcal{N}_A$ driving load $R_L$, (b) Thévenin equivalent ($V_{\text{Th}}$ in series with $R_{\text{Th}}$), (c) Norton equivalent ($I_N$ in parallel with $R_N$), and (d) terminal $v_{ab}\text{-}i_L$ load line.*

### 2.3.2 Finding the Thevenin voltage

Remove the load element between terminals $a$ and $b$ (leaving an open circuit) and calculate the open-circuit potential difference $V_{\text{Th}} = V_{ab,\text{oc}} = V_a - V_b$ using nodal analysis, mesh analysis, or voltage division.

### 2.3.3 Finding the Thevenin resistance

Depending on the types of sources inside $\mathcal{N}_A$, $R_{\text{Th}}$ is found by one of three standard methods:

* **Method 1 (Networks with ONLY Independent Sources):** Set all independent voltage sources to $0\text{ V}$ (short circuit) and all independent current sources to $0\text{ A}$ (open circuit), then reduce the purely resistive network looking into $a\text{-}b$ via series-parallel and $\Delta\text{-}Y$ combinations to obtain $R_{\text{Th}} = R_{ab}$.
* **Method 2 (Open-Circuit / Short-Circuit Ratio — Universal):** Compute both the open-circuit voltage $V_{\text{Th}} = v_{ab,\text{oc}}$ and the **short-circuit current** $I_{\text{sc}} = i_{ab,\text{sc}}$ flowing from $a$ to $b$ when terminals $a$ and $b$ are shorted together:
  $$R_{\text{Th}} = \frac{V_{\text{Th}}}{I_{\text{sc}}} = \frac{v_{ab,\text{oc}}}{i_{ab,\text{sc}}}$$
  *(Valid for both independent and dependent sources, provided $V_{\text{Th}}$ and $I_{\text{sc}}$ are not both zero.)*

### 2.3.4 Thevenin equivalent with dependent sources

When dependent sources are present, Method 1 cannot be used because dependent sources cannot be turned off independently. Instead, use either **Method 2** ($R_{\text{Th}} = V_{\text{Th}} / I_{\text{sc}}$) or **Method 3 (Test Source Method)**.

### 2.3.5 Thevenin equivalent by test source method

* **Method 3 (External Test Source Excitation):**
  1. Deactivate all **independent** sources inside $\mathcal{N}_A$ (short independent voltage sources; open independent current sources), while leaving all **dependent** sources active.
  2. Apply a known external test voltage source $V_{\text{test}}$ (e.g., $1\text{ V}$) across terminals $a\text{-}b$ and calculate the resulting current $I_{\text{test}}$ entering terminal $a$ (or inject a test current $I_{\text{test}} = 1\text{ A}$ and calculate $V_{\text{test}}$).
  3. Compute the exact Thévenin resistance:
     $$R_{\text{Th}} = \frac{V_{\text{test}}}{I_{\text{test}}}$$


![Figure 2.5](./assets/Figure-2.5.png)
> *Figure 2.5: Test-source method ($v_t, i_t$) applied to a linear network containing dependent sources to determine $R_{th} = v_t / i_t$ after deactivating independent sources.*

### 2.3.6 Thevenin equivalent of a network with no independent source

If a linear network contains **only resistors and dependent sources** (zero independent sources), then with no external excitation all node voltages and branch currents vanish identically:
* $V_{\text{Th}} = 0\text{ V}$ (and $I_{\text{sc}} = 0\text{ A}$, so Method 2 gives an indeterminate $0/0$).
* The network reduces purely to a single passive or active equivalent resistance $R_{\text{Th}} = V_{\text{test}} / I_{\text{test}}$ determined exclusively by the **Test Source Method**. *(Note: Dependent sources can cause $R_{\text{Th}}$ to be negative, representing an active negative-resistance element!)*

---


![Figure 2.13](./assets/Figure-2.13.png)
> *Figure 2.13: Thévenin equivalent of a linear network containing only dependent sources and resistors ($V_{th} = 0$, $R_{th} = v_t / i_t$ measured via external test source).*

## 2.4 Norton's Theorem

Formulated independently in 1926 by Edward Lawry Norton and Hans Ferdinand Mayer, **Norton's Theorem** is the exact **dual** of Thévenin's Theorem.

### 2.4.1 Statement and proof

* **Statement:** Any linear two-terminal network $\mathcal{N}_A$ can be replaced at terminals $a\text{-}b$ by an equivalent circuit consisting of an ideal independent current source $I_N$ in **parallel** with an equivalent resistance $R_N$, where:
  1. $I_N$ is the **short-circuit current** $i_{ab,\text{sc}}$ flowing through an ideal short circuit placed across terminals $a\text{-}b$ (directed from $a$ to $b$).
  2. $R_N$ is the exact same input resistance looking into $a\text{-}b$ with all independent sources deactivated ($R_N = R_{\text{Th}}$).
* **Proof:** Apply source transformation directly to the Thévenin equivalent ($V_{\text{Th}}$ in series with $R_{\text{Th}}$) or repeat the superposition proof with a parallel test voltage source $v_{ab}$: total terminal current leaving terminal $a$ is $i_L = I_{\text{sc}} - \frac{v_{ab}}{R_{\text{Th}}} = I_N - \frac{v_{ab}}{R_N}$.

### 2.4.2 Norton current and resistance

$$I_N = i_{ab,\text{sc}}, \qquad R_N = R_{\text{Th}}, \qquad G_N = \frac{1}{R_N}$$

### 2.4.3 Relation between Thevenin and Norton equivalents

Thévenin and Norton equivalents are linked by direct source transformation:

$$V_{\text{Th}} = I_N R_N = I_N R_{\text{Th}}, \qquad I_N = \frac{V_{\text{Th}}}{R_{\text{Th}}}, \qquad R_N = R_{\text{Th}} = \frac{V_{\text{Th}}}{I_N}$$

*(Special Cases: If $R_{\text{Th}} = 0$, the network has a Thévenin equivalent of an ideal voltage source $V_{\text{Th}}$ with zero series resistance, and **no Norton equivalent** because $I_N \to \infty$. Conversely, if $R_{\text{Th}} = \infty$, the network has a Norton equivalent of an ideal current source $I_N$, and **no Thévenin equivalent** because $V_{\text{Th}} \to \infty$.)*

---


![Figure 2.6](./assets/Figure-2.6.png)
> *Figure 2.6: Norton equivalent circuit ($I_N \\parallel R_N$) and its direct source-transformation equivalence with the Thévenin circuit ($V_{th}$ in series with $R_{th}$).*

## 2.5 Maximum Power Transfer Theorem

In communication transmitters, audio amplifiers, sensor interfaces, and RF front-ends, maximizing the power delivered from a source network to an external load is critical.

### 2.5.1 Statement and proof for resistive load

* **Statement:** A linear DC source network represented by its Thévenin equivalent ($V_{\text{Th}}, R_{\text{Th}}$ with $R_{\text{Th}} > 0$) delivers **maximum power** to a variable resistive load $R_L$ when the load resistance equals the Thévenin source resistance:
  $$R_L = R_{\text{Th}}$$
* **Proof:** When load $R_L$ is connected across the Thévenin equivalent, load current is $I_L = \frac{V_{\text{Th}}}{R_{\text{Th}} + R_L}$, and power absorbed by $R_L$ is:
  $$P_L(R_L) = I_L^2 R_L = \frac{V_{\text{Th}}^2 R_L}{(R_{\text{Th}} + R_L)^2}$$
  Differentiating $P_L$ with respect to $R_L$ and setting $\frac{dP_L}{dR_L} = 0$:
  $$\frac{dP_L}{dR_L} = V_{\text{Th}}^2 \frac{(R_{\text{Th}} + R_L)^2 \cdot 1 - R_L \cdot 2(R_{\text{Th}} + R_L)}{(R_{\text{Th}} + R_L)^4} = V_{\text{Th}}^2 \frac{R_{\text{Th}} - R_L}{(R_{\text{Th}} + R_L)^3} = 0$$
  Solving gives $R_L = R_{\text{Th}}$ (and $\frac{d^2 P_L}{dR_L^2}\big|_{R_L = R_{\text{Th}}} = -\frac{V_{\text{Th}}^2}{8 R_{\text{Th}}^3} < 0$, confirming a global maximum). Substituting $R_L = R_{\text{Th}}$ yields the **maximum available power** $P_{\max}$:
  $$P_{\max} = \frac{V_{\text{Th}}^2}{4 R_{\text{Th}}}$$

### 2.5.2 Efficiency at maximum power transfer

At $R_L = R_{\text{Th}}$, equal power is dissipated inside the internal Thévenin resistance $R_{\text{Th}}$ and the load $R_L$:

$$\eta = \frac{P_L}{P_{\text{total}}} = \frac{I_L^2 R_L}{I_L^2 (R_{\text{Th}} + R_L)} = \frac{R_L}{R_{\text{Th}} + R_L} \xrightarrow{R_L = R_{\text{Th}}} \frac{R_{\text{Th}}}{2 R_{\text{Th}}} = 0.50 \quad (50\%)$$

> [!important] Key Fact
> Maximum power transfer operates at **exactly 50% efficiency** (measured relative to the Thévenin source power; actual internal circuit efficiency may be even lower). Therefore, **impedance matching ($R_L = R_{\text{Th}}$)** is used in low-power signal/RF systems where signal-to-noise ratio matters most, whereas **electric power utilities** operate with $R_L \gg R_{\text{Th}}$ to achieve $> 95\%$ transmission efficiency.

![Figure 2.2](./assets/Figure-2.2.png)
> *Figure 2.2: Normalized load power $P_L / P_{\max}$ and power transfer efficiency $\eta$ versus normalized load resistance $R_L / R_{\text{Th}}$, illustrating the maximum power peak and $50\%$ efficiency at $R_L = R_{\text{Th}}$.*

### 2.5.3 Maximum power transfer with variable load

If $R_L$ is constrained within a bounded range $R_{\min} \le R_L \le R_{\max}$ that does not include $R_{\text{Th}}$, $P_L(R_L)$ is unimodal around $R_{\text{Th}}$: choose $R_L = R_{\min}$ if $R_{\text{Th}} < R_{\min}$, or $R_L = R_{\max}$ if $R_{\text{Th}} > R_{\max}$. *(Conversely, if $R_L$ is fixed and $R_{\text{Th}}$ is adjustable, $P_L = \frac{V_{\text{Th}}^2 R_L}{(R_{\text{Th}} + R_L)^2}$ is maximized by making $R_{\text{Th}} = 0$, NOT $R_{\text{Th}} = R_L$!)*

### 2.5.4 Maximum power transfer in networks with dependent sources

Because Thévenin's theorem reduces any linear network containing dependent sources to $(V_{\text{Th}}, R_{\text{Th}})$, the maximum power transfer condition remains $R_L = R_{\text{Th}}$ whenever $R_{\text{Th}} > 0$. *(If dependent sources make $R_{\text{Th}} \le 0$, the network can supply unlimited power into $R_L \to |R_{\text{Th}}|$ until physical component saturation occurs.)*

---

## 2.6 Reciprocity Theorem

### 2.6.1 Statement and proof

* **Statement:** In any **linear, passive, bilateral, single-source** network, if an ideal voltage source $V_s$ placed in branch $j$ produces a short-circuit current $I_k$ in branch $k$, then moving the identical voltage source $V_s$ into branch $k$ will produce the **exact same current** $I_j = I_k$ in branch $j$ (with the same relative polarity). Dually, an ideal current source $I_s$ applied across node pair $j$ produces an open-circuit voltage $V_k$ across node pair $k$ equal to the voltage $V_j = V_k$ produced across node pair $j$ when $I_s$ is moved to node pair $k$:
  $$\left.\frac{I_k}{V_{sj}}\right|_{V_{sk}=0} = \left.\frac{I_j}{V_{sk}}\right|_{V_{sj}=0} \qquad \text{and} \qquad \left.\frac{V_k}{I_{sj}}\right|_{I_{sk}=0} = \left.\frac{V_j}{I_{sk}}\right|_{I_{sj}=0}$$
* **Proof:** In a linear bilateral resistive network, the mesh resistance matrix $\mathbf{R}_{\text{mesh}}$ is **symmetric** ($R_{jk} = R_{kj}$), so its inverse $\mathbf{G} = \mathbf{R}_{\text{mesh}}^{-1}$ is also symmetric ($G_{kj} = G_{jk}$). Applying source $V_s$ solely in mesh $j$ yields $I_k = G_{kj} V_s$; applying $V_s$ solely in mesh $k$ yields $I_j = G_{jk} V_s = G_{kj} V_s = I_k$.


![Figure 2.7](./assets/Figure-2.7.png)
> *Figure 2.7: Reciprocity theorem test setup illustrating interchange of an ideal voltage excitation $V_s$ and ammeter response $I$ between two branches of a bilateral linear network.*

### 2.6.2 Applicability and exceptions

1. Applies **only** to linear, **bilateral**, passive networks with a **single independent excitation** (or evaluated one source at a time).
2. **Fails** in circuits containing **dependent sources** (which make $\mathbf{R}_{\text{mesh}}$ and $\mathbf{G}_{\text{node}}$ asymmetric), nonlinear elements (diodes), or time-varying elements.
3. **Important Precaution:** When interchanging a voltage source and an ammeter, preserve the internal impedance of each branch (an ideal voltage source has $R = 0$, matching an ideal ammeter; an ideal current source has $R = \infty$, matching an ideal voltmeter). Do **not** transform the source between voltage and current types during reciprocity interchange!

---

## 2.7 Substitution Theorem

### 2.7.1 Statement and proof

* **Statement:** If the branch voltage $v_k$ and branch current $i_k$ of any branch $k$ in a network (which has a unique solution) are known, then branch $k$ can be **replaced (substituted)** by any other branch having the **exact same terminal voltage $v_k$ and current $i_k$**—specifically:
  1. An ideal independent **voltage source** of value $v_k$, OR
  2. An ideal independent **current source** of value $i_k$, OR
  3. A resistor of value $R_k = v_k / i_k$ (for DC),
  without altering any voltage or current anywhere else in the network.
* **Proof:** Replacing branch $k$ by an element enforcing the identical $(v_k, i_k)$ pair leaves every KCL node equation and every KVL loop equation in the entire network completely unchanged. Since the network has a unique solution, all remaining voltages and currents remain identical.


![Figure 2.10](./assets/Figure-2.10.png)
> *Figure 2.10: Substitution theorem illustrating replacement of any branch carrying current $I_{ab}$ and voltage $V_{ab}$ with an equivalent independent voltage source $V_{ab}$ or current source $I_{ab}$ without altering the rest of the network.*

### 2.7.2 Use in network simplification

The substitution theorem allows replacing a nonlinear element (such as a diode at a known Q-point) or a subnetwork with an equivalent independent source, enabling superposition or sensitivity analysis on the remaining linear portion of the circuit.

---

## 2.8 Millman's Theorem

### 2.8.1 Statement and proof

* **Statement:** When $n$ practical voltage sources $(V_1, R_1), (V_2, R_2), \dots, (V_n, R_n)$ (with conductances $G_k = 1/R_k$) are connected **in parallel** between two common nodes $a$ and $b$, they collapse into a single equivalent practical voltage source $(V_M, R_M)$ given by:
  $$V_M = \frac{\sum_{k=1}^{n} G_k V_k}{\sum_{k=1}^{n} G_k} = \frac{\dfrac{V_1}{R_1} + \dfrac{V_2}{R_2} + \dots + \dfrac{V_n}{R_n}}{\dfrac{1}{R_1} + \dfrac{1}{R_2} + \dots + \dfrac{1}{R_n}}, \qquad R_M = \frac{1}{\sum_{k=1}^{n} G_k} = R_1 \parallel R_2 \parallel \dots \parallel R_n$$
* **Proof:** Convert each series pair $(V_k, R_k)$ into its Norton current equivalent ($I_k = G_k V_k$ in parallel with $G_k$). Parallel current sources sum to $I_{\text{eq}} = \sum_{k=1}^n G_k V_k$ and parallel conductances sum to $G_{\text{eq}} = \sum_{k=1}^n G_k$. Transforming back to a single Thévenin voltage source gives $V_M = I_{\text{eq}} / G_{\text{eq}}$ and $R_M = 1 / G_{\text{eq}}$.

### 2.8.2 Parallel voltage sources

Millman's theorem provides an immediate single-step formula for the common bus voltage of parallel-connected power supplies, battery cells, or multi-input resistive digital-to-analog (DAC) summing networks (where an open-circuit resistor branch with no source simply has $V_k = 0$ in the numerator while still contributing $G_k$ to the denominator).

---


![Figure 2.8](./assets/Figure-2.8.png)
> *Figure 2.8: Millman's theorem reducing $n$ parallel practical voltage-source branches ($V_k, R_k$) into a single equivalent source $V_M$ in series with $R_M$.*

## 2.9 Compensation Theorem

### 2.9.1 Statement and proof

* **Statement:** In any linear network, if the resistance of a branch $k$ carrying current $I_k$ is changed by an increment $\Delta R$ (from $R_k$ to $R_k + \Delta R$), the resulting incremental changes ($\Delta V, \Delta I$) in all voltages and currents throughout the network are identical to those produced by inserting a **compensation voltage source** $V_c = I_k' \, \Delta R$ in series with the modified branch (opposing $I_k$, where $I_k' = I_k + \Delta I_k$ is the new branch current after the change) while **deactivating all original independent sources** in the network:
  $$V_c = I_k' \, \Delta R = \frac{I_k \, \Delta R}{1 + \dfrac{\Delta R}{R_{\text{Th},k}}}$$
  where $R_{\text{Th},k}$ is the Thévenin resistance seen looking into branch $k$'s terminals.
* **Proof:** After changing $R_k \to R_k + \Delta R$, the total voltage across the branch is $V_k' = I_k'(R_k + \Delta R) = I_k' R_k + I_k' \Delta R$, which equals the original resistor $R_k$ in series with an independent source $V_c = I_k' \Delta R$ (by the Substitution Theorem). Applying superposition separates the original response $(V, I)$ from the perturbation response $(\Delta V, \Delta I)$ driven solely by $V_c$ with all original independent sources killed.

### 2.9.2 Application to bridge sensitivity

In a balanced Wheatstone bridge ($R_1 R_4 = R_2 R_3$, $I_G = 0$), if a sensor arm $R_1$ (carrying current $I_1$) changes by a small amount $\Delta R_1 \ll R_1$ (such as a strain gauge or RTD), the compensation theorem immediately yields the bridge unbalance detector current $\Delta I_G$ using $V_c \approx I_1 \Delta R_1$ without re-solving the entire bridge.

---


![Figure 2.9](./assets/Figure-2.9.png)
> *Figure 2.9: Compensation theorem equivalent circuit replacing a resistance perturbation $\\Delta R$ with a compensating voltage source $V_c = I \\Delta R$ to compute incremental branch changes.*

## 2.10 Tellegen's Theorem

Formulated by Bernard D. H. Tellegen in 1952, **Tellegen's Theorem** is a purely topological conservation law derived solely from Kirchhoff's laws and graph incidence matrices.

### 2.10.1 Statement and proof

* **Statement:** Consider any lumped network graph with $n$ nodes and $b$ directed branches. Let $\{v_1, v_2, \dots, v_b\}$ be **any** set of branch voltages obeying **KVL**, and let $\{i_1, i_2, \dots, i_b\}$ be **any** set of branch currents obeying **KCL** (using the passive sign convention), even if the voltages and currents belong to different instants of time or different networks sharing the exact same directed graph topology. Then:
  $$\sum_{k=1}^{b} v_k \, i_k = \mathbf{v}^T \mathbf{i} = 0$$
* **Proof:** Let $\mathbf{A}$ be the $(n-1) \times b$ reduced incidence matrix of the graph and $\mathbf{e}$ be the $(n-1) \times 1$ vector of node-to-reference voltages. By KVL, branch voltages are related to node voltages by $\mathbf{v} = \mathbf{A}^T \mathbf{e}$; by KCL, branch currents satisfy $\mathbf{A} \mathbf{i} = \mathbf{0}$. Taking the inner product:
  $$\mathbf{v}^T \mathbf{i} = (\mathbf{A}^T \mathbf{e})^T \mathbf{i} = \mathbf{e}^T (\mathbf{A} \mathbf{i}) = \mathbf{e}^T \mathbf{0} = 0$$

### 2.10.2 Conservation of power

Setting $\mathbf{v} = \mathbf{v}(t)$ and $\mathbf{i} = \mathbf{i}(t)$ at the same instant $t$ immediately proves **conservation of instantaneous power** ($\sum_{k=1}^b p_k(t) = 0$) for any linear, nonlinear, active, or time-varying circuit.

### 2.10.3 Relation to Kirchhoff's laws

Tellegen's theorem requires **nothing** about element constitutive laws ($v\text{-}i$ relations); it is an algebraic identity equivalent to the orthogonality of the KVL loop subspace and the KCL cut-set subspace ($\mathbf{v} \perp \mathbf{i}$), and is used to prove reciprocity, sensitivity adjoint network theorems, and power conservation across multi-port systems.

---


![Figure 2.12](./assets/Figure-2.12.png)
> *Figure 2.12: Tellegen's theorem branch-power conservation ($\sum v_k i_k = 0$) illustrated on a 4-branch directed network obeying KCL and KVL.*

## 2.11 Miller's Theorem

Formulated by John Milton Miller in 1920, **Miller's Theorem** decouples a floating feedback branch bridging two nodes whose voltage ratio is known—essential for analyzing high-frequency BJT/MOSFET amplifier bandwidth ($C_\mu, C_{gd}$) and op-amp feedback circuits.

### 2.11.1 Statement and proof

* **Statement:** Consider a linear branch of impedance $Z$ (resistance $R$ in DC) connected directly between two nodes $1$ and $2$ whose node voltages maintain a known ratio $K = V_2 / V_1$ ($K \ne 1$). Then the bridging branch $Z$ can be replaced by **two separate grounded branches**—$Z_1$ from node $1$ to ground and $Z_2$ from node $2$ to ground—without changing any node voltages or branch currents elsewhere in the network:
  $$Z_1 = \frac{Z}{1 - K}, \qquad Z_2 = \frac{Z}{1 - \dfrac{1}{K}} = \frac{K Z}{K - 1}$$
* **Proof:** The current flowing from node $1$ to node $2$ through the bridging branch $Z$ is:
  $$I_1 = \frac{V_1 - V_2}{Z} = \frac{V_1 - K V_1}{Z} = \frac{V_1}{Z / (1 - K)} \equiv \frac{V_1}{Z_1}$$
  Meanwhile, the current leaving node $2$ through $Z$ toward node $1$ is:
  $$I_2 = \frac{V_2 - V_1}{Z} = \frac{V_2 - V_2 / K}{Z} = \frac{V_2}{Z / (1 - 1/K)} \equiv \frac{V_2}{Z_2}$$
  Replacing the floating branch $Z$ with grounded impedances $Z_1$ at node $1$ and $Z_2$ at node $2$ draws the exact same terminal currents $I_1$ and $I_2$, preserving KCL at every node.

> [!important] Key Fact
> **The Miller Multiplication Effect:** In an inverting voltage amplifier with large negative gain $K = -A_v$ ($A_v > 0$), the input-side equivalent impedance shrinks to $Z_1 = \frac{Z}{1 + A_v}$. For a feedback capacitor $C_f$ ($Z = 1/sC_f$), the effective input capacitance multiplies by $(1 + A_v)$ to $C_{\text{in,Miller}} = C_f(1 + A_v)$, dominating the high-frequency roll-off of common-emitter and common-source amplifiers!

![Figure 2.3](./assets/Figure-2.3.png)
> *Figure 2.3: Miller's Theorem transformation splitting a floating bridging impedance $Z$ between nodes with voltage ratio $K = V_2 / V_1$ into equivalent grounded shunt impedances $Z_1 = Z / (1 - K)$ and $Z_2 = K Z / (K - 1)$.*

### 2.11.2 Dual of Miller's theorem

If a floating branch of admittance $Y$ (or impedance $Z$) carries current $I_1$ into node $1$ and $I_2$ out of node $2$ with known current ratio $\alpha = I_2 / I_1$ (as in series-series current feedback), the bridging branch can be decoupled into two series impedances $Z_a = Z(1 + \alpha)$ and $Z_b = Z(1 + 1/\alpha)$ inserted in series with the respective terminals.

---


![Figure 2.11](./assets/Figure-2.11.png)
> *Figure 2.11: Dual of Miller's theorem splitting a series impedance $Z$ in a current-gain ($I_2 = K I_1$) two-node network into decoupled series elements.*

## 2.12 Summary of Theorems

### 2.12.1 Comparison table of theorems

| Theorem | Network Requirements | Core Mathematical Relation | Primary Analytical Advantage |
| :--- | :--- | :--- | :--- |
| **Superposition** | Linear (independent + dependent sources) | $y = \sum_i y_i$ (kill other independent sources) | Separates effects of multiple sources (DC + AC) |
| **Thévenin** | Linear two-terminal network | $v_{ab} = V_{\text{Th}} - R_{\text{Th}} i_L$ | Simplifies complex network to single series source |
| **Norton** | Linear two-terminal network | $i_L = I_N - v_{ab} / R_N$ | Dual of Thévenin; ideal for parallel nodal loads |
| **Max Power Transfer** | Linear source + variable load | $R_L = R_{\text{Th}},\ P_{\max} = \frac{V_{\text{Th}}^2}{4 R_{\text{Th}}},\ \eta = 50\%$ | Maximizes power delivered to load |
| **Reciprocity** | Linear, passive, **bilateral**, single-source | $I_k / V_{sj} = I_j / V_{sk}$ | Swaps excitation and response positions |
| **Substitution** | Any network with unique solution | Replace branch $(v_k, i_k)$ by $V_k$ or $I_k$ | Isolates nonlinear or varying branch |
| **Millman** | Parallel practical voltage sources | $V_M = \frac{\sum G_k V_k}{\sum G_k},\ R_M = \frac{1}{\sum G_k}$ | Collapses parallel branches in one step |
| **Compensation** | Linear network with perturbed branch $\Delta R$ | $V_c = I_k' \Delta R$ (kill original sources) | Computes small-change sensitivity directly |
| **Tellegen** | **Any** lumped network obeying KCL & KVL | $\sum_{k=1}^b v_k i_k = 0$ | Universal topological power conservation |
| **Miller** | Linear bridging branch with $K = V_2 / V_1$ | $Z_1 = \frac{Z}{1-K},\ Z_2 = \frac{KZ}{K-1}$ | Decouples feedback paths in amplifiers |

### 2.12.2 Selecting the right theorem

* **Varying a single load resistor $R_L$ or finding maximum power:** Use **Thévenin's Theorem** (or **Norton's Theorem** for parallel loads).
* **Multiple independent sources at different frequencies (e.g., DC bias + AC signal):** Use **Superposition**.
* **Many parallel source-resistor branches feeding one bus:** Use **Millman's Theorem**.
* **Evaluating the effect of a small sensor resistance drift $\Delta R$ in a bridge:** Use **Compensation Theorem**.
* **Decoupling a feedback resistor or capacitor across an inverting amplifier stage:** Use **Miller's Theorem**.

---

[[INDEX|← Syllabus]] | [[01-Basic-Network-Concepts|← Previous]] | [[03-Single-Phase-AC-Circuits|Next →]]