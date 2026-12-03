---
subject: "Digital Electronics"
topic: 12
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[11-Programmable-Logic-Devices|← Previous]] | [[13-Register-Transfer-Level-Design|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 12. Hardware Description Languages

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Hardware Description Languages))
    HDL Foundations
      Hardware Concurrency
      Simulation vs Synthesis
      Abstraction Levels
    Verilog and SystemVerilog
      Modules and Ports
      Data Types logic wire reg
      Combinational and Sequential Blocks
      Blocking vs Non-Blocking Assignments
      Control and Structural Constructs
      FSM Coding and Latch Prevention
      Memories in HDL
    VHDL Brief Overview
      Entity and Architecture
      Strong Typing and std_logic
      Processes and Generics
    Modeling Patterns
      Combinational Circuits
      Sequential Circuits
      Memory Arrays
      Finite State Machines
      SystemVerilog Interfaces
    Verification Basics
      Testbench Anatomy
      Self-Checking and Stimulus Tasks
      Waveform Debugging
      SystemVerilog Assertions SVA
      Coverage and Constrained Random
    Advanced HDL Features
      Enum Struct and Packed Arrays
      Packages and Interfaces
      Tri-State and Bidirectional Ports
      Delays and Delta Cycles
      File I O and Synthesis Rules
```

## 12.1 HDL Foundations

A **Hardware Description Language (HDL)**—such as **SystemVerilog** (IEEE 1800), **Verilog** (IEEE 1364), or **VHDL** (IEEE 1076)—is a formal textual language used to model, simulate, verify, and synthesize digital electronic hardware. Unlike software programming languages (C, Python, Java) that specify sequential instructions executed one at a time on a CPU, an HDL describes physical spatial circuits composed of concurrently operating gates, wires, registers, and memories.

### 12.1.1 Hardware is concurrent

In physical hardware, every logic gate and every flip-flop operates **simultaneously (in parallel)** at every instant in time whenever power is applied:

* Multiple `assign` statements, `always_comb` blocks, `always_ff` blocks, and module instantiations inside an HDL module execute **concurrently**, regardless of the lexical order in which they are written in the source file.
* Sequential step-by-step execution occurs *only* inside procedural blocks (`begin ... end`) to describe priority or state transitions, and even those procedural statements compile into spatial combinational priority encoders and registers during synthesis.

### 12.1.2 Simulation vs. synthesis

An HDL serves two distinct toolflows that interpret the language differently:

1. **Event-Driven Simulation:** Executes the entire HDL language—including behavioral testbenches, `#10` time delays, `$display` print statements, file I/O, and assertions—by scheduling signal value transitions on a discrete-event time wheel.
2. **Logic Synthesis:** Translates **only the synthesizable subset** of the HDL into an equivalent gate-level netlist of flip-flops, multiplexers, adders, LUTs, and RAM macros. Non-synthesizable constructs (such as `#delay`, `initial` blocks for ASIC logic, division by arbitrary non-power-of-two variables, or `while` loops with non-constant bounds) are either ignored or rejected with synthesis errors.

### 12.1.3 Abstraction levels

Digital designs can be modeled in HDL across four descending levels of abstraction:

| Abstraction Level | Description Style | Primary Constructs | Typical Usage |
| :--- | :--- | :--- | :--- |
| **Behavioral / Algorithmic** | High-level functional behavior without specifying gate topology | `always_comb`, `always_ff`, `if/else`, `case`, `+`, `*` | Standard RTL design and verification models |
| **Register-Transfer Level (RTL)** | Explicit cycle-by-cycle data transfers between registers and combinational clouds | Clocked `always_ff` registers + combinational datapath logic | Industry standard for ASIC/FPGA synthesis sign-off |
| **Dataflow** | Continuous Boolean equations and conditional operators | `assign`, bitwise `& | ^ ~`, ternary `? :` | Glue logic, arithmetic expressions, combinational blocks |
| **Gate / Structural** | Explicit interconnection of primitive gates and sub-modules | `and`, `or`, `nand`, `bufif1`, module instantiations | Post-synthesis netlists, custom standard-cell wrappers |

![Figure 12.1](./assets/Figure-12.1.png)
> *Figure 12.1: Dual HDL design and verification workflow showing the Synthesizable RTL Design Under Test (DUT) mapped to gate-level hardware alongside the non-synthesizable Testbench environment driving stimulus and checking assertions.*

---

## 12.2 Verilog / SystemVerilog

**SystemVerilog** is a strict superset of Verilog-2005 that modernizes digital design and verification with stronger type checking, explicit hardware intent keywords (`always_comb`, `always_ff`, `logic`), and object-oriented verification constructs.

### 12.2.1 Modules and ports

The fundamental building block in Verilog/SystemVerilog is the **`module`**, which encapsulates an external pin interface (**ports**) and internal implementation:

```systemverilog
module alu_slice #(
    parameter int WIDTH = 32
) (
    input  logic [WIDTH-1:0] a,
    input  logic [WIDTH-1:0] b,
    input  logic [2:0]       alu_ctrl,
    output logic [WIDTH-1:0] result,
    output logic             zero
);
    // Internal declarations and concurrent hardware blocks
endmodule
```

* **ANSI-Style Port Declarations:** Declare port direction (`input`, `output`, `inout`), data type (`logic`, `wire`), and packed bit-width (`[WIDTH-1:0]`) directly inside the module header.
* **Parameterized Modules:** `parameter` constants allow generic, reusable RTL blocks whose bit widths or buffer depths are overridden at instantiation time (`alu_slice #(.WIDTH(64)) u_alu (.*);`).

### 12.2.2 Data types

Legacy Verilog forced designers to distinguish between **`wire`** (nets driven continuously by gates or `assign` statements) and **`reg`** (variables assigned inside `always` procedural blocks—which often misled beginners into thinking every `reg` synthesized into a flip-flop).

SystemVerilog resolves this confusion with the unified **`logic`** 4-state data type (`0`, `1`, `X` unknown, `Z` high-impedance):

* **`logic`:** Can be driven by *either* a continuous `assign` statement, a single module output port, *or* inside a procedural `always` block—eliminating `wire` vs. `reg` errors while catching accidental multi-driver shorts at compile time.
* **`wire`:** Still required whenever a signal has **multiple concurrent drivers** (such as a bidirectional tri-state data bus).
* **2-State Types (`bit`, `int`, `byte`):** Store only `0` and `1` (defaulting to `0` at time $0$); used in testbenches for faster simulation, but avoided in RTL because they hide `X`-propagation bugs.

### 12.2.3 Combinational description

SystemVerilog provides **`always_comb`** to model combinational logic safely:

```systemverilog
always_comb begin
    y = a & b;
end
```

Compared to legacy `always @(*)`, `always_comb`:
1. Automatically infers the complete sensitivity list (including signals read inside called functions).
2. Automatically executes once at time $0$ after initial blocks so combinational outputs settle immediately.
3. Enforces a compile/synthesis check that no other process drives the same variables and warns if an unintended latch is inferred.

### 12.2.4 Sequential description

SystemVerilog provides **`always_ff`** to explicitly declare edge-triggered flip-flops:

```systemverilog
always_ff @(posedge clk or negedge rst_n) begin
    if (!rst_n)
        q <= '0;          // Asynchronous active-low reset
    else if (en)
        q <= d;           // Synchronous clock-enabled capture
end
```

`always_ff` restricts the sensitivity list strictly to edge events (`posedge` / `negedge`) and instructs EDA tools to error out if the block fails to infer flip-flops.

### 12.2.5 Blocking vs. non-blocking

Verilog/SystemVerilog provides two procedural assignment operators whose misuse is the #1 source of simulation-vs-synthesis mismatches:

1. **Blocking Assignment (`=`):** Evaluates the right-hand side and updates the left-hand side **immediately** before advancing to the next line in the `begin ... end` block (identical to software assignment).
2. **Non-Blocking Assignment (`<=`):** Evaluates the right-hand sides of **all** `<=` statements at the active clock edge first, and schedules all left-hand side updates **simultaneously** at the end of the active simulation time step (the NBA region).

```mermaid
flowchart LR
    A["Procedural Assignment"] --> B{"Hardware Type?"}
    B -- "Combinational always_comb" --> C["Use Blocking ="]
    B -- "Sequential always_ff" --> D["Use Non-Blocking <="]
    C --> E["Immediate Evaluation within Block"]
    D --> F["Simultaneous Clock-Edge Update No Race"]
```

**Golden Coding Rules (Cliff Cummings' Guidelines):**
* **Rule 1:** Inside `always_ff` (sequential flip-flops and shift registers), **always use non-blocking (`<=`) assignments**. Using `=` in a shift register (`q1 = d; q2 = q1;`) collapses the pipeline into a single flip-flop in simulation!
* **Rule 2:** Inside `always_comb` (combinational logic), **always use blocking (`=`) assignments**.
* **Rule 3:** **Never mix `=` and `<=`** on the same variable or within the same `always` block, and **never assign the same variable from more than one `always` block**.

### 12.2.6 Control structures

* **`if / else if / else`:** Synthesizes into a **priority-encoded multiplexer tree** where earlier branches have higher priority (and shorter combinational delay) than later branches.
* **`case` / `casez` / `casex`:** Synthesizes into a **parallel multiplexer** when case items are mutually exclusive.
  * `casez` treats `?` (and `z`) in case labels as **don't-care** bits—ideal for decoding priority encoders or instruction opcodes cleanly.
  * `unique case` / `priority case` (SystemVerilog): Replaces dangerous legacy `// synopsys full_case parallel_case` pragmas with simulator-checked synthesis attributes that assert mutual exclusivity and completeness at runtime.

### 12.2.7 Structural constructs

Large designs connect smaller modules hierarchically via **named port instantiation** (preferred over positional mapping) and **`generate` loops**:

```systemverilog
// Array of 8 full adders instantiated via generate-for
genvar i;
generate
    for (i = 0; i < 8; i++) begin : gen_fa
        full_adder u_fa (
            .a    (a[i]),
            .b    (b[i]),
            .cin  (carry[i]),
            .sum  (sum[i]),
            .cout (carry[i+1])
        );
    end
endgenerate
```

### 12.2.8 Functions and tasks

* **`function`:** Must execute in **zero simulation time** (cannot contain `#` delays or `@(posedge clk)` event controls), takes one or more inputs, and returns a single value. Synthesizable functions are used to encapsulate pure combinational calculations (such as `clog2` bit-width math or parity trees).
* **`task`:** May consume simulation time (`#`, `@`, `wait`), can have multiple `input`, `output`, and `inout` arguments, and is used primarily in **testbenches** to encapsulate bus read/write transactions.

### 12.2.9 FSM coding styles

Finite State Machines are coded using either a **Two-Process (Two-Always)** style or a **Three-Process** style:

```systemverilog
typedef enum logic [1:0] {IDLE, START, RUN, DONE} state_t;
state_t state, next_state;

// 1. Sequential State Register
always_ff @(posedge clk or negedge rst_n) begin
    if (!rst_n) state <= IDLE;
    else        state <= next_state;
end

// 2. Combinational Next-State and Output Logic
always_comb begin
    next_state = state;   // Default: stay in current state
    done_flag  = 1'b0;    // Default output prevents latches
    case (state)
        IDLE:  if (go)   next_state = START;
        START:           next_state = RUN;
        RUN:   if (last) next_state = DONE;
        DONE:  begin
            done_flag  = 1'b1;
            next_state = IDLE;
        end
        default: next_state = IDLE; // Safe FSM recovery
    endcase
end
```

### 12.2.10 Avoiding unintended latches

In an `always_comb` block, if a variable is assigned on **some** execution paths (`if (en) y = d;`) but **not assigned** when `en == 0`, the synthesis tool must insert a **transparent level-sensitive D latch** to remember `y`'s previous value—causing timing-closure and scan-test failures.

**Two Universal Rules to Prevent Unintended Latches:**
1. Assign a **default value** to every combinational output at the very top of `always_comb` before any `if` or `case` statement.
2. Ensure every `if` has a matching `else` and every `case` includes a `default:` branch.

### 12.2.11 Memories in HDL

RAM and ROM blocks are modeled as unpacked two-dimensional arrays (`logic [DATA_W-1:0] mem [0:DEPTH-1]`). Describing a synchronous read (`q <= mem[raddr];` inside `always_ff @(posedge clk)`) allows FPGA and ASIC synthesis tools to infer dedicated **Block RAM (BRAM)** or compiled SRAM macros rather than flip-flops.

---

## 12.3 VHDL (Brief)

**VHDL** (VHSIC Hardware Description Language) is a strongly typed, Ada-inspired HDL widely used in aerospace, defense, and European industrial FPGA/ASIC flows.

### 12.3.1 Entity/architecture

VHDL strictly separates a module's external interface (**`entity`**) from its internal implementation (**`architecture`**), allowing multiple architectures (behavioral, structural, gate-level) to be bound to a single entity:

```vhdl
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.NUMERIC_STD.ALL;

entity counter is
    generic (WIDTH : positive := 8);
    port (
        clk   : in  std_logic;
        rst_n : in  std_logic;
        count : out std_logic_vector(WIDTH-1 downto 0)
    );
end entity counter;

architecture rtl of counter is
    signal cnt_reg : unsigned(WIDTH-1 downto 0);
begin
    process(clk, rst_n)
    begin
        if rst_n = '0' then
            cnt_reg <= (others => '0');
        elsif rising_edge(clk) then
            cnt_reg <= cnt_reg + 1;
        end if;
    end process;
    count <= std_logic_vector(cnt_reg);
end architecture rtl;
```

### 12.3.2 Types

VHDL enforces strict compile-time type checking (never implicitly converting bit vectors to integers):
* **`std_logic` / `std_logic_vector`:** IEEE 1164 9-valued resolved logic type (`'U'`, `'X'`, `'0'`, `'1'`, `'Z'`, `'W'`, `'L'`, `'H'`, `'-'`).
* **`unsigned` / `signed` (from `IEEE.NUMERIC_STD`):** Numeric bit-vector types supporting standard `+`, `-`, `<`, and `resize` operations cleanly.

### 12.3.3 Processes

Concurrent hardware behavior inside an `architecture` uses concurrent signal assignments (`y <= a and b;`) and **`process`** blocks (equivalent to Verilog `always` blocks). Signal assignments (`<=`) inside a `process` are inherently non-blocking (scheduled at process suspension), whereas local **`variable`** assignments (`:=`) update immediately.

### 12.3.4 Generics and generate statements

* **`generic`:** Parameterizes entity widths, depths, and timing constants (equivalent to Verilog `parameter`).
* **`for ... generate` / `if ... generate`:** Instantiates regular arrays of components or conditional logic structures at elaboration time.

---

## 12.4 Modeling Examples

The five canonical RTL templates below form the building blocks of almost every synthesizable digital design.

### 12.4.1 Combinational

```systemverilog
// 4-to-1 Multiplexer with Active-Low Enable
module mux4to1 #(parameter int W = 8) (
    input  logic [W-1:0] d0, d1, d2, d3,
    input  logic [1:0]   sel,
    input  logic         en_n,
    output logic [W-1:0] y
);
    always_comb begin
        y = '0;
        if (!en_n) begin
            case (sel)
                2'b00: y = d0;
                2'b01: y = d1;
                2'b10: y = d2;
                2'b11: y = d3;
            endcase
        end
    end
endmodule
```

### 12.4.2 Sequential

```systemverilog
// Parameterized Universal Shift Register (Hold, Shift-Right, Shift-Left, Load)
module univ_shift_reg #(parameter int W = 8) (
    input  logic         clk, rst_n,
    input  logic [1:0]   mode,
    input  logic         sr_in, sl_in,
    input  logic [W-1:0] p_in,
    output logic [W-1:0] q
);
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            q <= '0;
        else begin
            case (mode)
                2'b00: q <= q;                       // Hold
                2'b01: q <= {sr_in, q[W-1:1]};       // Shift Right
                2'b10: q <= {q[W-2:0], sl_in};       // Shift Left
                2'b11: q <= p_in;                    // Parallel Load
            endcase
        end
    end
endmodule
```

### 12.4.3 Memories

```systemverilog
// Simple Dual-Port Synchronous RAM (1 Write Port, 1 Read Port)
module sync_dp_ram #(
    parameter int DATA_W = 32,
    parameter int ADDR_W = 10
) (
    input  logic              clk,
    input  logic              we,
    input  logic [ADDR_W-1:0] waddr, raddr,
    input  logic [DATA_W-1:0] wdata,
    output logic [DATA_W-1:0] rdata
);
    logic [DATA_W-1:0] mem [0:(1<<ADDR_W)-1];

    always_ff @(posedge clk) begin
        if (we)
            mem[waddr] <= wdata;
        rdata <= mem[raddr]; // Synchronous read infers Block RAM
    end
endmodule
```

### 12.4.4 FSMs

```systemverilog
// Overlapping '101' Moore Sequence Detector
module seq_det_101 (
    input  logic clk, rst_n, x,
    output logic z
);
    typedef enum logic [1:0] {S0, S1, S10, S101} statetype;
    statetype state, nextstate;

    always_ff @(posedge clk or negedge rst_n)
        if (!rst_n) state <= S0;
        else        state <= nextstate;

    always_comb begin
        nextstate = S0;
        case (state)
            S0:   nextstate = x ? S1  : S0;
            S1:   nextstate = x ? S1  : S10;
            S10:  nextstate = x ? S101: S0;
            S101: nextstate = x ? S1  : S10;
            default: nextstate = S0;
        endcase
    end

    assign z = (state == S101); // Pure Moore output
endmodule
```

### 12.4.5 Interfaces

SystemVerilog **`interface`** bundles related bus wires (`valid`, `ready`, `addr`, `data`) into a single reusable port object with directional views (**`modport`**) for master and slave modules:

```systemverilog
interface axi_stream_if #(parameter int W = 32) (input logic clk, rst_n);
    logic [W-1:0] tdata;
    logic         tvalid;
    logic         tready;

    modport master (output tdata, tvalid, input tready);
    modport slave  (input  tdata, tvalid, output tready);
endinterface
```

---


![Figure 12.3](./assets/Figure-12.3.png)
> *Figure 12.3: Comparison of HDL modeling styles (structural netlist, continuous-assign dataflow, and procedural behavioral) synthesizing to equivalent hardware.*

## 12.5 Verification Basics

Verification typically consumes $60\%\text{--}70\%$ of total hardware engineering effort. A **testbench** is a non-synthesizable top-level module with no ports that instantiates the **Design Under Test (DUT)**, drives input stimulus, and checks outputs automatically.

### 12.5.1 Testbench anatomy

```systemverilog
`timescale 1ns / 1ps
module tb_seq_det;
    logic clk = 0, rst_n = 0, x = 0, z;

    // 1. Instantiate DUT
    seq_det_101 dut (.*);

    // 2. Free-Running Clock Generator (100 MHz -> 10 ns period)
    always #5 clk = ~clk;

    // 3. Reset & Stimulus Sequence
    initial begin
        rst_n = 0;
        repeat (2) @(posedge clk);
        rst_n = 1;
        @(negedge clk) x = 1;
        @(negedge clk) x = 0;
        @(negedge clk) x = 1;
        @(posedge clk); #1;
        assert (z === 1'b1) else $error("Detection failed at t=%0t", $time);
        $finish;
    end
endmodule
```

### 12.5.2 Self-checking

Manual visual waveform inspection does not scale beyond trivial blocks. A **self-checking testbench** incorporates a **Reference Model (Golden Predictor)**—written at a high behavioral level—that computes expected outputs for every input vector and compares them automatically against the DUT outputs using `assert` or `if (dut_out !== exp_out) $fatal(...)`.

### 12.5.3 Tasks for stimulus

Encapsulating bus protocols into reusable **`task`** procedures (such as `axi_write(addr, data)` and `axi_read(addr, read_val)`) separates high-level test scenarios from low-level pin wiggling.

### 12.5.4 Waveform debugging

Simulators dump signal transitions into Value Change Dump (`.vcd`), `.fsdb`, or `.wlf` waveform databases. Debugging trace analysis inspects clock-edge alignment, FSM state transitions, unknown (`X`) propagation origins, and handshake `valid`/`ready` stalls.

### 12.5.5 SystemVerilog Assertions (SVA)

**SystemVerilog Assertions (SVA)** embed formal temporal specifications directly alongside RTL code so both simulators and formal model checkers continuously verify protocol invariants:

```systemverilog
// Concurrent Assertion: Once 'req' is asserted, 'ack' must arrive within 1 to 4 cycles
property p_req_ack;
    @(posedge clk) disable iff (!rst_n)
    req |-> ##[1:4] ack;
endproperty
assert property (p_req_ack) else $error("Protocol timeout: req without ack");
```

### 12.5.6 Coverage and randomization

* **Constrained-Random Verification (CRV):** Uses `rand` class variables and `constraint` blocks (`randomize()`) to automatically generate thousands of valid corner-case transactions (back-to-back bursts, buffer-full states, simultaneous interrupts) that directed human tests overlook.
* **Coverage Metrics:**
  1. **Code Coverage:** Automatically measures line, toggle, branch, and FSM state/arc execution in the RTL.
  2. **Functional Coverage (`covergroup` / `coverpoint`):** Measures whether all specified architectural features and cross-conditions have actually been exercised during random simulation.

---

## 12.6 Advanced HDL Features

### 12.6.1 SystemVerilog types: enum, struct, packed arrays

* **`enum`:** Defines strongly typed state encodings (`typedef enum logic [2:0] {...} state_t;`) that display symbolic state names directly in waveform viewers and prevent illegal integer assignments.
* **`struct packed`:** Groups heterogeneous fields (such as an IEEE 754 floating-point word `{sign, exp, mant}` or instruction fields `{opcode, rd, funct3, rs1, rs2, funct7}`) into a contiguous bit vector accessible both by field name (`instr.opcode`) and as a raw bus (`instr[31:0]`).
* **Packed vs. Unpacked Dimensions:** Dimensions to the **left** of the variable name (`logic [3:0][7:0] word32;`) are **packed** (contiguous bits permitting bit/slice selection and arithmetic); dimensions to the **right** (`logic [31:0] mem [0:255];`) are **unpacked** (word arrays representing RAMs or register files).

### 12.6.2 Packages and interfaces

A SystemVerilog **`package`** (`package soc_pkg; ... endpackage`) centralizes shared `parameter` constants, `typedef` structs/enums, and utility functions, imported cleanly into any module via `import soc_pkg::*;` without polluting the global compilation namespace.

### 12.6.3 Tri-state and bidirectional ports

Bidirectional I/O pins (`inout wire [7:0] dq`) are modeled using conditional high-impedance (`1'bz`) assignment:

```systemverilog
assign dq      = oe ? data_out : 'z; // Drive bus only when Output Enable is HIGH
assign data_in = dq;                  // Always sample bus pin
```

### 12.6.4 User-defined primitives

**User-Defined Primitives (UDPs)** allow custom gate-level truth tables or edge-sensitive sequential state tables (`table ... endtable`) to be defined directly in Verilog—used primarily by silicon foundries to model standard-cell timing libraries (`cell.v`).

### 12.6.5 Delays, delta cycles, event scheduling

In an event-driven HDL simulator, multiple zero-delay assignments occurring at the exact same simulation timestamp $t$ are ordered using infinitesimal **delta cycles** ($\Delta t = 0$) across stratified **SystemVerilog Scheduling Regions**:

![Figure 12.2](./assets/Figure-12.2.png)
> *Figure 12.2: Stratified SystemVerilog simulation event-scheduling loop at a single time step* $t$*, illustrating the Active region (blocking assignments), Inactive (`#0`), Non-Blocking Assignment (NBA) update region, Observed (SVA evaluation), and Postponed (`$strobe`) regions.*

1. **Active Region:** Executes continuous `assign` statements, blocking assignments (`=`), and evaluates the RHS of non-blocking assignments (`<=`).
2. **Inactive Region:** Executes explicit `#0` delays.
3. **NBA (Non-Blocking Assignment) Region:** Updates the LHS of all scheduled `<=` assignments simultaneously—which is why `<=` eliminates race conditions between flip-flops sharing the same clock edge.
4. **Observed Region:** Evaluates concurrent SystemVerilog Assertions (`assert property`) using settled signal values.
5. **Reactive & Postponed Regions:** Executes testbench program checks and `$strobe` / `$monitor` displays after all delta cycles at time $t$ have converged.

### 12.6.6 File I/O and $readmem in testbenches

* **`$readmemh` / `$readmemb`:** Preloads ROMs, instruction memories, and test-vector arrays directly from ASCII hex or binary files (`initial $readmemh("firmware.hex", imem);`)—synthesizable in FPGA flows for initializing Block RAM contents.
* **Procedural File I/O:** `$fopen`, `$fscanf`, `$fwrite`, and `$fclose` stream large stimulus datasets and log simulation outputs to disk.

### 12.6.7 Synthesis coding rules for FPGA/ASIC

To guarantee clean synthesis, zero latches, and simulation-to-hardware equivalence:

1. **Separate Combinational and Sequential Logic:** Keep `always_ff` blocks focused on clean register state updates and place complex branching in `always_comb`.
2. **No Asynchronous Reset on RAMs:** Never clear large memory arrays in a reset loop; doing so prevents BRAM/SRAM macro inference and explodes flip-flop area.
3. **Avoid `#` Delays and `initial` Blocks in RTL:** Synthesis tools ignore `#` delays, creating dangerous discrepancies between behavioral simulation and synthesized hardware.
4. **Use Full Sensitivity / `always_comb`:** Never manually list signals in a combinational `always @(a or b)` list; incomplete sensitivity lists cause simulation-vs-synthesis mismatches.
5. **Avoid Combinational Feedback Loops:** Never feed a combinational output back into its own input without passing through a clocked `always_ff` register.

---

[[INDEX|← Syllabus]] | [[11-Programmable-Logic-Devices|← Previous]] | [[13-Register-Transfer-Level-Design|Next →]] | [[CHEATSHEET|Cheat Sheet]]
