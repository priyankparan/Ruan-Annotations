---
subject: "Solid State Electronic Devices"
topic: 14
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[13-Junction-FET-MESFET-and-HEMT|← Previous]] | [[15-Optoelectronic-Devices|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 14. Memory and Nonvolatile Devices

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Memory and Nonvolatile Devices))
    Semiconductor Memory Overview
      Memory Classification Hierarchy
      Volatile vs Nonvolatile Memories
      Cell Density Speed Endurance Retention
    Volatile Memory Cells
      6T SRAM Cell Device View
      1T1C DRAM Cell Structure
      Trench and Stacked Storage Capacitors
      Leakage Mechanisms and Refresh Retention Time
    Floating-Gate and Flash Devices
      Floating-Gate MOSFET Structure
      Threshold Voltage Shift Delta-VT
      Channel Hot-Electron Injection CHE
      Fowler-Nordheim Tunneling Program-Erase
      EPROM EEPROM NOR and NAND Flash
      Multi-Level Cells MLC TLC QLC
      3D NAND and Charge-Trap CTF Devices
      Endurance Wear-Out and Data Retention
    Emerging Nonvolatile Memories
      Ferroelectric Memory FeRAM FeFET
      Magnetoresistive Memory STT-MRAM
      Phase-Change Memory PCM
      Resistive Memory RRAM Memristor
    Charge-Coupled Devices
      CCD Potential Wells and Clocking
      Charge-Transfer Efficiency CTE
      Linear and Area Image Sensing
```

---

## 14.1 Semiconductor Memory Overview

Semiconductor memories store digital binary (or multi-bit) information as controllable physical states—such as bistable latch voltages, capacitor charge packets, trapped floating-gate charge, ferroelectric polarization, magnetic tunnel resistance, or amorphous/crystalline phase resistance—arranged in dense two- or three-dimensional crossbar arrays addressed by **word lines (WLs)** and **bit lines (BLs)**.

### 14.1.1 Memory classification

Semiconductor memories are classified by **data persistence without power**, **access mode**, and **physical storage mechanism**:

```mermaid
flowchart TD
    M["Semiconductor Memory"] --> V["Volatile Memory"]
    M --> NV["Nonvolatile Memory NVM"]
    V --> SRAM["SRAM 6T Bistable Latch"]
    V --> DRAM["DRAM 1T1C Charge Storage"]
    NV --> FG["Floating-Gate and Charge-Trap Flash"]
    NV --> EM["Emerging Nonvolatile Memories"]
    FG --> NOR["NOR Flash Random Access"]
    FG --> NAND["2D and 3D NAND Flash High Density"]
    EM --> FERAM["FeRAM and FeFET"]
    EM --> MRAM["STT-MRAM"]
    EM --> PCM["Phase-Change Memory PCM"]
    EM --> RRAM["Resistive Memory RRAM"]
```

### 14.1.2 Volatile and nonvolatile devices

* **Volatile Memory (SRAM, DRAM):** Retains stored data only while external power supply $V_{DD}$ is applied; stored logic states are lost immediately upon power interruption (or within milliseconds in DRAM unless refreshed).
* **Nonvolatile Memory (NVM — Flash, EEPROM, MRAM, FeRAM, PCM, RRAM):** Retains stored information indefinitely (typically $> 10\text{ years}$ at $85^\circ\text{C}$) with **zero standby power** when the power supply is disconnected, relying on energy barriers ($> 1\text{–}3\text{ eV}$) that prevent thermal equilibration at room temperature.

### 14.1.3 Memory cell requirements

Evaluating memory technologies involves a fundamental trade-off among five device-level metrics:

1. **Cell Footprint ($F^2$ units):** Area of a single bit cell expressed in multiples of the minimum lithographic feature size squared ($F^2$), governing bit density and cost per bit ($6\text{–}8 F^2$ for DRAM, $\sim 4 F^2$ for 2D NAND, $< 1 F^2$ effective for 3D NAND, vs. $120\text{–}150 F^2$ for 6T SRAM).
2. **Read / Write Latency:** Switching time required to sense or alter the bit state ($\sim 0.3\text{–}2\text{ ns}$ for SRAM, $\sim 10\text{–}30\text{ ns}$ for DRAM/MRAM, $\sim 10\text{–}100\ \mu\text{s}$ for NAND read/program, and $\sim 1\text{–}5\text{ ms}$ for block erase).
3. **Endurance (Write/Erase Cycling):** Maximum number of program/erase cycles before dielectric wear-out or physical fatigue degrades the sensing window ($> 10^{15}$ cycles for SRAM/DRAM/MRAM, $\sim 10^4\text{–}10^5$ cycles for SLC/TLC Flash).
4. **Data Retention Time:** Duration over which the programmed state remains distinguishable from the erased state without refresh ($\sim 64\text{ ms}$ for DRAM vs. $> 10\text{ years}$ for NVM).
5. **Programming Voltage & Energy per Bit:** Low-voltage compatibility with scaled CMOS logic ($0.7\text{–}1.2\text{ V}$ for SRAM/MRAM vs. $15\text{–}20\text{ V}$ charge-pump pulses required for Flash tunneling).

| Memory Technology | Storage Mechanism | Cell Area | Read / Write Time | Endurance (Cycles) | Nonvolatile? | Primary System Role |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **SRAM (6T)** | Bistable CMOS latch | $120\text{–}150\, F^2$ | $< 1\text{ ns}$ / $< 1\text{ ns}$ | $> 10^{16}$ | No | On-chip CPU caches (L1, L2, L3) |
| **DRAM (1T1C)** | Charge on storage capacitor | $6\text{–}8\, F^2$ | $\sim 15\text{ ns}$ / $\sim 15\text{ ns}$ | $> 10^{16}$ | No (refresh) | Main system working memory |
| **NOR Flash** | Trapped charge on floating gate | $10\, F^2$ | $\sim 50\text{ ns}$ / $\sim 10\ \mu\text{s}$ | $10^5$ | Yes | Code execution-in-place (XIP), firmware |
| **3D NAND Flash** | Trapped charge in $\text{Si}_3\text{N}_4$ / FG | $< 1\, F^2$ (eff.) | $\sim 25\ \mu\text{s}$ / $\sim 200\ \mu\text{s}$ | $10^3\text{–}10^5$ | Yes | Solid-state drives (SSDs), mass storage |
| **STT-MRAM** | Spin-polarized MTJ resistance | $10\text{–}20\, F^2$ | $\sim 5\text{ ns}$ / $\sim 10\text{ ns}$ | $> 10^{15}$ | Yes | Embedded NVM, last-level cache replacement |
| **PCM / RRAM** | Phase or filament resistance | $4\text{–}12\, F^2$ | $\sim 10\text{ ns}$ / $\sim 50\text{ ns}$ | $10^6\text{–}10^9$ | Yes | Storage-class memory, neuromorphic arrays |

---


![Figure 14.6](./assets/Figure-14.6.png)
> *Figure 14.6: Semiconductor memory cell taxonomy comparing 6T SRAM, 1T1C DRAM, floating-gate Flash, and emerging non-volatile MRAM/RRAM cells.*

## 14.2 Volatile Memory Cells

### 14.2.1 SRAM cell (device view)

A standard **6-Transistor (6T) Static Random-Access Memory (SRAM)** cell stores one bit on two cross-coupled CMOS inverters ($M_1\text{–}M_2$ and $M_3\text{–}M_4$) forming a regenerative bistable latch, accessed via two NMOS pass-gate transistors ($M_5, M_6$) controlled by the **Word Line (WL)** and connected to complementary **Bit Lines (**$\text{BL}$ **and** $\overline{\text{BL}}$**)**:

* **Hold State (**$\text{WL} = 0$**):** Access transistors $M_5, M_6$ are OFF; the cross-coupled inverters hold internal storage nodes $Q$ and $\overline{Q}$ indefinitely at $(V_{DD}, 0)$ or $(0, V_{DD})$ with zero static current (aside from subthreshold/gate leakage).
* **Device Sizing Constraints (Read Stability vs. Writability):**
  1. **Read Stability (Static Noise Margin):** When $\text{WL}$ turns ON to read a stored `'0'` at node $Q$ ($V_Q = 0$) while $\text{BL}$ is precharged to $V_{DD}$, current flows through $M_5$ and pull-down NMOS $M_1$, raising $V_Q$ slightly. To prevent $V_Q$ from exceeding the trip point of the opposite inverter (which would flip the cell), the pull-down transistor must be stronger than the access transistor: **Cell Ratio** $\text{CR} = \frac{(W/L)_{M1}}{(W/L)_{M5}} \approx 1.5\text{–}2.0$.
  2. **Writability:** To overwrite a stored `'1'` at node $Q$ by pulling $\text{BL}$ to $0\text{ V}$, the NMOS access transistor $M_5$ must overpower the PMOS pull-up transistor $M_2$: **Pull-Up Ratio** $\text{PR} = \frac{(W/L)_{M2}}{(W/L)_{M5}} \le 1.0$.

### 14.2.2 DRAM cell: 1T1C structure

A **1-Transistor, 1-Capacitor (1T1C) Dynamic RAM (DRAM)** cell achieves $15\text{–}20\times$ higher density than SRAM by storing a bit as electrical charge $Q_s = C_s V_{DD}$ (logic `'1'`) or $Q_s = 0$ (logic `'0'`) on a tiny storage capacitor $C_s$ ($\sim 10\text{–}25\text{ fF}$) gated by a single low-leakage NMOS **access transistor**:

* **Destructive Read & Sense-Amplifier Amplification:** Before a read, the bit line (parasitic capacitance $C_{\text{BL}} \gg C_s$, typically $C_{\text{BL}} / C_s \approx 5\text{–}10$) is precharged to $V_{DD}/2$. When $\text{WL}$ turns ON, charge sharing between $C_s$ and $C_{\text{BL}}$ produces a tiny voltage perturbation $\Delta V_{\text{BL}}$ on the bit line:
  $$\Delta V_{\text{BL}} = \pm \frac{V_{DD}}{2}\left(\frac{C_s}{C_s + C_{\text{BL}}}\right)$$
  Because $C_{\text{BL}} \gg C_s$, $\Delta V_{\text{BL}}$ is only $\sim 50\text{–}150\text{ mV}$. A cross-coupled differential **sense amplifier** detects this small signal, amplifies it back to full rail ($V_{DD}$ or $0\text{ V}$), and **writes the full charge back** into $C_s$ before $\text{WL}$ closes.

### 14.2.3 Storage capacitor technologies: trench and stacked

Because reliable sense-amplifier detection requires maintaining $C_s \gtrsim 15\text{–}20\text{ fF}$ even as cell footprint shrinks below $0.002\ \mu\text{m}^2$, DRAM capacitors extend into the third dimension using high-$\kappa$ dielectrics ($\text{ZrO}_2 / \text{Al}_2\text{O}_3 / \text{ZrO}_2$, ZAZ) in two geometries:

1. **Deep Trench Capacitor:** Etches a deep, high-aspect-ratio vertical hole ($5\text{–}10\ \mu\text{m}$ deep) into the silicon substrate beneath the access transistor, lined with high-$\kappa$ dielectric and filled with doped polysilicon.
2. **Stacked (Cylinder / Pillar) Capacitor:** Builds tall three-dimensional metal-insulator-metal (MIM) cups or cylinders **above** the access transistor and bit line, maximizing surface area per unit footprint.

### 14.2.4 Leakage and retention time

Stored charge $Q_s$ gradually leaks off $C_s$ through three mechanisms: (1) **subthreshold leakage** through the OFF access transistor (requiring elevated $V_T$ via negative word-line off-bias), (2) **reverse-bias** $p\text{-}n$ **junction / GIDL leakage** at the storage node diffusion, and (3) **capacitor dielectric tunneling**. The **retention time** $t_{\text{ret}}$ before voltage drops below the sense-amplifier noise margin is:

$$t_{\text{ret}} = \frac{C_s \, \Delta V_{\min}}{I_{\text{leak}}}$$

Consequently, every DRAM row must be periodically read and rewritten (**refreshed**) every $32\text{–}64\text{ ms}$ (and every $8\text{–}16\text{ ms}$ at elevated temperatures $> 85^\circ\text{C}$).

![Figure 14.1](./assets/Figure-14.1.png)
> *Figure 14.1: Volatile memory cell architectures: (a) 6T CMOS SRAM cell showing cross-coupled inverters and access transistors, and (b) 1T1C DRAM cell cross-section with high-aspect-ratio stacked storage capacitor and bit-line charge-sharing sense circuit.*

---

## 14.3 Floating-Gate Devices

Invented by Dawon Kahng and Simon Sze in 1967, the **Floating-Gate MOSFET (FGMOS)** forms the physical foundation of EPROM, EEPROM, and Flash nonvolatile memories.

### 14.3.1 Floating-gate MOSFET structure

An FGMOS modifies a standard $n$-channel MOSFET by inserting a second, completely electrically isolated polysilicon electrode—the **Floating Gate (FG)**—inside the gate dielectric stack between the silicon channel and the upper **Control Gate (CG)**:

* **Tunnel Oxide ($t_{\text{tun}} \approx 7\text{–}10\text{ nm}$ of thermal $\text{SiO}_2$):** Separates the floating gate from the underlying silicon channel. Thick enough to block direct tunneling at zero bias for $> 10\text{ years}$, yet thin enough to allow high-field Fowler-Nordheim tunneling or hot-electron injection during programming/erase.
* **Inter-Poly Dielectric (IPD):** An **ONO ($\text{SiO}_2 / \text{Si}_3\text{N}_4 / \text{SiO}_2$)** stack with higher effective dielectric constant separating the floating gate from the upper control gate, engineered so a large fraction of applied control-gate voltage couples capacitively onto the floating gate (**coupling ratio** $\alpha_{\text{CG}} = \frac{C_{\text{IPD}}}{C_{\text{IPD}} + C_{\text{tun}} + C_S + C_D} \approx 0.6\text{–}0.75$).

### 14.3.2 Threshold shift and charge storage

When a net charge $Q_{\text{FG}}$ ($\text{C/cm}^2$) is injected onto the floating gate, Gauss's law across the inter-poly dielectric shifts the threshold voltage $V_T$ seen from the **Control Gate** by $\Delta V_T$:

$$\Delta V_T = -\frac{Q_{\text{FG}}}{C_{\text{IPD}}}$$

* **Erased State (Logic `'1'`):** Zero or slightly positive charge on the floating gate ($Q_{\text{FG}} \approx 0$), yielding a **low threshold voltage** $V_{T,\text{erased}}$ ($\approx 1\text{–}2\text{ V}$). Applying a read voltage $V_{\text{read}}$ between $V_{T,\text{erased}}$ and $V_{T,\text{prog}}$ turns the transistor **ON** ($I_D > 0$).
* **Programmed State (Logic `'0'`):** Negative electron charge ($Q_{\text{FG}} < 0$) stored on the floating gate screens the control gate field, shifting the threshold voltage **positively** to a **high threshold voltage** $V_{T,\text{prog}} = V_{T,\text{erased}} + \frac{\vert{}Q_{\text{FG}}\vert{}}{C_{\text{IPD}}}$ ($\approx 4\text{–}6\text{ V}$). Under the same read bias $V_{\text{read}}$, the transistor remains **OFF** ($I_D \approx 0$).

![Figure 14.2](./assets/Figure-14.2.png)
> *Figure 14.2: Floating-Gate MOSFET cross-section showing the tunnel oxide, isolated floating gate, and ONO inter-poly dielectric, alongside $I_D\text{–}V_{\text{CG}}$ transfer curves illustrating the threshold voltage shift $\Delta V_T = -Q_{\text{FG}} / C_{\text{IPD}}$ between erased (`'1'`) and programmed (`'0'`) states.*

### 14.3.3 Hot-electron injection programming

Used in **EPROM** and **NOR Flash** for fast, bit-selective programming:

1. High positive voltages are applied simultaneously to the **Control Gate** ($V_{\text{CG}} \approx +9\text{ to }+12\text{ V}$) and the **Drain** ($V_D \approx +5\text{ to }+6\text{ V}$) with Source grounded ($V_S = 0$).
2. Channel electrons accelerating from source to drain gain kinetic energy exceeding the $\text{Si/SiO}_2$ conduction-band barrier ($\sim 3.1\text{ eV}$) near the high-field drain pinch-off region (**Channel Hot Electrons, CHE**).
3. Elastic scattering redirects a fraction of these energetic electrons upward toward the gate, where the strong positive control-gate field pulls them over the oxide barrier onto the floating gate, charging $Q_{\text{FG}} < 0$ within $\sim 1\text{–}10\ \mu\text{s}$.

### 14.3.4 Fowler-Nordheim tunneling erase

Used in **EEPROM** and both **NOR and NAND Flash** (where NAND uses FN tunneling for *both* programming and erasing):

* **FN Erase:** Applying a large negative voltage to the Control Gate ($V_{\text{CG}} \approx -15\text{ to }-20\text{ V}$, or grounding CG while pulsing the $p$-well to $+20\text{ V}$) creates a high electric field ($\mathcal{E}_{\text{ox}} \approx 10\text{ MV/cm}$) across the tunnel oxide. Stored electrons quantum-mechanically tunnel out of the floating gate through the triangular oxide barrier back into the silicon substrate, returning $V_T$ to $V_{T,\text{erased}}$.
* **FN Programming (in NAND Flash):** Applying $+18\text{ to }+20\text{ V}$ to the Control Gate with channel grounded causes electrons to tunnel uniformly from the inverted silicon channel into the floating gate at ultra-low current ($\sim \text{pA}$ per cell), allowing millions of NAND cells to be programmed simultaneously in parallel.

### 14.3.5 EPROM, EEPROM

* **EPROM (Erasable Programmable ROM):** Programmed electrically via CHE injection, but lacks electrical erase; must be erased globally by exposing the quartz-windowed package to **ultraviolet (UV) light** ($\lambda = 254\text{ nm}$), which photo-excites trapped electrons over the $3.1\text{ eV}$ oxide barrier.
* **EEPROM (Electrically Erasable PROM):** Adds a **2-transistor (2T) cell** (a floating-gate storage transistor with a thin tunneling window plus a dedicated select transistor) enabling **byte-by-byte electrical programming and erasing** via FN tunneling, at the cost of larger cell area.

### 14.3.6 NOR and NAND flash cells

**Flash memory** eliminates byte-level select transistors by erasing entire blocks of cells simultaneously, achieving single-transistor ($1\text{T}$) cell density in two array topologies:

1. **NOR Flash:** Memory cells are connected **in parallel** between individual bit-line contacts and a common ground line (like a NOR logic gate). Uses **CHE programming** and **FN block erase**. Provides **fast random-access read ($\sim 50\text{ ns}$)** so microprocessors can execute firmware directly (**Execute-In-Place, XIP**), though bit-line contacts enlarge cell area to $\sim 10 F^2$.
2. **NAND Flash:** Strings of $32\text{ to }128$ floating-gate transistors are connected **in series** without intermediate source/drain contacts between a single bit-line select transistor and a source-line select transistor (like a NAND gate). Uses **FN tunneling for both program and erase**. Eliminating per-cell contacts shrinks cell size to the theoretical planar limit ($\sim 4 F^2$), making NAND Flash the universal technology for high-capacity solid-state storage, though serial strings make random reads slower ($\sim 25\ \mu\text{s}$ page read).

![Figure 14.3](./assets/Figure-14.3.png)
> *Figure 14.3: Array architectures and bias conditions of (a) parallel-connected NOR Flash (CHE program, fast random access) and (b) series-string NAND Flash (FN program/erase, ultra-high density).*

### 14.3.7 Multi-level cells

Because FN programming pulse increments control the exact amount of charge $Q_{\text{FG}}$ placed on the floating gate with millivolt precision, a single physical transistor can store **multiple discrete threshold-voltage levels** ($2^N$ states for $N$ bits per cell):

* **SLC (Single-Level Cell, $1\text{ bit/cell}$):** $2$ $V_T$ states (`1`, `0`) — widest noise margin, fastest speed, highest endurance ($\sim 10^5$ cycles).
* **MLC ($2\text{ bits/cell}$):** $4$ $V_T$ states (`11`, `10`, `00`, `01`).
* **TLC ($3\text{ bits/cell}$):** $8$ $V_T$ states — mainstream consumer/enterprise SSDs.
* **QLC ($4\text{ bits/cell}$):** $16$ $V_T$ states — ultra-high density, requiring tight $V_T$ placement and strong LDPC error-correction coding (ECC).

### 14.3.8 3D NAND and charge-trap devices

Below the $\sim 15\text{ nm}$ planar node, 2D NAND hit two physical walls: (1) **floating-gate capacitive coupling interference** between adjacent cells separated by $< 15\text{ nm}$, and (2) **few-electron statistical noise** (where fewer than $100$ electrons represent a threshold state).

**3D Vertical NAND (V-NAND / BiCS)** solves both limits by rotating the NAND string **vertically** into hundreds of stacked alternating word-line gate planes ($100\text{–}300+$ layers) pierced by vertical cylindrical polysilicon channels, and replacing the conductive polysilicon floating gate with an insulating **Charge-Trap Flash (CTF)** dielectric stack (**SONOS / TANOS: Oxide–Nitride–Oxide**):

* Electrons tunnel into discrete deep traps inside the insulating **silicon nitride ($\text{Si}_3\text{N}_4$)** layer. Because charge is localized in non-conducting traps rather than spread across a conductive floating gate, a single oxide pinhole defect cannot drain the entire stored charge, eliminating cell-to-cell capacitive crosstalk and boosting reliability.

### 14.3.9 Endurance and data retention

* **Endurance Wear-Out:** Repeated high-field ($10\text{ MV/cm}$) FN tunneling cycles break $\equiv\text{Si–H}$ bonds and generate oxide traps ($Q_{ot}, D_{it}$) in the tunnel oxide, gradually narrowing the $V_T$ window between programmed and erased states until read errors exceed ECC correction capability.
* **Data Retention & Read Disturb:** Over years of storage, trapped electrons slowly escape via **Stress-Induced Leakage Current (SILC)** through oxide defects, while repeated reads on neighboring cells in a NAND string apply pass voltages ($V_{\text{pass}} \approx 6\text{–}8\text{ V}$) that cause weak unintended electron injection (**read disturb**).

---

## 14.4 Emerging Nonvolatile Memories

To bridge the latency and endurance gap between DRAM and NAND Flash, **emerging nonvolatile memories** store bits via non-charge physical state variables compatible with low-voltage CMOS back-end-of-line (BEOL) integration.

### 14.4.1 Ferroelectric memory (FeRAM)

**Ferroelectric RAM (FeRAM / FRAM)** replaces the linear dielectric in a 1T1C DRAM capacitor with a crystalline **ferroelectric perovskite** (such as $\text{Pb(Zr,Ti)O}_3$ [PZT] or CMOS-compatible doped $\text{HfO}_2$) that exhibits a bistable **remnant electric polarization** ($\pm P_r$) at zero applied electric field (a hysteretic $P\text{–}\mathcal{E}$ loop):

* Applying a positive or negative write pulse switches the spontaneous dipole orientation upward ($+P_r$, logic `'1'`) or downward ($-P_r$, logic `'0'`) within nanoseconds at low voltage ($1.2\text{–}3\text{ V}$).
* Readout is **destructive** (detecting whether a switching displacement-current pulse flows on the bit line, requiring write-back), whereas **Ferroelectric FETs (FeFETs)** integrate the ferroelectric directly into the transistor gate stack for non-destructive $V_T$ readout.

### 14.4.2 Magnetoresistive memory (MRAM)

**Spin-Transfer Torque MRAM (STT-MRAM)** stores data inside a **Magnetic Tunnel Junction (MTJ)** consisting of two thin ferromagnetic layers ($\text{CoFeB}$) separated by an ultra-thin crystalline **magnesium oxide ($\text{MgO}$, $\sim 1\text{ nm}$)** tunnel barrier:

* **Reference (Pinned) Layer:** Magnetic moment is fixed permanently in one direction.
* **Free Layer:** Magnetic moment can be switched between **Parallel (P)** (low electrical resistance $R_P$, logic `'0'`) and **Antiparallel (AP)** (high electrical resistance $R_{AP}$, logic `'1'`) via **Tunneling Magnetoresistance (TMR)** ($\text{TMR} = \frac{R_{AP} - R_P}{R_P} \approx 150\text{–}250\%$).
* **STT Writing:** Passing a spin-polarized write current through the MTJ transfers spin angular momentum directly to the free layer, flipping its magnetization without external magnetic fields. STT-MRAM offers **near-unlimited endurance ($> 10^{15}$ cycles)** and **nanosecond switching**, making it ideal for embedded flash replacement and persistent caches.

### 14.4.3 Phase-change memory

**Phase-Change Memory (PCM / PCRAM)** exploits the reversible thermal switching of a chalcogenide glass alloy—most commonly **$\text{Ge}_2\text{Sb}_2\text{Te}_5$ (GST)**—between two structural phases with a $10^3\times$ difference in electrical resistivity:

* **RESET (Amorphous High-Resistance State, Logic `'0'`):** A short, high-amplitude current pulse heats the GST cell above its melting point ($T_m \approx 600^\circ\text{C}$) and quenches it rapidly ($< 10\text{ ns}$), freezing atoms into a disordered amorphous glass ($\rho \sim 10^2\text{–}10^3\ \Omega\cdot\text{cm}$).
* **SET (Polycrystalline Low-Resistance State, Logic `'1'`):** A moderate, longer current pulse heats the GST above its crystallization temperature ($T_c \approx 150\text{–}200^\circ\text{C}$) below $T_m$, allowing atoms to order into a conductive crystalline phase ($\rho \sim 10^{-2}\ \Omega\cdot\text{cm}$).

### 14.4.4 Resistive memory (RRAM, memristor)

**Resistive RAM (RRAM / ReRAM)**—a physical realization of Leon Chua's **memristor**—consists of a simple metal–insulator–metal (MIM) capacitor using a transition-metal oxide ($\text{HfO}_x$, $\text{TaO}_x$, $\text{TiO}_2$):

* **SET Process:** Applying a positive forming/set voltage drives oxygen ions into the electrode, leaving behind a nanoscale **conductive filament of oxygen vacancies** bridging the oxide and switching the cell into a **Low-Resistance State (LRS)**.
* **RESET Process:** Applying an opposite-polarity (bipolar) or thermal (unipolar) voltage pulse ruptures the oxygen-vacancy filament, returning the cell to a **High-Resistance State (HRS)**. RRAM enables dense $4 F^2$ cross-point arrays and analog synaptic weights for in-memory neuromorphic computing.

![Figure 14.4](./assets/Figure-14.4.png)
> *Figure 14.4: Emerging nonvolatile memory cell structures and switching characteristics: (a) FeRAM ferroelectric $P\text{–}\mathcal{E}$ hysteresis loop, (b) STT-MRAM Magnetic Tunnel Junction (parallel vs. antiparallel states), (c) Phase-Change Memory (PCM) thermal SET/RESET pulses, and (d) RRAM oxygen-vacancy filament switching.*

---

## 14.5 Charge-Coupled Devices

Invented by Willard Boyle and George Smith in 1969, the **Charge-Coupled Device (CCD)** is an analog MOS shift-register array that stores and transfers discrete minority-carrier charge packets along a semiconductor surface.

### 14.5.1 CCD structure and charge transfer

A CCD consists of a closely spaced linear or 2D array of MOS gate electrodes separated by narrow gaps ($< 0.5\ \mu\text{m}$, or overlapping polysilicon gates) over a continuous oxidized silicon substrate operated in **deep depletion**:

1. **Charge Integration:** Incident photons absorbed in the depletion potential wells beneath biased gates generate electron-hole pairs; minority carriers (electrons in a $p$-substrate) accumulate inside each pixel's potential well in strict proportion to local light intensity ($Q_{\text{sig}} \propto I_{\text{opt}} t_{\text{int}}$).
2. **Multi-Phase Clocked Charge Transfer:** Applying overlapping **three-phase ($\phi_1, \phi_2, \phi_3$)** (or two/four-phase) clock pulses deepens the potential well under an adjacent gate while raising the potential barrier under the preceding gate, causing the minority electron packet to spill smoothly from one pixel to the next down the entire shift register into a low-capacitance floating-diffusion output amplifier.

### 14.5.2 Transfer efficiency

Because a charge packet in a megapixel CCD must undergo thousands of sequential transfers before reaching the output sense node, **Charge-Transfer Efficiency (CTE)** $\eta_{\text{CTE}}$ (and **Charge-Transfer Inefficiency**, $\varepsilon_{\text{CTI}} = 1 - \eta_{\text{CTE}}$) is critical. After $N$ transfers, the fraction of original charge remaining in the target packet is:

$$\frac{Q_N}{Q_0} = \eta_{\text{CTE}}^N = (1 - \varepsilon_{\text{CTI}})^N \approx 1 - N \varepsilon_{\text{CTI}}$$

In **surface-channel CCDs**, interface traps at the $\text{Si/SiO}_2$ boundary capture and slowly re-emit electrons, limiting $\eta_{\text{CTE}} \approx 0.999$. Modern **buried-channel CCDs** add a thin implanted $n$-layer beneath the oxide that shifts the potential minimum $\sim 0.5\ \mu\text{m}$ inside the bulk silicon away from surface traps, achieving $\eta_{\text{CTE}} > 0.999995$ ($> 99.9995\%$) at multi-megahertz clock rates.

### 14.5.3 Image sensing

Two dominant architectural readouts are used in CCD imagers:

* **Frame-Transfer CCD:** Uses an illuminated image-sensing array and an identical light-shielded storage array; after exposure, the entire image frame shifts rapidly into the storage section to be read out line-by-line while the next exposure begins.
* **Interline-Transfer CCD:** Places vertical light-shielded CCD shift registers directly alongside every column of photodiodes, enabling electronic shuttering with negligible motion smear.

![Figure 14.5](./assets/Figure-14.5.png)
> *Figure 14.5: Three-phase ($\phi_1, \phi_2, \phi_3$) Charge-Coupled Device (CCD) cross-section and surface potential well progression illustrating sequential packet transfer from gate $\phi_1$ to $\phi_2$.*

---

[[INDEX|← Syllabus]] | [[13-Junction-FET-MESFET-and-HEMT|← Previous]] | [[15-Optoelectronic-Devices|Next →]]