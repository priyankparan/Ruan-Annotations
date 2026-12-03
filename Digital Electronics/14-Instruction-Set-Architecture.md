---
subject: "Digital Electronics"
topic: 14
status: figures-pending
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[13-Register-Transfer-Level-Design|← Previous]] | [[15-Designing-A-CPU|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 14. Instruction Set Architecture

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Instruction Set Architecture))
    ISA Concepts
      Hardware-Software Contract
      ISA vs Microarchitecture
      CPU Storage Organizations
      RISC vs CISC Design Philosophy
    Instruction Formats
      Address Count 3 2 1 0
      Instruction Field Layout
      Fixed vs Variable Length
      Expanding Opcode Encoding
    Addressing Modes
      Effective Address Computation
      Tradeoffs and Frequency
    Instruction Types
      Data Transfer
      Arithmetic and Logic
      Shifts and Rotates
      Control Flow
      System and Privileged
      Atomic Synchronization
    ISAs to Study
      MIPS Architecture
      RISC-V Architecture
      ARM Architecture
      x86 Architecture
      Historical Architectures
    Assembly and Software Interface
      Assembly Language Syntax
      Compilation Toolchain
      Calling Convention and ABI
      Exceptions and Interrupts
      Translating C to Assembly
    Stack Subroutines and Program Control
      Hardware and Memory Stacks
      Reverse Polish Notation RPN
      Subroutine Call and Return
      Program Interrupts
      Program Control Instructions
      Data Manipulation Instructions
      RISC Delayed Load and Branch
```

## 14.1 ISA Concepts

The **Instruction Set Architecture (ISA)** is the formal boundary separating computer software from digital hardware. Standardized famously by Amdahl, Blaauw, and Brooks during the IBM System/360 project (1964), the ISA defines everything a machine-language programmer or compiler writer needs to know to write a functionally correct program, while hiding all physical implementation details below that boundary.

### 14.1.1 What an ISA defines

An ISA specifies seven architectural elements:

1. **Programmer-Visible State:** The number, bit width, and names of general-purpose registers (`GPR`s), special-purpose registers (`PC`, `SP`, status/control registers), and the addressable memory space.
2. **Data Types & Sizes:** Supported primitive representations—integers ($8, 16, 32, 64$-bit signed 2's complement and unsigned), IEEE 754 floating-point formats, and SIMD vector types—along with byte ordering (**Endianness**, Section 10.3.4) and alignment rules.
3. **Instruction Set (Operations):** The complete repertoire of supported machine operations (arithmetic, logical, shift, data movement, branch/jump, system/privileged, atomic).
4. **Instruction Encoding (Formats):** Exact binary bit-field layouts mapping symbolic assembly mnemonics into machine-code words.
5. **Addressing Modes:** Rules for computing the **Effective Address (`EA`)** of memory operands and branch targets.
6. **Memory Consistency & Virtual Memory Model:** Page-table formats, protection rings, and multi-core memory ordering guarantees.
7. **Exception & Interrupt Semantics:** Synchronous traps, asynchronous hardware interrupts, and precise state-saving contracts.

### 14.1.2 ISA vs. microarchitecture

| Layer | Definition | What It Specifies | Examples |
| :--- | :--- | :--- | :--- |
| **Instruction Set Architecture (ISA)** | The abstract **functional interface** (contract) visible to software | Registers, opcodes, addressing modes, bit encodings, architectural behavior | **RISC-V (RV32I/RV64I)**, **ARMv8-A**, **x86-64**, **MIPS32** |
| **Microarchitecture (Organization)** | The concrete **hardware implementation** realizing a given ISA | Pipeline depth, cache size/associativity, branch predictors, superscalar width, ALU topology | Intel Golden Cove vs. AMD Zen 4 (both implement **x86-64**); ARM Cortex-A55 vs. Apple M-series (both implement **ARMv8**) |

A single ISA can be realized by dozens of vastly different microarchitectures—ranging from a tiny $20\text{ MHz}$ single-cycle microcontroller core to a $5\text{ GHz}$ out-of-order superscalar server processor—while running the exact same compiled binary executable unchanged.

### 14.1.3 CPU organizations

Processors are classified into four classical organizations based on where ALU operands reside:

1. **Single-Accumulator Organization:** One implicit register (`AC`) supplies one source operand and receives the ALU result (e.g., Mano Basic Computer, Intel 8080, MOS 6502). Compact instructions, high memory traffic.
2. **Stack Organization (Zero-Address):** Operands are pushed onto a hardware/memory LIFO stack; ALU instructions implicitly pop the top two elements and push the result (e.g., JVM bytecode, HP calculators, x87 FPU).
3. **General-Purpose Register (GPR) — Register-Memory:** Allows one ALU operand to come directly from memory while the other comes from a GPR (e.g., x86, IBM System/360).
4. **General-Purpose Register (GPR) — Load-Store (Register-Register):** Restricts memory access **exclusively** to explicit `LOAD` and `STORE` instructions; all ALU operations read and write only fast on-chip GPRs (e.g., RISC-V, MIPS, ARM).

### 14.1.4 RISC vs. CISC

```mermaid
flowchart LR
    A["Instruction Set Design Philosophy"] --> B["CISC Complex Instruction Set"]
    A --> C["RISC Reduced Instruction Set"]
    B --> B1["Variable-Length Instructions 1 to 15 Bytes"]
    B --> B2["Memory-to-Memory and Register-Memory Ops"]
    B --> B3["Microprogrammed Control and Rich Addressing"]
    C --> C1["Fixed-Length 32-Bit Instructions"]
    C --> C2["Strict Load-Store Architecture"]
    C --> C3["Hardwired Control and Deep Pipelining"]
```

| Dimension | CISC (Complex Instruction Set Computer) | RISC (Reduced Instruction Set Computer) |
| :--- | :--- | :--- |
| **Design Goal** | Minimize assembly instruction count & code size; close semantic gap with high-level languages | Minimize clock cycle time ($T_{\text{clk}}$) and achieve $\text{CPI} \approx 1$ via clean pipelining |
| **Instruction Length** | Variable ($1$ to $15$ bytes in x86) | Fixed uniform width ($32$ bits in MIPS/RISC-V/ARMv8) |
| **Memory Access** | Allowed inside arithmetic/logic instructions | Strictly isolated to dedicated `LOAD` and `STORE` instructions |
| **Register Count** | Few ($8$ in x86-32, $16$ in x86-64) | Many ($32$ integer + $32$ FP registers in RISC-V/MIPS/ARMv8) |
| **Addressing Modes** | Dozens of complex scaled-index modes | Few simple modes (`base + offset`, `PC-relative`, `register`) |
| **Control Unit** | Historically microprogrammed (modern x86 decodes CISC macro-ops into RISC-like $\mu\text{ops}$) | Direct hardwired combinational decoding |

---


![Figure 14.5](./assets/Figure-14.5.png)
> *Figure 14.5: Stored-program computer organization comparing Von Neumann (unified instruction/data memory) versus Harvard (separate instruction/data buses).*

## 14.2 Instruction Formats

An **instruction format** defines the bit-field partitioning of a binary machine instruction word so hardware decoders can extract the operation and operand specifiers in parallel.

### 14.2.1 Address count

Evaluating the high-level assignment $X = (A + B) \times (C + D)$ across $3$-, $2$-, $1$-, and $0$-address instruction formats illustrates the fundamental trade-off between **instruction length** and **program instruction count**:

| Format | Instruction Syntax | Semantics | Code Sequence for $X = (A + B) \times (C + D)$ | Trade-Off |
| :--- | :--- | :--- | :--- | :--- |
| **3-Address** | `OP Rd, Rs1, Rs2` | $R_d \leftarrow R_{s1} \text{ op } R_{s2}$ | `ADD R1, A, B`<br>`ADD R2, C, D`<br>`MUL X, R1, R2` | Shortest program ($3$ instructions); widest instruction word ($3$ register specifiers) |
| **2-Address** | `OP Rd, Rs` | $R_d \leftarrow R_d \text{ op } R_s$ | `MOV R1, A`<br>`ADD R1, B`<br>`MOV X, C`<br>`ADD X, D`<br>`MUL X, R1` | Compact instruction word; overwrites one source operand |
| **1-Address** | `OP Addr` | $AC \leftarrow AC \text{ op } M[\text{Addr}]$ | `LOAD A`<br>`ADD B`<br>`STORE T`<br>`LOAD C`<br>`ADD D`<br>`MUL T`<br>`STORE X` | Very short instructions; requires temporary memory spills (`T`) |
| **0-Address** | `OP` | $\text{TOS} \leftarrow \text{TOS}_1 \text{ op } \text{TOS}$ | `PUSH A`<br>`PUSH B`<br>`ADD`<br>`PUSH C`<br>`PUSH D`<br>`ADD`<br>`MUL`<br>`POP X` | Shortest ALU opcodes (no operand bits); highest instruction count |

### 14.2.2 Field layout

Every machine instruction contains an **Opcode** field specifying the operation, plus zero or more **Operand Specifier** fields (`rs1`, `rs2`, `rd`), **Function Sub-Opcode** fields (`funct3`, `funct7`), and **Immediate / Displacement** constants:

![Figure 14.1](./assets/Figure-14.1.png)
> *Figure 14.1: Comparison of fixed-width 32-bit RISC-V instruction formats (R-type, I-type, S-type, B-type, U-type, and J-type), highlighting consistent placement of `opcode`, `rd`, `rs1`, and `rs2` fields for parallel register-file read.*

Notice how modern RISC formats keep `rs1` and `rs2` in **fixed bit positions** across all formats: this allows the CPU to read the register file *simultaneously* while decoding the `opcode`, saving an entire pipeline stage.

### 14.2.3 Length

* **Fixed-Length Encoding:** Every instruction occupies an identical bit width (e.g., $32$ bits). Instruction fetch and `PC + 4` alignment are trivial, and superscalar decoders can fetch and decode $4$ to $8$ instructions in parallel at fixed byte offsets.
* **Variable-Length Encoding:** Instructions span $1$ to $15$ bytes (e.g., x86) or mixed $16$-bit / $32$-bit compressed instructions (ARM Thumb-2, RISC-V `RVC`). Maximizes instruction-cache code density ($25\%\text{--}35\%$ smaller binaries), at the cost of complex sequential length-decoding hardware.

### 14.2.4 Expanding opcode

In a fixed-width $n$-bit instruction word, an **expanding opcode** scheme maximizes the number of supported instructions by borrowing unused operand specifier bits to extend the opcode for instructions requiring fewer operands:

* Suppose a $16$-bit instruction has $4$-bit register fields (`R0`–`R15`):
  * **2-Address Instructions** use a $4$-bit opcode + two $4$-bit register fields ($4 + 4 + 4 = 12$ bits, leaving $4$ bits for a third register or secondary opcode).
  * Reserving opcode `1111` as an **escape prefix** allows the next $4$-bit field to serve as an extended opcode for **1-Address Instructions** ($8$-bit opcode + one $4$-bit register + $4$-bit immediate).
  * Reserving `1111_1111` expands the opcode to $12$ or $16$ bits for **0-Address Instructions** (`NOP`, `RET`, `HALT`).

---

## 14.3 Addressing Modes

An **addressing mode** specifies the mathematical rule used by the CPU to compute the **Effective Address (`EA`)** of an operand (or directly supply its value) from the fields inside the instruction word.

### 14.3.1 Table

| Addressing Mode | Assembly Syntax Example | Effective Address (`EA`) / Operand Value | Typical Usage |
| :--- | :--- | :--- | :--- |
| **Immediate** | `ADDI R1, R2, #10` | $\text{Operand} = \text{SignExt}(\text{Imm})$ (inside instruction) | Loop bounds, small constants, bit masks |
| **Register Direct** | `ADD R1, R2, R3` | $\text{Operand} = \text{Reg}[R_{s1}]$ | Fast register-to-register ALU operations |
| **Direct (Absolute)** | `LD R1, (0x1000)` | $\text{EA} = \text{Addr}$ | Global static variables (legacy ISAs) |
| **Register Indirect** | `LD R1, (R2)` | $\text{EA} = \text{Reg}[R_2]$ | Pointer dereferencing (`*ptr`) |
| **Displacement (Base + Offset)** | `LD R1, 16(R2)` | $\text{EA} = \text{Reg}[R_2] + \text{SignExt}(\text{Offset})$ | Struct field access (`s->field`), stack frame locals (`fp - 8`) |
| **Indexed** | `LD R1, (R2 + R3)` | $\text{EA} = \text{Reg}[R_2] + \text{Reg}[R_3]$ | Array traversal (`arr[i]`) |
| **Scaled Indexed** | `MOV EAX, [EBX + ECX*4 + 8]` | $\text{EA} = \text{Base} + \text{Index} \times 2^s + \text{Disp}$ | Multi-byte array indexing (`int32_t arr[i]`) |
| **PC-Relative** | `BEQ R1, R2, label` | $\text{EA} = \text{PC} + \text{SignExt}(\text{Offset} \ll 1)$ | Position-independent branches and local jumps |
| **Auto-Increment / Decrement** | `LD R1, (R2)+` | $\text{EA} = \text{Reg}[R_2]$; then $R_2 \leftarrow R_2 + d$ | Sequential buffer scans and stack `PUSH`/`POP` |
| **Memory Indirect** | `JMP @(0x2000)` | $\text{EA} = M[\text{Addr}]$ | Jump tables, virtual function dispatch |

### 14.3.2 Trade-offs

* **RISC Minimalist Choice:** Quantitative SPEC benchmark studies demonstrated that **Immediate**, **Displacement (`Base + Offset`)**, and **PC-Relative** addressing account for over $85\%\text{--}90\%$ of all dynamic operand accesses. Supporting only these three modes in hardware keeps the ALU pipeline simple (a single adder computes both `Base + Offset` and `PC + Offset`) while complex modes are synthesized cleanly by the compiler.
* **CISC Rich Choice:** Reduces dynamic instruction count on array/string loops but requires multi-input address generation units (`AGU`s) and increases pipeline complexity.

---


![Figure 14.3](./assets/Figure-14.3.png)
> *Figure 14.3: Common ISA addressing modes (immediate, register, base-displacement, PC-relative, indirect) illustrating effective address calculation.*

## 14.4 Instruction Types

### 14.4.1 Data transfer

Move data between registers, memory, and I/O space without altering arithmetic flags:
* **Load / Store:** `LW` (32-bit word), `LH` / `LHU` (16-bit signed/unsigned half-word), `LB` / `LBU` (8-bit signed/unsigned byte), `SW`, `SH`, `SB`.
* **Register Move & Immediate Load:** `MV Rd, Rs` (pseudo-instruction `ADDI Rd, Rs, 0`), `LUI` (Load Upper Immediate to construct 32-bit constants in two instructions: `LUI` + `ADDI`).

### 14.4.2 Arithmetic/logic

* **Integer Arithmetic:** `ADD`, `SUB`, `ADDI`, `MUL` (low word), `MULH` (upper word of $32 \times 32 \to 64$-bit product), `DIV`, `REM`.
* **Bitwise Logic:** `AND`, `OR`, `XOR`, `ANDI`, `ORI`, `XORI` (bitwise NOT is synthesized via `XORI Rd, Rs, -1`).
* **Comparison:** `SLT` / `SLTU` (Set-on-Less-Than signed/unsigned, writing `1` or `0` into `Rd`).

### 14.4.3 Shifts and rotates

* **Logical Shifts:** `SLL` / `SLLI` (Shift Left Logical), `SRL` / `SRLI` (Shift Right Logical, zero-fill).
* **Arithmetic Shifts:** `SRA` / `SRAI` (Shift Right Arithmetic, sign-bit replication for signed division by $2^k$).
* **Rotates:** `ROL`, `ROR` (circular bit rotation, included in x86, ARM, and RISC-V Bitmanip `Zbb`).

### 14.4.4 Control flow

Alter the sequential fetch order (`PC <- PC + 4`):
* **Conditional Branches:** Evaluate a predicate and add a PC-relative offset if true (`BEQ`, `BNE`, `BLT`, `BGE`, `BLTU`, `BGEU`).
* **Unconditional Jumps:** `J` / `JAL` (Jump and Link, saving return address `PC + 4` in link register `ra` / `x1` for function calls) and `JALR` (Jump and Link Register, `PC <- (Rs1 + Offset) & ~1`, used for function returns `RET` and indirect function pointers).

### 14.4.5 System

Privileged instructions restricted to Operating System kernel (Supervisor / Machine) mode:
* `ECALL` / `SVC` / `SYSCALL`: Traps cleanly from User mode into OS kernel to request system services.
* `EBREAK`: Transfers control to a debugger breakpoint handler.
* `CSRRW` / `MRS` / `MSR`: Read/write Control and Status Registers (`CSR`s) managing interrupt enables, page-table root pointers, and privilege levels.
* `MRET` / `SRET` / `ERET`: Restores saved `PC` and privilege mode upon returning from a trap or interrupt handler.

### 14.4.6 Atomics

Multi-core processors require indivisible **Read-Modify-Write (RMW)** memory operations to implement mutex locks, semaphores, and lock-free data structures without race conditions:
* **Atomic Memory Operations (AMO):** `AMOSWAP`, `AMOADD`, `AMOAND`, `AMOOR`, `CAS` (Compare-And-Swap) lock the target cache line in exclusive `M` state while performing the read-modify-write atomically.
* **Load-Reserved / Store-Conditional (`LR` / `SC`):** `LR` reads a memory address and registers a hardware reservation monitor on that cache line; `SC` writes a new value *only* if no other core has written to that cache line in the interim, returning `0` on success or non-zero on failure (allowing a retry loop without bus locking).

---


![Figure 14.4](./assets/Figure-14.4.png)
> *Figure 14.4: Fixed-width 32-bit RISC instruction encoding formats (R-type, I-type, S-type, B-type, U-type, J-type) showing opcode, register, and immediate bit fields.*

## 14.5 ISAs to Study

### 14.5.1 MIPS

Developed by John Hennessy at Stanford (1985), **MIPS32** is a classic academic and embedded RISC ISA:
* $32 \times 32$-bit registers (`$0` hardwired to `0`, `$29` stack pointer `$sp`, `$31` return address `$ra`).
* Three clean 32-bit formats (`R`, `I`, `J`), no condition-code flags (branches compare two registers directly via `beq $s0, $s1, label` or use `slt`), and a single **branch delay slot** immediately following every branch/jump.

### 14.5.2 RISC-V

Developed at UC Berkeley (2010), **RISC-V** is a modern, open-standard, modular RISC ISA designed without legacy microarchitectural artifacts:
* **Modular Extension Naming (`RV32IMAFDC` / `RV64GC`):** Base integer core (`RV32I` or `RV64I`, $32$ registers with `x0 = 0`) plus optional standard extensions: `M` (Integer Multiply/Divide), `A` (Atomics), `F` (Single-Precision FP), `D` (Double-Precision FP), `C` (16-bit Compressed instructions, `G = IMAFD`).
* **Architectural Cleanliness:** Eliminates MIPS branch delay slots, keeps immediate sign bits fixed at Bit 31 across all formats to simplify sign-extension hardware, and scales cleanly from tiny 32-bit microcontrollers to 64-bit out-of-order server chips.

### 14.5.3 ARM

Dominant in smartphones, embedded microcontrollers, and energy-efficient servers:
* **ARMv7-M (Cortex-M):** Executes the variable-length 16/32-bit **Thumb-2** ISA with a hardware vector interrupt controller (`NVIC`) designed for deterministic real-time control.
* **ARMv8-A / ARMv9-A (`AArch64`):** A clean 64-bit load-store RISC architecture with $31 \times 64$-bit general registers (`X0`–`X30`), zero-register `XZR`, `NZCV` condition flags, and advanced SIMD/Vector extensions (`NEON`, `SVE2`).

### 14.5.4 x86

Evolved from the 16-bit Intel 8086 (1978) through 32-bit IA-32 to 64-bit **x86-64 (AMD64)**:
* Variable-length CISC encoding ($1\text{--}15$ bytes), $16 \times 64$-bit GPRs (`RAX`–`R15`), register-memory ALU instructions, condition flags (`EFLAGS`), and deep backward compatibility spanning four decades.
* Modern x86 CPUs include a front-end **Instruction Decoder** that translates complex variable-length x86 instructions into fixed-width RISC-like **micro-operations ($\mu\text{ops}$)** executed on an out-of-order superscalar core.

### 14.5.5 Historical

* **DEC VAX-11 (1977):** Peak CISC complexity—over $300$ instructions, $1$ to $54$ bytes long, featuring single instructions for polynomial evaluation (`POLY`) and queue manipulation.
* **IBM System/360 (1964):** Introduced the 8-bit byte, 32-bit word, hexadecimal notation, and the modern separation of ISA from microarchitecture.
* **DEC Alpha (1992):** Ultra-clean 64-bit RISC designed for multi-issue pipelining (omitted byte load/store initially and avoided condition codes and delay slots).

| ISA | Paradigm | Word Width | GPR Count | Instruction Width | Condition Flags? | Branch Delay Slot? |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **MIPS32** | RISC (Load-Store) | $32$-bit | $32$ (`$0 = 0`) | Fixed $32$-bit | No | Yes ($1$ slot) |
| **RISC-V (RV64I)** | RISC (Load-Store) | $64$-bit | $32$ (`x0 = 0`) | Fixed $32$-bit (+16b `C`) | No | No |
| **ARMv8 (AArch64)** | RISC (Load-Store) | $64$-bit | $31$ (`XZR = 0`) | Fixed $32$-bit | Yes (`NZCV`) | No |
| **x86-64** | CISC (Reg-Mem) | $64$-bit | $16$ | Variable $1\text{--}15$ B | Yes (`RFLAGS`) | No |

---

## 14.6 Assembly and Software Interface

### 14.6.1 Assembly language

Assembly language provides a 1-to-1 human-readable symbolic representation of machine code, augmented with **assembler directives** (`.text`, `.data`, `.word`, `.align`, `.globl`) and **pseudo-instructions** (`li`, `mv`, `nop`, `ret`) that the assembler expands into native machine instructions.

### 14.6.2 Toolchain

```mermaid
flowchart LR
    A["C Source Code .c"] --> B["Compiler cc1"]
    B --> C["Assembly Code .s"]
    C --> D["Assembler as"]
    D --> E["Relocatable Object .o"]
    E --> F["Linker ld"]
    F --> G["Executable Binary ELF"]
    G --> H["Loader OS Kernel"]
```

1. **Compiler:** Translates high-level C/C++/Rust into target ISA assembly (performing register allocation, loop optimization, and instruction scheduling).
2. **Assembler:** Translates assembly mnemonics into binary machine code, emitting a **Relocatable Object File** containing `.text` (code), `.data` (initialized globals), `.bss` (zero-initialized globals), a symbol table, and relocation entries.
3. **Linker:** Merges multiple `.o` files and static libraries, resolves cross-file symbol references, and assigns final virtual memory addresses to produce an executable binary (`ELF` / `PE`).
4. **Loader:** OS component that maps executable segments into virtual memory, sets up the initial stack frame, and jumps to `_start`.

### 14.6.3 Calling convention

An **Application Binary Interface (ABI)** defines strict register-usage rules so separately compiled functions interoperate seamlessly without corrupting one another's registers:

* **Argument & Return Registers (`a0`–`a7` in RISC-V):** Pass up to $8$ arguments and return values directly in registers without touching slow stack memory.
* **Caller-Saved (Temporary) Registers (`t0`–`t6`, `a0`–`a7`, `ra`):** A callee function may freely overwrite these registers; if the caller needs their values after a `JAL` call, the **caller** must save them to the stack before calling.
* **Callee-Saved (Saved) Registers (`s0`–`s11`, `sp`):** A callee function **must preserve** these registers; if the callee uses any `s`-register, it must push its original value onto the stack in its **function prologue** and restore it in its **function epilogue** before `RET`.

### 14.6.4 Exceptions and interrupts

* **Exception (Synchronous Trap):** Caused internally by the currently executing instruction (e.g., illegal opcode, misaligned address, divide-by-zero, TLB page fault, `ECALL`).
* **Interrupt (Asynchronous Event):** Triggered externally by hardware peripherals (timer tick, UART RX ready, DMA complete) unrelated to the current instruction.
* **Hardware Handling Sequence:** When a trap occurs, hardware automatically: (1) saves the offending instruction address in `EPC` (`mepc`/`sepc`), (2) records the trap cause code in `CAUSE` (`mcause`), (3) disables further interrupts and switches to Supervisor/Machine privilege mode, and (4) jumps `PC` to the OS **Trap Vector Base Address (`mtvec`)**.

### 14.6.5 Translating C to assembly

High-level structured control constructs map directly onto conditional branches and jumps:
* **`if (a == b) { S1 } else { S2 }`:** Evaluates the **negated** condition (`BNE a, b, ELSE_LABEL`), falls through into `S1`, ends `S1` with an unconditional jump `J END_IF`, and places `ELSE_LABEL:` before `S2`.
* **`while (cond) { body }`:** Evaluates the negated exit condition at the top (`BGE i, n, DONE`), executes `body`, and ends with an unconditional back-edge jump `J LOOP_TOP`.
* **Array Access `A[i]` (where `A` is `int32_t`):** Multiplies index `i` by element size $4$ (`SLLI t0, i, 2`), adds base address `A` (`ADD t0, base_A, t0`), and loads via `LW rd, 0(t0)`.

---

## 14.7 Stack, Subroutines, and Program Control

### 14.7.1 Stack organization

The runtime **Call Stack** resides in main memory and grows **downward** from high virtual addresses toward lower addresses, tracked by the **Stack Pointer (`SP`)**:

![Figure 14.2](./assets/Figure-14.2.png)
> *Figure 14.2: Downward-growing runtime memory stack layout illustrating nested stack frames, Frame Pointer (`FP`), Stack Pointer (`SP`), saved return addresses (`RA`), callee-saved registers, and local variables.*

* **Push Register `Rx` onto Stack:** `ADDI sp, sp, -4` followed by `SW Rx, 0(sp)`.
* **Pop Top of Stack into `Rx`:** `LW Rx, 0(sp)` followed by `ADDI sp, sp, 4`.
* Each active function invocation allocates a contiguous **Stack Frame (Activation Record)** bounded by the **Frame Pointer (`FP` / `s0`)** at the top and `SP` at the bottom.

### 14.7.2 Reverse Polish notation

**Reverse Polish Notation (RPN / Postfix Notation)** places operators *after* their operands (e.g., infix `(A + B) * (C + D)` becomes postfix `A B + C D + *`), completely eliminating parentheses and operator-precedence rules:
* Evaluates left-to-right on a **0-address stack machine**: scanning an operand executes `PUSH operand`; scanning a binary operator pops the top two operands, applies the operator, and pushes the result back onto the stack.

### 14.7.3 Subroutine call and return

1. **Caller (`JAL ra, func`):** Atomically writes `ra <- PC + 4` (the return address) and jumps `PC <- func`.
2. **Callee Prologue:** Decrements `sp` to allocate its stack frame, saves `ra` (if non-leaf) and any used `s`-registers onto the stack.
3. **Callee Body:** Executes function logic using `a0`–`a7` arguments and `t0`–`t6` temporaries.
4. **Callee Epilogue & Return:** Places return value in `a0`, restores `s`-registers and `ra` from the stack, increments `sp` to deallocate the frame, and executes `RET` (`JALR zero, 0(ra)`), jumping back to `ra`.

### 14.7.4 Program interrupts

Unlike a subroutine call—which is synchronous, explicitly coded by the programmer, and saves only `PC`—an **interrupt** occurs asynchronously at an arbitrary instruction boundary and must preserve the **entire architectural state** (`PC`, condition flags, and all modified registers) on the kernel stack so the interrupted user program resumes transparently with zero side effects after `MRET`/`IRET`.

### 14.7.5 Program control instructions

Include unconditional jumps (`JMP`, `JAL`), conditional branches (`BEQ`, `BNE`, `BLT`), subroutine call/return (`CALL`, `RET`), software traps (`INT`, `ECALL`), and processor halt/wait-for-interrupt (`HLT`, `WFI`) instructions that gate the core clock to save power until an external interrupt arrives.

### 14.7.6 Data manipulation instructions

Encompass all instructions that transform register values without altering control flow: integer arithmetic, bitwise Boolean operations, logical/arithmetic shifts, bit-field insert/extract (`BFI`, `UBFX`), leading-zero count (`CLZ`), and byte-swap endianness conversion (`REV`).

### 14.7.7 RISC characteristics, delayed load and branch

Early 1980s RISC pipelines (MIPS I, SPARC) lacked hardware pipeline-interlock stalls and dynamic branch predictors, exposing two microarchitectural timing hazards directly in the ISA:

* **Delayed Load (Load Delay Slot):** Because a `LW` instruction does not retrieve data from L1 cache until the end of the Memory (`MEM`) pipeline stage, the **single instruction immediately following `LW`** could not read the loaded register (compilers filled the load delay slot with an independent instruction or a `NOP`). Modern RISC ISAs (RISC-V, ARMv8) use hardware **hazard detection and pipeline stalling** instead.
* **Delayed Branch (Branch Delay Slot):** Because the branch target address and condition are resolved in the Decode (`ID`) or Execute (`EX`) stage, the **instruction immediately following a branch** is **always executed** regardless of whether the branch is taken or not taken. Compilers schedule a useful independent instruction into the delay slot; modern ISAs eliminate delay slots in favor of hardware **branch prediction** and speculative pipeline flushing.

---

[[INDEX|← Syllabus]] | [[13-Register-Transfer-Level-Design|← Previous]] | [[15-Designing-A-CPU|Next →]] | [[CHEATSHEET|Cheat Sheet]]
