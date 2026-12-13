# Figures Checklist — Digital Electronics

Tracks all figures referenced across Digital Electronics notes (`assets/Figure-X.Y.png`).

**Progress:** 136 / 136 figures ready in `assets/`

## [1. Number Systems and Codes](./01-Number-Systems-And-Codes.md) (10 figures)

- [x] **Figure 1.1** (`assets/Figure-1.1.png`) — Comparison of continuous analog waveform versus discrete-level digital waveform, alongside voltage transfer bands showing $V_{OH}$, $V_{IH}$, $V_{IL}$, $V_{OL}$, the forbidden transition region, and high/low noise margins ($NM_H$ and $NM_L$).
- [x] **Figure 1.2** (`assets/Figure-1.2.png`) — End-to-end block diagram of a mixed-signal/digital processing system showing physical sensor input, anti-aliasing filter, Sample-and-Hold, ADC, Digital Processing Core (Datapath + Control Unit + Memory), DAC, reconstruction filter, and actuator.
- [x] **Figure 1.3** (`assets/Figure-1.3.png`) — Bit-grouping mapping between binary, octal (3-bit groups), and hexadecimal (4-bit groups) around the radix point, showing zero-padding on the outer ends.
- [x] **Figure 1.4** (`assets/Figure-1.4.png`) — Number-circle representation of 4-bit 2's complement arithmetic modulo $2^4 = 16$, illustrating the continuous wrap-around from $-8$ (`1000`) through $-1$ (`1111`), $0$ (`0000`), up to $+7$ (`0111`), and the overflow boundary between `0111` and `1000`.
- [x] **Figure 1.5** (`assets/Figure-1.5.png`) — Optical rotary shaft encoder comparing standard binary encoding (showing multi-bit transition race ambiguity at boundary `011` to `100`) against 3-bit Gray code encoding (where every sector boundary changes only a single bit).
- [x] **Figure 1.6** (`assets/Figure-1.6.png`) — Venn diagram representation of the Hamming $(7,4)$ code showing three intersecting parity circles ($p_1, p_2, p_4$) enclosing data bits ($d_1, d_2, d_3, d_4$) such that every bit position lies in a unique subset of parity circles.
- [x] **Figure 1.7** (`assets/Figure-1.7.png`) — Bit-field layout of IEEE 754 Single Precision (32-bit: 1 sign bit, 8 exponent bits, 23 fraction bits) and Double Precision (64-bit: 1 sign bit, 11 exponent bits, 52 fraction bits).
- [x] **Figure 1.8** (`assets/Figure-1.8.png`) — Positional radix-weight expansion ($d_n r^n + \dots + d_0 r^0 + d_{-1} r^{-1}$) and repeated-division / repeated-multiplication base conversion diagram.
- [x] **Figure 1.9** (`assets/Figure-1.9.png`) — 4-bit two's-complement number wheel showing wrap-around arithmetic and signed overflow detection when carry-in differs from carry-out of the MSB.
- [x] **Figure 1.10** (`assets/Figure-1.10.png`) — 3-bit and 4-bit Gray code single-bit transition wheel showing why adjacent codes differ by only one bit to prevent multi-bit switching glitches.

## [2. Boolean Algebra and Logic Gates](./02-Boolean-Algebra-And-Logic-Gates.md) (7 figures)

- [x] **Figure 2.1** (`assets/Figure-2.1.png`) — Schematic symbol and internal switch-equivalent model of active-high and active-low tri-state buffers, plus a shared tri-state bus where mutually exclusive enable signals prevent bus contention.
- [x] **Figure 2.2** (`assets/Figure-2.2.png`) — Complete comparison chart of standard logic gates (Buffer, NOT, AND, OR, NAND, NOR, XOR, XNOR, Tri-State Buffer) showing Distinctive-Shape symbols, IEEE/IEC Rectangular symbols, algebraic expressions, and truth tables.
- [x] **Figure 2.3** (`assets/Figure-2.3.png`) — Graphical De Morgan equivalences (Bubble Pushing) showing NAND $\leftrightarrow$ bubbled-input OR, NOR $\leftrightarrow$ bubbled-input AND, and wire bubble cancellation.
- [x] **Figure 2.4** (`assets/Figure-2.4.png`) — Synthesis of NOT, AND, and OR primitives using only 2-input NAND gates (top row) and only 2-input NOR gates (bottom row).
- [x] **Figure 2.5** (`assets/Figure-2.5.png`) — Gate timing diagram showing input waveform $A(t)$ and delayed, finite-slope inverter output waveform $Y(t)$ with $50\%$ voltage crossing points defining $t_{pHL}$ and $t_{pLH}$, as well as $10\%\text{--}90\%$ rise ($t_r$) and fall ($t_f$) transition times.
- [x] **Figure 2.6** (`assets/Figure-2.6.png`) — Canonical Sum-of-Products (minterm $m_i$) and Product-of-Sums (maxterm $M_i$) two-level gate realizations derived directly from a truth table.
- [x] **Figure 2.7** (`assets/Figure-2.7.png`) — Beginner gate reference showing IEEE symbol, Boolean expression, truth table, and input/output timing waveform side-by-side for NOT, AND, OR, NAND, NOR, XOR, and XNOR.

## [3. Simplification and Minimization](./03-Simplification-And-Minimization.md) (7 figures)

- [x] **Figure 3.1** (`assets/Figure-3.1.png`) — Cell layouts and minterm index assignments for 2-variable ($2 \times 2$), 3-variable ($2 \times 4$), and 4-variable ($4 \times 4$) Karnaugh maps showing Gray-code axis ordering and edge wrap-around adjacency.
- [x] **Figure 3.2** (`assets/Figure-3.2.png`) — 5-variable Karnaugh map represented as two stacked $4 \times 4$ planes ($A = 0$ and $A = 1$), illustrating inter-plane vertical adjacency between corresponding coordinates.
- [x] **Figure 3.3** (`assets/Figure-3.3.png`) — Construction of a Reduced Ordered Binary Decision Diagram (ROBDD) from a full binary Shannon decision tree by merging isomorphic subtrees and eliminating redundant decision nodes.
- [x] **Figure 3.4** (`assets/Figure-3.4.png`) — Timing waveforms illustrating Static-1 hazard (momentary `1 -> 0 -> 1` dip), Static-0 hazard (momentary `0 -> 1 -> 0` pulse), and Dynamic hazard (multiple `0 -> 1 -> 0 -> 1` transitions).
- [x] **Figure 3.5** (`assets/Figure-3.5.png`) — Karnaugh map for $F = AB + \overline{B}C$ showing the uncovered adjacency boundary between $m_3$ and $m_7$ causing a Static-1 hazard, and its elimination by adding the redundant consensus loop $AC$.
- [x] **Figure 3.6** (`assets/Figure-3.6.png`) — Quine-McCluskey tabular prime-implicant reduction and prime-implicant selection chart.
- [x] **Figure 3.7** (`assets/Figure-3.7.png`) — Multi-level factored gate network versus two-level SOP implementation showing reduced fan-in and gate count.

## [4. Electrical Implementation and Logic Families](./04-Electrical-Implementation-And-Logic-Families.md) (9 figures)

- [x] **Figure 4.1** (`assets/Figure-4.1.png`) — Transistor-level schematic of a static CMOS inverter alongside its Voltage Transfer Characteristic (VTC), operating regions of $M_n$ and $M_p$, switching threshold $V_M$, and unity-gain points defining $V_{IL}$ and $V_{IH}$.
- [x] **Figure 4.2** (`assets/Figure-4.2.png`) — Static CMOS transistor-level schematics for a 2-input NAND gate (series NMOS PDN, parallel PMOS PUN) and a 2-input NOR gate (parallel NMOS PDN, series PMOS PUN).
- [x] **Figure 4.3** (`assets/Figure-4.3.png`) — CMOS Transmission Gate schematic (parallel NMOS and PMOS driven by complementary control signals $C$ and $\overline{C}$), IEEE schematic symbol, and 2-to-1 multiplexer implementation.
- [x] **Figure 4.4** (`assets/Figure-4.4.png`) — Bidirectional MOSFET voltage-level shifter circuit connecting a $3.3\text{ V}$ bus and a $5.0\text{ V}$ bus via a single enhancement NMOS and two pull-up resistors.
- [x] **Figure 4.5** (`assets/Figure-4.5.png`) — Schmitt trigger hysteresis transfer curve ($V_{\text{out}}$ vs. $V_{\text{in}}$ showing $V_{T+}$ and $V_{T-}$) and mechanical switch RC debouncing circuit.
- [x] **Figure 4.6** (`assets/Figure-4.6.png`) — CMOS Voltage Transfer Characteristic (VTC) curve illustrating $V_{OH}, V_{OL}, V_{IH}, V_{IL}$, noise margins $NM_H, NM_L$, and switching threshold $V_M$.
- [x] **Figure 4.7** (`assets/Figure-4.7.png`) — Transmission-line ringing and reflection on an unterminated high-speed digital trace versus series/parallel impedance termination.
- [x] **Figure 4.8** (`assets/Figure-4.8.png`) — Ideal pull-up and pull-down switch network model of a logic inverter illustrating static power versus dynamic switching current.
- [x] **Figure 4.9** (`assets/Figure-4.9.png`) — Classic TTL multi-emitter NAND gate schematic and Emitter-Coupled Logic (ECL) differential OR/NOR gate schematic.

## [5. Combinational Circuit Design](./05-Combinational-Circuit-Design.md) (9 figures)

- [x] **Figure 5.1** (`assets/Figure-5.1.png`) — Gate-level schematics of a Half Adder (XOR + AND) and a Full Adder constructed hierarchically from two Half Adders and an OR gate.
- [x] **Figure 5.2** (`assets/Figure-5.2.png`) — Four-bit 2's complement Adder/Subtractor circuit using XOR gates on operand* $B$*, mode control* $M$ *wired to* $C_0$*, and an XOR gate between* $C_3$ *and* $C_4$ *generating the signed overflow flag* $V$*.
- [x] **Figure 5.3** (`assets/Figure-5.3.png`) — Single-digit BCD Adder block diagram consisting of an initial 4-bit binary adder, decimal carry detection logic (*$C_{\text{out}} = K + Z_3 Z_2 + Z_3 Z_1$*), and a second 4-bit correction adder adding* $+6$*.
- [x] **Figure 5.4** (`assets/Figure-5.4.png`) — Hierarchical 4-to-16 binary decoder tree constructed using five 2-to-4 decoders with enable inputs.
- [x] **Figure 5.5** (`assets/Figure-5.5.png`) — Construction of an 8-to-1 multiplexer using two 4-to-1 multiplexers and one 2-to-1 multiplexer, alongside a 4-to-1 MUX configured as a universal 3-variable Boolean function generator.
- [x] **Figure 5.6** (`assets/Figure-5.6.png`) — Four-bit logarithmic barrel shifter built from two stages of 2-to-1 multiplexers controlled by shift-amount bits* $k_0$ *(shift by 1) and* $k_1$ *(shift by 2).
- [x] **Figure 5.7** (`assets/Figure-5.7.png`) — 4-bit magnitude comparator logic diagram generating $A > B$, $A = B$, and $A < B$ outputs.
- [x] **Figure 5.8** (`assets/Figure-5.8.png`) — Even/odd parity generator and checker circuit constructed from a cascaded XOR gate tree.
- [x] **Figure 5.9** (`assets/Figure-5.9.png`) — Static-1 and static-0 combinational logic hazards (glitches) caused by unequal path delays and elimination via redundant consensus prime implicants.

## [6. Arithmetic Circuits and the ALU](./06-Arithmetic-Circuits-And-The-ALU.md) (12 figures)

- [x] **Figure 6.1** (`assets/Figure-6.1.png`) — Four-bit Carry-Lookahead Adder (CLA) architecture showing the local $P_i/G_i$ generator array, two-level Carry-Lookahead Logic block, and final sum XOR gates.
- [x] **Figure 6.2** (`assets/Figure-6.2.png`) — Comparison of 8-bit Parallel-Prefix Adder graphs: Kogge-Stone topology (minimum depth, dense wiring) versus Brent-Kung topology (minimum area and wiring, deeper tree).
- [x] **Figure 6.3** (`assets/Figure-6.3.png`) — Block architecture of a high-speed parallel multiplier combining Radix-4 Booth partial-product generation, a Wallace/Dadda Carry-Save reduction tree, and a final Carry-Propagate Adder (CPA).
- [x] **Figure 6.4** (`assets/Figure-6.4.png`) — Gate-level schematic of a modular 1-bit ALU slice featuring programmable input inverters (`Ainvert`, `Binvert`), parallel AND/OR/Full-Adder units, and an operation output multiplexer.
- [x] **Figure 6.5** (`assets/Figure-6.5.png`) — IEEE-754 single-precision floating-point bit layout (sign, 8-bit exponent, 23-bit mantissa) and normalized floating-point adder datapath.
- [x] **Figure 6.6** (`assets/Figure-6.6.png`) — Iterative restoring binary divider datapath (dividend/quotient shift register, divisor register, and trial subtractor).
- [x] **Figure 6.7** (`assets/Figure-6.7.png`) — Logarithmic barrel shifter (mux-stage shift-by-1/2/4) and 4-to-2 priority encoder datapath blocks.
- [x] **Figure 6.8** (`assets/Figure-6.8.png`) — Step-by-step carry ripple propagation from LSB to MSB ($C_0 \to C_1 \to C_2 \to C_3 \to C_4$) in a 4-bit ripple-carry adder.
- [x] **Figure 6.9** (`assets/Figure-6.9.png`) — Architectural comparison of a $k$-bit Carry-Skip Adder block (using block-propagate bypass $P_{\text{block}}$) versus a $k$-bit Carry-Select Adder block (dual speculative $C_{\text{in}}=0/1$ adders feeding output multiplexers).
- [x] **Figure 6.10** (`assets/Figure-6.10.png`) — Four-bit Carry-Save Adder (CSA) 3-to-2 reduction stage showing four disconnected Full Adders producing Sum vector $S$ and shifted Carry vector $C$ in $\mathcal{O}(1)$ time before a final Carry-Propagate Adder (CPA).
- [x] **Figure 6.11** (`assets/Figure-6.11.png`) — Comparison of an area-efficient Sequential Shift-and-Add Multiplier datapath ($n$-bit adder reused over $m$ cycles) versus a $4 \times 4$ combinational Array Multiplier grid generating partial products $A_i B_j$ simultaneously.
- [x] **Figure 6.12** (`assets/Figure-6.12.png`) — Cascaded $n$-bit ALU datapath constructed from 1-bit slices (showing `Binvert` $\to C_0$, MSB overflow/set-less-than feedback `Less` to slice $0$, and wide NOR `Zero` detection) alongside two-level Main-to-ALU control decoding.

## [7. Latches and Flip-Flops](./07-Latches-And-Flip-Flops.md) (11 figures)

- [x] **Figure 7.1** (`assets/Figure-7.1.png`) — Cross-coupled inverter bistable loop alongside its overlaid Voltage Transfer Characteristics (VTCs), showing the two stable operating points (*$Q = 0$ *and* $Q = 1$*) and the unstable metastable intersection (*$V_M$*).
- [x] **Figure 7.2** (`assets/Figure-7.2.png`) — Gate-level schematics and timing waveforms of the NOR SR latch, gated D latch (showing transparent window when* $EN = 1$ *and hold window when* $EN = 0$*), and edge-triggered Master-Slave D flip-flop.
- [x] **Figure 7.3** (`assets/Figure-7.3.png`) — Standard IEEE schematic symbols for D latch, positive-edge-triggered D flip-flop, negative-edge-triggered D flip-flop with asynchronous* $\overline{\text{PRE}}/\overline{\text{CLR}}$*, JK flip-flop, T flip-flop, and clock-enabled D flip-flop.
- [x] **Figure 7.4** (`assets/Figure-7.4.png`) — Flip-flop timing diagram illustrating the setup time (*$t_{su}$*), hold time (*$t_h$*), sampling aperture window, and clock-to-Q contamination (*$t_{ccq}$*) and propagation (*$t_{pcq}$*) delays.
- [x] **Figure 7.5** (`assets/Figure-7.5.png`) — Internal functional block diagram of the 555 timer IC alongside external RC wiring configurations for Monostable (one-shot) and Astable (free-running oscillator) operation.
- [x] **Figure 7.6** (`assets/Figure-7.6.png`) — Flip-flop conversions using excitation logic: $D \to T$ (XOR gate), $D \to JK$ (multiplexed next-state logic), and $JK \to D$ (inverted $K = \overline{D}$).
- [x] **Figure 7.7** (`assets/Figure-7.7.png`) — Gate-level internals of a Master-Slave SR/JK flip-flop alongside timing waveforms demonstrating the "ones-catching" hazard caused by a transient input pulse during the active master clock window.
- [x] **Figure 7.8** (`assets/Figure-7.8.png`) — Classic 6-NAND positive-edge-triggered D flip-flop schematic, internal SR flip-flop construction, and edge-triggered input-to-output timing waveforms for D, JK, and T flip-flops.
- [x] **Figure 7.9** (`assets/Figure-7.9.png`) — Edge-triggered SR flip-flop gate-level schematic (pulse-steered NAND stages driving an output SR latch) alongside its clocked input-output timing waveform highlighting Set, Hold, Reset, and the forbidden $S=R=1$ region.
- [x] **Figure 7.10** (`assets/Figure-7.10.png`) — Edge-triggered JK flip-flop gate-level schematic showing 3-input input steering NAND gates with $Q$ and $\overline{Q}$ cross-feedback, alongside a rising-edge timing waveform demonstrating Hold, Reset, Set, and Toggle.
- [x] **Figure 7.11** (`assets/Figure-7.11.png`) — T (Toggle) flip-flop realizations from a JK flip-flop ($J=K=T$) and from a D flip-flop with XOR feedback ($D = T \oplus Q$), together with a divide-by-2 and cascaded divide-by-4 timing diagram.

## [8. Registers, Counters, and Finite State Machines](./08-Registers-Counters-And-Finite-State-Machines.md) (12 figures)

- [x] **Figure 8.1** (`assets/Figure-8.1.png`) — Four-bit Universal Shift Register (`74194` architecture) built from four D flip-flops and four 4-to-1 mode multiplexers controlled by $(S_1, S_0)$ for Hold, Shift-Right, Shift-Left, and Parallel-Load.
- [x] **Figure 8.2** (`assets/Figure-8.2.png`) — Comparison of a 4-bit Ring Counter (4 states, direct feedback $D_3 = Q_0$) and a 4-bit Johnson Counter (8 glitch-free states, inverted feedback $D_3 = \overline{Q_0}$).
- [x] **Figure 8.3** (`assets/Figure-8.3.png`) — Comparison of a 4-bit Asynchronous Ripple Counter (cascaded clocks, cumulative $4 \, t_{pcq}$ skew) versus a 4-bit Synchronous Binary Counter (common clock, parallel AND enable chain, simultaneous edge transitions).
- [x] **Figure 8.4** (`assets/Figure-8.4.png`) — Structural block diagrams comparing the Moore FSM (outputs depend only on State Register $S$) and the Mealy FSM (outputs depend on both State Register $S$ and primary inputs $X$).
- [x] **Figure 8.5** (`assets/Figure-8.5.png`) — Basic building blocks of an Algorithmic State Machine (ASM) chart—State Box (Moore outputs), Decision Box, and Conditional Output Box (Mealy outputs)—showing one complete ASM block.
- [x] **Figure 8.6** (`assets/Figure-8.6.png`) — Huffman model of an asynchronous sequential circuit showing combinational logic with direct feedback delay paths and race/hazard considerations.
- [x] **Figure 8.7** (`assets/Figure-8.7.png`) — Practical counter and shift-register applications: ripple frequency-divider chain, 4-bit Johnson counter waveform, and PISO/SIPO serial-link conversion.
- [x] **Figure 8.8** (`assets/Figure-8.8.png`) — Moore versus Mealy FSM block diagrams and timing waveforms illustrating Moore synchronous output changes versus Mealy immediate input-dependent transitions.
- [x] **Figure 8.9** (`assets/Figure-8.9.png`) — Four-bit Serial-In, Serial-Out (SISO) shift register schematic using four cascaded D flip-flops alongside a cycle-by-cycle timing diagram showing $n = 4$ clock-cycle propagation delay from $D_{\text{in}}$ to $D_{\text{out}}$.
- [x] **Figure 8.10** (`assets/Figure-8.10.png`) — Four-bit Serial-In, Parallel-Out (SIPO) shift register showing serial shifting across four D flip-flops, parallel output taps $Q_3\text{--}Q_0$, and an optional output storage latch preventing mid-shift ripple.
- [x] **Figure 8.11** (`assets/Figure-8.11.png`) — Four-bit Parallel-In, Serial-Out (PISO) shift register schematic showing 2-to-1 `SHIFT/LOAD_n` steering multiplexers before each D flip-flop and a timing waveform showing 1-cycle parallel load followed by 3 shift cycles.
- [x] **Figure 8.12** (`assets/Figure-8.12.png`) — Four-bit Parallel-In, Parallel-Out (PIPO) register schematic with synchronous `LOAD` enable multiplexers and a 1-clock-cycle parallel capture timing waveform.

## [9. Timing, Synchronization, and Clocking](./09-Timing-Synchronization-And-Clocking.md) (6 figures)

- [x] **Figure 9.1** (`assets/Figure-9.1.png`) — Register-to-register synchronous timing path between launching flip-flop $R_1$ and capturing flip-flop $R_2$ showing clock distribution delays ($t_{\text{clk1}}, t_{\text{clk2}}$), clock-to-Q delays ($t_{ccq}, t_{pcq}$), combinational delays ($t_{cd}, t_{pd}$), and setup/hold timing windows.
- [x] **Figure 9.2** (`assets/Figure-9.2.png`) — Mechanical hill-analogy of bistable stability and metastability alongside waveforms showing an asynchronous input transition violating the setup/hold aperture and causing a delayed metastable resolution time $t_{\text{res}}$.
- [x] **Figure 9.3** (`assets/Figure-9.3.png`) — Two-flip-flop (2-FF) synchronizer architecture and timing diagram showing `FF1` resolving a metastable event within one destination clock period $T_{\text{clk,B}}$ before `FF2` samples `SYNC_OUT`.
- [x] **Figure 9.4** (`assets/Figure-9.4.png`) — Symmetric H-Tree clock distribution network showing equalized interconnect path lengths from the root clock buffer to all leaf clock sinks to minimize spatial clock skew.
- [x] **Figure 9.5** (`assets/Figure-9.5.png`) — Comparison of an unpipelined combinational datapath (delay $3T$, throughput $1/(3T)$) versus a 3-stage pipelined datapath with intermediate registers (clock period $T$, latency $3T$, throughput $1/T$).
- [x] **Figure 9.6** (`assets/Figure-9.6.png`) — Two-flip-flop synchronizer resolving metastability when an asynchronous input signal crosses into a synchronous clock domain.

## [10. Memory Systems](./10-Memory-Systems.md) (7 figures)

- [x] **Figure 10.1** (`assets/Figure-10.1.png`) — The computer memory hierarchy pyramid illustrating registers, L1/L2/L3 SRAM caches, main DRAM memory, NAND Flash SSDs, and magnetic/optical secondary storage ordered by access latency, capacity, and cost per bit.
- [x] **Figure 10.2** (`assets/Figure-10.2.png`) — Transistor-level schematics comparing a 6-transistor (6T) Static RAM (SRAM) cell (cross-coupled inverters plus two access NMOS transistors) against a 1-transistor, 1-capacitor (1T1C) Dynamic RAM (DRAM) cell.
- [x] **Figure 10.3** (`assets/Figure-10.3.png`) — Memory array expansion using* $1\text{K} \times 4$ *SRAM chips: (a) Word-width expansion to* $1\text{K} \times 8$ *(shared address and* $\overline{\text{CS}}$*, split data nibbles); (b) Address-capacity expansion to* $2\text{K} \times 4$ *(decoded MSB address line driving separate* $\overline{\text{CS}_0}$ *and* $\overline{\text{CS}_1}$*, shared data bus).
- [x] **Figure 10.4** (`assets/Figure-10.4.png`) — Comparison of the three cache block placement architectures—Direct-Mapped ($1$-way), $N$-Way Set-Associative, and Fully Associative—showing address breakdown into Tag, Index, and Block Offset fields.
- [x] **Figure 10.5** (`assets/Figure-10.5.png`) — Virtual-to-physical address translation flow through the Translation Lookaside Buffer (TLB) and multi-level hardware Page Table Walker, showing Page Offset preservation and Page Fault exception path.
- [x] **Figure 10.6** (`assets/Figure-10.6.png`) — Hamming $(7,4)$ Error-Correcting Code (ECC) parity-bit layout ($P_1, P_2, P_4$) and syndrome-based single-bit error correction logic.
- [x] **Figure 10.7** (`assets/Figure-10.7.png`) — Cache memory address breakdown (`Tag | Index | Block Offset`) comparing direct-mapped versus $N$-way set-associative tag lookup.

## [11. Programmable Logic Devices](./11-Programmable-Logic-Devices.md) (5 figures)

- [x] **Figure 11.1** (`assets/Figure-11.1.png`) — Structural comparison of two-level fixed-architecture programmable devices: (a) PROM (fixed AND decoder, programmable OR), (b) PLA (programmable AND, programmable OR), and (c) PAL (programmable AND, fixed OR).
- [x] **Figure 11.2** (`assets/Figure-11.2.png`) — Architecture of a Complex Programmable Logic Device (CPLD) showing multiple PAL-like Function Blocks surrounding a central Programmable Interconnect Matrix (PIM) and I/O blocks.
- [x] **Figure 11.3** (`assets/Figure-11.3.png`) — Internal architecture of an FPGA Logic Element / Slice containing a $k$-input Look-Up Table (LUT), dedicated fast carry-chain logic, a configurable D flip-flop, and routing output multiplexers.
- [x] **Figure 11.4** (`assets/Figure-11.4.png`) — Comparison of ASIC physical layout methodologies: (a) Gate Array / Structured ASIC (prefabricated transistor base, custom metal routing only), (b) Standard-Cell ASIC (rows of pre-characterized library cells with custom routing channels), and (c) Full-Custom ASIC (hand-crafted transistor geometries).
- [x] **Figure 11.5** (`assets/Figure-11.5.png`) — End-to-end FPGA CAD design flow from RTL entry, synthesis, technology mapping, place-and-route, and static timing analysis to bitstream generation.

## [12. Hardware Description Languages](./12-Hardware-Description-Languages.md) (3 figures)

- [x] **Figure 12.1** (`assets/Figure-12.1.png`) — Dual HDL design and verification workflow showing the Synthesizable RTL Design Under Test (DUT) mapped to gate-level hardware alongside the non-synthesizable Testbench environment driving stimulus and checking assertions.
- [x] **Figure 12.2** (`assets/Figure-12.2.png`) — Stratified SystemVerilog simulation event-scheduling loop at a single time step* $t$*, illustrating the Active region (blocking assignments), Inactive (`#0`), Non-Blocking Assignment (NBA) update region, Observed (SVA evaluation), and Postponed (`$strobe`) regions.
- [x] **Figure 12.3** (`assets/Figure-12.3.png`) — Comparison of HDL modeling styles (structural netlist, continuous-assign dataflow, and procedural behavioral) synthesizing to equivalent hardware.

## [13. Register Transfer Level Design](./13-Register-Transfer-Level-Design.md) (6 figures)

- [x] **Figure 13.1** (`assets/Figure-13.1.png`) — Canonical RTL Datapath-and-Control partition showing external data inputs/outputs flowing through the Datapath (registers, MUXes, ALU) and Control/Status handshake signals (`Control Word` and `Status Flags`) connecting the Control Unit FSM.
- [x] **Figure 13.2** (`assets/Figure-13.2.png`) — Complete RTL design of Euclid's GCD processor showing the Datapath (registers A and B, operand multiplexers, subtractor, and comparator) alongside the 2-state ASMD Control Chart.
- [x] **Figure 13.3** (`assets/Figure-13.3.png`) — Complete datapath architecture of the Mano Basic Computer showing the* $4096 \times 16$ *Memory, the eight CPU registers (`AR`, `PC`, `DR`, `AC`, `IR`, `TR`, `INPR`, `OUTR`), the 16-bit Common Bus (`S2:S0`), and the ALU feeding `AC` and `E`.
- [x] **Figure 13.4** (`assets/Figure-13.4.png`) — Finite State Machine with Datapath (FSMD) partitioning showing control signals from FSM to datapath and status flags returning to the controller.
- [x] **Figure 13.5** (`assets/Figure-13.5.png`) — Register-transfer operation ($R_2 \leftarrow R_1 + R_3$) implemented with edge-triggered registers, tri-state/mux bus routing, and ALU.
- [x] **Figure 13.6** (`assets/Figure-13.6.png`) — RTL datapath integrating a multi-port register file, ALU, status flags, and control-word multiplexers.

## [14. Instruction Set Architecture](./14-Instruction-Set-Architecture.md) (5 figures)

- [x] **Figure 14.1** (`assets/Figure-14.1.png`) — Comparison of fixed-width 32-bit RISC-V instruction formats (R-type, I-type, S-type, B-type, U-type, and J-type), highlighting consistent placement of `opcode`, `rd`, `rs1`, and `rs2` fields for parallel register-file read.
- [x] **Figure 14.2** (`assets/Figure-14.2.png`) — Downward-growing runtime memory stack layout illustrating nested stack frames, Frame Pointer (`FP`), Stack Pointer (`SP`), saved return addresses (`RA`), callee-saved registers, and local variables.
- [x] **Figure 14.3** (`assets/Figure-14.3.png`) — Common ISA addressing modes (immediate, register, base-displacement, PC-relative, indirect) illustrating effective address calculation.
- [x] **Figure 14.4** (`assets/Figure-14.4.png`) — Fixed-width 32-bit RISC instruction encoding formats (R-type, I-type, S-type, B-type, U-type, J-type) showing opcode, register, and immediate bit fields.
- [x] **Figure 14.5** (`assets/Figure-14.5.png`) — Stored-program computer organization comparing Von Neumann (unified instruction/data memory) versus Harvard (separate instruction/data buses).

## [15. Designing a CPU](./15-Designing-A-CPU.md) (8 figures)

- [x] **Figure 15.1** (`assets/Figure-15.1.png`) — Complete Single-Cycle RISC processor datapath and control unit (RV32I / MIPS style) showing Instruction Memory, Register File, Immediate Extender, ALU, Data Memory, PC update multiplexers, and Main/ALU Control Decoders.
- [x] **Figure 15.2** (`assets/Figure-15.2.png`) — Multi-Cycle processor datapath showing a single Unified Memory, a single shared ALU, intermediate state registers (`IR`, `MDR`, `A`, `B`, `ALUOut`), and a multi-state Control Unit FSM.
- [x] **Figure 15.3** (`assets/Figure-15.3.png`) — Five-stage pipelined RISC processor (`IF`, `ID`, `EX`, `MEM`, `WB`) showing inter-stage pipeline registers (`IF/ID`, `ID/EX`, `EX/MEM`, `MEM/WB`), data forwarding paths (`ForwardA`, `ForwardB`), and the Hazard Detection Unit.
- [x] **Figure 15.4** (`assets/Figure-15.4.png`) — Multi-cycle pipeline execution diagram illustrating an EX-to-EX data forwarding path (`add -> sub`) alongside a 1-cycle load-use pipeline stall bubble (`lw -> and`) followed by MEM-to-EX forwarding.
- [x] **Figure 15.5** (`assets/Figure-15.5.png`) — Microprogrammed control unit block diagram with control address register (CAR), control store ROM, and microinstruction sequencer.
- [x] **Figure 15.6** (`assets/Figure-15.6.png`) — Core single-cycle CPU building blocks: Program Counter (PC), Instruction Memory, Register File, Sign Extender, ALU, and Data Memory.
- [x] **Figure 15.7** (`assets/Figure-15.7.png`) — Exception and interrupt handling hardware showing `EPC` save, `Cause` register encoding, and PC redirection to the trap vector.
- [x] **Figure 15.8** (`assets/Figure-15.8.png`) — Classic 5-stage RISC pipeline (`IF -> ID -> EX -> MEM -> WB`) showing pipeline registers, ALU-to-ALU forwarding paths, and load-use hazard stall unit.

## [16. Integrating Memory, Peripherals, and Software](./16-Integrating-Memory-Peripherals-And-Software.md) (4 figures)

- [x] **Figure 16.1** (`assets/Figure-16.1.png`) — Top-level System-on-Chip (SoC) block diagram showing the CPU core, Instruction/Data caches, DMA controller, High-Speed System Crossbar (AXI/AHB), Peripheral Bridge, and Memory-Mapped Peripherals (Boot ROM, SRAM, GPIO, Timer/PWM, UART, SPI, I2C, and Interrupt Controller).
- [x] **Figure 16.2** (`assets/Figure-16.2.png`) — Internal hardware structure of a single bidirectional GPIO pad cell showing the output push-pull/open-drain driver, tri-state direction enable, programmable pull-up/pull-down resistors, Schmitt-trigger input buffer, 2-FF input synchronizer, and alternate-function multiplexers.
- [x] **Figure 16.3** (`assets/Figure-16.3.png`) — Standard 8-N-1 UART asynchronous serial frame waveform showing idle HIGH state, Start bit (`0`), 8 LSB-first data bits (`D0`–`D7`), Stop bit (`1`), and receiver 16x oversampling mid-bit sampling points.
- [x] **Figure 16.4** (`assets/Figure-16.4.png`) — Embedded system boot sequence from reset vector in Boot ROM through C runtime startup to main application execution in SRAM.

## [17. Advanced Microarchitecture](./17-Advanced-Microarchitecture.md) (5 figures)

- [x] **Figure 17.1** (`assets/Figure-17.1.png`) — Out-of-order superscalar processor microarchitecture illustrating In-Order Fetch/Decode, Register Alias Table (RAT) renaming, Reservation Stations (Issue Queue), parallel Execution Units, Common Data Bus (CDB), Load/Store Queue (LSQ), and in-order Reorder Buffer (ROB) retirement.
- [x] **Figure 17.2** (`assets/Figure-17.2.png`) — State transition diagram of a 2-bit saturating counter dynamic branch predictor (`Strongly Not-Taken`, `Weakly Not-Taken`, `Weakly Taken`, `Strongly Taken`) alongside a two-level `(m, n)` correlating predictor combining a Global Branch History Register (GHR) with `PC` bits.
- [x] **Figure 17.3** (`assets/Figure-17.3.png`) — Multiprocessor interconnection topologies comparing (a) Shared Time-Multiplexed Bus, (b)* $N \times N$ *Non-Blocking Crossbar Switch, (c) Omega Multistage Interconnection Network (MIN), and (d) 3D Binary Hypercube (*$P = 8$ *nodes).
- [x] **Figure 17.4** (`assets/Figure-17.4.png`) — Dynamic branch prediction (2-bit saturating counter / BTB) and speculative execution pipeline rollback on branch misprediction.
- [x] **Figure 17.5** (`assets/Figure-17.5.png`) — Issue-slot utilization comparing scalar in-order, superscalar, and Simultaneous Multithreading (SMT) pipelines.

## [18. Input/Output and Interconnect](./18-Input-Output-And-Interconnect.md) (5 figures)

- [x] **Figure 18.1** (`assets/Figure-18.1.png`) — Direct Memory Access (DMA) system architecture illustrating `DMA_REQ`/`DMA_ACK` peripheral handshaking, `HOLD`/`HLDA` bus mastership transfer with the CPU, and direct peripheral-to-memory data transfers.
- [x] **Figure 18.2** (`assets/Figure-18.2.png`) — Four-bit R-2R Ladder Digital-to-Analog Converter (DAC) schematic showing binary-weighted current division across the R-2R resistor network and an inverting op-amp current-to-voltage output stage.
- [x] **Figure 18.3** (`assets/Figure-18.3.png`) — Block diagram of a Successive Approximation Register (SAR) ADC showing the Sample-and-Hold (S/H) circuit, analog comparator, internal N-bit DAC, and binary-search SAR control logic.
- [x] **Figure 18.4** (`assets/Figure-18.4.png`) — Timing waveforms comparing asynchronous UART framing, synchronous SPI (MOSI/MISO/SCLK/CS), and open-drain I2C (SDA/SCL) protocols.
- [x] **Figure 18.5** (`assets/Figure-18.5.png`) — Comparison of programmed I/O (polling), interrupt-driven I/O, and Direct Memory Access (DMA) data-transfer paths between peripheral and memory.

## [19. Implementation, Verification, and Test](./19-Implementation-Verification-And-Test.md) (5 figures)

- [x] **Figure 19.1** (`assets/Figure-19.1.png`) — Universal Verification Methodology (UVM) testbench architecture showing the Test, Environment, Agent (Sequencer, Driver, Monitor), Scoreboard with Reference Model, and Coverage Collector connected to the DUT via a virtual interface.
- [x] **Figure 19.2** (`assets/Figure-19.2.png`) — Scan-chain Design for Test (DFT) architecture replacing standard D flip-flops with Multiplexed-D Scan Flip-Flops (`SDFF`) stitched serially into a shift register (`SCAN_IN` to `SCAN_OUT`) controlled by `SCAN_EN`.
- [x] **Figure 19.3** (`assets/Figure-19.3.png`) — IEEE 1149.1 JTAG Boundary Scan architecture showing the 4-wire Test Access Port (`TCK`, `TMS`, `TDI`, `TDO`), the 16-state TAP Controller FSM, Instruction Register, and Boundary Scan Cells encircling every I/O pad.
- [x] **Figure 19.4** (`assets/Figure-19.4.png`) — ASIC RTL-to-GDSII physical design flow (synthesis, floorplanning, placement, clock-tree synthesis, routing, and DRC/LVS signoff).
- [x] **Figure 19.5** (`assets/Figure-19.5.png`) — Scan-chain Design-for-Testability (DFT) converting regular D flip-flops into multiplexed scan flip-flops for shift-in/capture/shift-out testing.
