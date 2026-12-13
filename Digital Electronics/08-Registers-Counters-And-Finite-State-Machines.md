---
subject: "Digital Electronics"
topic: 8
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[07-Latches-And-Flip-Flops|← Previous]] | [[09-Timing-Synchronization-And-Clocking|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 8. Registers, Counters, and Finite State Machines

```mermaid
mindmap
  root((Registers Counters and FSMs))
    Registers
      Parallel-Load Registers
      Shift Registers SISO SIPO PISO PIPO
      Universal Shift Register 74194
      Bit-Serial Adder
      Ring and Johnson Counters
      Linear Feedback Shift Registers LFSR
    Counters
      Asynchronous Ripple Counters
      Modulo-N Counters
      Synchronous Counters
      Up Down and Loadable Counters
      Arbitrary-Sequence and Self-Starting
    Finite State Machines
      Mealy vs Moore Models
      State Diagrams and Tables
      Analysis and State Reduction
      State Assignment and Design
      Sequence Detectors and ASM Charts
      Safe FSM Design
    Asynchronous Sequential Circuits
      Fundamental-Mode Model
      Primitive and Reduced Flow Tables
      Critical and Non-Critical Races
      Static Dynamic and Essential Hazards
      Pulse-Mode and Handshake Circuits
    Counter and Register Applications
      MSI Counter Design
      Frequency Dividers and Counters
      Time-Multiplexed Displays and Keypads
      Serial-Parallel Conversion
      Sequential PLDs and FSM Decomposition
      Transition Lists and Latch Analysis
```

## 8.1 Registers

A **register** is a linear array of $n$ edge-triggered flip-flops sharing a common clock (`CLK`) and reset (`RST`), capable of storing an $n$-bit binary word and updating all $n$ bits synchronously on each active clock edge.

### 8.1.1 Parallel-load registers

A **parallel-load register** captures an entire $n$-bit input word $D[n-1:0]$ simultaneously on a single active clock edge whenever its `LOAD` (clock-enable) control input is asserted:

$$
Q_i^+ = \text{LOAD} \cdot D_i + \overline{\text{LOAD}} \cdot Q_i \quad \text{for } i = 0, 1, \dots, n-1
$$

* When $\text{LOAD} = 1$: New data $D[n-1:0]$ replaces the stored word on the next clock edge.
* When $\text{LOAD} = 0$: Each flip-flop recycles its current output $Q_i$, preserving the stored word indefinitely without gating the clock signal.

### 8.1.2 Shift registers

A **shift register** connects $n$ edge-triggered D flip-flops in a cascade where the output $Q_i$ of one stage drives the data input of its neighbor, advancing stored bits by one bit position per active clock edge. Depending on whether data enters and exits **serially** (one bit per clock) or **in parallel** (all $n$ bits in a single clock cycle), shift registers are classified into four primary architectures:

| Mode | Acronym | Data Entry | Data Exit | Shift Latency (n-bit) | Extra Control Logic | Primary Application |
| :--- | :---: | :--- | :--- | :---: | :--- | :--- |
| **Serial-In, Serial-Out** | **SISO** | $1$ bit/clock | $1$ bit/clock | $n$ cycles (input-to-output) | None (direct chain) | Programmable digital delay line ($z^{-n}$) |
| **Serial-In, Parallel-Out** | **SIPO** | $1$ bit/clock | All $n$ bits simultaneously | $n$ cycles to fill | Optional output latch | Serial-to-parallel receiver (UART, SPI RX) |
| **Parallel-In, Serial-Out** | **PISO** | All $n$ bits in $1$ cycle | $1$ bit/clock | $1$ load + $(n-1)$ shifts | $2:1$ MUX per stage (`SHIFT/LOAD_n`) | Parallel-to-serial transmitter (UART, SPI TX) |
| **Parallel-In, Parallel-Out** | **PIPO** | All $n$ bits in $1$ cycle | All $n$ bits simultaneously | $1$ clock cycle | Optional `LOAD` / `EN` MUX | Pipeline buffer / multi-bit storage register |

#### 8.1.2.1 Serial-In, Serial-Out (SISO) Shift Register

In an $n$-bit **SISO** shift register, $n$ D flip-flops are wired in a pure linear cascade with **no external combinational logic** between stages. Data enters solely at the first stage (`DATA_IN`) and emerges solely from the final stage (`DATA_OUT`).

```mermaid
flowchart LR
    DIN["Serial In (D_in)"] --> FF0["DFF 0 (Q0)"]
    FF0 --> FF1["DFF 1 (Q1)"]
    FF1 --> FF2["DFF 2 (Q2)"]
    FF2 --> FF3["DFF n-1 (Qn-1)"]
    FF3 --> DOUT["Serial Out (D_out)"]
```

* **Next-State Equations (Right-Shift Convention):**
  $$D_{n-1} = D_{\text{in}}, \qquad D_i = Q_{i+1} \quad \text{for } i = 0, 1, \dots, n-2, \qquad D_{\text{out}} = Q_0$$
* **Timing & Latency:** An input bit applied before clock edge $k$ reaches `DATA_OUT` after exactly **$n$ active clock edges**, implementing an exact **$n$-cycle pure time delay** ($z^{-n}$, or $n \cdot T_{\text{clk}}$ seconds). Loading and then shifting out an entire $n$-bit word serially takes $2n - 1$ clock cycles (or $n$ cycles per word in continuous streaming).
* **Applications:** Fixed digital delay lines, bit-stream synchronization pipelines, and serial arithmetic delay elements.

![Figure 8.9](./assets/Figure-8.9.png)
> *Figure 8.9: Four-bit Serial-In, Serial-Out (SISO) shift register schematic using four cascaded D flip-flops alongside a cycle-by-cycle timing diagram showing $n = 4$ clock-cycle propagation delay from $D_{\text{in}}$ to $D_{\text{out}}$.*

#### 8.1.2.2 Serial-In, Parallel-Out (SIPO) Shift Register

A **SIPO** shift register uses the exact same cascaded flip-flop chain as SISO, but brings every intermediate flip-flop output $Q_{n-1}, \dots, Q_0$ out to parallel output pins so an entire $n$-bit word can be read simultaneously after $n$ shift clocks.

```mermaid
flowchart LR
    DIN["Serial In (D_in)"] --> FF3["DFF n-1 (Qn-1)"]
    FF3 --> FF2["DFF 2 (Q2)"]
    FF2 --> FF1["DFF 1 (Q1)"]
    FF1 --> FF0["DFF 0 (Q0)"]
    FF3 --> P3["Out n-1"]
    FF2 --> P2["Out 2"]
    FF1 --> P1["Out 1"]
    FF0 --> P0["Out 0"]
```

* **Next-State & Output Equations:**
  $$D_{n-1} = D_{\text{in}}, \qquad D_i = Q_{i+1} \quad (0 \le i \le n-2), \qquad Q_{\text{parallel}}[n-1:0] = \{Q_{n-1}, \dots, Q_1, Q_0\}$$
* **Operation & Output Stability:** It requires **$n$ clock cycles** to shift in a complete $n$-bit frame. During intermediate shift cycles ($1$ to $n-1$), the parallel pins ripple with partially shifted bits. In practical interfaces (e.g., `74HC595` or UART/SPI receivers), a secondary **parallel storage (output) register** latches $Q[n-1:0]$ on a `LATCH` / `DATA_VALID` pulse once all $n$ bits arrive so downstream logic never observes half-shifted intermediate data.
* **Applications:** Microcontroller GPIO port expanders (`74HC595`), LED matrix column/row drivers, and UART/SPI serial-to-parallel receiver deserializers.

> [!warning] Common Pitfall
> Reading a raw SIPO shift register's parallel outputs while bits are still shifting causes transient garbage values on downstream buses. Always double-buffer the parallel outputs with an output latch (or gate downstream reads with a `FRAME_READY` flag) until all $n$ clock cycles complete.

![Figure 8.10](./assets/Figure-8.10.png)
> *Figure 8.10: Four-bit Serial-In, Parallel-Out (SIPO) shift register showing serial shifting across four D flip-flops, parallel output taps $Q_3\text{--}Q_0$, and an optional output storage latch preventing mid-shift ripple.*

#### 8.1.2.3 Parallel-In, Serial-Out (PISO) Shift Register

A **PISO** shift register accepts an $n$-bit parallel word $P[n-1:0]$ in a single clock cycle and then shifts it out one bit per clock cycle onto a single serial output line. Each flip-flop stage (except the input-most stage) is preceded by a **2-to-1 multiplexer** controlled by a mode line `SHIFT / LOAD_n` ($\text{SH}/\overline{\text{LD}}$).

```mermaid
flowchart LR
    P["Parallel Inputs P0..Pn-1"] --> MUX["2:1 MUX Array (SHIFT or LOAD_n)"]
    PREV["Previous Stage Q(i+1)"] --> MUX
    CTRL["Mode Control (SHIFT / LOAD_n)"] --> MUX
    MUX --> FF["D Flip-Flop Stage i (Qi)"]
    FF --> NEXT["To Next Stage or Serial Out"]
```

* **Next-State Equation for Stage $i$:**
  $$D_i = (\text{SH}/\overline{\text{LD}}) \cdot Q_{i+1} + \overline{(\text{SH}/\overline{\text{LD}})} \cdot P_i$$
  *(For the MSB stage $n-1$ when shifting right: $D_{n-1} = (\text{SH}/\overline{\text{LD}}) \cdot D_{\text{serial\_fill}} + \overline{(\text{SH}/\overline{\text{LD}})} \cdot P_{n-1}$, where $D_{\text{serial\_fill}}$ is typically tied to `0` or an idle level.)*
* **Operating Sequence:**
  1. **Load Phase ($\text{SH}/\overline{\text{LD}} = 0$):** On one active clock edge (or asynchronously in preset/clear designs like `74HC165`), all $n$ flip-flops simultaneously capture $P[n-1:0]$. Output $Q_0$ immediately presents the first bit (`LSB` in right-shift order).
  2. **Shift Phase ($\text{SH}/\overline{\text{LD}} = 1$):** Over the next **$n - 1$ clock cycles**, the stored bits march down the chain, appearing sequentially on `SERIAL_OUT` ($Q_0$).
* **Total Serialization Time:** $1$ load cycle + $(n - 1)$ shift cycles = **$n$ clock cycles** per word.
* **Applications:** Parallel-to-serial transmitters (UART TX, SPI MOSI, I²S audio serialization) and reading many parallel switches/sensors into a microcontroller over 1 data pin (`74HC165`).

> [!important] Key Fact
> Unlike SISO and SIPO (which are pure flip-flop chains), **PISO requires $(n - 1)$ 2-to-1 multiplexers** (or $n$ if the leading stage supports serial fill) to switch cleanly between loading parallel data $P_i$ and shifting neighbor data $Q_{i+1}$ on a shared clock.

![Figure 8.11](./assets/Figure-8.11.png)
> *Figure 8.11: Four-bit Parallel-In, Serial-Out (PISO) shift register schematic showing 2-to-1 `SHIFT/LOAD_n` steering multiplexers before each D flip-flop and a timing waveform showing 1-cycle parallel load followed by 3 shift cycles.*

#### 8.1.2.4 Parallel-In, Parallel-Out (PIPO) Register

A **PIPO** register has **no serial shift path** between adjacent flip-flops: each stage $i$ loads its own parallel input $P_i$ independently and drives its own parallel output $Q_i$ on the very same clock edge.

```mermaid
flowchart LR
    PI["Parallel Inputs P0..Pn-1"] --> ENM["Optional LOAD Enable MUX"]
    ENM --> DFF["n Independent D Flip-Flops"]
    DFF --> QO["Parallel Outputs Q0..Qn-1"]
    DFF -->|"Hold Path (LOAD=0)"| ENM
```

* **Next-State & Output Equations:**
  $$D_i = \text{EN} \cdot P_i + \overline{\text{EN}} \cdot Q_i \quad (\text{or } D_i = P_i \text{ if always enabled}), \qquad Q_{\text{out}}[n-1:0] = \{Q_{n-1}, \dots, Q_0\}$$
* **Timing & Throughput:** Every bit transfers from input to output in **exactly $1$ clock cycle** (latency $= 1 \, T_{\text{clk}}$, maximum throughput $= n$ bits per clock cycle), at the cost of requiring $n$ input pins and $n$ output pins.
* **Applications:** CPU general-purpose registers, pipeline stage registers (`IF/ID`, `ID/EX`, etc.), memory data buffers, and the parallel output holding latch paired with a SIPO deserializer.

![Figure 8.12](./assets/Figure-8.12.png)
> *Figure 8.12: Four-bit Parallel-In, Parallel-Out (PIPO) register schematic with synchronous `LOAD` enable multiplexers and a 1-clock-cycle parallel capture timing waveform.*

![Figure 8.1](./assets/Figure-8.1.png)
> *Figure 8.1: Four-bit Universal Shift Register (`74194` architecture) built from four D flip-flops and four 4-to-1 mode multiplexers controlled by $(S_1, S_0)$ for Hold, Shift-Right, Shift-Left, and Parallel-Load.*

### 8.1.3 Universal shift register (74194)

A **universal shift register** (exemplified by the classic 4-bit `74194` IC) unifies Hold, Shift-Right, Shift-Left, and Parallel-Load into a single register by placing a **4-to-1 multiplexer** at the $D$ input of each flip-flop controlled by two mode select lines $(S_1, S_0)$:

| $S_1$ | $S_0$ | Operating Mode | Flip-Flop Input ($D_i$) |
| :---: | :---: | :--- | :--- |
| $0$ | $0$ | **Hold (No Change)** | $Q_i$ |
| $0$ | $1$ | **Shift Right** (toward LSB) | $Q_{i+1}$ (with `SR_IN` entering MSB $D_{n-1}$) |
| $1$ | $0$ | **Shift Left** (toward MSB) | $Q_{i-1}$ (with `SL_IN` entering LSB $D_0$) |
| $1$ | $1$ | **Parallel Load** | $P_i$ (parallel data input bit $i$) |

### 8.1.4 Serial adder

A **bit-serial adder** adds two $n$-bit numbers $A$ and $B$ over $n$ clock cycles using **only one single Full Adder** and **one single D flip-flop** (storing the carry-out $C_{i+1}$ from cycle $i$ to serve as carry-in $C_i$ in cycle $i+1$):

* Operands $A$ and $B$ are loaded into two $n$-bit shift registers and shifted right LSB-first on each clock edge.
* The Full Adder computes $S_i = A_i \oplus B_i \oplus C_i$ (shifted into the result register) and $C_{i+1} = A_i B_i + C_i(A_i \oplus B_i)$ (latched into the carry flip-flop, which is cleared to `0` prior to cycle $0$).
* Trades $n\times$ longer latency ($n$ cycles) for $\mathcal{O}(1)$ combinational hardware area.

### 8.1.5 Ring and Johnson counters

Connecting the serial output of an $n$-bit shift register back to its serial input creates a cyclic state generator without external decoding logic:

* **Ring Counter (One-Hot Counter):** Feeds $Q_0$ directly back to $D_{n-1}$ ($D_{n-1} = Q_0$). Initialized with a single `1` (`100...0`), the single `1` circulates around the ring, generating **$n$ distinct one-hot states** ($f_{\text{out}} = f_{\text{clk}} / n$) with zero output decoding gates required.
* **Johnson Counter (Switch-Tail / Twisted-Ring Counter):** Feeds the **inverted** output $\overline{Q_0}$ back to $D_{n-1}$ ($D_{n-1} = \overline{Q_0}$). Starting from `000...0`, `1`s shift in until the register fills (`111...1`), then `0`s shift in until it empties—generating **$2n$ distinct Gray-coded states** (adjacent states differ in strictly $1$ bit, enabling **glitch-free** 2-input AND gate decoding of any state).

![Figure 8.2](./assets/Figure-8.2.png)
> *Figure 8.2: Comparison of a 4-bit Ring Counter (4 states, direct feedback $D_3 = Q_0$) and a 4-bit Johnson Counter (8 glitch-free states, inverted feedback $D_3 = \overline{Q_0}$).*

### 8.1.6 LFSR

A **Linear Feedback Shift Register (LFSR)** is an $n$-bit shift register whose serial input bit is computed as the **XOR (modulo-2 sum)** of a selected subset of flip-flop outputs (**taps**) specified by a **characteristic polynomial** $P(x) = 1 + c_1 x + c_2 x^2 + \dots + c_n x^n$ over $\text{GF}(2)$:

* **Fibonacci (External-XOR) LFSR:** Tap bits are XORed together in an external tree and fed back to the first stage.
* **Galois (Internal-XOR) LFSR:** XOR gates are placed directly between adjacent flip-flops along the shift path, reducing critical-path delay to a single XOR gate regardless of tap count.
* **Maximal-Length Sequence (m-Sequence):** When $P(x)$ is a **primitive polynomial** over $\text{GF}(2)$ (e.g., $x^4 + x + 1$ for $n = 4$, or $x^{32} + x^{22} + x^2 + x + 1$ for $n = 32$), the LFSR cycles through all **$2^n - 1$ non-zero states** in a deterministic **pseudo-random binary sequence (PRBS)** before repeating (`000...0` is a locked-up state that must be avoided on reset).
* **Applications:** Built-In Self-Test (BIST) pattern generation, CRC computation, spread-spectrum/scrambler communication systems, and fast pseudo-random counters.

## 8.2 Counters

A **counter** is a sequential circuit that progresses through a prescribed sequence of binary states upon the application of input clock pulses.

### 8.2.1 Asynchronous (ripple) counters

In an $n$-bit **asynchronous (ripple) counter**, the external clock drives **only the LSB flip-flop** ($Q_0$), while the output of each flip-flop drives the clock input of the next more significant flip-flop:

* Using negative-edge-triggered T flip-flops with $T = 1$, $Q_0$ toggles on every falling edge of `CLK` ($f_0 = f_{\text{clk}}/2$), $Q_1$ toggles on every falling edge of $Q_0$ ($f_1 = f_{\text{clk}}/4$), and stage $i$ toggles at $f_i = f_{\text{clk}} / 2^{i+1}$.
* **Critical Limitation (Ripple Delay & Glitches):** Because flip-flops switch sequentially rather than simultaneously, worst-case settling delay grows linearly as $n \cdot t_{pcq}$. During multi-bit transitions (such as `0111 -> 1000`), intermediate transient states (`0110 -> 0100 -> 0000 -> 1000`) appear momentarily, causing severe decoding glitches and restricting ripple counters to low-speed frequency-division tasks.

### 8.2.2 Modulo-N counters

A **Modulo-$N$ (Mod-$N$) counter** cycles through $N$ distinct states ($0, 1, \dots, N-1$) before returning to $0$, dividing the input clock frequency by $N$. Whenever $N$ is not a power of two ($2^{n-1} < N < 2^n$), $n = \lceil \log_2 N \rceil$ flip-flops are required, and the unwanted $2^n - N$ states are bypassed by either:

1. **Asynchronous Truncation:** Decoding state $N$ (`1010` for a Mod-10 BCD decade counter) with a NAND gate wired to the asynchronous $\overline{\text{CLR}}$ pins (produces a brief glitch in state $N$ before resetting).
2. **Synchronous Truncation (Preferred):** Decoding state $N - 1$ (`1001` for Mod-10) to assert a synchronous reset/load signal so the counter transitions cleanly from $N - 1 \to 0$ on the very next active clock edge without glitches.

### 8.2.3 Synchronous counters

In a **synchronous counter**, **all flip-flops share the exact same master clock (`CLK`)** and update simultaneously on each active clock edge. Combinational logic determines which bits toggle:

* In an $n$-bit binary up-counter, bit $Q_i$ toggles iff **all lower-order bits** $Q_0, Q_1, \dots, Q_{i-1}$ are simultaneously equal to `1`:

$$
T_0 = 1, \qquad T_1 = Q_0, \qquad T_2 = Q_1 Q_0, \qquad T_i = \prod_{k=0}^{i-1} Q_k
$$

* **Ripple-Carry vs. Lookahead Enable:** Cascading 2-input AND gates ($T_i = T_{i-1} \cdot Q_{i-1}$) keeps gate fan-in constant at $2$ with $(n-2)$ AND delays; using parallel multi-input AND gates yields constant $\mathcal{O}(1)$ combinational delay independent of $n$.

![Figure 8.3](./assets/Figure-8.3.png)
> *Figure 8.3: Comparison of a 4-bit Asynchronous Ripple Counter (cascaded clocks, cumulative $4 \, t_{pcq}$ skew) versus a 4-bit Synchronous Binary Counter (common clock, parallel AND enable chain, simultaneous edge transitions).*

### 8.2.4 Up/down counters

A bidirectional **Up/Down Counter** uses a mode control signal `UP` (`UP = 1` counts up $0 \to 1 \to 2 \dots$; `UP = 0` counts down $\dots 2 \to 1 \to 0$):

* **Up Mode:** Bit $i$ toggles when all lower bits are `1` ($\prod_{k=0}^{i-1} Q_k = 1$).
* **Down Mode:** Bit $i$ toggles when all lower bits are `0` ($\prod_{k=0}^{i-1} \overline{Q_k} = 1$).
* Combining both conditions yields the toggle equation for stage $i$:

$$
T_i = \text{UP} \left(\prod_{k=0}^{i-1} Q_k\right) + \overline{\text{UP}} \left(\prod_{k=0}^{i-1} \overline{Q_k}\right)
$$

### 8.2.5 Loadable and cascaded counters

Commercial MSI synchronous counters (such as the 4-bit `74161` asynchronous-clear and `74163` synchronous-clear binary counters) include:

* **Synchronous Parallel Load (`LOAD`):** Loads external preset data $D[3:0]$ on the next rising clock edge (higher priority than count enable).
* **Count Enable (`ENP`, `ENT`) & Ripple Carry Output (`RCO`):** `RCO` is asserted combinatorially iff the counter is in its terminal count state (`1111` for binary, `1001` for decade `74160`/`74162`) **and** `ENT = 1`:

$$
\text{RCO} = \text{ENT} \cdot Q_3 Q_2 Q_1 Q_0
$$

Connecting `RCO` of stage $k$ to `ENT` of stage $k+1$ cascades multiple 4-bit counters into synchronous $8$-, $12$-, or $16$-bit counters with zero extra glue logic.

### 8.2.6 Arbitrary-sequence counters

To design a synchronous counter following any non-sequential cyclic state ordering (e.g., Gray code, Fibonacci sequence, or custom control sequence):

1. List the **Present State** $Q(t)$ and required **Next State** $Q(t+1)$ for every state in the sequence; mark all unused states as don't-cares (`X`) (unless self-starting is required).
2. Using the chosen flip-flop's **excitation table** (Section 7.3.7), determine the required flip-flop inputs ($D_i$, $J_i/K_i$, or $T_i$) for every state row.
3. Minimize each flip-flop input equation via K-maps and implement the combinational next-state logic.

### 8.2.7 Self-starting

If a Mod-$N$ counter using $n$ flip-flops ($N < 2^n$) powers up or is knocked by noise into one of the $2^n - N$ **unused states**, it must not become trapped in an isolated dead-end loop (**lock-up**). A counter is **self-starting** if, from *every* unused state, the state transition graph leads into the main valid counting loop within a finite number of clock cycles. Self-starting is guaranteed by explicitly assigning the next state of every unused state to a valid state (e.g., `000...0`) rather than leaving them as unconstrained don't-cares.

### 8.2.8 Applications

Counters serve as fundamental timing and control blocks across digital systems: frequency dividers ($f_{\text{out}} = f_{\text{clk}}/N$), digital timers and real-time clocks, PWM duty-cycle generators, ADC ramp/successive-approximation controllers, and Program Counters (PC) in CPUs.

## 8.3 Finite State Machines

A **Finite State Machine (FSM)** is the formal mathematical and hardware model for synchronous sequential controllers, consisting of:
* A finite set of states $\mathcal{S} = \{S_0, S_1, \dots, S_{M-1}\}$ stored in a **State Register** ($n \ge \lceil \log_2 M \rceil$ flip-flops).
* A **Next-State Logic** combinational block computing $S(t+1) = \delta\big(S(t), X(t)\big)$.
* An **Output Logic** combinational block computing $Z(t)$.

### 8.3.1 Models

Synchronous FSMs follow one of two canonical architectural models depending on whether the outputs depend solely on the present state or also directly on the present inputs:

![Figure 8.4](./assets/Figure-8.4.png)
> *Figure 8.4: Structural block diagrams comparing the Moore FSM (outputs depend only on State Register $S$) and the Mealy FSM (outputs depend on both State Register $S$ and primary inputs $X$).*

| Feature | Moore Machine | Mealy Machine |
| :--- | :--- | :--- |
| **Output Function** | $Z(t) = \lambda\big(S(t)\big)$ (depends on **state only**) | $Z(t) = \lambda\big(S(t), X(t)\big)$ (depends on **state AND inputs**) |
| **State Diagram Label** | Outputs written **inside** state circles (`State / Output`) | Outputs written **on transition arcs** (`Input / Output`) |
| **Output Timing** | Strictly **synchronous**; changes only after active clock edge | **Asynchronous** to clock; changes immediately when inputs change (may pass input glitches) |
| **Response Latency** | Delayed by $1$ clock cycle relative to input change | Responds within the **same** clock cycle |
| **State Count** | Typically requires **more states** (separate states for different outputs) | Typically requires **fewer states** |

### 8.3.2 Representations

1. **State Transition Diagram:** A directed graph where vertices represent states and directed edges represent transitions labeled with input conditions (and outputs in Mealy machines).
2. **State Transition Table:** Tabular truth-table listing Present State, Input(s), Next State, and Output(s).
3. **Characteristic State Equations:** Minimized Boolean equations for each next-state flip-flop input and each output signal.

### 8.3.3 Analysis procedure

Given a gate-level schematic of a synchronous sequential circuit:

1. Identify all flip-flops (state variables $Q_{n-1}\dots Q_0$) and write the **excitation equations** for every flip-flop input ($D_i$, $J_i/K_i$, or $T_i$) and every primary output $Z_k$.
2. Substitute the excitation equations into each flip-flop's **characteristic equation** (Section 7.3.6) to obtain the **Next-State Equations** $Q_i^+ = f_i(Q, X)$.
3. Evaluate $Q^+$ and $Z$ for all $2^{n + m}$ combinations of present state and inputs to populate the **State Transition Table**, and draw the corresponding **State Diagram**.

### 8.3.4 State reduction

Two states $S_a$ and $S_b$ are **equivalent** ($S_a \equiv S_b$) if, for *every* possible input sequence, starting the machine in $S_a$ produces the **exact same output sequence** as starting in $S_b$. Merging equivalent states eliminates redundant states and can reduce flip-flop count:

1. **Row-Matching (Inspection):** Iteratively merge pairs of states in the transition table that have identical outputs and identical next-state entries for every input combination.
2. **Implication Chart Method (Exact):** Construct a lower-triangular grid comparing every pair of states $(S_i, S_j)$:
   * Immediately cross out (`×`) any pair whose outputs differ.
   * For remaining pairs, write the implied next-state pairs $(S_i^+, S_j^+)$ for each input combination inside the cell.
   * Iteratively cross out any cell whose implied pair has already been crossed out, until no further cells can be eliminated; all surviving uncrossed pairs are equivalent and merged into equivalence classes.

### 8.3.5 State assignment

**State assignment (state encoding)** maps each abstract symbolic state $S_k$ to a unique binary vector in the State Register:

* **Binary Encoding:** Uses $\lceil \log_2 M \rceil$ flip-flops; minimizes register area.
* **Gray Encoding:** Assigns adjacent binary codes (Hamming distance $1$) to frequent sequential transitions; reduces dynamic switching power and output decoding glitches.
* **One-Hot Encoding:** Uses $M$ flip-flops (one flip-flop per state, only one `1` active at a time); simplifies next-state logic to small OR/AND cones and maximizes clock frequency in FPGA architectures.
* **Output-Encoded Assignment:** Embeds Moore output bits directly into the state register bits so output decoding requires zero combinational gates.

### 8.3.6 Design procedure

```mermaid
flowchart LR
    A["1. Word Specification"] --> B["2. State Diagram Mealy or Moore"]
    B --> C["3. State Transition Table"]
    C --> D["4. State Minimization"]
    D --> E["5. State Assignment Encoding"]
    E --> F["6. Flip-Flop Excitation Equations"]
    F --> G["7. Gate-Level Implementation and Verification"]
```

### 8.3.7 Sequence detectors

A **sequence detector** is a classic single-input ($X$), single-output ($Z$) FSM that asserts $Z = 1$ whenever a target bit pattern (e.g., `1011`) arrives serially:

* **Overlapping Sequence Detector:** Allows the suffix of one valid pattern to serve as the prefix of the next valid pattern (e.g., input `1011011` triggers $Z = 1$ twice).
* **Non-Overlapping Sequence Detector:** Resets completely back to the initial `IDLE` state immediately upon detecting a valid pattern (input `1011011` triggers $Z = 1$ only once).

### 8.3.8 ASM charts

An **Algorithmic State Machine (ASM) chart** is a hardware-oriented flowchart equivalent to a state diagram that explicitly shows clock-cycle boundaries and conditional datapath register transfers:

1. **State Box (Rectangle):** Represents one clock cycle in a specific state; lists state name, binary encoding, and unconditional **Moore** outputs.
2. **Decision Box (Diamond):** Tests a single input or status flag (`0` / `1` branches) within the **same** clock cycle.
3. **Conditional Output Box (Oval / Rounded Rectangle):** Placed on a branch exiting a decision box; lists **Mealy** outputs or conditional RTL micro-operations executed during that cycle.

![Figure 8.5](./assets/Figure-8.5.png)
> *Figure 8.5: Basic building blocks of an Algorithmic State Machine (ASM) chart—State Box (Moore outputs), Decision Box, and Conditional Output Box (Mealy outputs)—showing one complete ASM block.*

### 8.3.9 Classic examples

Standard textbook FSM archetypes illustrate state-driven control:
* **Traffic Light Controller:** Timed Moore machine sequencing Green $\to$ Yellow $\to$ Red phases with sensor overrides and countdown timer flags.
* **Vending Machine Controller:** Accumulates coin denominations (`5¢`, `10¢`, `25¢`), tracks cumulative balance states, dispenses product, and returns change.
* **UART Receiver FSM:** Detects start-bit falling edge, samples $8$ data bits at mid-bit baud intervals via a bit counter, verifies parity/stop bit, and asserts `DATA_VALID`.

### 8.3.10 Safe FSMs

In safety-critical systems (aerospace, automotive, medical) or systems receiving un-synchronized inputs, radiation or timing violations can force an FSM into an **unreachable/illegal state** (especially in One-Hot FSMs where $2^M - M$ encodings are illegal). A **Safe FSM** guarantees deterministic recovery:

1. Explicitly decode **all** $2^n$ binary combinations (using a `default` branch in HDL `case` statements rather than leaving unused states as don't-cares) so every illegal state transitions directly back to `RESET / IDLE` on the very next clock edge.
2. Optionally assert an `FSM_FAULT` error flag and use Hamming-distance-$3$ (SEC) state encodings for radiation-hardened designs.


![Figure 8.8](./assets/Figure-8.8.png)
> *Figure 8.8: Moore versus Mealy FSM block diagrams and timing waveforms illustrating Moore synchronous output changes versus Mealy immediate input-dependent transitions.*

## 8.4 Asynchronous Sequential Circuits

**Asynchronous sequential circuits** operate without a master clock; state changes occur immediately in response to input transitions, governed by internal gate and feedback delays.

### 8.4.1 Fundamental-mode model

In **fundamental-mode** operation, the circuit consists of a combinational logic block with $k$ feedback paths delayed by lumped inertial delays $\Delta_1 \dots \Delta_k$, subject to two strict environmental assumptions:

1. **Single-Input Change (SIC):** **Only one** primary input variable is permitted to change at a time.
2. **Settling Guarantee:** No subsequent input change may occur until the circuit has completely settled into a **stable total state** where every next-state variable equals its present-state variable:

$$
Y_i(t) = y_i(t) \quad \forall i \in \{1, \dots, k\}
$$

### 8.4.2 Flow tables

A **flow table** specifies an asynchronous sequential circuit by listing present internal states ($y$) as rows and input combinations ($X$) as columns:

* **Stable Total State:** Any cell where the next-state entry $Y$ equals the row's present state $y$ (conventionally **circled**, e.g., $\textcircled{a}$).
* **Unstable Total State:** Any cell where $Y \ne y$ (uncircled); upon entering this column, the circuit transitions vertically to row $Y$ until reaching a circled stable cell.
* **Primitive Flow Table:** A flow table having **strictly one stable state per row** (constructed directly from the word specification before merging compatible rows via merger diagrams).

### 8.4.3 Race conditions

When a state transition requires **two or more state variables** $(y_1, y_2)$ to change simultaneously (e.g., `00 -> 11`), unequal physical propagation delays cause one variable to change first (`00 -> 01` or `00 -> 10`), creating a **race condition**:

* **Non-Critical Race:** Regardless of which state variable changes first, the circuit always converges to the **same intended final stable state**.
* **Critical Race:** Depending on the relative delay between state variables, the circuit settles into **different, erroneous final stable states**. Critical races must be eliminated by making **race-free state assignments** (assigning adjacent Gray-code vectors with Hamming distance $1$ to all transitions, inserting intermediate bridge states, or sharing states).

### 8.4.4 Hazards and essential hazards

* **Static/Dynamic Combinational Hazards:** Glitches in the next-state combinational logic can prematurely trigger unintended feedback transitions; all next-state equations must be covered with **redundant consensus prime implicants** (Section 3.5.4).
* **Essential Hazard:** A structural timing hazard unique to asynchronous sequential circuits caused by an input change $X_i$ reaching one feedback loop *before* reaching another feedback loop (i.e., inverter delay on $X_i$ exceeds feedback loop delay). Essential hazards cannot be fixed by logic minimization alone; they require inserting **deliberate delay elements** into the affected feedback paths so the input transition settles everywhere before the new state feeds back.

### 8.4.5 Pulse-mode and handshake circuits

* **Pulse-Mode Circuits:** Inputs are narrow trigger pulses (rather than levels) whose width is long enough to flip storage elements (such as unclocked SR latches or edge-triggered flip-flops) but shorter than the feedback loop propagation delay, ensuring each pulse triggers at most one state transition.
* **Handshake Circuits (4-Phase & 2-Phase):** Coordinate asynchronous modules without a shared clock using `Request` (`REQ`) and `Acknowledge` (`ACK`) control wires (e.g., Muller **C-element**, whose output becomes `1` iff all inputs are `1`, becomes `0` iff all inputs are `0`, and holds its previous state otherwise).


![Figure 8.6](./assets/Figure-8.6.png)
> *Figure 8.6: Huffman model of an asynchronous sequential circuit showing combinational logic with direct feedback delay paths and race/hazard considerations.*

## 8.5 Counter and Register Applications

### 8.5.1 Design with MSI counters

Arbitrary Modulo-$N$ counters (counting from starting value $A$ to ending value $B$) are built cleanly with synchronous loadable MSI counters (`74163`):
* **Reset-to-Zero Method ($0$ to $N-1$):** Decode terminal state $N-1$ using a NAND/AND gate wired to synchronous $\overline{\text{CLR}}$, forcing the next state to `0000`.
* **Preset-Load Method ($A$ to $B$):** Wire constant $A$ to parallel inputs $D[3:0]$, decode terminal state $B$ (`RCO` when $B = 15$, or an external gate for $B < 15$) wired to synchronous $\overline{\text{LOAD}}$, forcing the next state to $A$.

### 8.5.2 Frequency counters and divider chains

* **Clock Divider Chain:** Cascading Modulo-$N_1$, Modulo-$N_2$, $\dots$ counters divides a high-frequency crystal oscillator (e.g., $50\text{ MHz}$) down to precise low-frequency timing ticks ($1\text{ kHz}$ scan clock, $1\text{ Hz}$ real-time clock).
* **Digital Frequency Counter:** Uses a precision $1\text{ s}$ gate pulse (from a divided crystal reference) to enable a decade counter counting unknown input pulses $f_{\text{in}}$; the accumulated count latched at the end of the $1\text{ s}$ window equals $f_{\text{in}}$ directly in Hertz.

### 8.5.3 Time-multiplexed displays and keypad scanning

* **Time-Multiplexed 7-Segment Displays:** Driving $k$ digits requires only **one** BCD-to-7-segment decoder instead of $k$ decoders. A Modulo-$k$ scan counter cycles rapidly ($> 100\text{ Hz}$, above human flicker fusion) through a digit-select MUX and digit-enable decoder, illuminating one digit at a time while persistence of vision creates a steady multi-digit readout.
* **Matrix Keypad Scanning:** An $R \times C$ keypad ($R + C$ pins instead of $R \times C$ pins) uses a ring/scan counter to drive one row LOW at a time while reading the $C$ pull-up column lines to locate pressed keys.

### 8.5.4 Serial/parallel conversion

High-speed serial interfaces (UART, SPI, PCIe) convert wide internal parallel processor words into single-wire serial bitstreams using a **PISO** shift register governed by a bit-counter FSM at the transmitter, and reconstruct parallel words at the receiver using a **SIPO** shift register double-buffered into a **PIPO** holding register once all $n$ bits arrive.

### 8.5.5 Sequential PLDs and registered outputs

Registered Programmable Logic Devices (such as the `PAL16R8` and `GAL22V10`) integrate a programmable SOP AND-OR array feeding D flip-flops on each output macrocell, with internal feedback paths from $Q$ back into the AND array—implementing complete compact FSMs and counters on a single chip.

### 8.5.6 Decomposing state machines

Complex controllers with dozens of states and multi-cycle wait loops are partitioned into **coupled communicating FSMs** (e.g., a high-level **Main Control FSM** issuing `START` commands to a sub-module **Timer/Counter FSM** and waiting for a `DONE` flag), dramatically reducing state explosion and simplifying verification.

### 8.5.7 State-machine synthesis using transition lists

For wide-input controllers where truth tables ($2^{n+m}$ rows) become unwieldy, **transition lists** tabulate only the active transition arcs (`Current_State`, `Transition_Condition`, `Next_State`, `Outputs`). Each flip-flop excitation equation is synthesized directly by summing the product of `(Current_State_Code) · (Transition_Condition)` over all arcs entering states where $Q_i^+ = 1$.

### 8.5.8 Feedback (latch-based) sequential-circuit analysis

To analyze an asynchronous or latch-based sequential circuit containing combinational feedback loops without edge-triggered flip-flops:
1. Break every feedback loop at a chosen cut-point, labeling the loop output as **Present State** $y_i$ and the loop input as **Next State** $Y_i$.
2. Derive the Boolean excitation equations $Y_i = f_i(y, X)$ for the resulting combinational network.
3. Construct the **Transition / Excitation Table** plotting $Y_i$ for every $(y, X)$ cell, circle all stable states where $Y_i = y_i$, and check for critical races and static hazards.

---

![Figure 8.7](./assets/Figure-8.7.png)
> *Figure 8.7: Practical counter and shift-register applications: ripple frequency-divider chain, 4-bit Johnson counter waveform, and PISO/SIPO serial-link conversion.*


[[INDEX|← Syllabus]] | [[07-Latches-And-Flip-Flops|← Previous]] | [[09-Timing-Synchronization-And-Clocking|Next →]] | [[CHEATSHEET|Cheat Sheet]]
