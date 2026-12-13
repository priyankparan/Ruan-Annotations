---
subject: "Digital Electronics"
topic: 7
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[06-Arithmetic-Circuits-And-The-ALU|← Previous]] | [[08-Registers-Counters-And-Finite-State-Machines|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 7. Latches and Flip-Flops

```mermaid
mindmap
  root((Latches and Flip-Flops))
    The Sequential Concept
      Combinational vs Sequential
      Bistable Feedback Loops
      Synchronous vs Asynchronous
      Clock Terminology
    Latches
      SR Latch NOR and NAND
      Gated SR Latch
      D Latch Transparency
      Level-Sensitive Hazards
    Flip-Flops
      Master-Slave Construction
      D JK and T Flip-Flops
      Asynchronous Controls
      Characteristic and Excitation Tables
      Flip-Flop Conversions
      Edge Types and Enables
    Timing Parameters
      Setup Time tsu
      Hold Time th
      Clock-to-Q Delay tcq
      Minimum Pulse Width
      Timing Violations
    Multivibrators and Timers
      Astable Monostable Bistable
      555 Timer Architecture
      One-Shot ICs 74121 and 74123
      Schmitt-Trigger Oscillator
      Latch-Based and Two-Phase Clocking
```

## 7.1 The Sequential Concept

Combinational circuits alone cannot store history, count events, or execute multi-step algorithms because their outputs vanish or change the instant their inputs change. **Sequential logic circuits** overcome this limitation by introducing memory elements capable of holding binary state over time.

### 7.1.1 Combinational vs. sequential

In a **sequential circuit**, the outputs at time $t$ depend not only on the **present external inputs** $X(t)$, but also on the **present internal state** $Q(t)$ stored in memory elements—which summarizes the entire past history of inputs:

$$Z(t) = g\big(X(t), \, Q(t)\big), \qquad Q(t + \Delta t) = f\big(X(t), \, Q(t)\big)$$

| Attribute | Combinational Logic | Sequential Logic |
| :--- | :--- | :--- |
| **Output Dependence** | Present inputs $X(t)$ only | Present inputs $X(t)$ and present state $Q(t)$ |
| **Feedback Loops** | Strictly acyclic (no feedback) | Contains closed regenerative feedback loops |
| **Memory Capability** | None (stateless) | Stores $1$ or more bits of state |
| **Primary Building Blocks** | Logic gates (AND, OR, NOT, MUX) | Latches, Flip-Flops, Registers, Counters |

### 7.1.2 Feedback creates memory

Connecting two inverting logic gates in a closed ring (**cross-coupled inverters**) creates a **bistable element** with two stable equilibrium states (`Q = 0, Q_bar = 1` and `Q = 1, Q_bar = 0`) and one unstable metastable equilibrium point where $V_1 = V_2 = V_M$:

* If noise perturbs $V_1$ slightly above $V_M$, the first inverter drives $V_2$ toward $0\text{ V}$, which causes the second inverter to reinforce $V_1$ toward $V_{DD}$ (**positive regenerative feedback**).
* Because the circuit holds its state indefinitely as long as power is applied, a cross-coupled inverter pair stores **1 bit of static memory**—forming the core of every latch, flip-flop, and SRAM cell.

![Figure 7.1](./assets/Figure-7.1.png)
> *Figure 7.1: Cross-coupled inverter bistable loop alongside its overlaid Voltage Transfer Characteristics (VTCs), showing the two stable operating points (*$Q = 0$ *and* $Q = 1$*) and the unstable metastable intersection (*$V_M$*).*

### 7.1.3 Synchronous vs. asynchronous

Sequential circuits are categorized by *when* their internal memory elements are permitted to update their state:

* **Synchronous Sequential Circuits:** State transitions occur **only** at discrete, globally coordinated instants dictated by a periodic master **Clock (`CLK`)** signal (specifically on rising or falling clock edges). Combinational glitches between clock edges are ignored, making timing deterministic and scalable to billion-transistor systems.
* **Asynchronous Sequential Circuits:** Have no global clock; memory elements change state immediately whenever any input signal transitions. Faster in principle, but vulnerable to race conditions, critical hazards, and timing-dependent failures (analyzed in Chapter 8).

### 7.1.4 Clock terms

A periodic digital clock waveform $CLK(t)$ is defined by five fundamental timing parameters:

1. **Clock Period ($T_{\text{clk}}$):** The time interval (in $\text{ns}$ or $\text{ps}$) between two consecutive rising (or falling) edges.
2. **Clock Frequency ($f_{\text{clk}}$):** The switching rate in Hertz ($\text{MHz}$ or $\text{GHz}$), given by $f_{\text{clk}} = 1 / T_{\text{clk}}$.
3. **Duty Cycle ($D$):** The percentage of one clock period during which the clock signal is HIGH:

$$D = \frac{t_{\text{HIGH}}}{T_{\text{clk}}} \times 100\%$$

4. **Rising Edge (Positive Edge):** The `0 -> 1` transition of `CLK` (often denoted $\uparrow$ or `posedge`).
5. **Falling Edge (Negative Edge):** The `1 -> 0` transition of `CLK` (often denoted $\downarrow$ or `negedge`).

---

## 7.2 Latches

A **latch** is a **level-sensitive** bistable storage element: whenever its enable/control input is asserted, the latch is **transparent** (changes on the data inputs immediately propagate to the output); when de-asserted, the latch holds its last captured state.

### 7.2.1 SR latch (NOR)

An active-high **Set-Reset (SR) Latch** consists of two cross-coupled **NOR** gates with inputs $S$ (Set) and $R$ (Reset) and complementary outputs $Q$ and $\overline{Q}$:

$$Q_{\text{next}} = \overline{R + \overline{Q}}, \qquad \overline{Q}_{\text{next}} = \overline{S + Q}$$

| $S$ | $R$ | $Q_{\text{next}}$ | $\overline{Q}_{\text{next}}$ | Operating Mode |
| :---: | :---: | :---: | :---: | :--- |
| $0$ | $0$ | $Q$ | $\overline{Q}$ | **Hold (Memory):** Both NOR gates act as inverters holding previous state |
| $0$ | $1$ | $0$ | $1$ | **Reset:** $R=1$ forces $Q=0$; $S=0$ and $Q=0$ yield $\overline{Q}=1$ |
| $1$ | $0$ | $1$ | $0$ | **Set:** $S=1$ forces $\overline{Q}=0$; $R=0$ and $\overline{Q}=0$ yield $Q=1$ |
| $1$ | $1$ | $0^*$ | $0^*$ | **Forbidden / Invalid:** Violates $Q = \overline{\overline{Q}}$; leads to race/metastability if both drop to `0` simultaneously |

### 7.2.2 SR latch (NAND)

An active-low **$\overline{\text{S}}\,\overline{\text{R}}$ Latch** consists of two cross-coupled **NAND** gates:

* **Hold:** $\overline{S} = 1, \overline{R} = 1$ ($Q_{\text{next}} = Q$).
* **Set:** $\overline{S} = 0, \overline{R} = 1 \implies Q_{\text{next}} = 1, \overline{Q}_{\text{next}} = 0$.
* **Reset:** $\overline{S} = 1, \overline{R} = 0 \implies Q_{\text{next}} = 0, \overline{Q}_{\text{next}} = 1$.
* **Forbidden:** $\overline{S} = 0, \overline{R} = 0 \implies Q = \overline{Q} = 1$ (invalid state).

### 7.2.3 Gated SR latch

Adding two steering AND gates (or NAND gates in an all-NAND implementation) controlled by an **Enable (`EN` / `C`)** input isolates the cross-coupled core from input transitions whenever `EN = 0`:

* When `EN = 0`: The steering gates output `0` (or `1` for NAND core), locking the latch in **Hold** mode regardless of $S$ and $R$.
* When `EN = 1`: $S$ and $R$ pass directly to the latch core, behaving identically to an ungated SR latch.

### 7.2.4 D latch

The **D (Data / Transparent) Latch** eliminates the illegal $S = R = 1$ input state of the gated SR latch by connecting $S = D$ and $R = \overline{D}$ through a single inverter:

$$Q_{\text{next}} = EN \cdot D + \overline{EN} \cdot Q$$

![Figure 7.2](./assets/Figure-7.2.png)
> *Figure 7.2: Gate-level schematics and timing waveforms of the NOR SR latch, gated D latch (showing transparent window when* $EN = 1$ *and hold window when* $EN = 0$*), and edge-triggered Master-Slave D flip-flop.*

| $EN$ | $D$ | $Q_{\text{next}}$ | Latch State |
| :---: | :---: | :---: | :--- |
| $0$ | `X` | $Q$ | **Opaque / Latched:** Output holds last sampled value |
| $1$ | $0$ | $0$ | **Transparent:** $Q$ follows $D = 0$ immediately |
| $1$ | $1$ | $1$ | **Transparent:** $Q$ follows $D = 1$ immediately |

### 7.2.5 Level-sensitive hazards

Because a D latch remains **transparent** during the entire half-cycle while `EN = 1`, two critical problems arise in synchronous design:

1. **Glitch Pass-Through:** Any combinational hazard arriving on $D$ while `EN = 1` passes straight through to $Q$, corrupting downstream logic.
2. **Race-Through (Shoot-Through):** If the output $Q$ of a latch feeds back into its own input $D$ through fast combinational logic while `EN = 1`, the signal can race around the loop multiple times within a single clock pulse, producing unpredictable oscillations.

---

## 7.3 Flip-Flops

A **flip-flop** is an **edge-triggered** bistable memory element that samples its data inputs and updates its state **only** at the discrete instant of an active clock transition (rising edge or falling edge), remaining completely opaque before and after the edge.

```mermaid
flowchart LR
    CLK["Master Clock (CLK)"] --> EDGE["Edge-Detector or Master-Slave Stage"]
    IN["Inputs (S R D J K T)"] --> STEER["Steering Logic"]
    STEER --> CORE["Bistable Core (Q and Q_bar)"]
    EDGE --> CORE
    ASYNC["Async Controls (PRE_n CLR_n)"] --> CORE
    CORE --> OUT["Registered Output Q"]
```

> [!important] Key Fact
> Unlike a level-sensitive latch (which stays transparent throughout the entire active clock half-cycle), an edge-triggered flip-flop isolates its output from input glitches before and after the active clock transition—provided $D$ stays stable across the $[t_{\text{clk}} - t_{su}, \; t_{\text{clk}} + t_h]$ aperture window.

### 7.3.1 Master-slave construction

A positive-edge-triggered **Master-Slave D Flip-Flop** cascades two level-sensitive D latches in series driven by **complementary clock phases**:

* **Master Latch (Leading):** Controlled by $\overline{\text{CLK}}$ (transparent when $\text{CLK} = 0$, opaque when $\text{CLK} = 1$).
* **Slave Latch (Trailing):** Controlled by $\text{CLK}$ (opaque when $\text{CLK} = 0$, transparent when $\text{CLK} = 1$).

```mermaid
flowchart LR
    D["Data In D"] --> M["Master D-Latch (EN = CLK_bar)"]
    M -->|"Qm"| S["Slave D-Latch (EN = CLK)"]
    S --> Q["Output Q"]
    CLK["CLK"] --> INV["NOT Gate"] -->|"CLK_bar"| M
    CLK --> S
```

**Operation Across a Rising Clock Edge (`0 -> 1`):**
1. While $\text{CLK} = 0$: The Master latch tracks $D$ ($Q_m = D$), while the Slave latch is locked and holds the previous output $Q$.
2. At the rising edge $\text{CLK}: 0 \to 1$: The Master latch immediately locks the instantaneous value of $D$, and the Slave latch simultaneously opens to pass that locked Master value $Q_m$ to $Q$.
3. While $\text{CLK} = 1$: Because the Master latch is opaque, subsequent changes or glitches on $D$ cannot reach the Slave latch until the next clock cycle.

#### Master-Slave SR and JK Flip-Flops & the "Ones-Catching" Hazard
In classic **Master-Slave SR / JK Flip-Flops** built from two gated SR latches clocked by $\text{CLK}$ (Master) and $\overline{\text{CLK}}$ (Slave) with feedback from $Q$/$\overline{Q}$:
* While $\text{CLK} = 1$, the Master SR latch remains open. If a brief positive glitch occurs on $J$ while $Q = 0$ (or on $K$ while $Q = 1$) and then returns to `0` before $\text{CLK}$ falls, the Master latch **latches that transient `1`** and transfers it to the Slave on the falling edge—a flaw known as **ones-catching**.
* **Modern True Edge-Triggered Construction (6-NAND DFF):** Standard-cell libraries eliminate ones-catching using three cross-coupled SR NAND latches (classic 6-NAND positive-edge-triggered D flip-flop) or CMOS transmission-gate master-slave stages where the Master stage is transparent on $\text{CLK} = 0$ and samples only at the rising edge.

![Figure 7.7](./assets/Figure-7.7.png)
> *Figure 7.7: Gate-level internals of a Master-Slave SR/JK flip-flop alongside timing waveforms demonstrating the "ones-catching" hazard caused by a transient input pulse during the active master clock window.*

#### Clocked SR Flip-Flop (Edge-Triggered)

Before introducing the D, JK, and T variants, the **Clocked SR (Set-Reset) Flip-Flop** replaces the level-sensitive enable of a gated SR latch with a rising-edge pulse detector (or master-slave pair) so state changes occur **strictly** on the active clock edge:

$$Q^+ = S + \overline{R}Q \qquad (\text{constraint: } S \cdot R = 0)$$

| Clock (`CLK`) | $S$ | $R$ | $Q^+$ | $\overline{Q}^+$ | Operating Mode |
| :---: | :---: | :---: | :---: | :---: | :--- |
| $\uparrow$ | $0$ | $0$ | $Q$ | $\overline{Q}$ | **Hold** (Memory preserved) |
| $\uparrow$ | $0$ | $1$ | $0$ | $1$ | **Reset** (Clear to `0`) |
| $\uparrow$ | $1$ | $0$ | $1$ | $0$ | **Set** (Preset to `1`) |
| $\uparrow$ | $1$ | $1$ | `?` | `?` | **Forbidden / Indeterminate** (Both steering lines active; race on release) |
| $0, \, 1, \, \downarrow$ | `X` | `X` | $Q$ | $\overline{Q}$ | **Hold (Opaque)** |

* **Why SR Flip-Flops Are Upgraded to D and JK:** Leaving $S = R = 1$ undefined creates an illegal input state; forcing $R = \overline{S}$ creates the **D flip-flop**, while feeding $Q$/$\overline{Q}$ back into steering gates converts `11` into **Toggle** (the **JK flip-flop**).

![Figure 7.9](./assets/Figure-7.9.png)
> *Figure 7.9: Edge-triggered SR flip-flop gate-level schematic (pulse-steered NAND stages driving an output SR latch) alongside its clocked input-output timing waveform highlighting Set, Hold, Reset, and the forbidden $S=R=1$ region.*

### 7.3.2 D flip-flop

The **D (Data / Delay) Flip-Flop** eliminates the forbidden $S = R = 1$ condition by driving the internal set and reset paths with complementary signals ($S = D$, $R = \overline{D}$). It captures $D$ at the active clock edge and holds it until the next active clock edge:

$$Q^+ = D$$

| Clock (`CLK`) | $D$ | $Q^+$ | $\overline{Q}^+$ | Operating Mode |
| :---: | :---: | :---: | :---: | :--- |
| $\uparrow$ | $0$ | $0$ | $1$ | **Load `0` (Reset)** |
| $\uparrow$ | $1$ | $1$ | $0$ | **Load `1` (Set)** |
| $0, \, 1, \, \downarrow$ | `X` | $Q$ | $\overline{Q}$ | **Hold (Opaque)** |

* **Gate-Level 6-NAND Positive-Edge-Triggered DFF:** Built from three interconnected NAND latches—an upper input latch, a lower input latch, and the output SR NAND latch:
  * When $\text{CLK} = 0$: Both intermediate steering lines stay at `1`, locking the output latch in Hold while the input latches track $D$.
  * At $\text{CLK}: 0 \to 1$: One steering line drops to `0` based on the setup-time snapshot of $D$, updating the output latch and simultaneously disabling the opposing steering latch so further changes on $D$ while $\text{CLK} = 1$ are ignored.
* **System Role:** Because $Q^+$ depends solely on $D$, the D flip-flop acts as a 1-bit synchronous register stage or unit-cycle delay element ($z^{-1}$).

![Figure 7.8](./assets/Figure-7.8.png)
> *Figure 7.8: Classic 6-NAND positive-edge-triggered D flip-flop schematic, internal SR flip-flop construction, and edge-triggered input-to-output timing waveforms for D, JK, and T flip-flops.*

### 7.3.3 JK flip-flop

The **JK Flip-Flop** is the universal edge-triggered flip-flop. It generalizes the clocked SR flip-flop by feeding $Q$ and $\overline{Q}$ back into two 3-input input steering gates ($S_{\text{int}} = J\overline{Q}, \; R_{\text{int}} = KQ$), converting the forbidden `11` input into a deterministic **Toggle** operation:

$$Q^+ = J\overline{Q} + \overline{K}Q$$

| Clock (`CLK`) | $J$ | $K$ | $Q^+$ | Flip-Flop Operation |
| :---: | :---: | :---: | :---: | :--- |
| $\uparrow$ | $0$ | $0$ | $Q$ | **Hold** (No change) |
| $\uparrow$ | $0$ | $1$ | $0$ | **Reset** (Clear to `0`) |
| $\uparrow$ | $1$ | $0$ | $1$ | **Set** (Preset to `1`) |
| $\uparrow$ | $1$ | $1$ | $\overline{Q}$ | **Toggle** (Invert current state) |
| $0, \, 1, \, \downarrow$ | `X` | `X` | $Q$ | **Hold (Opaque)** |

* **Why Race-Around Is Eliminated:** Unlike a level-sensitive gated JK latch (where $J = K = 1$ causes continuous oscillation while the enable pulse is HIGH — the **race-around condition**), an edge-triggered or master-slave JK flip-flop samples $Q$ and $\overline{Q}$ once at the active edge, allowing **at most one toggle per clock period**.

> [!warning] Common Pitfall
> Never apply $J = K = 1$ to a **level-sensitive** JK latch with a clock pulse wider than the internal propagation delay ($t_{\text{pw}} > t_{pd}$): the output will toggle repeatedly during the pulse, leaving $Q$ indeterminate (**race-around condition**). Always use edge-triggered or master-slave flip-flops.

![Figure 7.10](./assets/Figure-7.10.png)
> *Figure 7.10: Edge-triggered JK flip-flop gate-level schematic showing 3-input input steering NAND gates with $Q$ and $\overline{Q}$ cross-feedback, alongside a rising-edge timing waveform demonstrating Hold, Reset, Set, and Toggle.*

### 7.3.4 T flip-flop

The **T (Toggle) Flip-Flop** has a single synchronous control input $T$, constructed either by tying the inputs of a JK flip-flop together ($J = K = T$) or by driving a D flip-flop through an XOR gate ($D = T \oplus Q$):

$$Q^+ = T \oplus Q = T\overline{Q} + \overline{T}Q$$

| Clock (`CLK`) | $T$ | $Q^+$ | Operating Mode |
| :---: | :---: | :---: | :--- |
| $\uparrow$ | $0$ | $Q$ | **Hold** (State preserved) |
| $\uparrow$ | $1$ | $\overline{Q}$ | **Toggle** (State complemented) |
| $0, \, 1, \, \downarrow$ | `X` | $Q$ | **Hold (Opaque)** |

* **Frequency Division & Counters:** When $T = 1$ continuously, $Q$ changes state once per active clock edge, completing one full output cycle every two clock cycles ($f_{\text{out}} = f_{\text{clk}} / 2$) with an exact $50\%$ duty cycle regardless of the input clock's duty cycle. Cascading $n$ T flip-flops yields binary frequency division by $2^n$.

![Figure 7.11](./assets/Figure-7.11.png)
> *Figure 7.11: T (Toggle) flip-flop realizations from a JK flip-flop ($J=K=T$) and from a D flip-flop with XOR feedback ($D = T \oplus Q$), together with a divide-by-2 and cascaded divide-by-4 timing diagram.*

> [!tip] Tip
> Remember all four flip-flop characteristic equations from one unified form: start with $Q^+ = S + \overline{R}Q$ (with $SR = 0$), substitute $S = D, R = \overline{D}$ for D ($Q^+ = D$), substitute $S = J\overline{Q}, R = KQ$ for JK ($Q^+ = J\overline{Q} + \overline{K}Q$), and set $J = K = T$ for T ($Q^+ = T \oplus Q$).

### 7.3.5 Asynchronous controls

Most practical flip-flops provide overriding **asynchronous** initialization inputs—**Preset (`PRE` / `SET`)** and **Clear (`CLR` / `RST`)**—that force $Q = 1$ or $Q = 0$ immediately regardless of the clock or synchronous data inputs:

* **Active-Low Convention ($\overline{\text{PRE}}, \overline{\text{CLR}}$):** Both are normally held HIGH (`1`) during synchronous operation; asserting $\overline{\text{CLR}} = 0$ immediately resets $Q \to 0$, and asserting $\overline{\text{PRE}} = 0$ immediately sets $Q \to 1$ (asserting both simultaneously is forbidden).
* **Synchronous Reset Alternative:** Gates the reset signal into the synchronous $D$ input ($D_{\text{eff}} = D \cdot \overline{\text{SYNC\_RST}}$) so reset occurs cleanly only on the active clock edge, avoiding asynchronous recovery/removal timing hazards.

### 7.3.6 Characteristic equations

The **characteristic equation** defines the next state $Q^+$ algebraically as a Boolean function of the present inputs and present state $Q$:

| Flip-Flop Type | Characteristic Equation ($Q^+$) | Forbidden Input Condition |
| :--- | :--- | :--- |
| **SR** | $Q^+ = S + \overline{R}Q$ | $S \cdot R = 1$ |
| **D** | $Q^+ = D$ | None |
| **JK** | $Q^+ = J\overline{Q} + \overline{K}Q$ | None |
| **T** | $Q^+ = T \oplus Q = T\overline{Q} + \overline{T}Q$ | None |

### 7.3.7 Excitation tables

An **excitation table** answers the inverse synthesis question: *given the desired state transition $Q \to Q^+$, what input values must be applied to the flip-flop before the clock edge?*

| Present State ($Q$) | Next State ($Q^+$) | $S$ | $R$ | $D$ | $J$ | $K$ | $T$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $0$ | $0$ | $0$ | `X` | $0$ | $0$ | `X` | $0$ |
| $0$ | $1$ | $1$ | $0$ | $1$ | $1$ | `X` | $1$ |
| $1$ | $0$ | $0$ | $1$ | $0$ | `X` | $1$ | $1$ |
| $1$ | $1$ | `X` | $0$ | $1$ | `X` | $0$ | $0$ |

### 7.3.8 Conversions

To convert a given flip-flop of **Type A** (available hardware) into a target flip-flop of **Type B** (desired behavior):

1. Write the truth table listing all combinations of Type B's inputs and the present state $Q$, and evaluate Type B's next state $Q^+$.
2. Use Type A's **excitation table** to determine the required inputs to Type A that produce each transition $Q \to Q^+$.
3. Simplify the Boolean expressions for Type A's inputs in terms of Type B's inputs and $Q$ via K-maps:
   * **D $\to$ JK:** $D = J\overline{Q} + \overline{K}Q$.
   * **D $\to$ T:** $D = T \oplus Q$.
   * **JK $\to$ D:** $J = D, \; K = \overline{D}$.
   * **JK $\to$ T:** $J = T, \; K = T$.

### 7.3.9 Edge types

* **Positive-Edge-Triggered (Rising Edge):** Samples inputs on the `0 -> 1` clock transition; schematic symbol has a plain dynamic clock triangle (`>`).
* **Negative-Edge-Triggered (Falling Edge):** Samples inputs on the `1 -> 0` clock transition; schematic symbol has an inversion bubble preceding the clock triangle (`o>`).

![Figure 7.3](./assets/Figure-7.3.png)
> *Figure 7.3: Standard IEEE schematic symbols for D latch, positive-edge-triggered D flip-flop, negative-edge-triggered D flip-flop with asynchronous* $\overline{\text{PRE}}/\overline{\text{CLR}}$*, JK flip-flop, T flip-flop, and clock-enabled D flip-flop.*

### 7.3.10 Enables

In synchronous designs, registers frequently hold their value across multiple clock cycles. Rather than gating the clock wire (which introduces clock skew and glitches), a **Clock-Enabled D Flip-Flop** places a 2-to-1 multiplexer in front of the $D$ input controlled by `EN`:

$$D_{\text{int}} = \text{EN} \cdot D + \overline{\text{EN}} \cdot Q$$

When `EN = 1`, new data $D$ is loaded on the clock edge; when `EN = 0`, the flip-flop recycles its own output $Q$ cleanly on every clock edge.

---

## 7.4 Timing Parameters [Key]

Reliable edge-triggered sampling requires the data input $D$ to remain stable within a strict **aperture window** surrounding the active clock edge.

![Figure 7.4](./assets/Figure-7.4.png)
> *Figure 7.4: Flip-flop timing diagram illustrating the setup time (*$t_{su}$*), hold time (*$t_h$*), sampling aperture window, and clock-to-Q contamination (*$t_{ccq}$*) and propagation (*$t_{pcq}$*) delays.*

### 7.4.1 Setup time (tsu)

**Setup Time ($t_{su}$)** is the **minimum time before** the active clock edge during which the data input $D$ must remain stable (unchanging) so the internal master latch can reliably capture the logic level before its transmission gate closes.

### 7.4.2 Hold time (th)

**Hold Time ($t_h$)** is the **minimum time after** the active clock edge during which the data input $D$ must remain stable so the closing clock switch completes isolation without corrupting the newly captured state.

Together, $t_{su} + t_h$ defines the **aperture (sampling) window** around the clock edge during which $D$ is forbidden to transition.

### 7.4.3 Clock-to-Q (tcq)

Once the active clock edge occurs, the output $Q$ does not change instantaneously:

* **Clock-to-Q Contamination Delay ($t_{ccq}$):** Minimum time after the active clock edge until $Q$ *begins* to change.
* **Clock-to-Q Propagation Delay ($t_{pcq}$):** Maximum time after the active clock edge until $Q$ *settles* to its valid new logic level.

### 7.4.4 Minimum pulse width

**Minimum Pulse Width ($t_{w,\min}$)** is the shortest duration for which the clock signal must remain HIGH ($t_{wH,\min}$) and LOW ($t_{wL,\min}$)—and for which asynchronous `PRE`/`CLR` pulses must remain asserted—to guarantee complete internal state regeneration.

### 7.4.5 Violations

If input $D$ transitions inside the $[t_{\text{clk}} - t_{su}, \; t_{\text{clk}} + t_h]$ aperture window, a **setup or hold violation** occurs:

1. **Wrong Value Captured:** The flip-flop captures either the old value or the new value unpredictably.
2. **Metastability:** The internal cross-coupled bistable node becomes balanced near the switching threshold $V_M$ (an undefined intermediate voltage between $V_{IL}$ and $V_{IH}$) for an unbounded random resolution time before eventually falling to `0` or `1` (analyzed quantitatively in Chapter 9).

---

## 7.5 Multivibrators and Timers

A **multivibrator** is a regenerative two-state circuit classified by the number of stable states it possesses.

### 7.5.1 Astable, monostable, bistable multivibrators

| Multivibrator Type | Stable States | Quasi-Stable States | Trigger Requirement | Primary Application |
| :--- | :---: | :---: | :--- | :--- |
| **Bistable** | $2$ (`0` and `1`) | $0$ | External trigger for every state change | Latches, Flip-Flops, SRAM cells |
| **Monostable (One-Shot)** | $1$ | $1$ (duration $T_W$) | External trigger initiates timed pulse; auto-returns | Pulse stretching, timeout watchdogs, debouncing |
| **Astable (Free-Running)** | $0$ | $2$ ($T_H$ and $T_L$) | None (self-oscillating) | Square-wave clock generation, PWM carriers |

### 7.5.2 555 timer

The **555 Timer IC** is a classic mixed-signal monolithic timer integrating a three-resistor internal voltage divider ($5\text{ k}\Omega$–$5\text{ k}\Omega$–$5\text{ k}\Omega$, setting upper threshold $\frac{2}{3}V_{CC}$ and lower trigger $\frac{1}{3}V_{CC}$), two analog voltage comparators, an internal **SR flip-flop**, a high-current totem-pole output stage, and an open-collector **Discharge** transistor (`pin 7`).

![Figure 7.5](./assets/Figure-7.5.png)
> *Figure 7.5: Internal functional block diagram of the 555 timer IC alongside external RC wiring configurations for Monostable (one-shot) and Astable (free-running oscillator) operation.*

1. **Monostable Mode:** An external negative-going trigger pulse ($< \frac{1}{3}V_{CC}$) sets the internal SR flip-flop (`OUT = HIGH`) and turns OFF the discharge transistor, allowing capacitor $C$ to charge through resistor $R$ toward $V_{CC}$. When $V_C(t) = V_{CC}(1 - e^{-t/RC})$ reaches $\frac{2}{3}V_{CC}$, the upper comparator resets the flip-flop (`OUT = LOW`) and discharges $C$, producing a clean pulse of width:

$$T_W = \ln(3) \, R C \approx 1.1 \, R C$$

2. **Astable Mode:** Connecting the trigger and threshold pins together between $R_A$, $R_B$, and $C$ causes $V_C(t)$ to oscillate continuously between $\frac{1}{3}V_{CC}$ and $\frac{2}{3}V_{CC}$:

$$t_{\text{HIGH}} = \ln(2) (R_A + R_B) C \approx 0.693 (R_A + R_B) C$$

$$t_{\text{LOW}} = \ln(2) R_B C \approx 0.693 R_B C$$

$$f_{\text{osc}} = \frac{1}{t_{\text{HIGH}} + t_{\text{LOW}}} = \frac{1.44}{(R_A + 2 R_B) C}, \qquad \text{Duty Cycle} = \frac{R_A + R_B}{R_A + 2 R_B} > 50\%$$

### 7.5.3 One-shot ICs (74121/74123)

Dedicated digital monostable multivibrator ICs generate precision pulses triggered directly by logic transitions:

* **74121 (Non-Retriggerable One-Shot):** Once triggered, ignores any further trigger edges until the timing period $T_W \approx 0.7 R_{\text{ext}} C_{\text{ext}}$ completes.
* **74123 (Dual Retriggerable One-Shot):** Each new trigger edge arriving *before* $T_W$ expires resets the timing capacitor and extends the output pulse by another full $T_W$ duration—ideal for **missing-pulse detectors** and **watchdog timers**.

### 7.5.4 Schmitt-trigger oscillator

Connecting a single feedback resistor $R_f$ from the output of a **Schmitt-trigger inverter** (`74HC14`) back to its input and a capacitor $C$ from the input to $\text{GND}$ forms a compact relaxation oscillator:

* When $V_{\text{out}} = V_{DD}$, $C$ charges through $R_f$ until $V_C$ reaches $V_{T+}$, flipping $V_{\text{out}} \to 0\text{ V}$.
* $C$ then discharges through $R_f$ until $V_C$ drops to $V_{T-}$, flipping $V_{\text{out}} \to V_{DD}$.
* The oscillation period is:

$$T = R_f C \ln\left(\frac{V_{DD} - V_{T-}}{V_{DD} - V_{T+}} \cdot \frac{V_{T+}}{V_{T-}}\right)$$

### 7.5.5 Latch-based and two-phase clocking

While single-edge-triggered flip-flops dominate standard ASIC/FPGA design, ultra-high-speed custom microprocessors frequently use **two-phase non-overlapping clocks** ($\phi_1, \phi_2$) driving alternating level-sensitive D latches:

* Stage 1 latches are transparent during $\phi_1$, Stage 2 latches are transparent during $\phi_2$, and a guaranteed **non-overlap dead time** ($t_{\text{non-overlap}} > 0$ where $\phi_1 = \phi_2 = 0$) prevents race-through between stages.
* **Time Borrowing (Cycle Stealing):** Because a latch remains transparent throughout its active clock phase, a slow combinational logic stage can safely borrow time into the subsequent phase without failing—offering greater timing flexibility and lower clock-to-Q overhead than rigid edge-triggered flip-flops.

---

![Figure 7.6](./assets/Figure-7.6.png)
> *Figure 7.6: Flip-flop conversions using excitation logic: $D \to T$ (XOR gate), $D \to JK$ (multiplexed next-state logic), and $JK \to D$ (inverted $K = \overline{D}$).*


[[INDEX|← Syllabus]] | [[06-Arithmetic-Circuits-And-The-ALU|← Previous]] | [[08-Registers-Counters-And-Finite-State-Machines|Next →]] | [[CHEATSHEET|Cheat Sheet]]
