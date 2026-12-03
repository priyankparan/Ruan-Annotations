---
subject: "Digital Electronics"
topic: 19
status: figures-pending
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[18-Input-Output-And-Interconnect|← Previous]] | End → | [[CHEATSHEET|Cheat Sheet]]

# 19. Implementation, Verification, and Test

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Implementation Verification and Test))
    ASIC and VLSI Flow
      RTL to GDSII Design Flow
      Standard-Cell Libraries and PDKs
      Static Timing Analysis STA
      Power Analysis and Low-Power Design
      Open-Source EDA Flows
    Verification
      Simulation-Based Verification
      Formal Verification
      Universal Verification Methodology UVM
      ISA Compliance Testing
      FPGA Prototyping and Emulation
      Coverage Closure
    Design for Test DFT
      Fault Models Stuck-At and Transition
      Scan Chain Design
      Automatic Test Pattern Generation ATPG
      Built-In Self-Test BIST
      Boundary Scan JTAG IEEE 1149.1
    EDA Tools and Workflows
      Logic Learning Tools
      HDL Simulators
      Synthesis and Implementation Tools
      Software and Instruction Set Simulators
      Version Control and Hardware CI
    Logic Synthesis and CAD
      Technology-Independent Optimization
      Technology Mapping
      Placement and Routing Basics
      Timing Closure
      Gate-Level Netlist Simulation
      Design for Manufacturability DFM
```

## 19.1 ASIC / VLSI Flow

Transforming a behavioral Register-Transfer Level (RTL) specification into a fabricated silicon Integrated Circuit (IC) follows a multi-stage **RTL-to-GDSII** Electronic Design Automation (EDA) flow, divided into **Front-End Design** (architecture, RTL, verification, logic synthesis) and **Back-End Physical Design** (floorplanning, placement, clock-tree synthesis, routing, and sign-off verification).

### 19.1.1 Steps

```mermaid
flowchart LR
    A["1. Architecture and RTL Coding"] --> B["2. Functional Verification"]
    B --> C["3. Logic Synthesis"]
    C --> D["4. Floorplanning and Power Grid"]
    D --> E["5. Placement and Clock Tree Synthesis"]
    E --> F["6. Routing and RC Extraction"]
    F --> G["7. Physical Sign-Off STA DRC LVS"]
    G --> H["8. Tape-Out GDSII Masks"]
```

1. **System Specification & RTL Design:** Define PPA (Power, Performance, Area) targets, memory maps, and microarchitecture; author synthesizable SystemVerilog/VHDL RTL.
2. **Functional Verification:** Verify logical correctness against specifications using simulation, assertions, and formal methods before committing to physical layout.
3. **Logic Synthesis:** Compiles RTL + timing constraints (`.sdc`) + target standard-cell timing libraries (`.lib`) into a gate-level netlist (`netlist.v`).
4. **Floorplanning & Power Planning:** Defines silicon die aspect ratio, I/O pad ring, placement of hard IP macros (SRAMs, PLLs, PHYs), and low-resistance $V_{DD}/\text{GND}$ power/ground stripes.
5. **Placement:** Positions standard cells into horizontal power-rail rows to minimize wirelength and routing congestion.
6. **Clock Tree Synthesis (CTS):** Builds a balanced buffer network (H-tree / mesh) to distribute clock edges across all sequential flip-flops with minimal skew.
7. **Routing & Parasitic Extraction:** Connects all signal nets across multiple metal layers (`M1`–`M12+`), then extracts distributed interconnect resistance and capacitance into Standard Parasitic Exchange Format (`.spef`) files.
8. **Sign-Off & Tape-Out:** Performs multi-corner multi-mode Static Timing Analysis (STA), IR-drop power integrity checks, **Design Rule Checking (DRC)**, and **Layout Versus Schematic (LVS)** before exporting the final **GDSII / OASIS** mask database to the semiconductor foundry.

### 19.1.2 Standard-cell libraries and PDKs

* **Process Design Kit (PDK):** A foundry-specific data package (e.g., TSMC, Intel, Samsung, SkyWater) containing transistor SPICE models, metal layer stack rules, DRC/LVS verification decks, and parasitics for a specific technology node ($130\text{ nm}$, $28\text{ nm}$, $7\text{ nm}$, $3\text{ nm}$).
* **Standard-Cell Library:** A pre-designed, pre-characterized collection of fundamental logic gates (`INV`, `NAND2`, `NOR3`, `AOI21`, `MUX2`, `DFF`, `ICG`) having uniform **cell height** (matching horizontal $V_{DD}$ and $\text{GND}$ power rails) and quantized widths (`1x`, `2x`, `4x`, `8x` drive strengths), delivered in three core views:
  * **`.lib` (Liberty Timing/Power File):** Lookup tables characterizing cell propagation delay ($t_{pd}$) and output transition slew as functions of input slew and capacitive load ($C_L$), plus internal switching/leakage power.
  * **`.lef` (Library Exchange Format):** Abstract physical footprint showing cell boundary, pin locations, and routing blockages for the Place-and-Route engine.
  * **`.gds`:** Detailed polygon layout masks merged during final chip assembly.

### 19.1.3 Static timing analysis

**Static Timing Analysis (STA)** exhaustively verifies that every timing path in the design satisfies setup and hold constraints across all **PVT (Process, Voltage, Temperature) corners** (e.g., Slow-Slow at $125^\circ\text{C}$, $V_{DD,\min}$ for setup; Fast-Fast at $-40^\circ\text{C}$, $V_{DD,\max}$ for hold) without running dynamic input vectors:

* **Data Arrival Time ($T_{\text{arrival}}$):** Time elapsed from launch clock edge through launch clock network, $t_{pcq}$, and combinational logic cells/wires to the destination `D` pin.
* **Data Required Time ($T_{\text{required}}$):** Latest allowable arrival time at `D` ($T_{\text{clk}} + T_{\text{clk, capture}} - t_{su} - t_{\text{uncertainty}}$ for setup; $T_{\text{clk, capture}} + t_h + t_{\text{uncertainty}}$ for hold).
* **Timing Slack:**

$$\text{Slack}_{\text{setup}} = T_{\text{required, setup}} - T_{\text{arrival, max}}, \qquad \text{Slack}_{\text{hold}} = T_{\text{arrival, min}} - T_{\text{required, hold}}$$

Positive slack ($\text{Slack} \ge 0$) signifies timing closure; negative slack indicates a violation that must be resolved before tape-out.

### 19.1.4 Power analysis and low-power design

Modern SoCs employ multi-tiered architectural and physical power-reduction techniques governed by **Unified Power Format (UPF)** specifications:

1. **Clock Gating:** Automatically inserts ICG cells to disable clock toggling on idle register banks (cuts dynamic clock-tree power).
2. **Multi-$V_T$ (Multi-Threshold Voltage) Cell Swapping:** Uses fast, leaky **Low-$V_T$ (`LVT`)** cells *only* on timing-critical paths while mapping $80\%\text{--}90\%$ of non-critical gates to slow, ultra-low-leakage **High-$V_T$ (`HVT`)** cells.
3. **Dynamic Voltage and Frequency Scaling (DVFS):** Scales $V_{DD}$ and $f_{\text{clk}}$ together based on workload demand ($P_{\text{dyn}} \propto V_{DD}^2 f_{\text{clk}}$).
4. **Power Gating (Sleep Transistors):** Places high-$V_T$ header/footer MOS switches between the power supply and idle logic islands, completely cutting off static leakage current during deep sleep (requiring **Isolation Cells** on outputs and **Retention Flip-Flops** to preserve state).

### 19.1.5 Open-source flows

The democratization of silicon design has produced complete open-source RTL-to-GDSII toolchains (such as **OpenLane** and **OpenROAD** targeting the open **SkyWater `SKY130`**, **GlobalFoundries `GF180MCU`**, and **IHP `SG13G2`** PDKs):
* **Yosys:** Open-source RTL synthesis engine.
* **OpenSTA:** Industrial-grade static timing analyzer.
* **OpenROAD:** Automated floorplanning, global/detailed placement, CTS, and global/detailed routing.
* **Magic / KLayout:** Polygon layout editing, DRC checking, and GDSII streaming.
* **Netgen:** Layout-versus-Schematic (LVS) netlist equivalence checker.

---


![Figure 19.4](./assets/Figure-19.4.png)
> *Figure 19.4: ASIC RTL-to-GDSII physical design flow (synthesis, floorplanning, placement, clock-tree synthesis, routing, and DRC/LVS signoff).*

## 19.2 Verification

Because fabricating an ASIC mask set costs millions of dollars and takes months, **pre-silicon verification** must catch functional bugs before tape-out.

### 19.2.1 Simulation-based

**Dynamic simulation** applies stimulus waveforms to the RTL Design Under Test (DUT) and checks responses over discrete simulated clock cycles:
* **Directed Testing:** Hand-crafted test sequences targeting specific corner cases (reset behavior, boundary overflow, specific instructions).
* **Constrained-Random Verification (CRV):** Uses object-oriented randomization engines with constraints to automatically explore millions of unexpected state combinations and concurrent bus transactions.

### 19.2.2 Formal

Unlike simulation—which tests only a tiny fraction of all $2^N$ possible input/state trajectories—**Formal Verification** uses mathematical SAT (Boolean Satisfiability) and BDD solvers to **prove or disprove properties exhaustively across all possible inputs and states**:
* **Formal Property Verification (Model Checking):** Proves that SystemVerilog Assertions (`assert property`) can *never* be violated over any reachable state sequence (or produces an exact counterexample waveform showing how a bug occurs).
* **Logic Equivalence Checking (LEC):** Mathematically proves that a post-synthesis or post-PnR gate-level netlist is $100\%$ Boolean-equivalent to the golden source RTL (confirming synthesis, retiming, and scan insertion introduced zero functional bugs).

### 19.2.3 UVM

The **Universal Verification Methodology (UVM)** (IEEE 1800.2) is the industry-standard SystemVerilog class library for building modular, reusable, self-checking verification environments:

![Figure 19.1](./assets/Figure-19.1.png)
> *Figure 19.1: Universal Verification Methodology (UVM) testbench architecture showing the Test, Environment, Agent (Sequencer, Driver, Monitor), Scoreboard with Reference Model, and Coverage Collector connected to the DUT via a virtual interface.*

* **Sequence & Sequencer:** Generates high-level randomized transaction objects (`seq_item`).
* **Driver:** Translates abstract transactions into cycle-accurate pin toggles on the DUT's virtual interface.
* **Monitor:** Passively samples DUT input/output pins and reconstructs observed transactions.
* **Scoreboard:** Feeds observed inputs into a high-level **Golden Reference Model** (often written in C++/SystemC) and compares predicted outputs against actual DUT outputs.

### 19.2.4 ISA compliance

When designing a custom CPU core implementing a standard ISA (such as RISC-V), **ISA Compliance Suites** (e.g., `RISCOF` / `riscv-arch-test`) execute thousands of self-checking assembly tests covering every instruction encoding, corner-case operand (`0`, `-1`, `INT_MIN`, `NaN`), misaligned trap, and privilege transition, comparing architectural state signatures against a certified golden ISS (`Spike` / `Sail`).

### 19.2.5 FPGA prototyping and emulation

Software RTL simulators run at $10\text{ Hz}\text{--}10\text{ kHz}$—far too slow to boot a full Linux operating system or run multi-second video/networking workloads before ASIC tape-out:
* **FPGA Prototyping:** Maps the ASIC RTL onto high-capacity multi-FPGA boards running at $20\text{ MHz}\text{--}100\text{ MHz}$, enabling early firmware/OS development and real-world peripheral testing.
* **Hardware Emulators (Palladium / ZeBu):** Specialized massively parallel processor/FPGA appliances offering full signal visibility and waveform debugging at megahertz speeds.

### 19.2.6 Coverage closure

Verification sign-off requires achieving **Coverage Closure** across two complementary metrics:
1. **Code Coverage ($100\%$ target):** Automatically instrumented by the simulator to verify that every RTL line, conditional branch, toggle bit, and FSM transition was executed.
2. **Functional Coverage ($100\%$ target):** User-defined `covergroup` bins measuring whether every architectural scenario, protocol corner case, and cross-interaction specified in the verification plan occurred during simulation.

---

## 19.3 Design for Test

Even a $100\%$ bug-free RTL design will experience physical manufacturing defects (dust particles, open metal traces, bridging shorts, oxide pinholes) on silicon wafers. **Design for Test (DFT)** embeds dedicated on-chip test structures so automated test equipment (**ATE**) can rapidly screen out defective chips after fabrication.

### 19.3.1 Fault models

Rather than modeling analog transistor physics for billions of defects, structural testing abstracts physical defects into logical **fault models**:
* **Stuck-At Fault Model (`SA0` / `SA1`):** Assumes a manufacturing defect permanently ties a single net in the gate-level netlist to logic `0` (**Stuck-At-0**) or logic `1` (**Stuck-At-1**).
* **Transition Delay Fault Model (`Slow-to-Rise` / `Slow-to-Fall`):** Models resistive vias or weak transistors that produce correct static logic levels but fail to switch within one rated clock period $T_{\text{clk}}$ (tested using **At-Speed Scan** double-clock pulses).
* **Bridging Fault Model:** Models unintended shorts between two adjacent routing wires.

### 19.3.2 Scan design

Testing a sequential circuit with $10{,}000$ internal flip-flops solely through primary I/O pins is practically impossible because internal states cannot be directly controlled or observed. **Full-Scan Insertion** transforms sequential testing into simple combinational testing:

![Figure 19.2](./assets/Figure-19.2.png)
> *Figure 19.2: Scan-chain Design for Test (DFT) architecture replacing standard D flip-flops with Multiplexed-D Scan Flip-Flops (`SDFF`) stitched serially into a shift register (`SCAN_IN` to `SCAN_OUT`) controlled by `SCAN_EN`.*

1. Replace every standard D flip-flop with a **Multiplexed-D Scan Flip-Flop (`SDFF`)** having a 2-to-1 MUX controlled by a global **Scan Enable (`SCAN_EN`)** pin selecting between normal functional data (`D`) and serial **Scan Input (`SI`)**.
2. Stitch all flip-flops serially (`Q_k -> SI_{k+1}`) into one or more long shift registers (**Scan Chains**) from `SCAN_IN` to `SCAN_OUT`.
3. **Three-Step Scan Test Cycle:**
   * **Shift-In (`SCAN_EN = 1`):** Shift a known test state vector serially into all flip-flops over $L$ clock cycles (**Controllability**).
   * **Capture (`SCAN_EN = 0`):** Apply primary inputs and pulse the functional clock **once** so combinational logic results are captured into the flip-flops.
   * **Shift-Out (`SCAN_EN = 1`):** Shift the captured state vector out through `SCAN_OUT` to the ATE comparator (while simultaneously shifting in the next test pattern) (**Observability**).

### 19.3.3 ATPG

**Automatic Test Pattern Generation (ATPG)** tools (such as Synopsys TetraMAX or Siemens Tessent) algorithmically analyze the gate-level netlist to compute a compact set of binary test vectors achieving $> 99\%$ **Fault Coverage**:
* For every target fault $f$ (e.g., net $n$ stuck-at-0), ATPG solves two Boolean conditions simultaneously:
  1. **Fault Activation (Excitation):** Drive net $n$ to the opposite logic value (`1` for `SA0`).
  2. **Fault Propagation (Sensitization):** Set side inputs of downstream gates so the fault effect propagates along a sensitized path to an observable scan flip-flop or primary output (computing the **Boolean Difference**, Section 2.6.4).

### 19.3.4 BIST

External ATE testers are expensive and limited in pin bandwidth. **Built-In Self-Test (BIST)** places test pattern generation and response compaction directly on the silicon die:
* **Logic BIST (LBIST):** Uses an on-chip **LFSR** (Section 8.1.6) as a pseudo-random pattern generator feeding the scan chains, and compresses thousands of captured output vectors into a compact digital **signature** using a **Multiple-Input Signature Register (MISR)**—comparing the final signature against a golden reference.
* **Memory BIST (MBIST):** Dedicated FSM controllers embedded next to every on-chip SRAM macro that automatically execute **March algorithms** (`March C-`) at power-on or manufacturing test to detect stuck-at, transition, and coupling faults inside memory arrays.

### 19.3.5 Boundary scan (JTAG)

Developed by the **Joint Test Action Group (IEEE Std 1149.1)**, **Boundary Scan (JTAG)** solves the problem of testing PCB solder joints and board-level interconnects beneath fine-pitch BGA packages without physical bed-of-nails probes:

![Figure 19.3](./assets/Figure-19.3.png)
> *Figure 19.3: IEEE 1149.1 JTAG Boundary Scan architecture showing the 4-wire Test Access Port (`TCK`, `TMS`, `TDI`, `TDO`), the 16-state TAP Controller FSM, Instruction Register, and Boundary Scan Cells encircling every I/O pad.*

* **Test Access Port (TAP):** Four mandatory pins (`TCK` test clock, `TMS` test mode select, `TDI` test data in, `TDO` test data out) plus optional active-low `TRST#` driving a standardized **16-state TAP Controller FSM**.
* **Boundary Scan Register (BSR):** Inserts a **Boundary Scan Cell** between every internal core logic pin and its external package I/O pad.
* **Core JTAG Instructions:**
  * `BYPASS`: Connects `TDI` directly to `TDO` through a 1-bit bypass register to skip inactive chips in a board-level daisy chain.
  * `SAMPLE / PRELOAD`: Captures live pin states during normal operation without interrupting chip execution.
  * `EXTEST`: Disconnects core logic from I/O pads so JTAG drives patterns directly onto PCB traces from one chip's output pads and captures them at the neighboring chip's input pads, pinpointing open or shorted solder balls.

---

## 19.4 Tools

### 19.4.1 Logic learning tools

Interactive schematic and waveform simulators bridge theoretical Boolean algebra and physical timing:
* **Logisim-evolution / Digital:** Open-source graphical logic simulators supporting gate-level circuits, ROM/RAM blocks, FSM synthesis, and direct VHDL/Verilog export to FPGA boards.
* **WaveDrom / TimingAnalyzer:** Declarative JSON/ASCII timing diagram generators for documenting bus protocols and setup/hold windows.

### 19.4.2 Simulators

* **Event-Driven RTL Simulators:** **Verilator** (compiles synthesizable SystemVerilog into multi-threaded cycle-accurate C++ executables at $10\times\text{--}100\times$ higher speed than interpreted simulators), **Icarus Verilog (`iverilog`)**, **GHDL** (VHDL), **Siemens Questa / ModelSim**, **Synopsys VCS**, and **Cadence Xcelium**.
* **Waveform Viewers:** **GTKWave**, **Surfer**, and **Verdi** for inspecting signal hierarchies, buses, and delta-cycle transitions.

### 19.4.3 Synthesis/implementation

* **FPGA Vendor Suites:** **AMD/Xilinx Vivado**, **Intel/Altera Quartus Prime**, and **Lattice Radiant** (integrating RTL synthesis, placement, routing, static timing analysis, and bitstream generation).
* **Open-Source FPGA Flow:** **Yosys** (synthesis) + **nextpnr** (timing-driven place and route) + **Project IceStorm / Trellis / F4PGA** (open bitstream generation).
* **Commercial ASIC Suites:** **Synopsys Design Compiler / Fusion Compiler** and **Cadence Genus / Innovus**.

### 19.4.4 Software/ISS

* **Instruction Set Simulators (ISS):** Fast architectural simulators (**Spike** for RISC-V, **QEMU** for ARM/RISC-V/x86) that execute compiled target binaries at hundreds of MIPS to validate software toolchains, OS kernels, and golden architectural state before RTL simulation.

### 19.4.5 Version control and CI

Modern hardware teams manage RTL and verification suites using software-grade DevOps workflows:
* **Git Version Control:** Tracks human-readable source files (`.sv`, `.vhd`, `.xdc`, `.ld`, `Makefile`, Python cocotb testbenches) while excluding large binary build artifacts (`.bit`, `.vcd`, `.log`) via `.gitignore`.
* **Continuous Integration (CI):** Automated pipelines (GitHub Actions / GitLab CI) run lint checks (`Verilator --lint-only`), regression testbenches, formal assertions, and synthesis timing checks on every pull request.

---

## 19.5 Logic Synthesis and CAD

**Logic synthesis** is the automated algorithmic translation of a high-level RTL behavioral model into an optimal technology-mapped gate-level netlist subject to area, timing, and power constraints.

```mermaid
flowchart LR
    A["RTL Source Code"] --> B["1. Elaboration and High-Level Inference"]
    B --> C["2. Technology-Independent Optimization"]
    C --> D["3. Technology Mapping Library or LUT"]
    D --> E["4. Timing-Driven Sizing and Buffering"]
    E --> F["Gate-Level Netlist"]
```

### 19.5.1 Technology-independent optimization

First, the synthesis engine parses RTL into abstract **Control/Data Flow Graphs (CDFGs)**, infers memory elements (flip-flops, latches, BRAMs) and arithmetic datapath operators (adders, multipliers), and optimizes the combinational logic independently of any target silicon process:
* Represents logic as **And-Inverter Graphs (AIGs)** or sum-of-products covers.
* Performs **constant propagation**, **dead-code elimination**, **common subexpression / kernel extraction** (Section 3.4.3), **Espresso two-level minimization**, and **Boolean resubstitution** to minimize literal count and logic depth.

### 19.5.2 Technology mapping

Next, **technology mapping** covers the technology-independent Boolean network using physical primitives from the target library:
* **Standard-Cell Mapping (DAG Covering):** Matches subgraphs of the AIG against characterized cells in the `.lib` library (`NAND2`, `NOR2`, `AOI21`, `OAI22`, `MUX2`), selecting cell drive strengths (`1x`–`16x`) to minimize area on non-critical paths and delay on critical paths.
* **FPGA LUT Mapping (FlowMap / Cut Enumeration):** Partitions the AIG into $k$-feasible cones ($k \le 6$) and programs each cone's truth table into a single $k$-LUT while packing carry chains into dedicated `CARRY4`/`CARRY8` primitives.

### 19.5.3 Placement and routing basics

* **Global & Detailed Placement:** Uses analytical quadratic/nonlinear force-directed solvers to spread standard cells uniformly across rows while minimizing **Half-Perimeter Wirelength (HPWL)** and timing-weighted net delays.
* **Global & Detailed Routing:** Allocates horizontal and vertical routing tracks across metal layers (`M1` local cell connections, `M2`–`M5` intermediate signal routing, thick upper layers `M6`–`M12` for low-resistance clock trees and power grids) without DRC spacing shorts.

### 19.5.4 Timing closure

**Timing closure** is the iterative physical-synthesis refinement loop performed until **Worst Negative Slack ($\text{WNS} \ge 0$)** and **Total Negative Slack ($\text{TNS} = 0$)** are achieved across all PVT corners:
* **Gate Sizing:** Upsizes drivers along negative-slack paths to boost current drive and lower RC delay.
* **Buffer / Inverter Insertion:** Splits long high-capacitance wires to break quadratic Elmore RC delay ($t_{\text{wire}} \propto \ell^2$).
* **Logic Cloning (Replication):** Duplicates high-fan-out drivers so physically distant sinks receive dedicated low-capacitance paths.
* **Useful Skew & Retiming:** Adjusts local clock arrival times or shifts register boundaries across combinational cones.

### 19.5.5 Gate-level netlist simulation

After Place-and-Route, the synthesized gate-level netlist is simulated alongside exact back-annotated cell and interconnect delays stored in a **Standard Delay Format (`.sdf`)** file. Gate-level SDF simulation catches subtle physical issues invisible in zero-delay RTL simulation: asynchronous reset recovery/removal violations, clock-domain crossing glitches, and uninitialized `X`-state propagation.

### 19.5.6 Design for manufacturability

At deep sub-micron process nodes ($< 28\text{ nm}$), sub-wavelength photolithography ($193\text{ nm}$ immersion DUV and $13.5\text{ nm}$ EUV) causes optical diffraction distortions unless layouts adhere to **Design for Manufacturability (DFM)** rules:
* **Optical Proximity Correction (OPC):** Pre-distorts mask polygon corners with serifs and hammerheads so printed silicon shapes match intended rectangles.
* **Dummy Metal Fill:** Inserts floating non-functional metal tiles in sparse layout regions to maintain uniform metal density across the wafer during **Chemical-Mechanical Polishing (CMP)** planarization.
* **Redundant Vias & Wide Wire Spreading:** Doubles vias on critical nets to prevent open-circuit yield loss and widens non-critical spacing to minimize random particle bridging defects.

---


![Figure 19.5](./assets/Figure-19.5.png)
> *Figure 19.5: Scan-chain Design-for-Testability (DFT) converting regular D flip-flops into multiplexed scan flip-flops for shift-in/capture/shift-out testing.*

[[INDEX|← Syllabus]] | [[18-Input-Output-And-Interconnect|← Previous]] | End → | [[CHEATSHEET|Cheat Sheet]]
