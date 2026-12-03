---
subject: "Digital Electronics"
topic: 13
status: figures-pending
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[12-Hardware-Description-Languages|← Previous]] | [[14-Instruction-Set-Architecture|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 13. Register Transfer Level Design

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Register Transfer Level Design))
    Register Transfer Notation
      Micro-Operations
      Conditional Transfers
      Bus Transfers
      Memory Transfers
      Shift and Rotate Micro-Operations
    Datapath and Control Partition
      Datapath Architecture
      Control Unit Architecture
      RTL Design Methodology
      ASMD Charts
      Hardwired vs Microprogrammed Control
    Worked RTL Designs
      Sequential Multiplier
      Sequential Divider
      GCD Processor
      Accumulator Machine
      Two-Way Handshaking
    The Basic Computer Mano Model
      Core Registers
      Common Bus System
      Instruction Format
      Instruction Cycle
      Instruction Set
      Control Logic
      Interrupt Cycle
    Arithmetic Control and Processor Registers
      Signed-Magnitude and 2s Complement Algorithms
      Multiplication and Division Control
      Floating-Point Hardware Algorithms
      Arithmetic Logic Shift Unit ALSU
      Status Register and Flags
      Hardware Stack Organization
```

## 13.1 Register Transfer Notation

At the **Register-Transfer Level (RTL)**, a digital system is modeled as a collection of storage registers interconnected by combinational processing logic (adders, shifters, multiplexers) and governed by a synchronous clock. **Register Transfer Language (RTL notation)** provides a concise symbolic hardware algebra for specifying data movement and elementary transformations executed within a single clock cycle.

### 13.1.1 Micro-operations

A **micro-operation** is an elementary hardware operation performed on data stored in one or more registers during a single clock cycle, transferring the result into a destination register at the active clock edge:

* **Register Naming:** Registers are denoted by uppercase identifiers (`R1`, `PC`, `IR`, `ACC`), individual bits by parentheses `R1(0)` or `R1(7:0)`, and sub-fields by `PC(L)` (low byte) / `PC(H)` (high byte).
* **Transfer Operator ($\leftarrow$):** Indicates synchronous parallel transfer from source to destination upon the active clock edge:

$$R2 \leftarrow R1$$

| Micro-Operation Category | Symbolic RTL Notation | Hardware Meaning |
| :--- | :--- | :--- |
| **Register Transfer** | $R2 \leftarrow R1$ | Copy contents of `R1` into `R2` on clock edge |
| **Arithmetic Add / Sub** | $R3 \leftarrow R1 + R2$, $\quad R3 \leftarrow R1 + \overline{R2} + 1$ | Parallel binary addition / 2's complement subtraction |
| **Increment / Decrement** | $R1 \leftarrow R1 + 1$, $\quad R1 \leftarrow R1 - 1$ | Up/down counting inside register `R1` |
| **Bitwise Logic** | $R3 \leftarrow R1 \wedge R2$, $\quad R3 \leftarrow R1 \vee R2$, $\quad R3 \leftarrow R1 \oplus R2$ | Bitwise AND, OR, XOR |
| **Complement / Clear** | $R1 \leftarrow \overline{R1}$, $\quad R1 \leftarrow 0$ | Bitwise 1's complement; synchronous zero clear |

### 13.1.2 Conditional transfers

In real hardware, register transfers occur only when specific control conditions evaluate to `1`. A **conditional control function** $P$ (a Boolean function of FSM state variables and datapath status flags) precedes a colon (`:`):

$$P: \quad R2 \leftarrow R1$$

This notation specifies that the physical load enable (`LOAD`) of register `R2` is wired to Boolean signal $P$, so $R2$ captures $R1$ on the rising clock edge **if and only if** $P = 1$. Multiple concurrent micro-operations executing in the same clock cycle are separated by commas:

$$T_1: \quad R2 \leftarrow R1, \quad R1 \leftarrow 0$$

*(Both transfers read the **old** register values before the clock edge and update simultaneously on the clock edge—an inherent **swap** operation when written $T_1: R2 \leftarrow R1, \; R1 \leftarrow R2$.)*

### 13.1.3 Bus transfers

Connecting $k$ $n$-bit registers point-to-point requires $k(k - 1)$ multi-bit paths. A **common bus system** shares a single $n$-bit highway across all registers using either:

1. **Multiplexer-Based Common Bus:** $n$ $k$-to-1 multiplexers controlled by $\lceil \log_2 k \rceil$ select lines (`S[m-1:0]`) route the selected source register onto `BUS[n-1:0]`, while individual register `LOAD` enables determine which destination register(s) latch the bus value:

$$\text{BUS} \leftarrow R_i, \quad \text{LD}_j: \; R_j \leftarrow \text{BUS}$$

2. **Tri-State Common Bus:** Each source register drives `BUS` through $n$ tri-state buffers enabled by a one-hot decoder (`OE_i`).

### 13.1.4 Memory transfers

Main memory (`M`) is accessed via two dedicated interface registers—the **Memory Address Register (`AR`)** and the **Memory Data Register (`DR`)**:

* **Memory Read:** Transfers the word stored at the memory address held in `AR` into destination register `DR`:

$$\text{Read}: \quad DR \leftarrow M[AR]$$

* **Memory Write:** Writes the word held in `DR` (or `R1`) into the memory location specified by `AR`:

$$\text{Write}: \quad M[AR] \leftarrow DR$$

### 13.1.5 Shift and rotate micro-operations

Shift micro-operations transfer shifted register contents either back into the same register or into another register:

| Symbolic Notation | Operation Name | Bit-Level Transfer ($n$-bit register $R$) |
| :--- | :--- | :--- |
| $R \leftarrow \text{shl } R$ | **Logical Shift Left** | $R(i) \leftarrow R(i-1)$ for $i = n-1 \dots 1$; $R(0) \leftarrow 0$ |
| $R \leftarrow \text{shr } R$ | **Logical Shift Right** | $R(i) \leftarrow R(i+1)$ for $i = 0 \dots n-2$; $R(n-1) \leftarrow 0$ |
| $R \leftarrow \text{ashl } R$ | **Arithmetic Shift Left** | Same as `shl`; overflow flag $V = R(n-1) \oplus R(n-2)$ |
| $R \leftarrow \text{ashr } R$ | **Arithmetic Shift Right** | $R(i) \leftarrow R(i+1)$ for $i = 0 \dots n-2$; $R(n-1) \leftarrow R(n-1)$ |
| $R \leftarrow \text{cil } R$ | **Circular Shift (Rotate) Left** | $R(i) \leftarrow R(i-1)$ for $i = n-1 \dots 1$; $R(0) \leftarrow R(n-1)$ |
| $R \leftarrow \text{cir } R$ | **Circular Shift (Rotate) Right** | $R(i) \leftarrow R(i+1)$ for $i = 0 \dots n-2$; $R(n-1) \leftarrow R(0)$ |


![Figure 13.5](./assets/Figure-13.5.png)
> *Figure 13.5: Register-transfer operation ($R_2 \\leftarrow R_1 + R_3$) implemented with edge-triggered registers, tri-state/mux bus routing, and ALU.*

## 13.2 Datapath and Control Partition [Key]

Every complex digital processor, DSP accelerator, or hardware controller is cleanly partitioned into two interacting subsystems: a **Datapath** (which stores and transforms multi-bit data) and a **Control Unit** (an FSM that sequences the datapath cycle by cycle).

![Figure 13.1](./assets/Figure-13.1.png)
> *Figure 13.1: Canonical RTL Datapath-and-Control partition showing external data inputs/outputs flowing through the Datapath (registers, MUXes, ALU) and Control/Status handshake signals (`Control Word` and `Status Flags`) connecting the Control Unit FSM.*

### 13.2.1 Datapath

The **Datapath** contains all word-wide storage and computational hardware:

* **Storage Elements:** Data registers, counters, shift registers, register files, and local RAMs.
* **Functional Units:** Adders, subtractors, ALUs, multipliers, comparators, and shifters.
* **Routing Elements:** Multiplexers and buses selecting operand sources.
* **Interface Signals:** Receives **Control Signals** (`load_a`, `sel_mux`, `alu_op`, `shift_en`) from the Control Unit and sends single-bit **Status Flags** (`zero`, `negative`, `carry_out`, `lt`, `done_cnt`) back to the Control Unit.

### 13.2.2 Control unit

The **Control Unit** is a synchronous Finite State Machine (Section 8.3) that receives external command inputs (`start`, `reset`, instruction opcodes) and internal datapath `Status Flags`, and asserts the exact **Control Word** required in each clock cycle to orchestrate the RTL micro-operations.

### 13.2.3 Design method

Designing a custom RTL accelerator from a behavioral algorithm follows a deterministic six-step methodology:

```mermaid
flowchart LR
    A["1. Behavioral Algorithm"] --> B["2. ASMD Chart"]
    B --> C["3. Identify Datapath Registers and Functional Units"]
    C --> D["4. Wire Datapath MUXes and Status Flags"]
    D --> E["5. Synthesize Control Unit FSM"]
    E --> F["6. Verify Cycle-Accurate RTL"]
```

1. Express the target computation as a step-by-step algorithm with explicit cycle boundaries.
2. Construct an **ASMD chart** specifying every register transfer and branch condition per clock state.
3. Instantiate the minimum set of datapath registers and functional units (ALUs, comparators, shifters) needed to support parallel transfers in each state.
4. Insert multiplexers wherever a register is loaded from more than one source, and extract all status comparator flags needed by decision boxes.
5. Synthesize the Control Unit FSM from the ASMD chart's state transitions and control assertions.
6. Verify timing closure (ensuring the combined datapath + control critical path fits within $T_{\text{clk}}$) and simulate against corner cases.

### 13.2.4 ASMD charts

An **Algorithmic State Machine with Datapath (ASMD) chart** extends the standard ASM chart (Section 8.3.8) by explicitly writing **RTL micro-operations** ($R_1 \leftarrow R_1 + R_2$) inside state boxes and conditional output ovals instead of abstract control signal names:

* **State Box:** Lists unconditional RTL transfers executed at the rising clock edge exiting that state.
* **Decision Box:** Tests a datapath status flag (e.g., `B(0) == 1` or `A < B`) during the current clock cycle.
* **Conditional Output Oval:** Lists conditional RTL transfers executed at the same rising clock edge iff the decision path is taken.

### 13.2.5 Control styles

| Control Architecture | Implementation Mechanism | Speed & Flexibility | Best Application |
| :--- | :--- | :--- | :--- |
| **Hardwired Control** | Combinational logic gates / PLA / synthesized FSM flip-flops | Fastest ($\mathcal{O}(1)$ gate delay); rigid (changing behavior requires hardware redesign) | High-speed RISC pipelines, dedicated DSP/RTL accelerators |
| **Microprogrammed Control** | Control Memory (ROM/RAM) storing microinstructions sequenced by a Microprogram Counter | Slower (ROM access delay); highly flexible (bugs fixed or instructions added via firmware update) | Complex CISC CPUs, multi-cycle legacy processors |

## 13.3 Worked RTL Designs

The following five classic RTL architectures demonstrate the datapath-control design methodology in action.

### 13.3.1 Sequential multiplier

**Algorithm:** Multiply two $n$-bit unsigned integers $X$ (multiplicand) and $Y$ (multiplier) into a $2n$-bit product $\{A, Q\}$ over $n$ cycles:

* **Datapath Registers:** $n$-bit register `B` (holds multiplicand $X$), $n$-bit accumulator `A` (cleared to `0`), 1-bit carry flip-flop `C`, $n$-bit register `Q` (initialized with multiplier $Y$), and $\lceil \log_2 n \rceil$-bit down-counter `P` (initialized to $n$).
* **Control States:**
  1. `IDLE`: Wait for `start == 1`; on start, execute $A \leftarrow 0, \; C \leftarrow 0, \; B \leftarrow X, \; Q \leftarrow Y, \; P \leftarrow n$.
  2. `ADD_TEST`: Test `Q(0)`. If `Q(0) == 1`, execute $\{C, A\} \leftarrow A + B$; if `Q(0) == 0`, hold $A$. Transition unconditionally to `SHIFT`.
  3. `SHIFT`: Shift $\{C, A, Q\}$ right by 1 bit (`C <- 0`, `A(n-1) <- C`, `Q(n-1) <- A(0)`), and decrement counter $P \leftarrow P - 1$. If $P == 0$, return to `IDLE` and assert `done = 1`; otherwise loop back to `ADD_TEST`.

### 13.3.2 Sequential divider

**Algorithm:** Restoring unsigned division of $2n$-bit dividend $\{A, Q\}$ by $n$-bit divisor `B` (producing $n$-bit quotient in `Q` and $n$-bit remainder in `A`):

1. `IDLE`: On `start == 1`, load $\{A, Q\} \leftarrow \text{Dividend}$, $B \leftarrow \text{Divisor}$, $P \leftarrow n$.
2. `SHIFT_SUB`: Shift $\{E, A, Q\}$ left by 1 bit (`E` captures MSB shifted out of `A`), then compute trial subtraction $\{E, A\} \leftarrow \{E, A\} - B$.
3. `RESTORE_TEST`: Inspect borrow/sign bit `E`.
   * If `E == 1` ($A < B$, borrow occurred): Restore $\{E, A\} \leftarrow \{E, A\} + B$ and set quotient LSB $Q(0) \leftarrow 0$.
   * If `E == 0` ($A \ge B$): Keep subtracted remainder and set $Q(0) \leftarrow 1$.
   * Decrement $P \leftarrow P - 1$; repeat if $P \ne 0$, else transition to `IDLE` (`done = 1`).

### 13.3.3 GCD processor

**Algorithm (Euclid's Subtraction Algorithm):** Compute $\gcd(X, Y)$ for positive integers $X, Y$:

$$\text{while } (A \ne B) \text{ do: if } (A > B) \text{ then } A \leftarrow A - B \text{ else } B \leftarrow B - A$$

* **Datapath:** Two $n$-bit registers `A` and `B` with input 2-to-1 MUXes (`LOAD_X/Y` vs. subtractor feedback), one $n$-bit subtractor with input operand MUXes (selecting `A - B` or `B - A`), and a magnitude comparator asserting status flags `A_eq_B` and `A_gt_B`.
* **Control FSM:**
  * `IDLE`: On `start == 1`, load $A \leftarrow X, \; B \leftarrow Y$ and enter `COMP`.
  * `COMP`:
    * If `A_eq_B == 1`: Assert `done = 1` (result resides in `A`) and return to `IDLE`.
    * Else if `A_gt_B == 1`: Execute $A \leftarrow A - B$ and stay in `COMP`.
    * Else (`A < B`): Execute $B \leftarrow B - A$ and stay in `COMP`.

![Figure 13.2](./assets/Figure-13.2.png)
> *Figure 13.2: Complete RTL design of Euclid's GCD processor showing the Datapath (registers A and B, operand multiplexers, subtractor, and comparator) alongside the 2-state ASMD Control Chart.*

### 13.3.4 Accumulator machine

A minimal single-accumulator processor executes memory-reference instructions (`LOAD addr`, `ADD addr`, `STORE addr`, `JNZ addr`) using an **Accumulator (`AC`)**, **Program Counter (`PC`)**, **Address Register (`AR`)**, **Data Register (`DR`)**, and **Instruction Register (`IR`)**:

* `FETCH1`: $AR \leftarrow PC$
* `FETCH2`: $IR \leftarrow M[AR], \quad PC \leftarrow PC + 1$
* `DECODE`: $AR \leftarrow IR(\text{addr})$
* `EXEC_ADD`: $DR \leftarrow M[AR]$ followed by $AC \leftarrow AC + DR$

### 13.3.5 Handshaking

When transferring multi-bit data between two independent RTL modules whose processing latencies vary dynamically, a **4-Phase (Return-to-Zero) Ready/Valid Handshake** prevents data loss or duplication:

1. **Sender** places valid data on `DATA` bus and asserts `REQ = 1`.
2. **Receiver** detects `REQ == 1`, latches `DATA`, and asserts `ACK = 1`.
3. **Sender** sees `ACK == 1` and de-asserts `REQ = 0`.
4. **Receiver** sees `REQ == 0` and de-asserts `ACK = 0`, completing the transfer cycle.

*(In synchronous single-clock pipelines, this reduces to the **2-wire AXI-Stream `VALID`/`READY` handshake**, where a single word transfers on every rising clock edge where `VALID && READY == 1`.)*

## 13.4 The Basic Computer (Mano Model)

M. Morris Mano's **Basic Computer** is a canonical 16-bit pedagogical stored-program processor that illustrates how registers, a shared bus, instruction decoding, and hardwired control unite into a complete CPU.

### 13.4.1 Registers

The Basic Computer contains **eight specialized registers** connected to a 16-bit common bus:

| Register | Symbol | Width (Bits) | Functional Role |
| :--- | :---: | :---: | :--- |
| **Program Counter** | `PC` | $12$ | Holds memory address of the **next** instruction to fetch |
| **Address Register** | `AR` | $12$ | Holds memory address for current `M[AR]` read/write |
| **Instruction Register** | `IR` | $16$ | Holds the 16-bit machine instruction currently being decoded/executed |
| **Data Register** | `DR` | $16$ | Holds memory operand fetched from `M[AR]` for ALU operations |
| **Accumulator** | `AC` | $16$ | Primary general-purpose processor processing/result register |
| **Temporary Register** | `TR` | $16$ | Holds temporary data during multi-step execution (e.g., interrupt return address) |
| **Input Register** | `INPR` | $8$ | Holds 8-bit character received from external input device |
| **Output Register** | `OUTR` | $8$ | Holds 8-bit character sent to external output device |

*(Plus single-bit flip-flops: `E` extended carry flip-flop, `I` indirect addressing bit, `S` start/stop flip-flop, `R` interrupt flip-flop, `IEN` interrupt enable, `FGI`/`FGO` I/O ready flags.)*

### 13.4.2 Common bus

All eight registers and the $4096 \times 16$ main memory connect to a single **16-bit Multiplexer Common Bus** controlled by three bus-selection lines $(S_2, S_1, S_0)$:

* `001`: `AR` onto bus (zero-extended to 16 bits)
* `010`: `PC` onto bus (zero-extended to 16 bits)
* `011`: `DR` onto bus
* `100`: `AC` onto bus
* `101`: `IR` onto bus
* `110`: `TR` onto bus
* `111`: Memory `M[AR]` onto bus (`Read` asserted)

Simultaneously, the ALU receives inputs exclusively from `AC`, `DR`, and `INPR`, writing results directly back into `AC` and carry flip-flop `E`.

![Figure 13.3](./assets/Figure-13.3.png)
> *Figure 13.3: Complete datapath architecture of the Mano Basic Computer showing the* $4096 \times 16$ *Memory, the eight CPU registers (`AR`, `PC`, `DR`, `AC`, `IR`, `TR`, `INPR`, `OUTR`), the 16-bit Common Bus (`S2:S0`), and the ALU feeding `AC` and `E`.*

### 13.4.3 Instruction format

Each 16-bit instruction word is partitioned into three fields:

$$\underbrace{I}_{\text{Bit 15 (Indirect)}} \;\Big|\; \underbrace{\text{Opcode}}_{\text{Bits 14:12 (3 bits)}} \;\Big|\; \underbrace{\text{Address / Register-I/O Sub-Opcode}}_{\text{Bits 11:0 (12 bits)}}$$

* **Memory-Reference Instructions (`Opcode = 000` to `110`):** Bits `11:0` specify a 12-bit memory address ($0\text{--}4095$); `I = 0` indicates **direct addressing** (`Operand = M[Addr]`), while `I = 1` indicates **indirect addressing** (`Operand = M[M[Addr]]`).
* **Register-Reference Instructions (`Opcode = 111`, `I = 0`):** Bits `11:0` specify one of 12 single-cycle register/flag micro-operations (`CLA`, `CLE`, `CMA`, `INC`, `SPA`, `HLT`, etc.).
* **Input-Output Instructions (`Opcode = 111`, `I = 1`):** Bits `11:0` specify I/O transfers and interrupt flag controls (`INP`, `OUT`, `SKI`, `SKO`, `ION`, `IOF`).

### 13.4.4 Instruction cycle

Every instruction executes through a deterministic sequence of timing states $T_0, T_1, T_2, \dots$ generated by a 4-bit **Sequence Counter (`SC`)** decoded by a 4-to-16 decoder:

1. **Fetch Phase ($T_0, T_1$):**

$$T_0: \quad AR \leftarrow PC$$

$$T_1: \quad IR \leftarrow M[AR], \quad PC \leftarrow PC + 1$$

2. **Decode Phase ($T_2$):** Decode `IR(14:12)` via a 3-to-8 decoder into outputs $D_0 \dots D_7$, latch indirect bit $I \leftarrow IR(15)$, and transfer address bits into `AR`:

$$T_2: \quad D_0 \dots D_7 \leftarrow \text{Decode } IR(14:12), \quad AR \leftarrow IR(11:0), \quad I \leftarrow IR(15)$$

3. **Indirect / Execute Phase ($T_3$):**
   * If $D_7 = 0$ and $I = 1$ (Memory-Reference Indirect): $D_7' I T_3: \; AR \leftarrow M[AR]$ (pointer dereference).
   * If $D_7 = 1$ (Register-Reference or I/O): Execute immediately in $T_3$ and reset $SC \leftarrow 0$.
   * If $D_7 = 0$ (Memory-Reference): Execute across $T_4, T_5, T_6$ and reset $SC \leftarrow 0$.

### 13.4.5 Instruction set

| Mnemonic | Hex Code ($I=0 / I=1$) | Symbolic RTL Execution Micro-Operations | Description |
| :--- | :---: | :--- | :--- |
| **`AND`** | `0xxx` / `8xxx` | $D_0 T_4: DR \leftarrow M[AR]; \quad D_0 T_5: AC \leftarrow AC \wedge DR, \; SC \leftarrow 0$ | Logical AND memory word to `AC` |
| **`ADD`** | `1xxx` / `9xxx` | $D_1 T_4: DR \leftarrow M[AR]; \quad D_1 T_5: AC \leftarrow AC + DR, \; E \leftarrow C_{\text{out}}, \; SC \leftarrow 0$ | Add memory word to `AC` |
| **`LDA`** | `2xxx` / `Axxx` | $D_2 T_4: DR \leftarrow M[AR]; \quad D_2 T_5: AC \leftarrow DR, \; SC \leftarrow 0$ | Load `AC` from memory |
| **`STA`** | `3xxx` / `Bxxx` | $D_3 T_4: M[AR] \leftarrow AC, \; SC \leftarrow 0$ | Store `AC` into memory |
| **`BUN`** | `4xxx` / `Cxxx` | $D_4 T_4: PC \leftarrow AR, \; SC \leftarrow 0$ | Branch unconditionally |
| **`BSA`** | `5xxx` / `Dxxx` | $D_5 T_4: M[AR] \leftarrow PC, \; AR \leftarrow AR + 1; \quad D_5 T_5: PC \leftarrow AR, \; SC \leftarrow 0$ | Branch and save return address (subroutine call) |
| **`ISZ`** | `6xxx` / `Exxx` | $D_6 T_4: DR \leftarrow M[AR]; \quad D_6 T_5: DR \leftarrow DR + 1; \quad D_6 T_6: M[AR] \leftarrow DR, \; \text{if}(DR=0) PC \leftarrow PC+1, \; SC \leftarrow 0$ | Increment memory and skip next instruction if zero |

### 13.4.6 Control logic

Hardwired control equations are derived by collecting every occurrence of each register control signal across the entire instruction table. For example, `AR` is loaded (`LD(AR)`) under five conditions:

$$\text{LD}(AR) = R' T_0 + R' T_2 + D_7' I T_3$$

and incremented (`INR(AR)`) under $D_5 T_4$, and cleared (`CLR(AR)`) during interrupt cycle $R T_0$. Similarly, bus selection lines $(S_2, S_1, S_0)$ are driven by a priority encoder whose inputs are the ORed timing conditions requesting each source register onto the bus.

### 13.4.7 Interrupt cycle

When an external I/O device completes a transfer (`FGI = 1` or `FGO = 1`) while Interrupt Enable `IEN = 1`, the interrupt flip-flop `R` sets at the end of the current instruction's execute phase ($T_3$ or later). Instead of entering fetch (`R' T_0`), the CPU enters the **Interrupt Cycle (`R = 1`)**, saving the current `PC` at memory address `0` and jumping to the Interrupt Service Routine (ISR) at address `1`:

$$R T_0: \quad AR \leftarrow 0, \quad TR \leftarrow PC$$

$$R T_1: \quad M[AR] \leftarrow TR, \quad PC \leftarrow 0$$

$$R T_2: \quad PC \leftarrow PC + 1, \quad IEN \leftarrow 0, \quad R \leftarrow 0, \quad SC \leftarrow 0$$

## 13.5 Arithmetic Control and Processor Registers

### 13.5.1 Hardware algorithms: add/subtract (signed-magnitude, 2's complement)

* **2's Complement Hardware Algorithm:** Uses a single parallel adder/subtractor (Section 5.2.5):
  * Addition (`A + B`): $AC \leftarrow AC + BR, \quad V \leftarrow C_n \oplus C_{n-1}$.
  * Subtraction (`A - B`): $AC \leftarrow AC + \overline{BR} + 1, \quad V \leftarrow C_n \oplus C_{n-1}$.
* **Signed-Magnitude Hardware Algorithm:** Compares sign bits $A_s$ and $B_s$ before arithmetic:
  * If signs match during addition (or differ during subtraction), add magnitudes ($EA \leftarrow A + B$) and keep $A_s$; carry-out $E = 1$ flags magnitude overflow.
  * If signs differ during addition (or match during subtraction), compute $EA \leftarrow A + \overline{B} + 1$: if end-carry $E = 1$ ($A \ge B$), keep $A$ and $A_s$ (setting $A_s = 0$ if $A = 0$); if $E = 0$ ($A < B$), take 2's complement of $A$ ($A \leftarrow \overline{A} + 1$) and invert $A_s \leftarrow \overline{A_s}$.

### 13.5.2 Hardware multiplication and division control

Both Booth multiplication (Section 6.2.4) and restoring/non-restoring division (Section 6.3) are governed by an explicit **Sequence Counter (`SC`)** initialized to word width $n$ and decremented on each shift cycle until zero-flag `Z_SC == 1` terminates the state machine.

### 13.5.3 Floating-point arithmetic hardware algorithms

A floating-point coprocessor partitions operands into sign, exponent, and mantissa registers (`AS, AE, A` and `BS, BE, B`) sequenced by a micro-controller:

1. Check zero operands; align mantissas by incrementing the smaller exponent and right-shifting its mantissa until $AE == BE$.
2. Add/subtract mantissas using signed-magnitude rules.
3. Normalize result by shifting mantissa left (decrementing exponent) until MSB is `1` (or shifting right once on carry-out and incrementing exponent), checking exponent underflow/overflow bounds.

### 13.5.4 Arithmetic logic shift unit (ALSU)

An **Arithmetic Logic Shift Unit (ALSU)** integrates an $n$-bit ALU (arithmetic + logic stages) with a combinational shift multiplexer at the output stage under a 4-bit select code $(S_3, S_2, S_1, S_0)$:

* $S_3 S_2 = 00$: Arithmetic unit output ($A + B$, $A - B$, increment, decrement, transfer).
* $S_3 S_2 = 01$: Logic unit output ($\text{AND}, \text{OR}, \text{XOR}, \text{NOT}$).
* $S_3 S_2 = 10$: Shift-right unit output ($H_i = F_{i+1}$).
* $S_3 S_2 = 11$: Shift-left unit output ($H_i = F_{i-1}$).

### 13.5.5 Status register and flag operations

The **Processor Status Word (PSW) / Condition Code Register (CCR)** latches the four ALU flags (`N`, `Z`, `V`, `C`, Section 6.5.5) at the end of arithmetic/logic instructions so subsequent conditional branch instructions (`BEQ`, `BNE`, `BLT`, `BGE`, `BHI`, `BLO`) can evaluate signed and unsigned relational predicates:

| Branch Condition | Signed 2's Complement Flag Test | Unsigned Flag Test |
| :--- | :---: | :---: |
| **Equal (`==`)** | $Z = 1$ | $Z = 1$ |
| **Not Equal (`!=`)** | $Z = 0$ | $Z = 0$ |
| **Less Than (`<`)** | $N \oplus V = 1$ | $C = 0$ (not-borrow) or $C = 1$ (borrow) |
| **Greater Than or Equal (`>=`)** | $N \oplus V = 0$ | $C = 1$ (not-borrow) or $C = 0$ (borrow) |
| **Greater Than (`>`)** | $Z = 0 \;\wedge\; (N \oplus V = 0)$ | $Z = 0 \;\wedge\; C = 1$ (not-borrow) |
| **Less Than or Equal (`<=`)** | $Z = 1 \;\vee\; (N \oplus V = 1)$ | $Z = 1 \;\vee\; C = 0$ (not-borrow) |

### 13.5.6 Hardware stack organization in hardware

A hardware stack (LIFO) can be implemented either as a dedicated register array or inside a reserved region of main memory managed by a **Stack Pointer (`SP`)** register and two status flip-flops (`FULL`, `EMTY`):

* **Push Operation (in a 64-word hardware stack where `SP` points to top item):**

$$SP \leftarrow SP + 1, \quad M[SP] \leftarrow DR, \quad \text{if}(SP == 0) \; FULL \leftarrow 1, \quad EMTY \leftarrow 0$$

* **Pop Operation:**

$$DR \leftarrow M[SP], \quad SP \leftarrow SP - 1, \quad \text{if}(SP == 0) \; EMTY \leftarrow 1, \quad FULL \leftarrow 0$$

*(In modern general-purpose CPUs such as x86, ARM, and RISC-V, the memory stack grows **downward** from high addresses toward low addresses: `PUSH` decrements `SP` before writing `M[SP]`, and `POP` reads `M[SP]` before incrementing `SP`.)*

---


![Figure 13.4](./assets/Figure-13.4.png)
> *Figure 13.4: Finite State Machine with Datapath (FSMD) partitioning showing control signals from FSM to datapath and status flags returning to the controller.*

![Figure 13.6](./assets/Figure-13.6.png)
> *Figure 13.6: RTL datapath integrating a multi-port register file, ALU, status flags, and control-word multiplexers.*


[[INDEX|← Syllabus]] | [[12-Hardware-Description-Languages|← Previous]] | [[14-Instruction-Set-Architecture|Next →]] | [[CHEATSHEET|Cheat Sheet]]
