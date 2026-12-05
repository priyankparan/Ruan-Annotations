---
subject: "Digital Electronics"
topic: 15
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[14-Instruction-Set-Architecture|← Previous]] | [[16-Integrating-Memory-Peripherals-And-Software|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 15. Designing a CPU

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Designing a CPU))
    Building Blocks Review
      State Elements
      Combinational Elements
      Clocking Methodology
    Single-Cycle Processor
      Instruction Fetch
      Datapaths per Instruction Type
      Control Signals
      Main and ALU Decoders
      Critical Path and Limitations
    Multi-Cycle Processor
      Multi-Cycle Concept
      Shared Hardware Resources
      Control FSM
      CPI Performance Analysis
    Microprogrammed Control
      Control Memory Concept
      Horizontal vs Vertical Formats
      Microinstruction Sequencing
      Nanoprogramming and WCS
      Hardwired vs Microprogrammed
    Pipelined Processor
      Five Classic Pipeline Stages
      Ideal Speedup
      Structural Hazards
      Data Hazards and Forwarding
      Control Hazards and Branch Delay
      Precise Exceptions
      Pipeline Performance and Diagrams
    Performance Analysis
      Iron Law of Processor Performance
      Amdahls Law
      Industry Benchmarks
      Dynamic Power and Energy
    Exceptions and Control Extensions
      Exception Handling Datapath
      Basic Computer Microprograms
      Control Memory Design
```

## 15.1 Building Blocks Review

A Central Processing Unit (CPU) executes machine instructions by orchestrating data movement and computation across two classes of synchronous digital components: **state elements** (which retain architectural context across clock cycles) and **combinational elements** (which compute new values within a clock cycle).

### 15.1.1 State elements

1. **Program Counter (`PC`):** A $32$- or $64$-bit edge-triggered register holding the byte address of the currently executing instruction; updated every cycle (or when unstalled) to `PC + 4` or a branch/jump target address.
2. **Instruction Memory (`IMEM`):** Stores machine-code instructions; modeled combinationally (`RD = IMEM[A]`) in simple single-cycle pedagogic designs, or as a synchronous L1 instruction cache in practical processors.
3. **Register File (`RF`):** A multi-ported SRAM array ($32 \times 32$-bit in RV32I/MIPS32) with **two asynchronous/combinational read ports** (`A1 -> RD1`, `A2 -> RD2`) and **one synchronous clock-edge write port** (`A3`, `WD3`, `WE3`). Register `x0` (`$zero`) is hardwired to constant `0`.
4. **Data Memory (`DMEM`):** Stores program data; features an address port `A`, write data port `WD`, synchronous clock-edge write enable `WE`, and read data output `RD`.

### 15.1.2 Combinational elements

* **Arithmetic Logic Unit (`ALU`):** Computes arithmetic (`ADD`, `SUB`), logical (`AND`, `OR`, `XOR`), shift, and comparison (`SLT`) results from two $n$-bit inputs `SrcA` and `SrcB` under a $3$- or $4$-bit `ALUControl` bus, outputting `ALUResult` and condition flags (`Zero`, `Negative`, `Overflow`, `Carry`).
* **Dedicated Adders:** Simple ripple/CLA adders dedicated to computing `PCPlus4 = PC + 4` and `PCTarget = PC + ImmExt` without contending for the main ALU.
* **Immediate Extender (`ImmExt`):** Extracts scrambled immediate bits from the instruction word and sign- or zero-extends them to full datapath width (`32` bits) under `ImmSrc` control.
* **Multiplexers (`MUX`):** Route alternate data sources (e.g., `RegWrite` source, `ALUSrcB`, `PCSrc`) onto shared datapath buses.

### 15.1.3 Clocking methodology

Standard RISC microarchitectures follow an **edge-triggered synchronous clocking methodology**:
* At the rising edge of `CLK`, state elements (`PC`, `RF`, `DMEM`, pipeline registers) launch their stored values.
* Signals propagate through combinational clouds (`IMEM -> RF -> MUX -> ALU -> DMEM -> MUX`) during the clock period $T_{\text{clk}}$.
* All signals settle at the inputs of destination state elements at least $t_{su}$ before the next rising edge of `CLK`, ensuring race-free state updates in a single clock cycle.

---


![Figure 15.6](./assets/Figure-15.6.png)
> *Figure 15.6: Core single-cycle CPU building blocks: Program Counter (PC), Instruction Memory, Register File, Sign Extender, ALU, and Data Memory.*

## 15.2 Single-Cycle Processor

A **single-cycle processor** executes **every instruction from fetch to register write-back in exactly one clock cycle** ($\text{CPI} = 1.0$). Because no hardware resource can be used more than once per instruction, instruction memory, data memory, and ALU/PC adders must all be separate physical blocks.

![Figure 15.1](./assets/Figure-15.1.png)
> *Figure 15.1: Complete Single-Cycle RISC processor datapath and control unit (RV32I / MIPS style) showing Instruction Memory, Register File, Immediate Extender, ALU, Data Memory, PC update multiplexers, and Main/ALU Control Decoders.*

### 15.2.1 Fetch

At the start of every cycle, the `PC` supplies the instruction address to `IMEM`, which outputs the 32-bit `Instr` word combinationally. Simultaneously, a dedicated adder computes `PCPlus4 = PC + 4` for sequential execution.

### 15.2.2 Datapaths per instruction type

Uniting the datapaths of the four core instruction classes via multiplexers yields the complete single-cycle datapath:

1. **R-Type Arithmetic/Logic (`add`, `sub`, `and`, `or`, `slt`):**
   * Reads `rs1` and `rs2` from `RF` (`RD1`, `RD2`).
   * `ALUSrc = 0` routes `RD2` to `SrcB`.
   * ALU computes `ALUResult`; `ResultSrc = 00` routes `ALUResult` back to `RF[rd]` (`RegWrite = 1`).
2. **I-Type Immediate & Load (`addi`, `lw`):**
   * `ALUSrc = 1` routes sign-extended immediate `ImmExt` to `SrcB`; ALU computes `SrcA + ImmExt`.
   * For `addi`: `ResultSrc = 00` writes `ALUResult` to `RF[rd]`.
   * For `lw`: `ALUResult` addresses `DMEM`, `ResultSrc = 01` routes `ReadData` to `RF[rd]` (`RegWrite = 1`).
3. **S-Type Store (`sw`):**
   * `ALUSrc = 1` computes effective memory address `RD1 + ImmExt`; `RD2` connects directly to `DMEM.WD`; `MemWrite = 1`, `RegWrite = 0`.
4. **B-Type Conditional Branch (`beq`) & J-Type Jump (`jal`):**
   * For `beq`: `ALUSrc = 0` subtracts `RD1 - RD2`; if `Zero == 1`, `PCSrc = 1` selects `PCTarget = PC + ImmExt` as the next `PC`.
   * For `jal`: `PCSrc = 1` jumps to `PC + ImmExt` while `ResultSrc = 10` saves `PCPlus4` into `RF[rd]` (`RegWrite = 1`).

### 15.2.3 Control signals

| Control Signal | Width | `0` Action | `1` (or Multi-Bit) Action |
| :--- | :---: | :--- | :--- |
| **`RegWrite`** | $1$ | Do not write Register File | Write `Result` into `RF[rd]` on rising clock edge |
| **`ImmSrc`** | $2$ / $3$ | Select I-type immediate format | Select S-type, B-type, U-type, or J-type immediate extraction |
| **`ALUSrc`** | $1$ | `SrcB = RD2` (register operand) | `SrcB = ImmExt` (sign-extended immediate) |
| **`MemWrite`** | $1$ | Read-only memory cycle | Write `RD2` into `DMEM[ALUResult]` on rising clock edge |
| **`ResultSrc`** | $2$ | `00`: `ALUResult` | `01`: `DMEM ReadData`; `10`: `PCPlus4` |
| **`Branch` / `Jump`** | $1$ each | Sequential `PCPlus4` | `PCSrc = (Branch & Zero) | Jump` selects `PCTarget` |
| **`ALUControl`** | $3$ / $4$ | `000`: ADD, `001`: SUB | `010`: AND, `011`: OR, `101`: SLT, etc. |

### 15.2.4 Main decoder truth table

| Instruction | `Opcode` | `RegWrite` | `ImmSrc` | `ALUSrc` | `MemWrite` | `ResultSrc` | `Branch` | `ALUOp` | `Jump` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`lw`** | `0000011` | $1$ | `00` | $1$ | $0$ | `01` | $0$ | `00` | $0$ |
| **`sw`** | `0100011` | $0$ | `01` | $1$ | $1$ | `XX` | $0$ | `00` | $0$ |
| **R-type** | `0110011` | $1$ | `XX` | $0$ | $0$ | `00` | $0$ | `10` | $0$ |
| **`beq`** | `1100011` | $0$ | `10` | $0$ | $0$ | `XX` | $1$ | `01` | $0$ |
| **I-type ALU** | `0010011` | $1$ | `00` | $1$ | $0$ | `00` | $0$ | `10` | $0$ |
| **`jal`** | `1101111` | $1$ | `11` | `X` | $0$ | `10` | $0$ | `XX` | $1$ |

### 15.2.5 ALU decoder

| `ALUOp` | `funct3` | `{op[5], funct7[5]}` | `ALUControl` | Operation |
| :---: | :---: | :---: | :---: | :--- |
| `00` | `XXX` | `XX` | `000` | `ADD` (address calculation for `lw`/`sw`) |
| `01` | `XXX` | `XX` | `001` | `SUB` (comparison for `beq`) |
| `10` | `000` | `00`, `01`, `10` | `000` | `ADD` (`add` / `addi`) |
| `10` | `000` | `11` | `001` | `SUB` (`sub`) |
| `10` | `010` | `XX` | `101` | `SLT` (`slt` / `slti`) |
| `10` | `110` | `XX` | `011` | `OR` (`or` / `ori`) |
| `10` | `111` | `XX` | `010` | `AND` (`and` / `andi`) |

### 15.2.6 Critical path

The clock period $T_{\text{clk}}$ of a single-cycle processor is dictated by the **slowest instruction in the ISA**—invariably the **Load Word (`lw`)** instruction, which traverses every major functional block in series:

$$
T_{\text{clk, single}} = t_{pcq,\text{PC}} + t_{\text{IMEM}} + t_{\text{RF, read}} + t_{\text{MUX}} + t_{\text{ALU}} + t_{\text{DMEM, read}} + t_{\text{MUX}} + t_{\text{RF, setup}}
$$

### 15.2.7 Limitations

1. **Worst-Case Clock Period:** Fast instructions (like `add` or `beq`, which do not touch `DMEM`) are forced to wait for the slow `lw` critical path, wasting clock cycle slack.
2. **Hardware Duplication:** Requires separate Instruction and Data memories plus three separate adders (`PC+4`, `PCTarget`, and main `ALU`), increasing silicon area and cost.

---

## 15.3 Multi-Cycle Processor

### 15.3.1 Idea

A **multi-cycle processor** breaks instruction execution into a sequence of short, elementary steps (typically $3$ to $5$ steps per instruction), where **each step takes one short clock cycle**:
* Simple instructions (`beq`, `j`) finish in **$3$ cycles**, ALU/store instructions finish in **$4$ cycles**, and load instructions finish in **$5$ cycles**.
* Because the clock period $T_{\text{clk}}$ is bounded only by the **single slowest stage** (e.g., one memory access or one ALU operation) rather than the sum of all stages, $f_{\text{clk}}$ increases dramatically.

### 15.3.2 Shared resources

By inserting non-architectural **internal state registers** between steps—**Instruction Register (`IR`)**, **Memory Data Register (`MDR`)**, operand registers **`A` and `B`**, and **`ALUOut`**—a single **Unified Memory** (holding both instructions and data) and a **Single ALU** (computing `PC+4`, effective addresses, branch targets, and R-type operations in different cycles) are reused across multiple cycles of the same instruction.

![Figure 15.2](./assets/Figure-15.2.png)
> *Figure 15.2: Multi-Cycle processor datapath showing a single Unified Memory, a single shared ALU, intermediate state registers (`IR`, `MDR`, `A`, `B`, `ALUOut`), and a multi-state Control Unit FSM.*

### 15.3.3 Control FSM

Instead of a purely combinational decoder, the Multi-Cycle Control Unit is a **Moore Finite State Machine** whose outputs depend on the current execution step (`Fetch`, `Decode`, `MemAdr`, `MemRead`, `MemWB`, `MemWrite`, `ExecuteR`, `ALUWB`, `Branch`, `Jump`):

```mermaid
stateDiagram-v2
    [*] --> Fetch
    Fetch --> Decode
    Decode --> MemAdr : lw or sw
    Decode --> ExecuteR : R-type
    Decode --> Branch : beq
    Decode --> Jump : jal
    MemAdr --> MemRead : lw
    MemAdr --> MemWrite : sw
    MemRead --> MemWB
    MemWB --> Fetch
    MemWrite --> Fetch
    ExecuteR --> ALUWB
    ALUWB --> Fetch
    Branch --> Fetch
    Jump --> Fetch
```

### 15.3.4 CPI analysis

In a multi-cycle CPU, the **Average Cycles Per Instruction ($\text{CPI}_{\text{avg}}$)** is the weighted sum of instruction cycle counts $C_i$ multiplied by their dynamic instruction mix frequencies $f_i$:

$$
\text{CPI}_{\text{avg}} = \sum_{i} f_i \cdot C_i
$$

For example, with a typical mix of $25\%$ loads ($5$ cycles), $10\%$ stores ($4$ cycles), $45\%$ R/I-ALU ($4$ cycles), $15\%$ branches ($3$ cycles), and $5\%$ jumps ($3$ cycles):

$$
\text{CPI}_{\text{avg}} = 0.25(5) + 0.10(4) + 0.45(4) + 0.15(3) + 0.05(3) = 4.05 \text{ cycles/instruction}
$$

---

## 15.4 Microprogrammed Control

### 15.4.1 Concept

For Complex Instruction Set Computers (CISC) with hundreds of variable-length instructions and complex addressing modes, designing a hardwired control FSM becomes error-prone. **Microprogrammed Control** (invented by Maurice Wilkes in 1951) implements the control unit as a small, fast internal processor inside the CPU:
* Each machine-language instruction invokes a **microprogram (firmware routine)** stored in a high-speed **Control Memory (Control Store ROM/SRAM)**.
* Each word in Control Memory is a **microinstruction** whose bit fields directly specify the datapath control signals (`RegWrite`, `ALUSrcA`, `ALUSrcB`, `ALUOp`, `MemWrite`, `PCWrite`) for one clock cycle, plus sequencing fields determining the next microinstruction address ($\mu\text{PC}$).

### 15.4.2 Microinstruction formats

| Format Style | Encoding Structure | Control Word Width | Speed & Flexibility |
| :--- | :--- | :--- | :--- |
| **Horizontal Microprogramming** | Every physical datapath control line has its own dedicated bit ($1$ bit per signal) | Very wide ($64\text{--}256+$ bits) | Maximum parallelism and speed (no decoding delay); large ROM size |
| **Vertical Microprogramming** | Mutually exclusive control signals are encoded into compact binary fields ($k$ bits encode $2^k$ actions) | Narrow ($16\text{--}48$ bits) | Compact Control Store area; requires field decoders (extra gate delay) |

### 15.4.3 Sequencing

A **Microprogram Sequencer** computes the next **Control Address Register (`CAR` / $\mu\text{PC}$)** every clock cycle from four possible sources selected by a `Seq` multiplexer:
1. **Increment (`CAR + 1`):** Advance sequentially to the next microinstruction in the current routine.
2. **Opcode Dispatch (Mapping ROM):** Jump to the entry address corresponding to the newly fetched machine `Opcode` (after the common Fetch/Decode microinstructions).
3. **Conditional Branch:** Jump to a specified target micro-address if a datapath status flag (`Zero`, `Negative`, `Interrupt`) is asserted.
4. **Subroutine Return (`SBR`):** Return from a shared micro-subroutine (e.g., common effective-address calculation).

### 15.4.4 Nanoprogramming and writable control store

* **Nanoprogramming (Two-Level Control Store):** Used when many wide horizontal microinstructions repeat identical control combinations. A narrow **Micro-ROM** stores pointers into a wide **Nano-ROM** holding only the unique horizontal control words, drastically cutting total ROM bits (used in the Motorola 68000).
* **Writable Control Store (WCS):** Replaces mask ROM with fast SRAM so microcode patches can be loaded at boot time by the OS/BIOS to fix CPU hardware errata or add custom instructions (still standard in modern x86 CPUs).

### 15.4.5 Hardwired vs. microprogrammed

| Attribute | Hardwired Control | Microprogrammed Control |
| :--- | :--- | :--- |
| **Implementation** | Combinational gates / PLA / state flip-flops | Control Store ROM/SRAM + Sequencer |
| **Operating Speed** | Very fast (single-cycle combinational decode) | Slower (Control Store memory read latency) |
| **Design & Verification Cost** | Complex for large CISC instruction sets | Structured, tabular, easy to modify/patch |
| **Primary Domain** | Modern RISC cores (RISC-V, ARM, MIPS) | Legacy CISC mainframes & complex x86 microcode engines |

---


![Figure 15.5](./assets/Figure-15.5.png)
> *Figure 15.5: Microprogrammed control unit block diagram with control address register (CAR), control store ROM, and microinstruction sequencer.*

## 15.5 Pipelined Processor

**Pipelining** combines the high clock frequency of a multi-cycle processor with the $\text{CPI} \approx 1$ throughput of a single-cycle processor by overlapping the execution of **multiple consecutive instructions simultaneously** across separate hardware stages.

### 15.5.1 Five stages

The canonical 5-stage RISC pipeline partitions execution into five balanced stages separated by four inter-stage **pipeline registers** (`IF/ID`, `ID/EX`, `EX/MEM`, `MEM/WB`):

![Figure 15.3](./assets/Figure-15.3.png)
> *Figure 15.3: Five-stage pipelined RISC processor (`IF`, `ID`, `EX`, `MEM`, `WB`) showing inter-stage pipeline registers (`IF/ID`, `ID/EX`, `EX/MEM`, `MEM/WB`), data forwarding paths (`ForwardA`, `ForwardB`), and the Hazard Detection Unit.*

1. **IF (Instruction Fetch):** Read instruction from `IMEM[PC]` and compute `PC + 4`.
2. **ID (Instruction Decode & Register Read):** Decode instruction opcode, read source operands `RD1` and `RD2` from `RF`, and sign-extend the immediate `ImmExt`.
3. **EX (Execute / Address Calculation):** Perform ALU operation (`SrcA op SrcB`) or compute effective memory address (`Base + Offset`) and branch target (`PC + ImmExt`).
4. **MEM (Memory Access):** Read from or write to `DMEM` (for `lw`/`sw`); non-memory instructions pass `ALUResult` straight through.
5. **WB (Write-Back):** Write the final result (`ALUResult`, `ReadData`, or `PCPlus4`) back into destination register `RF[rd]`.

### 15.5.2 Ideal speedup

For a single-cycle processor with critical path $T_{\text{single}}$ partitioned into $k$ perfectly balanced pipeline stages (ignoring register setup/clock-to-Q overhead):

$$
T_{\text{clk, pipe}} = \frac{T_{\text{single}}}{k}, \qquad \text{Ideal Speedup} = \frac{T_{\text{single}}}{T_{\text{clk, pipe}}} = k
$$

For $N$ instructions executed on a $k$-stage pipeline without stalls, total execution time is $(k + N - 1)$ cycles, approaching an ideal throughput of **$1$ instruction completed per clock cycle** ($\text{CPI}_{\text{ideal}} = 1.0$) as $N \to \infty$.

### 15.5.3 Structural hazards

A **structural hazard** occurs when two instructions in different pipeline stages attempt to use the **exact same hardware resource** during the same clock cycle:
* **Memory Conflict:** Prevented by separating `IMEM` (Harvard L1 I-Cache) and `DMEM` (Harvard L1 D-Cache) so `IF` and `MEM` operate concurrently without stalling.
* **Register File Conflict:** Prevented by writing `WB` on the **first half** (or rising edge) of the clock cycle and reading `ID` on the **second half** (or falling edge) of the same cycle.

### 15.5.4 Data hazards and forwarding

A **data hazard** (specifically **Read-After-Write, RAW**) occurs when an instruction depends on the result of a preceding instruction still in the pipeline that has not yet completed `WB`:

```text
add x1, x2, x3    # Writes x1 in Stage 5 (WB)
sub x4, x1, x5    # Needs new x1 in Stage 3 (EX) -> RAW Hazard!
```

1. **Data Forwarding (Bypassing):** Rather than waiting for `add` to finish `WB`, dedicated **forwarding multiplexers** (`ForwardA`, `ForwardB`) route `ALUResult` directly from the `EX/MEM` or `MEM/WB` pipeline registers back into the ALU inputs at the start of `EX` whenever `EX/MEM.RegWrite && (EX/MEM.rd != 0) && (EX/MEM.rd == ID/EX.rs1)` (with `EX/MEM` taking priority over `MEM/WB` for the most recent value).
2. **Load-Use Stall (Bubble Insertion):** When a `lw` instruction is immediately followed by an instruction reading the loaded register, the data is not available until the **end** of `lw`'s `MEM` stage—too late to forward to the dependent instruction's `EX` stage in the same cycle. A **Hazard Detection Unit** stalls `IF` and `ID` for **1 clock cycle** (holding `PC` and `IF/ID` unchanged and flushing `ID/EX` control bits to `0` to inject a `NOP` **bubble**), after which `MEM/WB` forwards the loaded word cleanly.

### 15.5.5 Control hazards and branch delay

A **control hazard (branch hazard)** arises because the next `PC` after a conditional branch (`beq`) is unknown during `IF` while the branch condition is still being evaluated in `ID` or `EX`:

1. **Pipeline Flush (Predict-Not-Taken):** Fetch `PC + 4` speculatively; if the branch is taken, assert `Flush` to clear the speculatively fetched instruction(s) in `IF/ID` (and `ID/EX`) into `NOP`s—incurring a $1$- to $2$-cycle **branch penalty**.
2. **Early Branch Resolution:** Move the branch comparator (`RD1 == RD2`) and target adder into the `ID` stage to cut the branch penalty from $2$ cycles down to $1$ cycle.
3. **Delayed Branch (Historical MIPS/SPARC):** Always execute the single instruction immediately following a branch (**branch delay slot**) regardless of branch outcome; compilers fill this slot with an independent useful instruction.
4. **Dynamic Branch Prediction (Chapter 17):** Use a **Branch Target Buffer (BTB)** and saturating 2-bit direction predictors in `IF` to predict both direction and target address with $> 95\%$ accuracy.

### 15.5.6 Exceptions

An **exception** (arithmetic overflow, illegal instruction, page fault) or **interrupt** must preserve **precise exception semantics**: all instructions *before* the faulting instruction must complete normally, and the faulting instruction plus all subsequent speculative instructions in earlier pipeline stages must be cleanly **flushed** without modifying architectural state (`RF` or `DMEM`). Hardware saves the faulting `PC` into an **Exception Program Counter (`EPC` / `mepc`)**, records the reason in a **`Cause` (`mcause`)** register, and redirects `PC` to the OS trap handler vector.

### 15.5.7 Pipeline performance

Accounting for pipeline stalls from load-use hazards and branch mispredictions:

$$
\text{CPI}_{\text{pipe}} = 1.0 + \text{Stall Cycles per Instruction}
$$

### 15.5.8 Pipeline diagrams

Pipeline execution is visualized using **Multi-Cycle Pipeline Diagrams** (clock cycles along the horizontal axis, instructions listed vertically showing `IF | ID | EX | MEM | WB` progression, stalls as `---` or `NOP` bubbles, and forwarding arrows from `EX/MEM` or `MEM/WB` to `EX`).

![Figure 15.4](./assets/Figure-15.4.png)
> *Figure 15.4: Multi-cycle pipeline execution diagram illustrating an EX-to-EX data forwarding path (`add -> sub`) alongside a 1-cycle load-use pipeline stall bubble (`lw -> and`) followed by MEM-to-EX forwarding.*

---


![Figure 15.8](./assets/Figure-15.8.png)
> *Figure 15.8: Classic 5-stage RISC pipeline (`IF -> ID -> EX -> MEM -> WB`) showing pipeline registers, ALU-to-ALU forwarding paths, and load-use hazard stall unit.*

## 15.6 Performance Analysis

### 15.6.1 Iron law

The **Iron Law of Processor Performance** decomposes total program execution time $T_{\text{exec}}$ into three orthogonal factors governed by different layers of system design:

$$
T_{\text{exec}} = \frac{\text{Instructions}}{\text{Program}} \times \frac{\text{Clock Cycles}}{\text{Instruction}} \times \frac{\text{Seconds}}{\text{Clock Cycle}} = \text{IC} \times \text{CPI} \times T_{\text{clk}} = \frac{\text{IC} \times \text{CPI}}{f_{\text{clk}}}
$$

* **Instruction Count (`IC`):** Determined by source algorithm, compiler optimization, and ISA richness.
* **Cycles Per Instruction (`CPI`):** Determined by ISA, microarchitecture (pipelining, cache miss rates, branch prediction), and compiler scheduling.
* **Clock Period ($T_{\text{clk}} = 1/f_{\text{clk}}$):** Determined by logic depth per pipeline stage, circuit design, and semiconductor process technology.

*(Evaluating a processor based on $f_{\text{clk}}$ alone—the "megahertz myth"—is invalid because a deeper pipeline can increase $f_{\text{clk}}$ while simultaneously degrading $\text{CPI}$ through higher branch/load stall penalties.)*

### 15.6.2 Amdahl's law

**Amdahl's Law** bounds the maximum overall system speedup achievable when enhancing only a fraction $f_{\text{enh}} \in [0, 1]$ of total execution time by a speedup factor $S_{\text{enh}}$:

$$
S_{\text{overall}} = \frac{T_{\text{old}}}{T_{\text{new}}} = \frac{1}{(1 - f_{\text{enh}}) + \frac{f_{\text{enh}}}{S_{\text{enh}}}}
$$

As $S_{\text{enh}} \to \infty$, overall speedup asymptotically saturates at $\frac{1}{1 - f_{\text{enh}}}$, proving that overall performance is ultimately limited by the unaccelerated sequential portion (**Make the Common Case Fast**).

### 15.6.3 Benchmarks

Because synthetic peak MIPS or FLOPS ratings do not reflect real workloads, processor architects measure sustained performance using standardized **benchmark suites** (such as **SPEC CPU** for integer/floating-point compute, **CoreMark / Dhrystone** for embedded microcontrollers, and **MLPerf** for AI accelerators) and aggregate scores across multiple programs using the **geometric mean** so results remain invariant to reference machine normalization.

### 15.6.4 Dynamic power and energy

When high-frequency CMOS scaling hit thermal limits ($\sim 100\text{ W/cm}^2$), **energy efficiency** replaced raw frequency as the primary design constraint:

$$
P_{\text{dyn}} = \alpha \, C \, V_{DD}^2 \, f_{\text{clk}}, \qquad E_{\text{task}} = P_{\text{avg}} \cdot T_{\text{exec}}
$$

**Dynamic Voltage and Frequency Scaling (DVFS)** exploits the cubic relationship between power and frequency ($f_{\text{clk}} \propto V_{DD} \implies P_{\text{dyn}} \propto V_{DD}^3$) to throttle voltage and clock rate dynamically during light workloads, saving massive battery and data-center energy.

---

## 15.7 Exceptions and Control Extensions

### 15.7.1 Exception handling in single-cycle/multi-cycle designs

Adding exception support to a multi-cycle or single-cycle datapath requires:
1. Two new Control/Status Registers: **`EPC`** (capturing `PC - 4` in multi-cycle or `PC` in single-cycle) and **`Cause`** (encoding exception cause, e.g., `0` for undefined instruction, `1` for arithmetic overflow).
2. Expanding the `PC` source multiplexer with a fixed exception vector address (`0x8000_0180` in MIPS, or `mtvec` CSR in RISC-V).
3. Adding `EPCWrite`, `CauseWrite`, and `IntCause` control outputs to the Control FSM to save state and vector to the handler when `Overflow` or `UndefinedOpcode` asserts.

### 15.7.2 Microprogram examples for a basic computer

In a microprogrammed implementation of a basic accumulator computer (Section 13.4), each machine instruction maps to a short symbolic micro-routine:

```text
# Fetch Routine (Address 64)
FETCH:  AR <- PC                        , U_JMP NEXT
        IR <- M[AR], PC <- PC + 1       , U_JMP NEXT
        AR <- IR(11:0)                  , U_MAP_OPCODE

# ADD Routine (Address 0)
ADD:    NOP                             , U_CALL_INDR  # Dereference M[AR] if I=1
        DR <- M[AR]                     , U_JMP NEXT
        AC <- AC + DR, E <- Cout        , U_JMP FETCH

# BRANCH UNCONDITIONAL Routine (Address 16)
BUN:    NOP                             , U_CALL_INDR
        PC <- AR                        , U_JMP FETCH
```

### 15.7.3 Control memory design

A complete microprogrammed control unit comprises four hardware blocks:
1. **Control Memory (`ROM` / `WCS`):** $2^k \times w$-bit memory storing the microprograms.
2. **Control Address Register (`CAR`):** Holds the current microinstruction address feeding Control Memory.
3. **Next-Address Generator (Sequencer):** Combinational MUX and incrementer (`CAR + 1`) selecting the next address from `CAR + 1`, `MAP(Opcode)`, `BranchAddr`, or `SubroutineReturnReg (SBR)` based on the microinstruction's branch condition field (`CD`) and branching mode (`BR`).
4. **Control Data Register (`CDR` / Pipeline Register):** Latches the fetched microinstruction word to stabilize control lines during the next clock cycle.

---

![Figure 15.7](./assets/Figure-15.7.png)
> *Figure 15.7: Exception and interrupt handling hardware showing `EPC` save, `Cause` register encoding, and PC redirection to the trap vector.*


[[INDEX|← Syllabus]] | [[14-Instruction-Set-Architecture|← Previous]] | [[16-Integrating-Memory-Peripherals-And-Software|Next →]] | [[CHEATSHEET|Cheat Sheet]]
