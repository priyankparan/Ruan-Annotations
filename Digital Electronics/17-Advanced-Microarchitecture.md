---
subject: "Digital Electronics"
topic: 17
status: figures-pending
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[16-Integrating-Memory-Peripherals-And-Software|← Previous]] | [[18-Input-Output-And-Interconnect|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 17. Advanced Microarchitecture

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Advanced Microarchitecture))
    Instruction-Level Parallelism
      Limits of Simple Pipelines
      Superscalar Issue
      Static Scheduling
      Dynamic Scheduling Tomasulo
      Register Renaming
      Reorder Buffer ROB
      Load and Store Queues
    Branch Prediction
      Static Prediction
      Dynamic 1-Bit and 2-Bit Predictors
      Correlating Two-Level Predictors
      Branch Target Buffer BTB
      Misprediction Penalty
    Beyond a Single Thread
      VLIW and EPIC
      SIMD and Vector Processing
      Hardware Multithreading SMT
      Multicore Architectures
      GPUs and Domain Accelerators
    Speculation and Security
      Speculative Execution
      Microarchitectural Side Channels
    Pipeline Vector and Multiprocessor Systems
      Arithmetic Pipelines
      Instruction Pipelines
      Vector and Array Processors
      Interconnection Networks
      Arbitration and Synchronization
```

## 17.1 Instruction-Level Parallelism (ILP)

A classic scalar 5-stage pipeline (Chapter 15) completes at most **one instruction per clock cycle** ($\text{CPI} \ge 1.0$, $\text{IPC} \le 1.0$). **Instruction-Level Parallelism (ILP)** exploits the natural concurrency among independent instructions within a single instruction stream to issue and execute multiple instructions simultaneously.

### 17.1.1 Limits of simple pipelines

Three fundamental barriers constrain scalar in-order pipelines:
1. **Throughput Ceiling ($\text{IPC} \le 1$):** Even with zero hazards, a single-issue pipeline can never retire more than $1$ instruction per cycle.
2. **In-Order Stall Propagation:** When a cache miss (`lw` taking $100+$ cycles) or long-latency floating-point divide stalls at the head of an in-order pipeline, all subsequent completely independent instructions behind it are blocked.
3. **False Data Dependencies:** Reusing a limited number of architectural registers ($32$ GPRs) introduces artificial name dependencies—**Write-After-Read (WAR)** anti-dependencies and **Write-After-Write (WAW)** output dependencies—that serialize unrelated code sequences.

### 17.1.2 Superscalar issue

A **$W$-way superscalar processor** fetches, decodes, issues, and retires up to $W$ instructions per clock cycle ($W = 2$ to $8+$) across multiple parallel execution units (multiple integer ALUs, load/store units, branch units, and FPUs):
* **In-Order Superscalar:** Dispatches up to $W$ consecutive instructions in program order; stops issuing at the first instruction that has an unresolved data or structural hazard.
* **Out-of-Order (OoO) Superscalar:** Decouples **in-order fetch/decode** from **out-of-order execution** and **in-order commit**, allowing younger ready instructions to bypass older stalled instructions.

### 17.1.3 Static scheduling

**Static scheduling** relies on the **compiler** at compile time to reorder instructions, unroll loops (**Loop Unrolling**), and software-pipeline iterations so independent instructions fill load-use and branch latency slots without hardware reordering logic. While power-efficient, static scheduling cannot adapt to runtime cache misses or dynamic branch outcomes.

### 17.1.4 Dynamic scheduling

**Dynamic scheduling** (pioneered by Robert Tomasulo in the IBM 360/91) uses hardware **Reservation Stations (RS)** and a **Common Data Bus (CDB)** to execute instructions as soon as their source operands become ready rather than in rigid program order:
1. **Issue (Dispatch):** An instruction enters an available Reservation Station for its target functional unit; available source operands are copied directly from the Register File, while unavailable operands are tagged with the ID of the producing Reservation Station / ROB entry.
2. **Execute:** Each Reservation Station snoops the Common Data Bus; the moment all source tags match broadcast results, the instruction launches into its execution unit.
3. **Write Result (Broadcast):** Upon completion, the functional unit broadcasts `{Tag, Result}` across the Common Data Bus to all waiting Reservation Stations and the Reorder Buffer simultaneously.

![Figure 17.1](./assets/Figure-17.1.png)
> *Figure 17.1: Out-of-order superscalar processor microarchitecture illustrating In-Order Fetch/Decode, Register Alias Table (RAT) renaming, Reservation Stations (Issue Queue), parallel Execution Units, Common Data Bus (CDB), Load/Store Queue (LSQ), and in-order Reorder Buffer (ROB) retirement.*

### 17.1.5 Register renaming

**Register renaming** eliminates false **WAR** and **WAW** hazards completely by mapping the small set of **Architectural Registers** (`x0`–`x31`) onto a much larger pool of **Physical Registers** (`p0`–`p127`) via a **Register Alias Table (RAT / Frontend Rename Map)**:
* Every instruction writing to an architectural destination register `rd` allocates a fresh free physical register `p_new` from the Free List and updates `RAT[rd] = p_new`.
* Subsequent consumer instructions reading `rd` look up `RAT[rd]` to obtain `p_new`, preserving true **Read-After-Write (RAW)** flow dependencies while allowing multiple writes to the same architectural register `rd` to execute concurrently in separate physical registers.

### 17.1.6 Reorder buffer (ROB)

Because instructions finish execution out of program order, writing directly to architectural state would corrupt **precise exceptions** and branch misprediction recovery. The **Reorder Buffer (ROB)** is a circular hardware FIFO queue allocated in program order at decode and deallocated in strict program order at **Commit (Retire)**:
* Completed instructions write their speculative results into their ROB entry (and physical register) and set their `Ready` bit.
* Only when the oldest instruction at the **head** of the ROB is `Ready` and exception-free does it commit permanently to architectural state (`Arch_RAT`) and release its superseded physical register back to the Free List.
* If an instruction at the ROB head faults or mispredicts a branch, all younger entries in the ROB are flushed in a single cycle without corrupting architectural state.

### 17.1.7 Load/store queues

Memory accesses cannot be disambiguated at decode time because effective addresses (`Base + Offset`) are unknown until execution. A **Load/Store Queue (LSQ)** tracks all in-flight memory operations in program order:
* **Store Buffer:** Holds speculative stores until the store instruction reaches the ROB head (preventing speculative writes from polluting L1 data cache).
* **Store-to-Load Forwarding:** A younger load checks the Store Queue for older stores to the same physical address; if a match is found, the store forwards its data directly to the load without waiting for cache access.
* **Memory Disambiguation:** If a load executes speculatively *before* an older store whose address later turns out to match, the LSQ detects the memory ordering violation and squashes/replays the load.

---

## 17.2 Branch Prediction

In a deep, wide-issue superscalar pipeline ($12\text{--}20$ stages, $4\text{--}8$ instructions/cycle), a single branch misprediction flushes dozens of in-flight instructions. Modern processors predict branch **direction** (taken vs. not-taken) and **target address** every cycle during the `IF` stage with $> 97\%$ accuracy.

### 17.2.1 Static

**Static branch prediction** makes fixed compile-time decisions without runtime history:
* **Predict Always Not-Taken:** Fetch `PC + 4` unconditionally.
* **BTFN (Backward Taken, Forward Not-Taken):** Predicts backward branches (`offset < 0`, typical of loop closing branches) as **Taken**, and forward branches (`offset > 0`, typical of `if-else` error checks) as **Not-Taken**.

### 17.2.2 Dynamic

Dynamic predictors record runtime branch outcomes in a hardware **Branch History Table (BHT / Pattern History Table, PHT)** indexed by the lower bits of `PC`:
* **1-Bit Predictor:** Stores the single last outcome (`T` or `NT`); suffers from two consecutive mispredictions on every loop exit and re-entry.
* **2-Bit Saturating Counter Predictor:** Uses a 4-state FSM (`00` Strongly Not-Taken, `01` Weakly Not-Taken, `10` Weakly Taken, `11` Strongly Taken) that increments on Taken and decrements on Not-Taken (saturating at `00` and `11`). Requires **two consecutive wrong outcomes** to flip prediction direction, tolerating single-iteration loop exits.

![Figure 17.2](./assets/Figure-17.2.png)
> *Figure 17.2: State transition diagram of a 2-bit saturating counter dynamic branch predictor (`Strongly Not-Taken`, `Weakly Not-Taken`, `Weakly Taken`, `Strongly Taken`) alongside a two-level `(m, n)` correlating predictor combining a Global Branch History Register (GHR) with `PC` bits.*

### 17.2.3 Correlating (two-level) predictors

A branch's outcome frequently depends not only on its own past history, but also on the outcomes of **recently executed neighboring branches** (global correlation) and longer local patterns:
* **Two-Level Adaptive Predictor (`Gshare` / `GAp`):** Shifts the outcomes (`1` = Taken, `0` = Not-Taken) of the most recent $k$ executed branches into a $k$-bit **Global History Register (GHR)**, and XORs (or concatenates) `GHR` with `PC` bits to index the 2-bit saturating counter Pattern History Table.
* **Tournament / TAGE Predictors:** Combine multiple predictors tracking different history lengths (from local to very long global histories) using tagged geometric history tables and a meta-predictor choosing the most accurate table per branch.

### 17.2.4 Target prediction

Knowing a branch is predicted **Taken** during `IF` is useless unless the processor also knows *where* to jump before decoding the instruction. A **Branch Target Buffer (BTB)** is a small hardware cache indexed by `PC` that stores `{Valid, Tag, Predicted_Target_PC}` for previously taken branches and jumps, supplying the target `PC` at the end of the `IF` cycle. Indirect jumps and function returns (`ret`) use a dedicated hardware **Return Address Stack (RAS)** that pushes `PC + 4` on `call` and pops the predicted target on `ret`.

### 17.2.5 Misprediction penalty

The **branch misprediction penalty** ($P_{\text{br}}$) is the number of pipeline cycles lost between fetching a mispredicted branch and fetching the first corrected instruction after resolution in `EX`/`Commit`. Its contribution to overall $\text{CPI}$ is:

$$
\text{CPI}_{\text{branch}} = f_{\text{branch}} \times (1 - \text{Accuracy}) \times P_{\text{br}}
$$

For example, if $20\%$ of instructions are branches ($f_{\text{branch}} = 0.20$) and $P_{\text{br}} = 15$ cycles, improving prediction accuracy from $90\%$ to $98\%$ cuts branch stall $\text{CPI}$ from $0.30$ down to $0.06$.

---

## 17.3 Beyond a Single Thread

When diminishing returns and power limits constrain single-thread ILP extraction, architectures exploit **Data-Level Parallelism (DLP)** and **Thread-Level Parallelism (TLP)**.

### 17.3.1 VLIW/EPIC

* **Very Long Instruction Word (VLIW):** Packs multiple independent operations (e.g., 2 integer ALU ops, 1 load/store, 1 FP op) into a single wide instruction bundle ($128\text{--}256$ bits) scheduled statically by the **compiler**—eliminating complex out-of-order hardware schedulers and RATs (used in DSPs such as TI C6000).
* **EPIC (Explicitly Parallel Instruction Computing):** Extends VLIW with explicit stop bits, predication, and speculative load hints (e.g., Intel Itanium).

### 17.3.2 SIMD and vector processing

* **SIMD (Single Instruction, Multiple Data):** Applies a single instruction simultaneously across packed fixed-width sub-elements inside wide registers (e.g., x86 `AVX-512` $512$-bit registers performing sixteen 32-bit floating-point additions in parallel; ARM `NEON`).
* **Vector Architectures (RISC-V Vector `RVV`, ARM `SVE`):** Use variable-length vector registers (`VLEN`-agnostic) with hardware strip-mining and predication masks, amortizing instruction fetch/decode overhead across long data arrays.

### 17.3.3 Multithreading

**Hardware Multithreading** hides long-latency cache misses and pipeline stalls by sharing a single physical CPU core among multiple hardware thread contexts (each having its own `PC`, Architectural Register File, and RAT):
1. **Fine-Grained Multithreading:** Switches between ready hardware threads every clock cycle (interleaving instructions round-robin).
2. **Coarse-Grained Multithreading:** Switches threads only upon a long-latency event (such as an L2/L3 cache miss).
3. **Simultaneous Multithreading (SMT / Hyper-Threading):** Issues instructions from **two or more independent threads simultaneously in the exact same clock cycle** into the shared out-of-order execution units and ROB of a wide superscalar core, filling unused execution slots.

### 17.3.4 Multicore

**Chip Multiprocessors (CMP / Multicore)** integrate $2$ to $128+$ independent processor cores onto a single silicon die sharing an L3 cache and memory controllers. Dividing work across $N$ cores running at moderate frequency and lower $V_{DD}$ delivers far higher throughput per Watt than pushing a single monolithic core to extreme clock frequencies.

### 17.3.5 GPUs and accelerators

* **Graphics Processing Units (GPUs):** Prioritize **massive parallel throughput** over single-thread latency. Instead of large caches and complex branch predictors, a GPU packs thousands of lightweight arithmetic cores organized into **Streaming Multiprocessors (SMs)** executing groups of $32$ threads in lockstep (**SIMT — Single Instruction, Multiple Threads**) with zero-overhead hardware warp switching to hide DRAM latency.
* **Domain-Specific Accelerators (NPUs / TPUs):** Dedicated hardware arrays (such as **Systolic Arrays** for matrix multiplication $C = A \times B + C$) tailored to neural networks, cryptography, or video codecs, achieving $10\times\text{--}100\times$ higher TOPS/Watt than general-purpose CPUs.

---


![Figure 17.5](./assets/Figure-17.5.png)
> *Figure 17.5: Issue-slot utilization comparing scalar in-order, superscalar, and Simultaneous Multithreading (SMT) pipelines.*

## 17.4 Speculation and Security

### 17.4.1 Speculative execution

Modern out-of-order processors continuously execute instructions **speculatively** past unresolved conditional branches and unverified memory addresses to keep execution units fed. If the branch prediction or memory disambiguation proves correct, speculative results are committed seamlessly; if wrong, all architectural register and memory updates are rolled back cleanly.

### 17.4.2 Side channels

While speculative rollbacks erase all **architectural** state changes (`RF`, `DMEM`), they leave behind measurable **microarchitectural footprints**—such as evicted or newly loaded cache lines in L1/L2 caches, branch predictor entries, or port contention timings:
* **Spectre & Meltdown Vulnerabilities:** Malicious code tricks a processor into speculatively executing transient instructions that access secret kernel/process memory and encode the secret value into a cache-line address (`array[secret * 4096]`). Even after the CPU squashes the transient instructions, the attacker measures cache hit vs. miss latency (**Flush+Reload** / **Prime+Probe** timing side channels) to reconstruct the secret data bit by bit.
* **Hardware Mitigations:** Kernel Page-Table Isolation (`KPTI`), Indirect Branch Restricted Speculation (`IBRS`), speculative load hardening, and cache partitioning.

---

## 17.5 Pipeline, Vector, and Multiprocessor Systems

### 17.5.1 Arithmetic pipelines

High-throughput floating-point adders, multipliers, and dividers partition multi-step arithmetic operations (exponent alignment, mantissa multiply, normalization, rounding) into $k$ balanced pipeline stages so a new floating-point operation enters every clock cycle, yielding an arithmetic throughput of $1\text{ FLOP/cycle}$ per pipeline.

### 17.5.2 Instruction pipelines

Instruction pipelines overlap instruction fetch, decode, operand fetch, execution, and write-back across consecutive instructions, bounded by structural, data, and control hazards (Section 15.5) and generalized to multi-issue superscalar pipelines.

### 17.5.3 Vector processing and array processors

* **Vector Processor:** Streams consecutive elements of a 1D vector from interleaved memory banks through deeply pipelined vector functional units (`VADD`, `VMUL`), avoiding per-element instruction fetch/decode overhead.
* **Array Processor (Processor Array / Systolic Array):** A synchronous 2D grid of $N \times N$ identical **Processing Elements (PEs)** operating in parallel where each PE performs a local MAC operation and passes operands rhythmically to its nearest neighbors on every clock edge.

### 17.5.4 Interconnection structures (bus, crossbar, multistage, hypercube)

Connecting $P$ processors and $M$ memory modules in a multiprocessor system requires an **Interconnection Network** balancing bandwidth, latency, and wiring cost:

![Figure 17.3](./assets/Figure-17.3.png)
> *Figure 17.3: Multiprocessor interconnection topologies comparing (a) Shared Time-Multiplexed Bus, (b)* $N \times N$ *Non-Blocking Crossbar Switch, (c) Omega Multistage Interconnection Network (MIN), and (d) 3D Binary Hypercube (*$P = 8$ *nodes).*

| Topology | Switch / Link Complexity | Bisection Bandwidth | Latency (Hops) | Characteristics |
| :--- | :--- | :--- | :--- | :--- |
| **Shared Bus** | $\mathcal{O}(1)$ bus, $\mathcal{O}(P)$ interfaces | $\mathcal{O}(1)$ (bottleneck) | $\mathcal{O}(1)$ | Simple, cheap, natural snooping broadcast; saturates past $4\text{--}8$ cores |
| **Crossbar Switch** | $\mathcal{O}(P^2)$ crosspoint switches | $\mathcal{O}(P)$ (non-blocking) | $\mathcal{O}(1)$ | Maximum throughput; quadratic switch area limits scale ($P \le 16\text{--}32$) |
| **Multistage Network (Omega / Butterfly)** | $\mathcal{O}(P \log_2 P)$ $2\times 2$ switches | $\mathcal{O}(P)$ | $\mathcal{O}(\log_2 P)$ | Logarithmic cost-performance compromise; possible internal blocking |
| **2D Mesh / Torus** | $\mathcal{O}(P)$ links (degree $4$) | $\mathcal{O}(\sqrt{P})$ | $\mathcal{O}(\sqrt{P})$ | Planar VLSI layout; standard **Network-on-Chip (NoC)** in many-core CPUs |
| **Binary Hypercube ($d$-dim)** | $\mathcal{O}(P \log_2 P)$ links (degree $\log_2 P$) | $\mathcal{O}(P)$ | $\mathcal{O}(\log_2 P)$ | High fault tolerance and diameter $\log_2 P$; non-planar wiring at large $P$ |

### 17.5.5 Interprocessor arbitration, communication, synchronization

1. **Bus Arbitration:** Resolves simultaneous master requests using **Daisy-Chaining** (serial grant propagation, fixed spatial priority), **Polling** (central counter cycling master IDs), or **Independent Request/Grant** with a **Round-Robin / Rotating Priority Arbiter** (guaranteeing starvation-free fairness).
2. **Interprocessor Communication:**
   * **Shared-Memory Model:** Cores communicate implicitly via normal `LOAD`/`STORE` instructions to a globally visible virtual/physical address space backed by hardware cache coherence (`MESI`/`MOESI`).
   * **Message-Passing Model:** Cores have private local memories and exchange explicit packets (`SEND` / `RECEIVE`) over an interconnection network (scales to thousands of supercomputer nodes).
3. **Hardware Synchronization Primitives:** Multi-threaded software requires indivisible **Read-Modify-Write (RMW)** atomic instructions—such as **Test-and-Set**, **Compare-and-Swap (`CAS`)**, or **Load-Linked / Store-Conditional (`LL/SC`)**—to construct spinlocks, mutexes, and lock-free queues without data races.

---


![Figure 17.4](./assets/Figure-17.4.png)
> *Figure 17.4: Dynamic branch prediction (2-bit saturating counter / BTB) and speculative execution pipeline rollback on branch misprediction.*

[[INDEX|← Syllabus]] | [[16-Integrating-Memory-Peripherals-And-Software|← Previous]] | [[18-Input-Output-And-Interconnect|Next →]] | [[CHEATSHEET|Cheat Sheet]]
