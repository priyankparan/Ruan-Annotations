---
subject: "Digital Electronics"
topic: 4
status: figures-pending
tags:
  - ec
  - digital-electronics
---

[[INDEX|← Syllabus]] | [[03-Simplification-And-Minimization|← Previous]] | [[05-Combinational-Circuit-Design|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 4. Electrical Implementation and Logic Families

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Electrical Implementation and Logic Families))
    Semiconductor Switches
      Diode as a Switch
      BJT as a Switch
      MOSFET as a Switch
    CMOS Logic
      CMOS Inverter
      Voltage Transfer Characteristic
      NAND and NOR Topologies
      Complex Gates AOI and OAI
      Transmission Gates and Pass Transistors
      Dynamic and Domino Logic
      Static and Dynamic Power
      Dennard and Post-Dennard Scaling
    Legacy and Alternative Families
      RTL and DTL
      TTL 7400 Series
      Open-Collector TTL
      ECL Emitter-Coupled Logic
      CMOS Subfamilies
    Electrical Parameters
      Voltage Levels
      Noise Margins
      DC and AC Fan-Out
      Propagation Delay
      Power-Delay Product
      Reading Datasheets
    Practical Interfacing
      Level Shifting
      Open-Drain and Wired Logic
      Tri-State Buses
      Unused Inputs
      Decoupling and Ground Bounce
      Schmitt Triggers and Debouncing
      Driving LEDs and Loads
    Signal Integrity
      Wire Delay and RC Effects
      Reflections and Termination
      Crosstalk
      ESD Protection
```

## 4.1 Semiconductor Basics

Logic gates are physical analog networks composed of nonlinear semiconductor devices operated as voltage- or current-controlled switches between two extreme states (**ON / low-resistance** and **OFF / high-resistance**).

### 4.1.1 Diode as a switch

A $p$-$n$ junction diode conducts current unidirectionally from Anode ($A$) to Cathode ($K$) according to the Shockley diode equation:

$$I_D = I_S \left(e^{V_D / (n V_T)} - 1\right)$$

where $V_T = k_B T / q \approx 25.85\text{ mV}$ at $300\text{ K}$. In digital switching analysis, a piecewise-linear model characterizes its two states:

* **Forward-Biased (ON / Closed Switch):** When $V_A - V_K \ge V_\gamma$ (cut-in voltage $V_\gamma \approx 0.7\text{ V}$ for silicon, $\approx 0.3\text{ V}$ for Schottky diodes), the diode conducts with a small dynamic resistance $r_d$ and holds an approximately constant forward voltage drop $V_D \approx V_\gamma$.
* **Reverse-Biased (OFF / Open Switch):** When $V_A - V_K < V_\gamma$, $I_D \approx -I_S \approx 0$ (open circuit).
* **Limitation:** Diodes are two-terminal passive devices without power gain; cascaded diode logic attenuates signal levels by $V_\gamma$ per stage and cannot implement logical inversion (NOT).

### 4.1.2 BJT as a switch

A Bipolar Junction Transistor (BJT, such as an NPN device) is a three-terminal current-controlled switch operated between two extreme bias regions:

1. **Cutoff Region (OFF Switch):** Both the base-emitter ($V_{BE} < 0.5\text{ V}$) and base-collector junctions are reverse-biased. Collector current $I_C \approx 0$, so $V_{CE} \approx V_{CC}$ (logic `1`).
2. **Saturation Region (ON Switch):** Base current $I_B$ exceeds the minimum saturation threshold:

$$I_B > I_{B,\text{sat}} = \frac{I_{C,\text{sat}}}{\beta_F}$$

Both junctions are forward-biased, clamping the collector-emitter voltage to a low saturation drop $V_{CE,\text{sat}} \approx 0.1\text{ V}\text{--}0.2\text{ V}$ (logic `0`).

* **Storage Delay Time ($t_s$):** Driving a BJT deep into saturation injects excess minority carriers into the base region. Turning the BJT OFF requires sweeping out this stored base charge before $I_C$ can drop, introducing a significant storage delay $t_s$ that limits switching speed unless prevented by a **Schottky-clamped** base-collector diode.

### 4.1.3 MOSFET as a switch

Metal-Oxide-Semiconductor Field-Effect Transistors (MOSFETs) are four-terminal (Gate, Drain, Source, Body) voltage-controlled switches that form the foundation of modern VLSI:

* **NMOS Transistor:** Conducts when Gate-to-Source voltage exceeds the positive threshold voltage ($V_{GS} > V_{Tn} > 0$), creating an $n$-type inversion channel between Drain and Source. Passes a **strong `0`** ($\text{GND}$), but passes a **weak (degraded) `1`** up to $V_{DD} - V_{Tn}$ because the channel pinches off as $V_S$ approaches $V_{DD} - V_{Tn}$.
* **PMOS Transistor:** Conducts when $V_{GS} < V_{Tp} < 0$ (i.e., $|V_{GS}| > |V_{Tp}|$), creating a $p$-type inversion channel. Passes a **strong `1`** ($V_{DD}$), but passes a **weak (degraded) `0`** down to $|V_{Tp}|$.

| Transistor Type | Turn-ON Condition | Passes Strong `0` ($\text{GND}$)? | Passes Strong `1` ($V_{DD}$)? | Primary Role in Static CMOS |
| :--- | :--- | :---: | :---: | :--- |
| **NMOS** | $V_{GS} > V_{Tn}$ ($V_G = V_{DD}$) | **Yes** ($0\text{ V}$) | No (degrades to $V_{DD} - V_{Tn}$) | Pull-Down Network (PDN) to $\text{GND}$ |
| **PMOS** | $V_{GS} < V_{Tp}$ ($V_G = 0\text{ V}$) | No (degrades to $|V_{Tp}|$) | **Yes** ($V_{DD}$) | Pull-Up Network (PUN) to $V_{DD}$ |

---


![Figure 4.8](./assets/Figure-4.8.png)
> *Figure 4.8: Ideal pull-up and pull-down switch network model of a logic inverter illustrating static power versus dynamic switching current.*

## 4.2 CMOS Logic

**Complementary MOS (CMOS)** combines complementary PMOS and NMOS networks so that in every steady logic state, one network is completely ON while the other is completely OFF—eliminating steady-state DC path current between $V_{DD}$ and $\text{GND}$.

### 4.2.1 Inverter

The static CMOS inverter consists of a single PMOS pull-up transistor ($M_p$, source tied to $V_{DD}$) and a single NMOS pull-down transistor ($M_n$, source tied to $\text{GND}$), with their gates tied together as input $V_{\text{in}}$ and their drains tied together as output $V_{\text{out}}$:

* **When $V_{\text{in}} = 0\text{ V}$ (Logic `0`):** $V_{GSn} = 0 < V_{Tn}$ ($M_n$ is **OFF**); $V_{GSp} = -V_{DD} < V_{Tp}$ ($M_p$ is **ON** in linear/triode mode). Output $V_{\text{out}}$ is pulled solidly to $V_{DD}$ (Logic `1`) with zero static current.
* **When $V_{\text{in}} = V_{DD}$ (Logic `1`):** $V_{GSn} = V_{DD} > V_{Tn}$ ($M_n$ is **ON**); $V_{GSp} = 0 > V_{Tp}$ ($M_p$ is **OFF**). Output $V_{\text{out}}$ is pulled solidly to $0\text{ V}$ (Logic `0`) with zero static current.

![Figure 4.1](./assets/Figure-4.1.png)
> *Figure 4.1: Transistor-level schematic of a static CMOS inverter alongside its Voltage Transfer Characteristic (VTC), operating regions of $M_n$ and $M_p$, switching threshold $V_M$, and unity-gain points defining $V_{IL}$ and $V_{IH}$.*

### 4.2.2 Voltage transfer characteristic (VTC)

Sweeping $V_{\text{in}}$ continuously from $0$ to $V_{DD}$ traces the inverter's DC **Voltage Transfer Characteristic (VTC)** across five operating regions:

| Region | Input Range | NMOS ($M_n$) State | PMOS ($M_p$) State | Output Behavior |
| :---: | :--- | :--- | :--- | :--- |
| **1** | $0 \le V_{\text{in}} < V_{Tn}$ | Cutoff (OFF) | Linear / Triode | $V_{\text{out}} = V_{DD}$ |
| **2** | $V_{Tn} \le V_{\text{in}} < V_M$ | Saturation | Linear / Triode | $V_{\text{out}}$ begins falling gently |
| **3** | $V_{\text{in}} \approx V_M$ | Saturation | Saturation | High-gain vertical transition |
| **4** | $V_M < V_{\text{in}} \le V_{DD} + V_{Tp}$ | Linear / Triode | Saturation | $V_{\text{out}}$ approaches $0\text{ V}$ |
| **5** | $V_{\text{in}} > V_{DD} + V_{Tp}$ | Linear / Triode | Cutoff (OFF) | $V_{\text{out}} = 0\text{ V}$ |

* **Switching Threshold ($V_M$):** The point where $V_{\text{out}} = V_{\text{in}} = V_M$ (both transistors in saturation). Equating $I_{Dn} = I_{Dp}$ yields:

$$V_M = \frac{V_{Tn} + \sqrt{\frac{k_p}{k_n}}(V_{DD} + V_{Tp})}{1 + \sqrt{\frac{k_p}{k_n}}}$$

where $k_n = \mu_n C_{\text{ox}} (W/L)_n$ and $k_p = \mu_p C_{\text{ox}} (W/L)_p$. Sizing $(W/L)_p \approx (2\text{--}2.5)(W/L)_n$ compensates for lower hole mobility ($\mu_p < \mu_n$), centering $V_M \approx V_{DD}/2$ for symmetric noise margins.

* **Input Thresholds ($V_{IL}, V_{IH}$):** Formally defined as the two points on the VTC where the small-signal voltage gain equals $-1$ ($\frac{dV_{\text{out}}}{dV_{\text{in}}} = -1$).

### 4.2.3 NAND/NOR

General static CMOS gates consist of two **dual** subnetworks:

1. **Pull-Down Network (PDN):** Built exclusively from **NMOS** transistors; conducts ($Y = 0$) when $\overline{Y} = 1$.
2. **Pull-Up Network (PUN):** Built exclusively from **PMOS** transistors; conducts ($Y = 1$) when $Y = 1$.

**Duality Construction Rule:** Series connections in the PDN correspond to parallel connections in the PUN, and parallel connections in the PDN correspond to series connections in the PUN:

* **2-Input CMOS NAND ($Y = \overline{A \cdot B}$):**
  * **PDN:** Two NMOS transistors in **series** (conducts to $\text{GND}$ iff $A = 1$ AND $B = 1$).
  * **PUN:** Two PMOS transistors in **parallel** (conducts to $V_{DD}$ iff $A = 0$ OR $B = 0$).
* **2-Input CMOS NOR ($Y = \overline{A + B}$):**
  * **PDN:** Two NMOS transistors in **parallel** (conducts to $\text{GND}$ iff $A = 1$ OR $B = 1$).
  * **PUN:** Two PMOS transistors in **series** (conducts to $V_{DD}$ iff $A = 0$ AND $B = 0$).

![Figure 4.2](./assets/Figure-4.2.png)
> *Figure 4.2: Static CMOS transistor-level schematics for a 2-input NAND gate (series NMOS PDN, parallel PMOS PUN) and a 2-input NOR gate (parallel NMOS PDN, series PMOS PUN).*

**Design Consequence:** Because PMOS devices have roughly half the carrier mobility of NMOS devices, stacking PMOS transistors in series (as in multi-input NOR gates) significantly increases pull-up resistance and delay; therefore, **NAND gates are faster and more compact than NOR gates** in CMOS.

### 4.2.4 Complex gates (AOI/OAI)

Any inverting Boolean function $Y = \overline{f(x_1, \dots, x_n)}$ can be synthesized directly as a single compound static CMOS gate with $2n$ transistors:

1. Express the complement $\overline{Y} = f$ using only uncomplemented AND and OR operations.
2. Construct the **NMOS PDN** directly from $\overline{Y}$: each AND ($\cdot$) becomes a **series** NMOS branch, and each OR ($+$) becomes a **parallel** NMOS branch.
3. Construct the **PMOS PUN** as the topological dual of the PDN (series $\leftrightarrow$ parallel).

For example, an **AOI21** gate implementing $Y = \overline{A \cdot B + C}$ uses an NMOS PDN with $(M_{nA} \text{ in series with } M_{nB})$ in parallel with $M_{nC}$, and a PMOS PUN with $(M_{pA} \text{ in parallel with } M_{pB})$ in series with $M_{pC}$—requiring only $6$ transistors and $1$ inverting stage.

### 4.2.5 Transmission gates and pass-transistor logic

* **Pass-Transistor Logic (PTL):** Uses single NMOS switches to route signals between nodes, reducing transistor count (e.g., multiplexers and XOR gates). However, passing logic `1` through an NMOS drops the voltage to $V_{DD} - V_{Tn}$, reducing noise margin and causing static leakage in downstream CMOS gates unless restored by a swing-restoration keeper.
* **CMOS Transmission Gate (TG):** Connects one NMOS transistor (controlled by $C$) in **parallel** with one PMOS transistor (controlled by $\overline{C}$). When $C = 1$ ($\overline{C} = 0$), both transistors conduct: the NMOS passes logic `0` strongly down to $0\text{ V}$ and the PMOS passes logic `1` strongly up to $V_{DD}$, forming a bidirectional, rail-to-rail analog/digital switch.

![Figure 4.3](./assets/Figure-4.3.png)
> *Figure 4.3: CMOS Transmission Gate schematic (parallel NMOS and PMOS driven by complementary control signals $C$ and $\overline{C}$), IEEE schematic symbol, and 2-to-1 multiplexer implementation.*

### 4.2.6 Dynamic and domino logic

Static CMOS requires $2n$ transistors for an $n$-input gate and presents high input capacitance due to the large PMOS pull-up network. **Dynamic logic** eliminates the PMOS logic tree, replacing it with a single clocked precharge PMOS transistor and a clocked footer NMOS transistor:

1. **Precharge Phase ($\text{CLK} = 0$):** The precharge PMOS turns ON, charging the dynamic output node capacitance $C_L$ unconditionally to $V_{DD}$ (`1`), while the footer NMOS is OFF.
2. **Evaluation Phase ($\text{CLK} = 1$):** The precharge PMOS turns OFF and the footer NMOS turns ON. Depending on the inputs to the NMOS PDN, the dynamic node either conditionally discharges to `0` or remains floating at `1` (held by $C_L$).

* **Domino Logic:** Because dynamic gates can only transition monotonically from `1` $\to$ `0` during evaluation (and cascading two dynamic gates directly causes premature discharge), appending a **static CMOS inverter** to each dynamic stage produces a non-inverting **Domino gate** whose output transitions monotonically from `0` $\to$ `1` during evaluation, allowing high-speed cascade chains.
* **Drawbacks:** Sensitive to charge sharing, crosstalk noise, leakage droop (requiring a minimum clock frequency or weak keeper PMOS), and higher switching activity.

### 4.2.7 Power

Total power dissipation in a CMOS integrated circuit consists of **dynamic** and **static** components:

$$P_{\text{total}} = P_{\text{dynamic}} + P_{\text{short-circuit}} + P_{\text{static}}$$

1. **Dynamic (Capacitive Switching) Power:** Charging and discharging load capacitance $C_L$ through supply $V_{DD}$ at clock frequency $f_{\text{clk}}$ with switching activity factor $\alpha \in [0, 1]$ (average transitions per clock cycle):

$$P_{\text{dynamic}} = \alpha \, C_L \, V_{DD}^2 \, f_{\text{clk}}$$

*(Note: During each `0 -> 1` transition, total energy drawn from $V_{DD}$ is $C_L V_{DD}^2$: half ($\frac{1}{2}C_L V_{DD}^2$) is stored on $C_L$ and half is dissipated as heat in the PMOS network; during `1 -> 0`, the stored $\frac{1}{2}C_L V_{DD}^2$ is dissipated in the NMOS network.)*

2. **Short-Circuit Power:** During finite input rise/fall times ($t_r, t_f$), both NMOS and PMOS conduct briefly when $V_{Tn} < V_{\text{in}} < V_{DD} + V_{Tp}$, creating a direct current pulse $I_{\text{sc}}$ from $V_{DD}$ to $\text{GND}$ ($P_{\text{sc}} \propto \tau_{\text{in}} V_{DD} I_{\text{peak}} f_{\text{clk}}$).
3. **Static (Leakage) Power:** Subthreshold weak-inversion conduction ($I_{\text{sub}}$), gate-oxide tunneling current ($I_{\text{gate}}$), and reverse-biased junction leakage ($I_{\text{junc}}$) when transistors are nominally OFF:

$$P_{\text{static}} = I_{\text{leak}} \, V_{DD}$$

### 4.2.8 Scaling

* **Classical Dennard Scaling (1974):** Scaling all linear transistor dimensions ($L, W, t_{\text{ox}}$) and supply voltage $V_{DD}$ by $1/\kappa$ ($\kappa > 1$) while increasing doping by $\kappa$ kept electric fields constant, yielding $\kappa^2$ transistor density, $\kappa$ faster delay, and **constant power density** ($P/A \propto \kappa^0$).
* **Post-Dennard Scaling (Sub-$90\text{ nm}$ Era):** Threshold voltage $V_T$ could no longer scale down proportionally with $V_{DD}$ because subthreshold leakage increases exponentially ($I_{\text{sub}} \propto 10^{-V_T / S}$, where subthreshold swing $S \ge 60\text{ mV/dec}$ at $300\text{ K}$). With $V_{DD}$ stalled near $0.7\text{ V}\text{--}1.0\text{ V}$, transistor density continued doubling (Moore's Law) while power density increased, giving rise to **dark silicon**, multi-core architectures, High-$\kappa$ Metal Gate (HKMG) stacks, and 3D FinFET / Gate-All-Around (GAA) nanosheet transistors.

---

## 4.3 Legacy and Alternative Families

### 4.3.1 RTL, DTL

* **Resistor-Transistor Logic (RTL):** Early 1960s family using input base resistors feeding a common-emitter BJT inverter (NOR primitive). Suffered from very poor noise margins, low fan-out, and slow turn-off.
* **Diode-Transistor Logic (DTL):** Replaced input resistors with a diode AND network followed by level-shifting diodes and a BJT inverter (NAND primitive), improving noise margin and fan-out over RTL.

### 4.3.2 TTL (7400 series)

**Transistor-Transistor Logic (TTL)** replaced the DTL input diodes with a **multi-emitter NPN input transistor** (for rapid base charge removal) and a **totem-pole output stage** (active pull-up NPN + phase-splitter + active pull-down NPN) for fast low-impedance switching:

* **Standard 74xx TTL:** $V_{CC} = 5.0\text{ V}$, $t_{pd} \approx 10\text{ ns}$, $P \approx 10\text{ mW/gate}$.
* **74LSxx (Low-Power Schottky):** Places a Schottky barrier diode across the base-collector junction of each BJT, preventing deep saturation and eliminating storage delay ($t_{pd} \approx 9.5\text{ ns}$ at only $2\text{ mW/gate}$).
* **74ALS / 74F (Advanced Low-Power Schottky / FAST):** Refined oxide-isolated bipolar processes achieving $t_{pd} \approx 1.5\text{ ns}\text{--}4\text{ ns}$.

### 4.3.3 Open-collector TTL

**Open-collector TTL** omits the upper totem-pole pull-up transistor and diode, leaving the collector of the output pull-down NPN uncommitted. Requires an external pull-up resistor $R_P$ to $V_{CC}$ (or a higher voltage rail up to $15\text{ V}\text{--}30\text{ V}$ in buffer variants like `7406`/`7407`) to enable wired-AND busing and high-voltage load driving.

### 4.3.4 ECL

**Emitter-Coupled Logic (ECL)** is the fastest classical bipolar logic family ($t_{pd} < 0.5\text{ ns}$). Instead of switching transistors between cutoff and saturation, ECL steers a constant tail current $I_{EE}$ between two sides of a **differential amplifier pair** operated strictly in the **active (non-saturating) region**, followed by emitter-follower output buffers:

* **Characteristics:** Simultaneously provides complementary outputs ($Y$ and $\overline{Y}$), eliminates saturation storage delay, and draws nearly constant supply current (minimizing switching noise).
* **Drawbacks:** Very high continuous static power dissipation, small voltage swing ($\approx 0.8\text{ V}$), and low noise margins ($\approx 0.15\text{ V}\text{--}0.25\text{ V}$).

### 4.3.5 CMOS families

| Logic Family | Supply Voltage ($V_{DD}$) | Typical $t_{pd}$ | Input Threshold Compatibility | Key Characteristics |
| :--- | :---: | :---: | :--- | :--- |
| **4000B Series** | $3\text{ V}\text{--}15\text{ V}$ | $\approx 50\text{--}100\text{ ns}$ | CMOS ($V_{DD}/2$) | Original metal-gate CMOS; wide supply range, slow |
| **74HC** | $2\text{ V}\text{--}6\text{ V}$ | $\approx 8\text{ ns}$ | CMOS ($V_{DD}/2$) | High-speed silicon-gate CMOS |
| **74HCT** | $4.5\text{ V}\text{--}5.5\text{ V}$ | $\approx 8\text{ ns}$ | **TTL** ($V_{IL}=0.8\text{ V}, V_{IH}=2.0\text{ V}$) | Drop-in CMOS replacement for 74LS TTL |
| **74AC / 74ACT** | $2\text{ V}\text{--}6\text{ V}$ / $5\text{ V}$ | $\approx 3\text{ ns}$ | CMOS / **TTL** | Advanced high-speed CMOS; high output drive ($\pm 24\text{ mA}$) |
| **74LVC** | $1.65\text{ V}\text{--}3.6\text{ V}$ | $\approx 2.5\text{ ns}$ | $3.3\text{ V}$ CMOS ($5\text{ V}$-tolerant inputs) | Standard $3.3\text{ V}$ logic; ideal for $5\text{ V} \to 3.3\text{ V}$ interfacing |
| **74AUP** | $0.8\text{ V}\text{--}3.6\text{ V}$ | $\approx 3\text{--}5\text{ ns}$ | Low-voltage CMOS | Ultra-low-power portable systems |

---


![Figure 4.9](./assets/Figure-4.9.png)
> *Figure 4.9: Classic TTL multi-emitter NAND gate schematic and Emitter-Coupled Logic (ECL) differential OR/NOR gate schematic.*

## 4.4 Electrical Parameters \[Key\]

### 4.4.1 Voltage levels

Guaranteed worst-case logic voltage thresholds across temperature and supply tolerances:

* **Standard 5V TTL (`74LS`):** $V_{OL,\max} = 0.4\text{ V}$, $V_{IL,\max} = 0.8\text{ V}$, $V_{IH,\min} = 2.0\text{ V}$, $V_{OH,\min} = 2.7\text{ V}$.
* **Standard 5V CMOS (`74HC` at $V_{DD} = 5.0\text{ V}$):** $V_{OL,\max} = 0.1\text{ V}$, $V_{IL,\max} = 1.35\text{ V}$ ($\approx 0.3 V_{DD}$), $V_{IH,\min} = 3.5\text{ V}$ ($\approx 0.7 V_{DD}$), $V_{OH,\min} = 4.9\text{ V}$.

### 4.4.2 Noise margins

Using the worst-case voltage specifications from Section 1.1.1:

$$NM_H = V_{OH,\min} - V_{IH,\min}, \qquad NM_L = V_{IL,\max} - V_{OL,\max}$$

* **Compatibility Check (`74LS` driving `74HC`):** `74LS` guarantees $V_{OH,\min} = 2.7\text{ V}$, which falls **below** `74HC`'s required $V_{IH,\min} = 3.5\text{ V}$ ($NM_H = -0.8\text{ V}$, **incompatible** without a pull-up resistor or `74HCT` buffer). Conversely, `74HCT` lowers $V_{IH,\min}$ to $2.0\text{ V}$, restoring $NM_H = 2.7\text{ V} - 2.0\text{ V} = +0.7\text{ V}$.

### 4.4.3 Fan-out

* **DC Fan-Out (Current Limited):** Must satisfy both HIGH-state sourcing and LOW-state sinking limits:

$$N_{\text{DC}} = \min\left(\left\lfloor \frac{|I_{OH,\max}|}{|I_{IH,\max}|} \right\rfloor, \; \left\lfloor \frac{|I_{OL,\max}|}{|I_{IL,\max}|} \right\rfloor\right)$$

* **AC Fan-Out (Delay Limited):** Each additional CMOS load adds input capacitance $C_{\text{in}}$, increasing propagation delay linearly according to:

$$t_{pd}(N) = t_{pd,0} + K_{\text{load}} \cdot (N \cdot C_{\text{in}} + C_{\text{wire}})$$

### 4.4.4 Propagation delay

Propagation delay is governed by the RC time constant of the driving transistor's effective ON-resistance ($R_{\text{on}}$) charging or discharging the total load capacitance ($C_L$):

$$t_{pHL} \approx 0.69 \, R_{\text{on}, n} \, C_L, \qquad t_{pLH} \approx 0.69 \, R_{\text{on}, p} \, C_L$$

Datasheets specify **typical** ($25^\circ\text{C}$, nominal $V_{DD}$) and **maximum** (worst-case high temperature, minimum $V_{DD}$, maximum rated $C_L = 15\text{ pF}$ or $50\text{ pF}$) propagation delays. Synchronous timing closure must always use the **maximum** $t_{pd}$.

### 4.4.5 Power-delay product

To compare logic families fairly across speed and energy efficiency, two figures of merit are defined:

1. **Power-Delay Product (PDP):** Measures the average **energy consumed per switching event** (in Joules, $\text{pJ}$ or $\text{fJ}$):

$$\text{PDP} = P_{\text{avg}} \cdot t_{pd} \quad [\text{Joules}]$$

2. **Energy-Delay Product (EDP):** Weights switching delay equally with energy to prevent artificially lowering $V_{DD}$ at the expense of unacceptable slowness:

$$\text{EDP} = \text{PDP} \cdot t_{pd} = P_{\text{avg}} \cdot t_{pd}^2 \quad [\text{J}\cdot\text{s}]$$

### 4.4.6 Reading datasheets

When evaluating a digital IC datasheet, verify four critical sections in order:

1. **Absolute Maximum Ratings:** Stress limits ($V_{CC,\max}$, input pin voltage range, storage temperature, ESD rating) beyond which permanent damage occurs—never operate at these values.
2. **Recommended Operating Conditions:** Guaranteed functional bounds for $V_{CC}$, ambient temperature $T_A$, and maximum input transition rise/fall rate ($\Delta t / \Delta v$, critical to prevent CMOS oscillation and crowbar current).
3. **DC Electrical Characteristics:** Worst-case $V_{OH}, V_{OL}, I_{OH}, I_{OL}, I_{IH}, I_{IL}$, and quiescent supply current $I_{CCQ}$ across the full temperature range.
4. **AC Switching Characteristics:** $t_{pLH}, t_{pHL}$, output enable/disable times ($t_{pZH}, t_{pZL}, t_{pHZ}, t_{pLZ}$), and maximum toggle frequency $f_{\max}$ specified at defined load capacitance $C_L$ and load resistance $R_L$.

---


![Figure 4.6](./assets/Figure-4.6.png)
> *Figure 4.6: CMOS Voltage Transfer Characteristic (VTC) curve illustrating $V_{OH}, V_{OL}, V_{IH}, V_{IL}$, noise margins $NM_H, NM_L$, and switching threshold $V_M$.*

## 4.5 Practical Interfacing

### 4.5.1 Level shifting

Interfacing logic families operating at different supply voltages (e.g., $5\text{ V} \leftrightarrow 3.3\text{ V} \leftrightarrow 1.8\text{ V}$) requires preserving valid noise margins without over-voltaging low-voltage gate oxides:

* **High-to-Low ($5\text{ V} \to 3.3\text{ V}$):** Use a **$5\text{ V}$-tolerant** $3.3\text{ V}$ buffer (such as `74LVC244`, whose input protection omits the upper clamping diode to $V_{DD}$) or a precision resistive voltage divider (only at low speeds where RC delay is acceptable).
* **Low-to-High ($3.3\text{ V} \to 5\text{ V}$):** Use a TTL-compatible $5\text{ V}$ buffer (`74HCT`), a dual-supply unidirectional level translator (`74LVC1T45`), or a bidirectional **NMOS pass-transistor level shifter** with pull-up resistors on both rails (standard for $\text{I}^2\text{C}$).

![Figure 4.4](./assets/Figure-4.4.png)
> *Figure 4.4: Bidirectional MOSFET voltage-level shifter circuit connecting a $3.3\text{ V}$ bus and a $5.0\text{ V}$ bus via a single enhancement NMOS and two pull-up resistors.*

### 4.5.2 Open-drain and wired logic

When connecting open-drain outputs to a shared pull-up resistor $R_P$, $R_P$ must be bounded between two limits:

$$R_{P,\min} = \frac{V_{DD} - V_{OL,\max}}{I_{OL,\max}}, \qquad R_{P,\max} = \frac{t_r}{0.8473 \, C_{\text{bus}}}$$

* **Lower Bound ($R_{P,\min}$):** Prevents sinking current from exceeding $I_{OL,\max}$ or pulling $V_{OL}$ above $V_{OL,\max}$ when a driver asserts LOW.
* **Upper Bound ($R_{P,\max}$):** Ensures the passive RC rising edge ($10\%\text{--}90\%$ rise time $t_r = \ln(9) R_P C_{\text{bus}} \approx 2.2 R_P C_{\text{bus}}$, or $0.8473 R_P C_{\text{bus}}$ from $0$ to $0.7 V_{DD}$) meets timing requirements.

### 4.5.3 Tri-state buses

To prevent destructive bus contention on shared tri-state buses:

1. Decode enable signals mutually exclusively so at most one driver is active at any time.
2. Insert a **dead-time (turn-around) cycle** when switching bus ownership because turn-on time ($t_{pZH}/t_{pZL}$) is often faster than turn-off time ($t_{pHZ}/t_{pLZ}$).
3. Attach weak **bus-holder (keeper)** latches or pull-up/pull-down resistors so an undriven bus never floats into the forbidden $[V_{IL}, V_{IH}]$ region.

### 4.5.4 Unused inputs

* **CMOS Unused Inputs:** **Must NEVER be left floating.** Because a CMOS gate input is an insulated capacitor, floating pins pick up ambient electric fields, drifting into the mid-rail region where both NMOS and PMOS conduct simultaneously—causing excessive static current, thermal runaway, or high-frequency oscillation. Tie unused AND/NAND inputs to $V_{DD}$ and unused OR/NOR inputs to $\text{GND}$ (directly or via a $1\text{ k}\Omega\text{--}10\text{ k}\Omega$ resistor).
* **TTL Unused Inputs:** Float high ($\approx 1.4\text{ V}$), but are susceptible to noise; tie to $V_{CC}$ via a $1\text{ k}\Omega\text{--}4.7\text{ k}\Omega$ resistor (for AND/NAND) or directly to $\text{GND}$ (for OR/NOR).

### 4.5.5 Decoupling and ground bounce

* **Decoupling Capacitors:** Rapid CMOS switching draws sharp current spikes ($di/dt$). Package lead inductance $L_{\text{pkg}}$ induces supply droop $\Delta V = L_{\text{pkg}} \frac{di}{dt}$. Placing low-ESL ceramic **decoupling capacitors** ($10\text{ nF}\text{--}100\text{ nF}$) immediately adjacent to every IC's $V_{DD}$ and $\text{GND}$ pins supplies local transient charge.
* **Ground Bounce (Simultaneous Switching Noise, SSN):** When multiple outputs on the same chip switch from `1` $\to$ `0` simultaneously, the combined discharge current surges through the shared ground-pin inductance $L_{\text{GND}}$, momentarily raising the internal chip ground potential by $V_{\text{bounce}} = N \cdot L_{\text{GND}} \frac{di}{dt}$. If $V_{\text{bounce}} > NM_L$, quiet logic-`0` outputs falsely appear as logic-`1` pulses to downstream receivers.

### 4.5.6 Schmitt triggers and debouncing

A **Schmitt trigger** is a comparator/buffer with **positive feedback** that exhibits **hysteresis**—having two distinct switching thresholds depending on input direction: a higher positive-going threshold $V_{T+}$ and a lower negative-going threshold $V_{T-}$, separated by hysteresis voltage $V_H = V_{T+} - V_{T-} > 0$.

![Figure 4.5](./assets/Figure-4.5.png)
> *Figure 4.5: Schmitt trigger hysteresis transfer curve ($V_{\text{out}}$ vs. $V_{\text{in}}$ showing $V_{T+}$ and $V_{T-}$) and mechanical switch RC debouncing circuit.*

* **Applications:** Restoring slow, noisy edges into crisp digital transitions without multi-trigger oscillation, and **debouncing mechanical switches** (whose metal contacts bounce open and closed for $1\text{ ms}\text{--}20\text{ ms}$ upon actuation) using an RC low-pass filter followed by a Schmitt-trigger inverter (`74HC14`).

### 4.5.7 Driving LEDs and loads

Because modern CMOS outputs source/sink current symmetrically, an LED can be driven either **active-high** (anode to gate output, cathode via resistor $R$ to $\text{GND}$) or **active-low** (anode to $V_{DD}$, cathode via resistor $R$ to gate output—preferred when $I_{OL,\max} > I_{OH,\max}$). The current-limiting series resistor is sized by:

$$R = \frac{V_{DD} - V_{OL} - V_{F,\text{LED}}}{I_{\text{LED}}}$$

Inductive loads (relays, solenoids, motors) require an external **flyback (freewheeling) diode** in anti-parallel across the coil to clamp the inductive voltage spike $V = L \frac{di}{dt}$ upon turn-off.

---

## 4.6 Transmission Lines and Signal Integrity (Introduction)

At high clock speeds and fast edge rates ($t_r < 1\text{ ns}$), PCB traces and on-chip interconnects cease to behave as ideal equipotential nodes and exhibit distributed resistance, inductance, and capacitance.

### 4.6.1 Wire delay and RC effects

* **On-Chip Interconnects:** Narrow metal wires have high series resistance $R_w$ and capacitance $C_w$ per unit length. By the **Elmore Delay Model**, a distributed RC wire of length $\ell$ exhibits a propagation delay proportional to the **square of wire length**:

$$t_{pd,\text{wire}} \approx 0.38 \, r_w \, c_w \, \ell^2$$

Inserting repeater buffers at regular intervals linearizes interconnect delay with respect to $\ell$.

### 4.6.2 Reflections and termination

A PCB trace behaves as a **transmission line** with characteristic impedance $Z_0 = \sqrt{L_0 / C_0}$ (typically $50\text{ }\Omega$) whenever the one-way signal propagation time $t_{\text{flight}} = \ell / v_p$ exceeds roughly one-quarter to one-half of the signal rise time ($t_{\text{flight}} > t_r / 4$).

Any impedance mismatch at the load ($Z_L \ne Z_0$) reflects a fraction of the incident voltage wave back toward the driver with **reflection coefficient** $\Gamma_L$:

$$\Gamma_L = \frac{Z_L - Z_0}{Z_L + Z_0}$$

Because a CMOS gate input is nearly an open circuit ($Z_L \to \infty$, $\Gamma_L \approx +1$), an unterminated line doubles the incident voltage wave at the receiver, causing severe **overshoot, undershoot, and ringing** that can violate logic thresholds or damage inputs.

* **Series (Source) Termination:** Place a resistor $R_S = Z_0 - R_{\text{out}}$ directly at the driver output. The driver launches a half-amplitude wave ($V_{DD}/2$), which doubles to $V_{DD}$ at the open-circuit receiver ($\Gamma_L = +1$), and the reflected wave is completely absorbed at the source ($\Gamma_S = 0$).

### 4.6.3 Crosstalk

**Crosstalk** is unintended electromagnetic energy coupled from a switching **aggressor** trace onto an adjacent quiet **victim** trace via mutual capacitance $C_m$ (capacitive coupling) and mutual inductance $L_m$ (inductive coupling). Crosstalk induces voltage glitches on static victims and alters the propagation delay of simultaneously switching victims (**crosstalk-induced delay**). It is mitigated by increasing trace spacing (the "$3W$ rule"), routing adjacent signal layers orthogonally, and placing solid ground reference planes directly beneath signal layers.

### 4.6.4 ESD protection

**Electrostatic Discharge (ESD)** events (such as the Human Body Model, HBM, delivering $2\text{ kV}\text{--}8\text{ kV}$ pulses) can rupture nanometer-thin MOSFET gate oxides in picoseconds. Every IC I/O pad incorporates on-chip **ESD protection clamps**—typically dual reverse-biased steering diodes connected to $V_{DD}$ and $\text{GND}$ plus an active rail-to-rail SCR/MOSFET clamp—that safely shunt high-current ESD surges around sensitive internal transistor gates.

---


![Figure 4.7](./assets/Figure-4.7.png)
> *Figure 4.7: Transmission-line ringing and reflection on an unterminated high-speed digital trace versus series/parallel impedance termination.*

[[INDEX|← Syllabus]] | [[03-Simplification-And-Minimization|← Previous]] | [[05-Combinational-Circuit-Design|Next →]] | [[CHEATSHEET|Cheat Sheet]]
