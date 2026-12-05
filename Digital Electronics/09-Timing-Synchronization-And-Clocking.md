---
subject: "Digital Electronics"
topic: 9
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[08-Registers-Counters-And-Finite-State-Machines|← Previous]] | [[10-Memory-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 9. Timing, Synchronization, and Clocking

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Timing Synchronization and Clocking))
    Synchronous Timing Analysis
      Setup Time Constraint
      Hold Time Constraint
      Maximum Clock Frequency
      Clock Skew and Jitter
      Fixing Timing Violations
    Metastability and Synchronizers
      Physics of Metastability
      Mean Time Between Failures MTBF
      Two-Flop Synchronizer
      Multi-Bit Clock Domain Crossing
      Pulse and Toggle Synchronizers
      Asynchronous Inputs and Buttons
    Clock and Reset Distribution
      Clock Sources
      PLL and DLL
      Clock Trees
      Clock Gating
      Reset Strategies
    Throughput Techniques
      Pipelining
      Retiming
      Parallelism and Unrolling
      Latency Throughput Area Tradeoffs
    Design Methodology
      Synchronous Design Rules
      Documentation Standards
      Gated Clock Cautions
      Latch vs Flip-Flop Clocking
```

## 9.1 Synchronous Timing Analysis

In a synchronous digital system, data launched from a **launching flip-flop** ($R_1$) at clock edge $t = 0$ propagates through a combinational logic cloud and must be reliably captured by a **capturing flip-flop** ($R_2$) at the next active clock edge $t = T_{\text{clk}}$. **Static Timing Analysis (STA)** verifies that every register-to-register path satisfies both **setup** and **hold** constraints across all process, voltage, and temperature (PVT) corners without requiring input test vectors.

![Figure 9.1](./assets/Figure-9.1.png)
> *Figure 9.1: Register-to-register synchronous timing path between launching flip-flop $R_1$ and capturing flip-flop $R_2$ showing clock distribution delays ($t_{\text{clk1}}, t_{\text{clk2}}$), clock-to-Q delays ($t_{ccq}, t_{pcq}$), combinational delays ($t_{cd}, t_{pd}$), and setup/hold timing windows.*

### 9.1.1 Setup constraint

The **setup constraint** (max-delay / late-mode analysis) requires that the latest possible data transition launched by $R_1$ arrives at the $D_2$ input of $R_2$ at least $t_{su}$ before the capturing clock edge arrives at $R_2$:

$$t_{pcq} + t_{pd,\text{comb}} + t_{su} \le T_{\text{clk}} + t_{\text{skew}} - t_{\text{jitter}}$$

where $t_{\text{skew}} = t_{\text{clk2}} - t_{\text{clk1}}$ is the arrival time difference of the clock edge at $R_2$ relative to $R_1$. Rearranging gives the minimum allowable clock period $T_{\text{clk},\min}$:

$$T_{\text{clk}} \ge t_{pcq} + t_{pd,\text{comb}} + t_{su} - t_{\text{skew}} + t_{\text{jitter}}$$

* **Positive Skew ($t_{\text{clk2}} > t_{\text{clk1}}$):** The clock arrives later at the capturing flip-flop than at the launching flip-flop, **helping** setup timing (useful skew).
* **Negative Skew ($t_{\text{clk2}} < t_{\text{clk1}}$):** The clock arrives earlier at the capturing flip-flop, **hurting** setup timing by reducing the effective clock period.

### 9.1.2 Hold constraint

The **hold constraint** (min-delay / early-mode analysis) requires that the *earliest* possible data transition launched by $R_1$ at the active clock edge does not race through the combinational logic and overwrite $D_2$ before $R_2$ finishes holding the *previous* cycle's data for duration $t_h$:

$$t_{ccq} + t_{cd,\text{comb}} \ge t_h + t_{\text{skew}} \qquad (\text{adding } +t_{\text{jitter,diff}} \text{ only for differential clock-tree jitter})$$

*(Note: Because launch at $R_1$ and capture at $R_2$ occur on the **same** clock edge in a single-clock-domain path, source/PLL period jitter shifts both edges together and cancels out of same-edge hold checks; only differential spatial jitter between the two clock branches degrades hold.)*

**Critical Observation:** Notice that the clock period $T_{\text{clk}}$ **does not appear** in the hold-time inequality. Unlike setup violations—which can always be cured in the lab by slowing down the clock frequency ($T_{\text{clk}} \uparrow$)—a **hold violation is frequency-independent and fatal on fabricated silicon**.

* **Positive Skew ($t_{\text{clk2}} > t_{\text{clk1}}$):** Delays the capturing clock edge relative to the launch edge, **hurting** hold timing and increasing the risk of hold violations.

### 9.1.3 Maximum frequency

The maximum operating clock frequency $f_{\max}$ of a synchronous design is bounded by the slowest register-to-register critical path across the entire chip:

$$f_{\max} = \frac{1}{T_{\text{clk},\min}} = \frac{1}{\max_{\text{all paths}} \left(t_{pcq} + t_{pd,\text{comb}} + t_{su} - t_{\text{skew}} + t_{\text{jitter}}\right)}$$

### 9.1.4 Skew and jitter

* **Clock Skew ($t_{\text{skew}}$):** A **spatial** variation in clock arrival time between two physically separated flip-flops ($t_{\text{skew}} = t_{\text{clk2}} - t_{\text{clk1}}$) caused by unequal interconnect wire lengths, asymmetric buffer loading, and on-chip process/temperature gradients. Skew is deterministic for a given layout (aside from dynamic power-supply droop).
* **Clock Jitter ($t_{\text{jitter}}$):** A **temporal** cycle-to-cycle variation in the exact instant of a clock edge at a single point relative to its ideal periodic position, caused by thermal noise in crystal oscillators, PLL phase noise, and power-supply ripple:
  * **Period Jitter ($J_{\text{per}}$):** Maximum deviation of a single clock cycle duration from nominal $T_{\text{clk}}$; directly subtracts from available setup time.
  * **Cycle-to-Cycle Jitter ($J_{\text{cc}}$):** Maximum difference in duration between two immediately adjacent clock cycles.

| Parameter | Domain of Variation | Primary Physical Causes | Impact on Setup Constraint | Impact on Hold Constraint |
| :--- | :--- | :--- | :--- | :--- |
| **Clock Skew ($t_{\text{skew}}$)** | Spatial (across chip) | Wire length mismatch, unequal fan-out, PVT gradient | Helps if $t_{\text{skew}} > 0$; hurts if $t_{\text{skew}} < 0$ | Hurts if $t_{\text{skew}} > 0$; helps if $t_{\text{skew}} < 0$ |
| **Clock Jitter ($t_{\text{jitter}}$)** | Temporal (over time) | Oscillator phase noise, PLL noise, supply ripple | Always hurts (reduces effective $T_{\text{clk}}$) | Source period jitter cancels on same-edge hold; only differential branch jitter hurts |

### 9.1.5 Fixing violations

* **Fixing Setup Violations:**
  1. Reduce $t_{pd,\text{comb}}$ via logic restructuring, tree balancing, upsizing critical-path gates, or using low-$V_T$ standard cells.
  2. Insert pipeline registers to split the long combinational path into shorter stages (Section 9.4.1).
  3. Apply controlled **useful positive clock skew** to $R_2$ (if hold margin permits) or lower $f_{\text{clk}}$.
* **Fixing Hold Violations:**
  1. Increase $t_{cd,\text{comb}}$ by inserting non-inverting **delay buffers** (or pairs of inverters) along the fast data path between $R_1$ and $R_2$.
  2. Reduce positive clock skew $t_{\text{skew}}$ by rebalancing the clock tree.

---

## 9.2 Metastability and Synchronizers

Whenever a synchronous flip-flop samples an asynchronous input (such as a push-button, external serial interface, or signal crossing from an unrelated clock domain), input transitions inevitably occur inside the $[t_{\text{clk}} - t_{su}, \; t_{\text{clk}} + t_h]$ aperture window.

### 9.2.1 Metastability

When a flip-flop violates setup or hold time, its internal cross-coupled bistable latch can be left balanced near its unstable equilibrium voltage $V_M$ (analogous to a ball balanced on the peak of a hill). In this **metastable state**:

* The flip-flop output $Q$ hovers at an intermediate voltage between $V_{IL}$ and $V_{IH}$ (or oscillates) for an **unbounded, non-deterministic resolution time** $t_{\text{res}}$ before random thermal noise pushes it exponentially toward either `0` or `1`:

$$V(t) - V_M = \big(V(0) - V_M\big) e^{t / \tau}$$

where $\tau$ is the small-signal regenerative time constant of the cross-coupled inverters ($\tau \approx C_{\text{node}} / g_m$).

* **Why Metastability Is Dangerous:** If a metastable output $Q$ is read simultaneously by two different downstream logic paths before resolving, one gate may interpret it as `0` while another interprets it as `1` (**inconsistent state**), corrupting FSM state registers or counters.

![Figure 9.2](./assets/Figure-9.2.png)
> *Figure 9.2: Mechanical hill-analogy of bistable stability and metastability alongside waveforms showing an asynchronous input transition violating the setup/hold aperture and causing a delayed metastable resolution time $t_{\text{res}}$.*

### 9.2.2 MTBF

Because resolution time $t_{\text{res}}$ follows an exponential tail probability distribution, metastability can never be eliminated with $100\%$ certainty—instead, synchronizers are engineered to make the **Mean Time Between Failures (MTBF)** vastly exceed the lifetime of the universe ($> 10^9$ years).

For a synchronizer clocked at frequency $f_{\text{clk}}$ sampling an asynchronous data stream with average transition rate $f_{\text{data}}$ and allowing a slack resolution time $t_{\text{res}}$ before the output is sampled:

$$\text{MTBF} = \frac{e^{t_{\text{res}} / \tau}}{T_0 \cdot f_{\text{clk}} \cdot f_{\text{data}}}$$

where:
* $\tau$: Metastability resolution time constant of the flip-flop (ps; smaller in faster process nodes).
* $T_0$: Effective aperture window constant of the flip-flop (ps).
* $t_{\text{res}}$: Available time for the metastable node to resolve before downstream capture ($t_{\text{res}} = T_{\text{clk}} - t_{pcq} - t_{\text{comb}} - t_{su}$).

Because $t_{\text{res}}$ sits in the **exponent**, increasing the resolution window linearly produces an **exponential** improvement in MTBF.

### 9.2.3 Two-flop synchronizer

A **two-flip-flop (2-FF) synchronizer** cascades two back-to-back flip-flops clocked by the destination clock domain `CLK_B` with **zero combinational logic between them**:

* **Flop 1 (`FF1`):** Samples the asynchronous input `ASYNC_IN`; may enter metastability, and is given an entire clock period $T_{\text{clk,B}}$ (minus $t_{pcq1} + t_{su2}$) to resolve.
* **Flop 2 (`FF2`):** Samples the output of `FF1` on the next rising edge of `CLK_B`. As long as `FF1` resolved within $T_{\text{clk,B}}$, `FF2` outputs a clean, valid synchronous signal `SYNC_OUT` to the rest of Domain B.
* For ultra-high-frequency designs ($f_{\text{clk}} > 1\text{ GHz}$) where one cycle is short relative to $\tau$, a **3-FF synchronizer** doubles the resolution window to $2 T_{\text{clk,B}}$.

![Figure 9.3](./assets/Figure-9.3.png)
> *Figure 9.3: Two-flip-flop (2-FF) synchronizer architecture and timing diagram showing `FF1` resolving a metastable event within one destination clock period $T_{\text{clk,B}}$ before `FF2` samples `SYNC_OUT`.*

### 9.2.4 Multi-bit clock domain crossing

**Critical Rule:** **NEVER** pass a multi-bit binary bus (such as a binary counter or address bus) directly through parallel 2-FF synchronizers across asynchronous clock domains. Because independent synchronizer flops resolve slightly differently due to skew and metastability, a multi-bit transition like `0111 -> 1000` can be sampled transiently as `1111` or `0000` (**data incoherency**).

Three standard architectures solve multi-bit Clock Domain Crossing (CDC):

1. **Gray-Code Encoding (for Counters/FIFO Pointers):** Convert the binary counter to Gray code in Domain A (registering the Gray output in Domain A first so combinational XOR glitches never cross the boundary), pass the Gray bits through parallel 2-FF synchronizers into Domain B, and convert back to binary. Because adjacent Gray words differ in **strictly 1 bit**, at most one synchronizer flop experiences a transition at any edge—sampling either the old valid count or the new valid count.
2. **Mux Recirculation (MCP — Multi-Cycle Path Formulation):** Hold the multi-bit data bus stable in Domain A, pass a single-bit `DATA_VALID` control flag through a 2-FF synchronizer into Domain B, and use the synchronized flag as the clock-enable (`LOAD`) of a parallel holding register in Domain B.
3. **Asynchronous Dual-Clock FIFO:** Uses dual-port SRAM with Gray-coded read and write pointers synchronized across domains to generate `FULL` and `EMPTY` flags safely at full throughput.

### 9.2.5 Pulse synchronizers and toggle synchronizers

A standard 2-FF synchronizer can miss a narrow single-cycle pulse when crossing from a **fast** clock domain (`CLK_A`) to a **slow** clock domain (`CLK_B`).

* **Toggle Synchronizer:** Converts an input pulse in Domain A into a level toggle (`T_FF`: $Q_A^+ = Q_A \oplus \text{PULSE\_IN}$), passes the slowly changing level through a 2-FF synchronizer into Domain B, and uses an edge detector ($Q_{B,2} \oplus Q_{B,3}$) in Domain B to reconstruct a clean single-cycle pulse.
* **Closed-Loop Handshake Synchronizer:** Extends the toggle synchronizer by feeding the synchronized output back to Domain A as an `ACK` signal, preventing Domain A from issuing a new pulse until Domain B has confirmed receipt.

### 9.2.6 Asynchronous inputs and buttons

External human inputs (mechanical push-buttons, switches, DIP switches) are both **asynchronous** to the system clock and suffer from **mechanical contact bounce** ($1\text{ ms}\text{--}20\text{ ms}$). Processing a button requires two distinct stages in strict order:

1. **Synchronizer Stage:** Pass the raw button pin through a **2-FF synchronizer** first to prevent metastability.
2. **Debouncer Stage:** Feed the synchronized signal into a saturating counter (e.g., counting $10\text{ ms}$ of consecutive identical samples before updating the clean output) followed by a single-cycle edge detector (`SYNC & ~SYNC_DLY`) if a one-shot press strobe is needed.

---

## 9.3 Clock and Reset Distribution

Distributing a high-frequency clock and global reset across millions of flip-flops on a silicon die requires dedicated analog and physical synthesis structures.

### 9.3.1 Clock sources

* **RC / Ring Oscillators:** Integrated on-chip oscillators using inverter chains or RC networks; inexpensive and zero external components, but suffer from poor frequency accuracy ($\pm 10\%\text{--}20\%$) across temperature and voltage.
* **Quartz Crystal Oscillators (XO):** Exploit the piezoelectric resonance of a precision-cut quartz crystal to achieve exceptional frequency stability ($10\text{--}50\text{ ppm}$) and ultra-low jitter.
* **MEMS Oscillators:** Micro-electromechanical silicon resonators offering high shock resistance and programmable output frequencies.

### 9.3.2 PLL and DLL

External crystal frequencies ($10\text{--}50\text{ MHz}$) are much lower than internal processor clock speeds ($1\text{--}5\text{ GHz}$).

* **Phase-Locked Loop (PLL):** A closed-loop mixed-signal feedback system consisting of a **Phase-Frequency Detector (PFD)**, **Charge Pump**, **Loop Filter**, **Voltage-Controlled Oscillator (VCO)**, and a feedback **Frequency Divider ($\div N$)**:
  * In lock, the PFD forces $f_{\text{VCO}} / N = f_{\text{ref}}$, synthesizing a clean, low-jitter high-frequency internal clock $f_{\text{out}} = N \cdot f_{\text{ref}}$ (or fractional-$N$ multiples).
* **Delay-Locked Loop (DLL):** Replaces the VCO with a **Voltage-Controlled Delay Line (VCDL)** (no frequency multiplication, but superior jitter immunity because phase noise does not accumulate across cycles), widely used in DDR SDRAM interfaces to phase-align clocks and data strobes by $90^\circ$ or $180^\circ$.

```mermaid
flowchart LR
    A["Reference Clock f_ref"] --> B["Phase-Frequency Detector PFD"]
    B --> C["Charge Pump and Loop Filter"]
    C --> D["Voltage-Controlled Oscillator VCO"]
    D --> E["Output Clock f_out = N f_ref"]
    D --> F["Frequency Divider div N"]
    F --> B
```

### 9.3.3 Clock trees

Because a single clock pin cannot drive millions of flip-flop clock inputs directly due to massive capacitive load, physical synthesis builds a **Clock Tree Synthesis (CTS)** network:

* **H-Tree Topology:** A symmetric recursive binary tree of matched-length metal wires and balanced buffer stages designed so the geometric path length—and therefore RC propagation delay—from the root PLL to every leaf flip-flop is identical, minimizing **clock skew** ($t_{\text{skew}} \approx 0$).
* **Clock Mesh / Grid:** Used in ultra-high-performance microprocessors; drives a low-resistance metal grid across the die that averages out local skew variations at the expense of higher dynamic power.

![Figure 9.4](./assets/Figure-9.4.png)
> *Figure 9.4: Symmetric H-Tree clock distribution network showing equalized interconnect path lengths from the root clock buffer to all leaf clock sinks to minimize spatial clock skew.*

### 9.3.4 Clock gating

Because the clock network switches every cycle ($\alpha = 1$) across the entire chip, clock distribution often consumes **$30\%\text{--}50\%$ of total dynamic power**. **Clock gating** disables the clock to idle registers or functional blocks:

* **Integrated Clock Gating (ICG) Cell:** Combines a **negative-level-sensitive D latch** with an **AND gate** (`GCLK = CLK & EN_latched`). The latch captures `EN` while `CLK = 0` and holds it constant while `CLK = 1`, preventing glitches on `EN` from chopping or creating runt clock pulses.

### 9.3.5 Reset strategy

Flip-flops require a deterministic initial state at power-up (`RESET`). Two strategies exist:

| Reset Strategy | Hardware Mechanism | Advantages | Disadvantages |
| :--- | :--- | :--- | :--- |
| **Asynchronous Reset** | Connects directly to flip-flop async `CLR`/`PRE` pins | Works immediately even without a running clock; saves data-path logic | Requires **asynchronous reset synchronizer** on de-assertion to prevent recovery/removal violations and metastability |
| **Synchronous Reset** | Gates reset into combinational $D$ input (`D & ~RST`) | Completely immune to reset glitches between edges; standard STA timing | Requires active clock edges to take effect; adds one gate delay to data path |

**Best Practice (Asynchronous Assert, Synchronous De-assert):** Use an asynchronous reset for immediate power-on safety, but pass the external reset release through a **2-FF reset bridge** clocked by the local clock domain so de-assertion happens synchronously away from the active clock edge.

---

## 9.4 Techniques for Throughput

### 9.4.1 Pipelining

**Pipelining** increases system **throughput** (operations completed per second) by inserting intermediate pipeline registers to partition a long combinational critical path of delay $T_{\text{comb}}$ into $k$ balanced stages of delay $\approx T_{\text{comb}} / k$:

* **Unpipelined System:** Clock period $T_{\text{clk}} = T_{\text{comb}} + t_{pcq} + t_{su}$; latency $= 1$ cycle; throughput $= 1 / T_{\text{clk}}$.
* **$k$-Stage Pipelined System:** Clock period shrinks to $T_{\text{pipe}} = \frac{T_{\text{comb}}}{k} + t_{pcq} + t_{su}$, increasing maximum clock frequency and throughput by nearly a factor of $k$ (bounded by register overhead $t_{pcq} + t_{su}$ and stage imbalance), while total single-task **latency** increases to $k \cdot T_{\text{pipe}}$.

![Figure 9.5](./assets/Figure-9.5.png)
> *Figure 9.5: Comparison of an unpipelined combinational datapath (delay $3T$, throughput $1/(3T)$) versus a 3-stage pipelined datapath with intermediate registers (clock period $T$, latency $3T$, throughput $1/T$).*

### 9.4.2 Retiming

**Retiming** is a structural circuit optimization that relocates existing registers across combinational logic gates—preserving exact cycle-by-cycle input-output functional equivalence—to balance stage delays and minimize the critical-path clock period $T_{\text{clk}}$ without adding new pipeline stages (e.g., moving a register from the output of a slow adder backward to its inputs).

### 9.4.3 Parallelism and unrolling

When pipelining reaches diminishing returns due to register overhead or data dependencies, **spatial parallelism** (duplicating $M$ identical execution units operating concurrently on $M$ data items) multiplies throughput by $M$ at the cost of $M\times$ silicon area—allowing supply voltage $V_{DD}$ to be lowered to save massive dynamic power ($\propto V_{DD}^2$) while maintaining target throughput.

### 9.4.4 Latency vs. throughput vs. area

| Metric | Definition | Effect of $k$-Stage Pipelining | Effect of $M$-Way Parallelism |
| :--- | :--- | :--- | :--- |
| **Latency ($L$)** | Total elapsed time from input arrival to final output ($N_{\text{cycles}} \times T_{\text{clk}}$) | Slightly **increases** (due to $k$ register overheads) | Remains **unchanged** |
| **Throughput ($\Theta$)** | Rate of completed outputs per unit time ($\text{ops/s}$) | Increases by $\approx k\times$ | Increases by $M\times$ |
| **Area ($A$)** | Total silicon gate and register count | Slight increase ($k$ sets of pipeline registers) | Increases by $\approx M\times$ |

---


![Figure 9.6](./assets/Figure-9.6.png)
> *Figure 9.6: Two-flip-flop synchronizer resolving metastability when an asynchronous input signal crosses into a synchronous clock domain.*

## 9.5 Design Methodology and Documentation

### 9.5.1 Synchronous design rules

To ensure predictable timing closure, portability across ASIC/FPGA targets, and DFT scan-chain compatibility, professional RTL design enforces strict synchronous rules:

1. Use a single global clock edge (`posedge CLK`) per clock domain whenever possible.
2. Never feed combinational logic outputs into asynchronous `SET`/`RESET` or `CLOCK` pins.
3. Never use flip-flop $Q$ outputs as clocks for other flip-flops (no ripple clocks).
4. Isolate all clock domain crossings inside dedicated, verified synchronizer modules.
5. Register module outputs where practical to simplify inter-block timing budgets.

### 9.5.2 Sequential-circuit documentation standards

Clear engineering schematics and RTL specifications standardize sequential boundaries by:
* Drawing data flow strictly left-to-right and clock/reset signals vertically or along dedicated bottom rails.
* Naming signals with explicit polarity and domain suffixes (e.g., `rst_sys_n` for active-low reset in `sys` domain, `data_vld_sync` for synchronized valid strobe).
* Including timing diagrams showing setup/hold relationships for all external interfaces.

### 9.5.3 Gated clocks: cautions

Hand-coding clock gates in RTL using plain AND/OR gates (`assign gclk = clk & enable;`) causes two severe failures:
1. **Clock Glitches:** Any combinational hazard on `enable` while `clk = 1` passes straight into `gclk`, creating narrow runt clock pulses that violate minimum pulse width and trigger false edge captures.
2. **Excessive Clock Skew:** Adding an extra gate in the clock path shifts `gclk` relative to the main clock tree, creating hold violations on paths crossing between gated and ungated registers.
Always infer clock gating via synchronous register enables (`if (en) q <= d;`) so the synthesis tool automatically inserts a glitch-free **ICG latch cell** integrated into the balanced clock tree.

### 9.5.4 Latch-based vs. flip-flop-based clocking

| Feature | Edge-Triggered Flip-Flop Clocking | Two-Phase Level-Sensitive Latch Clocking |
| :--- | :--- | :--- |
| **Timing Edge Model** | Hard discrete clock edges (`posedge`) | Transparent active windows ($\phi_1, \phi_2$) |
| **Time Borrowing** | **Not possible** (hard cycle boundaries) | **Supported** (slow paths borrow time across phases) |
| **Clock Overhead** | Higher ($t_{pcq} + t_{su}$ per cycle) | Lower (transparent latch delay $t_{pd,DQ}$) |
| **STA & DFT Complexity** | Simple, universally supported by EDA tools | Complex multi-cycle transparency analysis & scan insertion |
| **Primary Domain** | Standard ASICs, SoCs, and all FPGAs | Ultra-high-frequency custom microprocessor cores |

---

[[INDEX|← Syllabus]] | [[08-Registers-Counters-And-Finite-State-Machines|← Previous]] | [[10-Memory-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]
