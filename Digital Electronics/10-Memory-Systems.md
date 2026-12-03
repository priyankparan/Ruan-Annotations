---
subject: "Digital Electronics"
topic: 10
status: complete
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[09-Timing-Synchronization-And-Clocking|← Previous]] | [[11-Programmable-Logic-Devices|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 10. Memory Systems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Memory Systems))
    Memory Fundamentals
      Memory Hierarchy
      Array Organization
      Read and Write Timing
      Volatile vs Non-Volatile
    Semiconductor Memory Types
      ROM Family Mask PROM EPROM EEPROM Flash
      6T SRAM Cell
      1T1C DRAM Cell and Organization
      SDRAM DDR1-DDR5 LPDDR GDDR HBM
      Register Files and CAM
    Interfacing Memory
      Address Decoding
      Word and Capacity Expansion
      System Memory Map
      Endianness and Alignment
      Handshaking and Wait States
      Hardware FIFOs and Stacks
    Cache Memory
      Temporal and Spatial Locality
      Direct Associative Set-Associative
      Tag Index Offset Breakdown
      Replacement and Write Policies
      AMAT Performance and 3C Misses
      Cache Coherence MESI
    Virtual Memory
      Pages and Multi-Level Page Tables
      Translation Lookaside Buffer TLB
      Memory Protection and Page Faults
    Reliability and Auxiliary Storage
      ECC Memory SECDED
      DRAM Refresh and Controllers
      Flash SSD Wear Leveling
      Magnetic and Optical Storage
      Memory Interleaving and Timing
```

## 10.1 Memory Fundamentals

Digital processors require storage spanning orders of magnitude in capacity, speed, and cost per bit. Because no single storage technology simultaneously achieves sub-nanosecond latency, terabyte capacity, and non-volatility at low cost, modern systems organize storage hierarchically.

### 10.1.1 Hierarchy

The **memory hierarchy** arranges storage technologies in a pyramid ordered from smallest, fastest, and most expensive per bit at the apex (closest to the CPU core) to largest, slowest, and cheapest per bit at the base:

![Figure 10.1](./assets/Figure-10.1.png)
> *Figure 10.1: The computer memory hierarchy pyramid illustrating registers, L1/L2/L3 SRAM caches, main DRAM memory, NAND Flash SSDs, and magnetic/optical secondary storage ordered by access latency, capacity, and cost per bit.*

| Level | Technology | Typical Capacity | Typical Access Time | Managed By |
| :--- | :--- | :--- | :--- | :--- |
| **CPU Registers** | Edge-triggered flip-flops | $256\text{ B}\text{--}2\text{ KB}$ | $< 0.5\text{ ns}$ ($1$ cycle) | Compiler / ISA |
| **L1 / L2 / L3 Cache** | On-die 6T SRAM | $32\text{ KB}\text{--}64\text{ MB}$ | $1\text{ ns}\text{--}15\text{ ns}$ | Hardware cache controller |
| **Main Memory** | Off-chip 1T1C DRAM | $4\text{ GB}\text{--}512\text{ GB}$ | $50\text{ ns}\text{--}100\text{ ns}$ | Operating System + MMU |
| **Secondary Storage** | NAND Flash SSD | $256\text{ GB}\text{--}8\text{ TB}$ | $25\text{ }\mu\text{s}\text{--}100\text{ }\mu\text{s}$ | OS File System + FTL |
| **Archival Storage** | Magnetic HDD / Optical | $1\text{ TB}\text{--}20\text{ TB}$ | $5\text{ ms}\text{--}10\text{ ms}$ | OS File System |

### 10.1.2 Organization

A semiconductor memory array storing $2^k$ words of $w$ bits each (denoted $2^k \times w$, total capacity $2^k \cdot w$ bits) is organized internally as a **two-dimensional matrix** of $2^r$ rows by $2^c$ columns ($r + c = k$) rather than a tall, narrow $2^k \times 1$ strip to keep bitline capacitance low and aspect ratio square:

* **Row Decoder ($r$-to-$2^r$):** Decodes the upper $r$ address bits (`A[k-1:c]`) to assert **one Wordline (`WL`)**, activating an entire row of $2^c \cdot w$ storage cells simultaneously.
* **Column Multiplexer / Sense Amplifiers:** The lower $c$ address bits (`A[c-1:0]`) select the desired $w$-bit word from the activated row and route it to the bidirectional `DATA[w-1:0]` pins through differential **sense amplifiers** and write drivers.

### 10.1.3 Timing

Memory accesses are governed by strict asynchronous or synchronous bus timing parameters:

* **Read Access Time ($t_{AA}$ / $t_{ACC}$):** Maximum delay from stable valid `ADDR` (with $\overline{\text{CS}} = 0, \overline{\text{OE}} = 0$) until valid `DATA` appears on the output bus.
* **Chip-Select Access Time ($t_{ACS}$):** Maximum delay from $\overline{\text{CS}}$ assertion until valid `DATA` is driven.
* **Output Disable Time ($t_{HZ}$ / $t_{OHZ}$):** Time after $\overline{\text{OE}}$ or $\overline{\text{CS}}$ de-assertion until the memory data outputs enter high-impedance (`Hi-Z`).
* **Write Cycle Time ($t_{WC}$) & Write Pulse Width ($t_{WP}$):** Minimum duration `ADDR` and `DATA` must remain stable around the write-enable ($\overline{\text{WE}}$) strobe to reliably overwrite the target cell.

### 10.1.4 Volatile vs. non-volatile

* **Volatile Memory:** Retains stored binary data *only* while continuous power ($V_{DD}$) is applied; data is lost upon power removal (e.g., Flip-Flops, SRAM, DRAM).
* **Non-Volatile Memory (NVM):** Retains stored data indefinitely without external power via physical charge trapping, permanent fuse links, or magnetic/phase-change states (e.g., Mask ROM, PROM, EPROM, EEPROM, NOR/NAND Flash, MRAM).

---

## 10.2 Semiconductor Memory Types

### 10.2.1 ROM family

**Read-Only Memory (ROM)** stores permanent or semi-permanent lookup tables, firmware bootloaders, and microcode:

1. **Mask ROM:** Programmed permanently during semiconductor fabrication via custom photolithography masks defining transistor connections; lowest unit cost at massive volume, zero field reprogrammability.
2. **PROM (Programmable ROM):** Manufactured with all bits at `1` (or `0`); programmed once by the user using a high-current pulse to permanently blow polysilicon/nichrome fuses or rupture anti-fuses (**One-Time Programmable, OTP**).
3. **EPROM (Erasable PROM):** Stores charge on an electrically isolated **floating-gate MOSFET** via hot-electron injection; erased bulk-wise by exposing a quartz window on the package to intense **ultraviolet (UV) light** for $15\text{--}20$ minutes.
4. **EEPROM (Electrically Erasable PROM):** Uses a thinner tunnel oxide allowing individual bytes to be erased and reprogrammed **electrically in-circuit** via Fowler-Nordheim tunneling ($10^5\text{--}10^6$ write endurance cycles).
5. **Flash Memory:** High-density block-erasable floating-gate/charge-trap NVM:
   * **NOR Flash:** Cells connected in parallel like a NOR gate; supports fast random byte-level reads (**Execute-In-Place, XIP** for microcontroller firmware), slower erase/write, lower density.
   * **NAND Flash:** Cells connected in series strings like a NAND gate; ultra-high density (3D multi-layer stacks, QLC/TLC multi-bit-per-cell), fast sequential page reads/writes, requires block-level erasure and controller ECC.

### 10.2.2 SRAM

**Static Random-Access Memory (SRAM)** stores each bit in a **6-transistor (6T) bistable latch** consisting of two cross-coupled CMOS inverters ($M_1\text{--}M_4$) and two NMOS access pass-transistors ($M_5, M_6$) controlled by the **Wordline (`WL`)** and connected to complementary **Bitlines (`BL` and $\overline{\text{BL}}$)**:

![Figure 10.2](./assets/Figure-10.2.png)
> *Figure 10.2: Transistor-level schematics comparing a 6-transistor (6T) Static RAM (SRAM) cell (cross-coupled inverters plus two access NMOS transistors) against a 1-transistor, 1-capacitor (1T1C) Dynamic RAM (DRAM) cell.*

* **Read Operation:** Both `BL` and $\overline{\text{BL}}$ are precharged to $V_{DD}$. Asserting `WL = 1` turns ON $M_5$ and $M_6$; whichever side stores `0` pulls its bitline slightly downward ($\Delta V \approx 50\text{--}100\text{ mV}$), which a fast differential **sense amplifier** detects and amplifies to full rail swing without disturbing the stored state (**non-destructive read**).
* **Write Operation:** Write drivers force one bitline to $V_{DD}$ and the other to $\text{GND}$; asserting `WL = 1` overpowers the weak pull-up PMOS of the cell, flipping the cross-coupled inverters.
* **Characteristics:** Requires no periodic refresh, offers sub-nanosecond speed, consumes low standby power, but requires $6$ transistors per bit ($\approx 100\text{--}150 F^2$ area), limiting capacity.

### 10.2.3 DRAM

**Dynamic Random-Access Memory (DRAM)** achieves $10\times\text{--}20\times$ higher density than SRAM by storing each bit as electrical charge $Q = C_{\text{cell}} V$ on a tiny trench or stacked capacitor ($C_{\text{cell}} \approx 20\text{--}30\text{ fF}$) accessed through a **single NMOS transistor (1T1C cell)**:

* **Destructive Read & Write-Back:** Precharging `BL` to $V_{DD}/2$ and asserting `WL = 1` shares charge between $C_{\text{cell}}$ and the much larger bitline capacitance $C_{\text{BL}}$, producing a tiny voltage perturbation:

$$\Delta V = \pm \frac{V_{DD}}{2} \left(\frac{C_{\text{cell}}}{C_{\text{cell}} + C_{\text{BL}}}\right)$$

A sense amplifier amplifies $\Delta V$ to $0\text{ V}$ or $V_{DD}$ and immediately drives the full voltage back onto `BL` while `WL` is still HIGH to restore the discharged cell capacitor.

* **Periodic Refresh:** Because subthreshold leakage through the access transistor drains $C_{\text{cell}}$ within milliseconds, every DRAM row must be read and rewritten (**refreshed**) at least once every **$64\text{ ms}$** (or $32\text{ ms}$ at elevated temperatures).

### 10.2.4 DRAM organization

To minimize package pin count, DRAM multiplexes **Row Address** and **Column Address** onto the same physical address pins (`A[n-1:0]`) using two strobes: **Row Address Strobe ($\overline{\text{RAS}}$)** and **Column Address Strobe ($\overline{\text{CAS}}$)**:

1. **ACTIVATE (`RAS`):** Opens an entire row (**page**, typically $8\text{ KB}\text{--}16\text{ KB}$) across a **Bank** into the row buffer (sense amplifiers), incurring row-to-column delay $t_{RCD}$.
2. **READ / WRITE (`CAS`):** Accesses columns within the already-open row buffer at high speed (column latency $t_{CL}$).
3. **PRECHARGE (`PRE`):** Writes the open row back to the storage array and precharges bitlines to $V_{DD}/2$ ($t_{RP}$) before opening a different row in the same bank.
4. **Hierarchy:** Channel $\to$ DIMM $\to$ Rank $\to$ Chip $\to$ Bank Group $\to$ Bank $\to$ Row $\times$ Column array.

### 10.2.5 SDRAM, DDR1-DDR5, LPDDR, GDDR, HBM

* **SDRAM (Synchronous DRAM):** Synchronizes all control/address/data transfers to an external clock edge and pipelines internal bank accesses in bursts.
* **DDR1–DDR5 (Double Data Rate SDRAM):** Transfers data on **both the rising and falling edges** of the data strobe (`DQS`), doubling I/O bandwidth per clock cycle. Successive generations increase internal **prefetch width** ($2n$ in DDR1, $4n$ in DDR2, $8n$ in DDR3/DDR4, $16n$ in DDR5) while lowering core/I/O supply voltage ($2.5\text{ V} \to 1.1\text{ V}$) and adding on-die ECC (DDR5).
* **LPDDR (Low-Power DDR):** Optimized for mobile/battery devices with deep sleep states, temperature-compensated refresh, and narrower channels ($16\text{--}32$ bits).
* **GDDR (Graphics DDR):** Wide-interface, ultra-high-clock-rate DRAM engineered for high-throughput GPU frame buffers.
* **HBM (High Bandwidth Memory):** Vertically stacks multiple DRAM dies using **Through-Silicon Vias (TSVs)** atop a logic base die connected via a silicon interposer, providing ultra-wide $1024$-bit to $4096$-bit buses at low energy per bit.

### 10.2.6 Register files

A **register file** is a small, ultra-fast multi-ported SRAM array inside a CPU core (e.g., $32 \times 64$-bit registers in RISC-V/MIPS) supporting **simultaneous parallel reads and writes** within a single clock cycle (typically **2 independent Read Ports** and **1 Write Port**). Each cell adds dedicated read wordlines and read bitlines isolated via buffer transistors so multiple instructions can read operands concurrently without disturbing cell state.

### 10.2.7 CAM

A **Content-Addressable Memory (CAM)** (or associative memory) reverses standard RAM addressing: instead of supplying an address to retrieve data, the system supplies a **search data word** (`KEY`), and the CAM compares `KEY` simultaneously in parallel against **every stored entry** in a single clock cycle, outputting the **matching address** (`MATCH_ADDR`) and a `MATCH_FOUND` flag.

* **Ternary CAM (TCAM):** Each cell can store `0`, `1`, or **`X` (Don't-Care mask)**, making TCAMs indispensable in **Translation Lookaside Buffers (TLBs)** and high-speed network router IP lookup tables.

---

## 10.3 Interfacing Memory

### 10.3.1 Address decoding

When interfacing $M$ memory devices to a processor with an $n$-bit address bus ($2^n$ total byte addresses), the address bus is split into:

* **Lower Address Bits (`A[k-1:0]`):** Wired in parallel to the internal address pins of every memory chip to select a location inside the chip ($2^k$ locations).
* **Upper Address Bits (`A[n-1:k]`):** Fed into an **Address Decoder** (Section 5.4.4) generating mutually exclusive active-low Chip Select signals ($\overline{\text{CS}_0}, \overline{\text{CS}_1}, \dots$) so at most one chip responds to any bus transaction:
  * **Full (Exhaustive) Decoding:** Uses *all* upper address bits (`A[n-1:k]`); every physical memory byte maps to strictly one unique address.
  * **Partial (Incomplete) Decoding:** Ignores one or more upper address lines to save decoding gates; creates **aliased (mirrored) address ranges** where the same physical memory appears at multiple addresses.

### 10.3.2 Expansion

Building a memory system larger than available single IC capacities requires two orthogonal expansion techniques:

![Figure 10.3](./assets/Figure-10.3.png)
> *Figure 10.3: Memory array expansion using* $1\text{K} \times 4$ *SRAM chips: (a) Word-width expansion to* $1\text{K} \times 8$ *(shared address and* $\overline{\text{CS}}$*, split data nibbles); (b) Address-capacity expansion to* $2\text{K} \times 4$ *(decoded MSB address line driving separate* $\overline{\text{CS}_0}$ *and* $\overline{\text{CS}_1}$*, shared data bus).*

1. **Word-Width Expansion ($2^k \times w \to 2^k \times (M \cdot w)$):** Connect `ADDR`, $\overline{\text{CS}}$, $\overline{\text{WE}}$, and $\overline{\text{OE}}$ in parallel to all $M$ chips, and partition the wide data bus across the chips (Chip 0 drives `D[w-1:0]`, Chip 1 drives `D[2w-1:w]`, etc.).
2. **Address-Capacity Expansion ($2^k \times w \to (M \cdot 2^k) \times w$):** Connect the $w$-bit data bus, lower $k$ address lines, $\overline{\text{WE}}$, and $\overline{\text{OE}}$ in parallel across all $M$ chips, and use an $\lceil \log_2 M \rceil$-to-$M$ decoder on the upper address bits to drive each chip's individual $\overline{\text{CS}_i}$ pin.

### 10.3.3 Memory map

A **system memory map** is a tabular specification partitioning the processor's entire linear address space (e.g., `0x0000_0000` to `0xFFFF_FFFF` for a 32-bit address bus) among Boot ROM, Flash, Main SRAM/DRAM, and Memory-Mapped I/O (MMIO) peripheral registers, specifying exact start/end hexadecimal addresses and access permissions.

### 10.3.4 Endianness and alignment

Multi-byte words ($16$-bit half-words, $32$-bit words, $64$-bit double-words) stored in byte-addressable memory follow one of two byte-ordering conventions:

* **Little-Endian (x86, RISC-V, default ARM):** Stores the **Least Significant Byte (LSB)** at the **lowest memory address** ($A$), and the MSB at $A + 3$.
* **Big-Endian (Network protocols, classic Motorola 68k, IBM mainframe):** Stores the **Most Significant Byte (MSB)** at the **lowest memory address** ($A$), and the LSB at $A + 3$.
* **Memory Alignment:** A $w$-byte data item is **naturally aligned** if its starting byte address $A$ satisfies $A \bmod w = 0$ (e.g., 32-bit words start at addresses ending in `0x0, 0x4, 0x8, 0xC`). Unaligned accesses span two physical memory words/cache lines, requiring two bus cycles or hardware alignment shifters.

### 10.3.5 Handshaking and wait states

When a fast CPU accesses a slow peripheral or memory device whose access time $t_{AA}$ exceeds one processor clock period $T_{\text{clk}}$:

* **Fixed Wait States:** The memory controller automatically stretches the bus cycle by $N_{\text{wait}}$ extra clock cycles (`T_wait`).
* **Closed-Loop Handshaking (`READY` / `WAIT`):** The target slave device holds an active-low `WAIT` (or de-asserts `READY`) until its internal read/write completes, signaling the CPU to latch `DATA` and terminate the bus cycle.

### 10.3.6 Hardware FIFOs and stacks

* **Hardware FIFO (First-In, First-Out Queue):** Built from dual-port SRAM with a **Write Pointer (`WPTR`)** and **Read Pointer (`RPTR`)** incrementing modulo buffer depth $D$. Status flags `EMPTY` (`WPTR == RPTR`) and `FULL` (`WPTR + 1 == RPTR`, or tracked via an extra wrap bit / occupancy counter) prevent underflow and overflow—essential for buffering bursty I/O and crossing asynchronous clock domains.
* **Hardware Stack (LIFO — Last-In, First-Out):** Controlled by a **Stack Pointer (`SP`)** that increments/decrements on `PUSH` and decrements/increments on `POP`.

---

## 10.4 Cache Memory

A **cache** is a small, high-speed SRAM buffer placed between the CPU and slow main DRAM that exploits statistical patterns in program memory accesses to keep frequently used data close to the processor.

### 10.4.1 Locality

Caches succeed because real programs obey the **Principle of Locality**:

1. **Temporal Locality:** If memory location $A$ is referenced at time $t$, it is highly likely to be referenced again in the near future (e.g., loop counters, local variables, repeatedly called functions).
2. **Spatial Locality:** If memory location $A$ is referenced at time $t$, nearby memory locations $A \pm \Delta$ are highly likely to be referenced soon (e.g., sequential instruction fetch, array traversal). Caches exploit spatial locality by transferring contiguous multi-byte blocks called **cache lines (blocks)** (typically $64\text{ bytes}$) rather than single bytes.

### 10.4.2 Placement

Given a cache of total data capacity $C$ bytes divided into $B$-byte cache lines ($N_{\text{blocks}} = C / B$), three mapping geometries govern where a main-memory block can reside:

![Figure 10.4](./assets/Figure-10.4.png)
> *Figure 10.4: Comparison of the three cache block placement architectures—Direct-Mapped ($1$-way), $N$-Way Set-Associative, and Fully Associative—showing address breakdown into Tag, Index, and Block Offset fields.*

1. **Direct-Mapped Cache ($1$-Way):** Each main-memory block maps to **strictly one** cache line index:

$$\text{Cache Index} = (\text{Block Address}) \bmod N_{\text{blocks}}$$

Fastest hit latency and lowest tag comparator hardware, but prone to severe **conflict misses** when two active addresses map to the same index.

2. **Fully Associative Cache ($N_{\text{blocks}}$-Way):** A memory block can be placed in **any** cache line in the entire cache. Eliminates conflict misses completely, but requires parallel tag comparators across *every* cache line (practical only for small structures like TLBs).
3. **$W$-Way Set-Associative Cache:** Partitions the cache into $S = \frac{C}{B \cdot W}$ **sets**, each holding $W$ cache lines (**ways**). A memory block maps to a unique set $\text{Set Index} = (\text{Block Address}) \bmod S$, and may occupy any of the $W$ ways within that set (searched in parallel by $W$ tag comparators).

### 10.4.3 Address breakdown

An $n$-bit physical byte address is partitioned from MSB to LSB into three bit fields:

$$\underbrace{\text{Tag } (t \text{ bits})}_{\text{Upper bits}} \;\Big|\; \underbrace{\text{Set Index } (s \text{ bits})}_{\text{Selects set}} \;\Big|\; \underbrace{\text{Byte / Block Offset } (b \text{ bits})}_{\text{Selects byte within line}}$$

where:

$$b = \log_2(\text{Block Size } B), \qquad s = \log_2(\text{Number of Sets } S), \qquad t = n - s - b$$

Each cache line stores its $t$-bit **Tag**, a **Valid bit (`V`)** (cleared on reset), a **Dirty bit (`D`)** (for write-back caches), and the $B$-byte data payload.

### 10.4.4 Replacement

In a $W$-way set-associative or fully associative cache, when all $W$ ways in a target set are valid and a cache miss occurs, a **replacement policy** selects the victim way to evict:

* **LRU (Least Recently Used):** Evicts the way that has gone longest without being accessed; exploits temporal locality best, exact for $W=2$, approximated via **Pseudo-LRU (PLRU)** binary trees for $W \ge 4$.
* **FIFO (First-In, First-Out):** Evicts the oldest loaded block regardless of recent accesses.
* **Random:** Selects a victim way via a pseudo-random LFSR; simple hardware and avoids pathological worst-case patterns.

### 10.4.5 Write policies

* **On a Write Hit:**
  * **Write-Through:** Updates both the cache line and main DRAM immediately on every write; keeps memory always coherent and requires no Dirty bit, but consumes high memory bus bandwidth (mitigated with a **Write Buffer**).
  * **Write-Back:** Updates *only* the cache line and sets its **Dirty bit (`D = 1`)**; the modified line is written back to main DRAM *only* when evicted later, dramatically reducing memory traffic.
* **On a Write Miss:**
  * **Write-Allocate (Fetch-on-Write):** Loads the missed block from DRAM into the cache first, then performs the write in cache (paired typically with Write-Back).
  * **No-Write-Allocate (Write-Around):** Writes directly to main DRAM bypassing the cache (paired typically with Write-Through).

### 10.4.6 Performance

Cache efficiency is quantified by **Hit Rate ($h$)**, **Miss Rate ($m = 1 - h$)**, and **Average Memory Access Time (AMAT)**:

$$\text{AMAT} = t_{\text{hit}} + \text{Miss Rate} \times \text{Miss Penalty}$$

For a multi-level hierarchy (L1 + L2 + Main Memory):

$$\text{AMAT} = t_{\text{hit, L1}} + m_{\text{L1}} \left(t_{\text{hit, L2}} + m_{\text{L2}} \times t_{\text{penalty, DRAM}}\right)$$

### 10.4.7 Miss types

Cache misses are classified into the **Three Cs** (plus Coherence misses in multiprocessors):

1. **Compulsory (Cold) Misses:** First-ever access to a memory block that has never been in the cache (unavoidable unless prefetched).
2. **Capacity Misses:** Occur because the working set of the program exceeds the total cache capacity $C$, forcing blocks to be evicted and later reloaded.
3. **Conflict (Collision) Misses:** Occur in direct-mapped or set-associative caches when multiple active blocks map to the exact same set index even though free space exists in other sets (eliminated by higher associativity $W$).

### 10.4.8 Coherence

In multi-core processors where each core possesses its own private L1/L2 cache, updating a shared variable in Core 0's cache leaves stale copies in Core 1's cache. Hardware **snooping protocols** enforce **cache coherence** (single-writer, multiple-reader invariant) over a shared broadcast interconnect:

* **MESI Protocol:** Tags every cache line with one of four states:
  * **M (Modified):** Present *only* in this cache, dirty ($D=1$, differs from main DRAM); this cache must supply data on remote reads.
  * **E (Exclusive):** Present *only* in this cache, clean ($D=0$, matches DRAM); can transition silently to `M` on a local write without bus traffic.
  * **S (Shared):** Clean copy potentially cached in two or more cores simultaneously.
  * **I (Invalid):** Cache line is invalid / stale.

---

## 10.5 Virtual Memory

**Virtual memory** decouples the software **Virtual Address Space (VAS)** seen by each user process from the physical DRAM chips installed on the board, enabling isolated multitasking, memory protection, and programs larger than physical RAM.

### 10.5.1 Pages and page tables

Both virtual and physical memory are partitioned into fixed-size contiguous blocks called **pages** (typically $4\text{ KB} = 2^{12}\text{ bytes}$, or huge pages of $2\text{ MB}$ / $1\text{ GB}$):

* **Virtual Address Breakdown:** Split into a **Virtual Page Number (`VPN`)** and a **Page Offset** (lowest $12$ bits for a $4\text{ KB}$ page, passed through unchanged).
* **Page Table:** A per-process data structure stored in main memory and indexed by `VPN`. Each **Page Table Entry (PTE)** contains the corresponding **Physical Page Number (`PPN`)** (frame number) plus permission/status bits (`Valid`, `Read`, `Write`, `Execute`, `User/Supervisor`, `Dirty`, `Accessed`).
* **Multi-Level (Hierarchical) Page Tables:** Because a flat 64-bit page table would occupy petabytes, modern architectures (x86-64, RISC-V Sv39/Sv48) split the `VPN` into 3 or 4 chunks indexing a tree of sparse page tables rooted at a hardware **Page Table Base Register (`CR3` / `satp`)**, allocating memory only for active address regions.

### 10.5.2 TLB

Walking a 4-level page table in main DRAM on every memory instruction would multiply memory latency by $5\times$. The **Translation Lookaside Buffer (TLB)** is a small, ultra-fast hardware **fully associative (or high-associativity) cache** inside the **Memory Management Unit (MMU)** that caches recent `VPN -> PPN` translations so address translation completes in $< 1$ clock cycle.

![Figure 10.5](./assets/Figure-10.5.png)
> *Figure 10.5: Virtual-to-physical address translation flow through the Translation Lookaside Buffer (TLB) and multi-level hardware Page Table Walker, showing Page Offset preservation and Page Fault exception path.*

### 10.5.3 Protection

The MMU checks PTE permission flags (`R/W/X`, `User/Kernel`) on every memory access in parallel with TLB lookup. Any unauthorized access (such as user-mode code writing to a read-only code page or executing data memory) immediately aborts the instruction and raises a hardware **Protection Fault (Segmentation Fault)** trap to the operating system.

### 10.5.4 Page faults

When a virtual page's PTE has `Valid = 0` (meaning the page currently resides on secondary SSD/disk storage or has not yet been allocated), the MMU triggers a **Page Fault exception**:

1. The CPU suspends the faulting instruction and traps into the OS kernel page-fault handler.
2. The OS allocates a free physical DRAM frame (evicting a dirty victim page to swap storage if DRAM is full), loads the required $4\text{ KB}$ page from SSD into DRAM via DMA, updates the PTE (`PPN` and `Valid = 1`), and restarts the faulting instruction.

---


![Figure 10.7](./assets/Figure-10.7.png)
> *Figure 10.7: Cache memory address breakdown (`Tag | Index | Block Offset`) comparing direct-mapped versus $N$-way set-associative tag lookup.*

## 10.6 Reliability and Auxiliary Storage

### 10.6.1 ECC memory (SECDED)

Alpha particles and cosmic-ray neutrons striking silicon can flip stored capacitor charges or SRAM latch states (**Soft Errors / Single-Event Upsets, SEU**). Enterprise servers use **Error-Correcting Code (ECC) DIMMs** (e.g., $72$-bit wide buses storing $64$ data bits + $8$ check bits) implementing **SECDED (Single-Error Correction, Double-Error Detection)** via an extended Hamming code ($d_{\min} = 4$, Section 1.6.7):

* Automatically corrects any 1-bit error on the fly without crashing the system, and raises an uncorrectable machine-check interrupt if a 2-bit error occurs.

### 10.6.2 DRAM refresh and memory controllers

Because DRAM cells lose charge continuously, the **DRAM Memory Controller** schedules periodic **Auto-Refresh (`REF`)** commands:

* For $8{,}192$ rows requiring refresh every $64\text{ ms}$, the controller issues one refresh command every $t_{REFI} = 64\text{ ms} / 8192 = 7.8\text{ }\mu\text{s}$ (staggered across banks via **per-bank refresh** in modern DDR4/DDR5/LPDDR to minimize stall latency).
* The memory controller also reorders queued read/write requests (**FR-FCFS: First-Ready, First-Come-First-Served**) to maximize open-row page hits and minimize costly row precharge/activate turnaround penalties.

### 10.6.3 Flash/SSD controllers: wear leveling, ECC

NAND Flash suffers from physical oxide degradation after $10^3\text{--}10^5$ program/erase (P/E) cycles and cannot overwrite pages in place without erasing an entire multi-megabyte erase block first. An SSD controller runs a **Flash Translation Layer (FTL)** performing:

* **Wear Leveling:** Remaps logical block addresses (`LBA`) across physical flash blocks so write/erase cycles distribute evenly across the entire die.
* **Garbage Collection & TRIM:** Consolidates valid pages out of fragmented blocks before erasing them.
* **Strong ECC (BCH / LDPC):** Corrects dozens of raw bit errors per kilobyte caused by multi-level cell voltage drift.

### 10.6.4 Magnetic disk and optical storage

* **Magnetic Hard Disk Drives (HDD):** Store bits as magnetic domain orientations on spinning ferromagnetic platters read/written by flying inductive/magnetoresistive heads; total access latency equals $\text{Seek Time (arm movement)} + \text{Rotational Latency } (\frac{1}{2 \cdot \text{RPM}}) + \text{Transfer Time}$.
* **Optical Storage (CD / DVD / Blu-ray):** Encodes binary transitions via microscopic pits and lands (or phase-change crystalline/amorphous spots) read by focused semiconductor laser reflectance.

### 10.6.5 Memory interleaving

**Memory interleaving** distributes consecutive memory words across $M$ independent memory banks (`Bank = Word Address mod M`) so sequential burst accesses overlap across all $M$ banks simultaneously, multiplying effective sustained memory bandwidth by up to $M\times$ despite slow single-bank cycle times.

### 10.6.6 Memory timing diagrams

Synchronous DRAM timing diagrams specify latency sequences in clock cycles—commonly summarized on DIMM datasheets as **`CL - tRCD - tRP - tRAS`** (e.g., `16-18-18-38`):

* **`CL` ($t_{CL}$ — CAS Latency):** Cycles from `READ` command to first valid data beat on `DQ`.
* **`tRCD` (RAS-to-CAS Delay):** Minimum cycles between `ACTIVATE` (row open) and `READ`/`WRITE` (column access).
* **`tRP` (Row Precharge Time):** Minimum cycles between `PRECHARGE` (row close) and next `ACTIVATE` to a different row in the same bank.
* **`tRAS` (Row Active Time):** Minimum cycles a row must stay open between `ACTIVATE` and `PRECHARGE` to ensure full charge restoration.

---

![Figure 10.6](./assets/Figure-10.6.png)
> *Figure 10.6: Hamming $(7,4)$ Error-Correcting Code (ECC) parity-bit layout ($P_1, P_2, P_4$) and syndrome-based single-bit error correction logic.*


[[INDEX|← Syllabus]] | [[09-Timing-Synchronization-And-Clocking|← Previous]] | [[11-Programmable-Logic-Devices|Next →]] | [[CHEATSHEET|Cheat Sheet]]
