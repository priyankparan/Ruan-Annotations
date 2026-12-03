---
subject: "Digital Electronics"
topic: 11
status: figures-pending
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[10-Memory-Systems|← Previous]] | [[12-Hardware-Description-Languages|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 11. Programmable Logic Devices

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Programmable Logic Devices))
    Fixed-Architecture Devices
      ROM as Combinational Logic
      Programmable Logic Array PLA
      PAL and GAL Architectures
      SPLD and CPLD Hierarchy
      PLA Program Table Format
    FPGAs
      Look-Up Tables LUTs
      Configurable Logic Cells
      Programmable Routing Fabric
      Dedicated Hard Blocks
      Configuration Bitstream
      FPGA vs ASIC vs MCU
    FPGA Design Flow
      RTL to Bitstream Pipeline
      Timing and Physical Constraints
      Utilization and Timing Reports
      Hardware Inference Rules
    Sequential PLDs and ASIC Styles
      Registered PLDs and Macrocells
      State Machines in PLDs
      ROM vs LUT Implementation
      Gate Array Standard Cell Full Custom
```

## 11.1 Fixed-Architecture Devices

Before the emergence of multi-million-gate Field-Programmable Gate Arrays (FPGAs), discrete SSI/MSI glue logic on printed circuit boards was consolidated into **Simple Programmable Logic Devices (SPLDs)**—regular two-level **AND-OR** arrays whose fuse or floating-gate interconnections could be programmed by the user to implement custom Sum-of-Products (SOP) equations.

### 11.1.1 ROM as logic

A $2^n \times m$ Read-Only Memory (ROM) consists of a **fixed** $n$-to-$2^n$ binary decoder (generating all $2^n$ minterms $m_0, \dots, m_{2^n - 1}$) driving a **programmable** $2^n \times m$ OR array. Consequently, a $2^n \times m$ ROM directly implements **any** set of $m$ arbitrary Boolean functions of $n$ input variables by storing their complete truth tables:

$$
F_j(x_{n-1}, \dots, x_0) = \sum_{i=0}^{2^n - 1} d_{i,j} \cdot m_i \quad \text{for } j = 0, 1, \dots, m-1
$$

where $d_{i,j} \in \{0, 1\}$ is the bit stored at row $i$, column $j$.

* **Advantage:** Zero Boolean minimization required; handles dense, unsimplifiable functions (such as multi-bit parity or cryptographic S-boxes) effortlessly.
* **Limitation:** Array size doubles with every additional input variable ($\mathcal{O}(2^n)$), making ROMs exponentially wasteful for sparse functions with wide input vectors ($n > 16$).

### 11.1.2 PLA

A **Programmable Logic Array (PLA)** overcomes the exponential minterm explosion of a ROM by making **both** the AND plane and the OR plane user-programmable:

* An $n$-input, $p$-product-term, $m$-output PLA contains $2n$ vertical true/complement input lines feeding $p$ programmable horizontal **AND** gates (generating up to $p$ arbitrary product terms $P_1, \dots, P_p$), which in turn feed $m$ programmable vertical **OR** gates (plus optional XOR output polarity inverters):

$$
P_k = \prod_{i \in \mathcal{A}_k} x_i \prod_{j \in \mathcal{B}_k} \overline{x_j}, \qquad F_r = \left(\sum_{k \in \mathcal{C}_r} P_k\right) \oplus \text{POL}_r
$$

* Because product terms are generated once in the AND plane and can be shared across multiple outputs in the OR plane, multi-output Espresso/Quine-McCluskey minimization directly minimizes the required product-term count $p$.

### 11.1.3 PAL/GAL

Because programming two cascaded fuse arrays made PLAs slower and more expensive to manufacture, Monolithic Memories introduced **Programmable Array Logic (PAL)** with a **programmable AND array** driving a **fixed OR array**:

* Each output OR gate receives a fixed allocation of dedicated product terms (typically $4$ to $8$ AND gates per output) that cannot be shared across outputs.
* Eliminating the second programmable fuse plane cut propagation delay roughly in half ($5\text{ ns}\text{--}15\text{ ns}$) and simplified programming.
* **GAL (Generic Array Logic):** Developed by Lattice Semiconductor (e.g., `GAL16V8`, `GAL22V10`), GALs replaced one-time-programmable bipolar fuses with **EEPROM floating-gate cells** (enabling instant electrical erasure and reprogramming) and introduced configurable **Output Logic Macrocells (OLMCs)** capable of emulating almost any legacy PAL device.

![Figure 11.1](./assets/Figure-11.1.png)
> *Figure 11.1: Structural comparison of two-level fixed-architecture programmable devices: (a) PROM (fixed AND decoder, programmable OR), (b) PLA (programmable AND, programmable OR), and (c) PAL (programmable AND, fixed OR).*

| Device Type | AND Array | OR Array | Product-Term Sharing | Reprogrammability | Speed & Cost |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PROM** | Fixed (full $2^n$ decoder) | Programmable | All $2^n$ minterms shared | Mask / OTP / UV / Flash | Exponential area in $n$ |
| **PLA** | Programmable | Programmable | Full sharing across outputs | OTP / Mask | Slower (two fuse planes) |
| **PAL** | Programmable | Fixed | None (dedicated per output) | OTP (bipolar fuses) | Fast, low cost |
| **GAL** | Programmable | Fixed + OLMC | None (dedicated per output) | Electrically erasable (EEPROM) | Fast, reusable |

### 11.1.4 SPLD/CPLD

* **SPLD (Simple PLD):** Single PAL, GAL, or PLA chip containing up to $\sim 20$ macrocells and $\sim 100\text{--}500$ equivalent gates; exhibits deterministic single-pass pin-to-pin delay.
* **CPLD (Complex PLD):** Integrates multiple SPLD-like **Function Blocks (FBs / LABs)** ($4$ to $64$ PAL blocks) around a central **Programmable Interconnect Matrix (PIM / Switch Matrix)** and I/O blocks on a single non-volatile (EEPROM/Flash) chip:
  * Supports $1{,}000$ to $50{,}000$ equivalent gates.
  * Retains **instant-on non-volatility** (boots immediately at power-up with no external configuration memory) and **deterministic, predictable routing delay** (every signal traversing the central crossbar experiences uniform delay), making CPLDs ideal for glue logic, power-sequencing controllers, and boot arbiters.

![Figure 11.2](./assets/Figure-11.2.png)
> *Figure 11.2: Architecture of a Complex Programmable Logic Device (CPLD) showing multiple PAL-like Function Blocks surrounding a central Programmable Interconnect Matrix (PIM) and I/O blocks.*

### 11.1.5 PLA table format

A **PLA program table** specifies the fuse connections of an $n$-input, $m$-output PLA concisely in ASCII tabular form:

* **Input Columns ($n$ bits):** Each entry in a product-term row is `1` (connect true literal $x_i$), `0` (connect complemented literal $\overline{x_i}$), or `-` (disconnect both, omitting variable $x_i$ from the product term).
* **Output Columns ($m$ bits):** Each entry is `1` (connect product term to output OR gate) or `-` / `0` (no connection), with an optional header line specifying output inversion polarity (`T` for active-high true, `C` for active-low complemented).

## 11.2 FPGAs

A **Field-Programmable Gate Array (FPGA)** abandons coarse two-level AND-OR planes in favor of a fine-grained two-dimensional sea of tens of thousands to millions of small programmable logic blocks embedded within a hierarchical programmable routing fabric.

### 11.2.1 LUTs

Modern SRAM-based FPGAs implement arbitrary combinational logic using **$k$-input Look-Up Tables ($k$-LUTs)** (typically $k = 4$ or $k = 6$):

* A $k$-LUT is a $2^k \times 1$-bit configuration SRAM memory coupled to a $2^k$-to-1 multiplexer tree whose select lines are the $k$ logic inputs $(x_{k-1}, \dots, x_0)$.
* During device configuration, the $2^k$ truth-table output bits of the target Boolean function are loaded into the LUT's SRAM cells.
* **Key Advantage:** A $6$-LUT implements **any** of the $2^{64}$ possible 6-variable Boolean functions (including XOR parity trees and multiplexers) with **constant propagation delay** independent of function complexity.

### 11.2.2 Logic cells

The fundamental repeating tile of an FPGA—called a **Configurable Logic Block (CLB)** (AMD/Xilinx) or **Logic Array Block (LAB)** (Intel/Altera)—groups several **Logic Elements / Slices**, each containing:

1. One or two **$k$-LUTs** (fracturable $6$-LUTs can split into two $5$-LUTs sharing inputs).
2. **Dedicated Fast Carry-Chain Logic:** Hardwired MUX-XOR carry paths running vertically between adjacent slices to build high-speed Ripple/Carry-Lookahead adders and counters without consuming general routing fabric.
3. **Storage Elements (Flip-Flops / Latches):** Edge-triggered D flip-flops with programmable clock enable (`CE`), synchronous/asynchronous reset (`SR`), and a bypass MUX allowing the LUT output to exit either combinationally or sequentially.

![Figure 11.3](./assets/Figure-11.3.png)
> *Figure 11.3: Internal architecture of an FPGA Logic Element / Slice containing a $k$-input Look-Up Table (LUT), dedicated fast carry-chain logic, a configurable D flip-flop, and routing output multiplexers.*

### 11.2.3 Routing

Over **$70\%\text{--}80\%$ of FPGA silicon area and path delay** resides in the programmable interconnect fabric rather than the LUTs:

* **Island-Style Routing Architecture:** Logic blocks sit in a 2D grid surrounded by horizontal and vertical **routing channels** containing segmented metal wires of varying lengths (single-hop, hex, long global lines).
* **Connection Boxes (CB):** Programmable pass-transistor / multiplexer switches linking CLB pins to adjacent channel tracks.
* **Switch Boxes (SB):** Programmable routing matrices at channel intersections allowing signals to turn $90^\circ$ or continue straight across the die.
* **Global Clock Networks:** Dedicated low-skew H-tree clock spine buffers (`BUFG`) driving flip-flop clock pins directly.

### 11.2.4 Hard blocks

Implementing wide multipliers, large memories, or multi-gigabit serial transceivers out of general-purpose LUTs is slow and area-inefficient. Modern FPGAs embed specialized silicon **Hard IP Blocks** directly into columns of the fabric:

* **Block RAM (BRAM) & UltraRAM:** Dedicated dual-port synchronous SRAM blocks ($18\text{ Kb}$ / $36\text{ Kb}$ / $288\text{ Kb}$) configurable as single/dual-port RAMs, ROMs, or hardware FIFOs.
* **DSP Slices:** Hardwired high-speed Multiply-Accumulate engines (e.g., $27 \times 18$-bit or $25 \times 18$-bit multipliers + pre-adders + 48-bit accumulators) running at $> 500\text{ MHz}$.
* **Clock Management Tiles:** On-chip PLLs and MMCMs/DLLs for frequency synthesis and phase alignment.
* **High-Speed I/O & Transceivers:** DDR memory PHYs, PCIe controllers, and multi-gigabit SerDes lanes ($10\text{--}112\text{ Gbps}$).

### 11.2.5 Configuration

Because standard FPGAs store all LUT contents and routing switch states in volatile **SRAM configuration cells**, the FPGA loses its hardware personality whenever power is removed:

* At power-up, an on-chip configuration controller reads a binary **bitstream** (`.bit` file) from an external non-volatile **SPI QSPI Flash memory** (or via JTAG / processor host) and shifts millions of configuration bits into the SRAM configuration grid before releasing global reset.
* *(Note: Flash-based FPGAs such as Microchip PolarFire store configuration directly in non-volatile floating-gate switches, offering instant-on operation and immunity to neutron-induced configuration SEU bit-flips.)*

### 11.2.6 FPGA vs. ASIC vs. MCU

| Metric | Microcontroller (MCU) | FPGA | Standard-Cell ASIC |
| :--- | :--- | :--- | :--- |
| **Execution Paradigm** | Sequential instruction fetch-execute | Massively parallel spatial hardware | Massively parallel spatial hardware |
| **Non-Recurring Engineering (NRE)** | Very low (software firmware only) | Low (HDL synthesis + dev board) | Extremely high ($\$1\text{M}\text{--}\$50\text{M}+$ masks) |
| **Unit Cost at High Volume** | Very low ($\$0.50\text{--}\$10$) | High ($\$10\text{--}\$5{,}000+$ per chip) | Very low at millions of units |
| **Reconfigurability** | Firmware flash update | Full hardware reconfiguration in field | Fixed permanently in silicon |
| **Clock Speed & Energy Efficiency** | Low throughput, low power | Moderate speed ($200\text{--}800\text{ MHz}$), $10\times$ power overhead | Maximum speed ($1\text{--}5\text{ GHz}$), highest energy efficiency |
| **Time-to-Market** | Weeks | Weeks to months | $12\text{--}24$ months |

## 11.3 FPGA Design Flow

Translating human-written RTL code into a working hardware configuration bitstream follows a deterministic multi-stage CAD compilation pipeline:

```mermaid
flowchart LR
    A["1. RTL Entry Verilog VHDL"] --> B["2. Functional Simulation"]
    B --> C["3. Logic Synthesis"]
    C --> D["4. Place and Route PnR"]
    D --> E["5. Static Timing Analysis STA"]
    E --> F["6. Bitstream Generation and Program"]
```

### 11.3.1 Steps

1. **Design Entry & Behavioral Simulation:** Write synthesizable Verilog/SystemVerilog/VHDL and verify cycle-accurate logic behavior in a simulator before targeting hardware.
2. **Logic Synthesis:** Compiles RTL constructs (`if`, `case`, `+`, `*`, registers) into an unplaced netlist of target FPGA primitives (`LUT6`, `FDRE`, `CARRY8`, `RAMB36`, `DSP48`).
3. **Implementation — Place & Route (PnR):**
   * **Placement:** Assigns each netlist primitive to a specific physical `(X, Y)` slice coordinate on the FPGA die to minimize total wirelength and critical-path delay.
   * **Routing:** Configures millions of switch-box and connection-box pass transistors to physically wire placed primitives together without routing congestion.
4. **Static Timing Analysis (STA):** Computes exact worst-case setup and hold slacks across all clock domains using post-route interconnect delays.
5. **Bitstream Generation:** Encodes all LUT truth tables, flip-flop attributes, BRAM initialization contents, and routing switch bits into a `.bit` configuration image.

### 11.3.2 Constraints

An FPGA design cannot close timing or connect to external PCB pins without an explicit **Constraints File** (`.xdc` in Xilinx Vivado, `.sdc`/`.qsf` in Intel Quartus):

* **Clock Constraints (`create_clock`):** Defines primary clock periods, waveforms, jitter, and asynchronous clock-domain groups (`set_clock_groups -asynchronous`).
* **I/O Timing Constraints (`set_input_delay`, `set_output_delay`):** Specifies external PCB trace delays and off-chip setup/hold requirements.
* **Physical Pin & I/O Standard Constraints (`PACKAGE_PIN`, `IOSTANDARD`):** Maps top-level RTL ports to physical BGA package ball coordinates and voltage standards (`LVCMOS33`, `LVDS_25`, `SSTL15`).

### 11.3.3 Reports

After synthesis and PnR, the engineer inspects three primary sign-off reports:

1. **Utilization Report:** Lists exact counts and percentages of used `LUT`s, `FF`s, `BRAM`s, `DSP`s, and `I/O` pins.
2. **Timing Summary Report:** Verifies **Worst Negative Slack (WNS $\ge 0$)** for setup paths and **Worst Hold Slack (WHS $\ge 0$)** for hold paths; any negative slack indicates a timing violation requiring pipelining or floorplanning.
3. **Power Report:** Estimates static leakage and dynamic switching power across clock trees, logic, BRAM, and I/O banks.

### 11.3.4 Inference

**Hardware inference** is the practice of writing standard, portable RTL behavioral patterns so the synthesis tool automatically maps them onto dedicated FPGA **Hard Blocks** (BRAMs and DSP slices) rather than wasting thousands of slow LUTs:

* **BRAM Inference:** Describe a synchronous-read, synchronous-write memory array without an asynchronous reset on the memory array contents; adding an asynchronous reset forces synthesis to map the memory onto individual flip-flops instead of BRAM.
* **DSP Inference:** Pipeline multiplication and accumulation inputs/outputs by $2\text{--}3$ register stages so synthesis packs the registers directly inside the DSP48 internal pipeline stages.

## 11.4 Sequential PLDs and ASIC Styles

### 11.4.1 Registered PLDs (PAL16R8, GAL macrocell modes)

Registered SPLDs extend basic combinational PALs by placing an edge-triggered D flip-flop at the output of each OR gate, with an internal feedback path routing $\overline{Q}$ back into the programmable AND plane:

* **PAL16R8:** Provides $8$ dedicated inputs, $8$ registered outputs with common clock (`CLK`) and output-enable ($\overline{\text{OE}}$) pins, and up to $8$ product terms per flip-flop.
* **GAL Output Logic Macrocell (OLMC):** Uses two configuration bits (`S0`, `S1`) per macrocell to program each pin dynamically as **Combinational** (bypassing the DFF), **Registered** (using the DFF), active-high or active-low polarity, and bidirectional I/O.

### 11.4.2 State machines in PLDs

Implementing a synchronous FSM in a registered PLD maps the state register directly onto the macrocell D flip-flops and the next-state/output logic onto the programmable AND-OR array:

* **Internal State Bits:** Buried macrocells (whose output pins are disabled via tri-state buffers) hold internal state variables while feeding $Q / \overline{Q}$ back into the AND plane.
* **Delay Advantage:** Because every product term traverses a single uniform AND-OR plane, the FSM achieves deterministic, high-speed single-cycle state transitions.

### 11.4.3 ROM vs. LUT function implementation

While a $2^n \times 1$ ROM and an $n$-input LUT are mathematically identical (both store a $2^n$-bit truth table addressed by $n$ inputs), their physical hardware organization and system roles differ sharply:

| Aspect | Discrete / Block ROM | FPGA Look-Up Table (LUT) |
| :--- | :--- | :--- |
| **Typical Input Width ($n$)** | Wide ($n = 10$ to $20+$, storing $1\text{ KB}\text{--}1\text{ MB}$) | Narrow ($k = 4$ to $6$, storing $16$ to $64$ bits) |
| **Output Width ($m$)** | Multi-bit words ($8, 16, 32, 64$ bits) | Single-bit output ($1$ bit, or $2$ bits in fracturable LUTs) |
| **Decoding Structure** | Centralized row decoder + column MUX + sense amps | Fully distributed tree of pass-transistor multiplexers |
| **Primary Role** | Firmware storage, wide lookup tables, microcode | Fine-grained random Boolean logic gates |

### 11.4.4 Gate arrays, standard cells, full-custom ASIC styles

When production volume, clock speed, or energy efficiency exceeds what FPGAs can deliver, designers transition to **Application-Specific Integrated Circuits (ASICs)** along a spectrum of customization:

![Figure 11.4](./assets/Figure-11.4.png)
> *Figure 11.4: Comparison of ASIC physical layout methodologies: (a) Gate Array / Structured ASIC (prefabricated transistor base, custom metal routing only), (b) Standard-Cell ASIC (rows of pre-characterized library cells with custom routing channels), and (c) Full-Custom ASIC (hand-crafted transistor geometries).*

1. **Gate Array / Structured ASIC:** The foundry prefabricates wafers containing a uniform sea of uncommitted transistors; only the upper **metal interconnect layers** (and vias) are customized for the customer's netlist. Lower mask cost and faster turnaround than standard-cell ASICs, with lower density.
2. **Standard-Cell ASIC (CBIC — Cell-Based IC):** The dominant methodology for modern digital SoCs. The designer synthesizes RTL into a pre-characterized library of uniform-height cells (`INV`, `NAND2`, `AOI21`, `DFF`, SRAM macros), and automated PnR tools place cells in horizontal rows and route all polysilicon and metal layers using a complete custom mask set.
3. **Full-Custom ASIC:** Engineers manually draw individual transistor geometries ($W, L$), diffusion wells, and custom dynamic/analog circuits at the polygon layout level. Achieves ultimate speed and density (used in microprocessor critical datapaths, SRAM bitcells, and RF/analog blocks) at massive engineering cost.

---


![Figure 11.5](./assets/Figure-11.5.png)
> *Figure 11.5: End-to-end FPGA CAD design flow from RTL entry, synthesis, technology mapping, place-and-route, and static timing analysis to bitstream generation.*

[[INDEX|← Syllabus]] | [[10-Memory-Systems|← Previous]] | [[12-Hardware-Description-Languages|Next →]] | [[CHEATSHEET|Cheat Sheet]]
