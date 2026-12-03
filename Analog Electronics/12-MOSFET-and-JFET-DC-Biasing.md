---
subject: "Analog Electronics"
topic: 12
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[11-BJT-DC-Biasing-and-Thermal-Stability|← Previous]] | [[13-BJT-Single-Stage-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 12. MOSFET and JFET DC Biasing

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((MOSFET and JFET DC Biasing))
    Biasing Objectives
      Saturation-Region Requirement
      DC Load Line
    JFET and Depletion-MOSFET Topologies
      Fixed-Bias Circuit
      Self-Bias Circuit
      Voltage-Divider Bias
    Enhancement-MOSFET Topologies
      Voltage-Divider Bias
      Drain-Feedback Bias
      Constant-Current Source Bias
    Solution Methodologies
      Graphical Shockley Intersection
      Analytical Quadratic Solution
      Complementary PMOS and PNP Biasing
```

## 12.1 Need for FET Biasing and Saturation-Region Requirement

To operate as a linear voltage or transconductance amplifier without clipping or severe harmonic distortion, a Field-Effect Transistor (MOSFET or JFET) must be biased at a stable quiescent operating point $Q = (V_{GSQ}, I_{DQ}, V_{DSQ})$ strictly inside the **saturation (active) region**.

### Saturation-Region Inequalities

1. **Enhancement NMOS ($V_{tn} > 0$):**
   $$V_{GSQ} > V_{tn} \qquad \text{and} \qquad V_{DSQ} \ge V_{GSQ} - V_{tn} = V_{OV}$$
2. **Depletion NMOS ($V_{tn} < 0$) and $n$-Channel JFET ($V_P < 0$):**
   $$V_{GSQ} > V_P \qquad \text{and} \qquad V_{DSQ} \ge V_{GSQ} - V_P$$

### Why FET Bias Stability Is Critical
* **Device Parameter Spread:** Manufacturing variations cause wide tolerances in $K_n = \mu_n C_{\text{ox}}(W/L)$ and threshold voltage $V_{tn}$ (for MOSFETs) or $I_{DSS}$ and $V_P$ (for JFETs).
* **Temperature Drift:** Carrier mobility $\mu_n$ decreases with temperature ($\propto T^{-1.5}$ to $T^{-2}$), reducing $K_n$ and $I_{DSS}$, while threshold voltage magnitude $|V_{tn}|$ decreases by roughly $2\text{ mV}/^\circ\text{C}$.
* **Zero DC Gate Current:** Unlike BJTs ($I_B \ne 0$), insulated-gate MOSFETs have $I_G = 0$ and reverse-biased JFETs have $I_G \approx 0$ ($\text{pA}$–$\text{nA}$), which simplifies input-loop voltage equations to pure open-circuit potential dividers.

---

## 12.2 Fixed-Bias Circuit for JFET/Depletion MOSFET

The **fixed-bias configuration** is the simplest biasing arrangement for normally-ON depletion devices ($n$-channel JFET or depletion-mode NMOS), using two separate DC supplies ($+V_{DD}$ and $-V_{GG}$).

![Figure 12.1](./assets/Figure-12.1.png)
> *Figure 12.1: JFET / depletion-MOSFET bias topologies: (a) fixed-bias circuit with negative gate supply $-V_{GG}$ and gate resistor $R_G$, and (b) single-supply self-bias circuit with source resistor $R_S$.*

### DC Analysis Equations ($n$-Channel Device)
1. **Gate-Source Loop:** Because $I_G \approx 0\text{ A}$, there is zero DC voltage drop across the gate resistor $R_G$ ($I_G R_G = 0$). Writing KVL around the gate-source loop with the source grounded ($V_S = 0$):
   $$V_{GSQ} = -V_{GG}$$
   *(Note: $V_{GG}$ must be positive so that $V_{GSQ} < 0$, keeping the $n$-channel JFET gate-source PN junction strictly reverse-biased.)*
2. **Quiescent Drain Current ($I_{DQ}$):** Substituting $V_{GSQ} = -V_{GG}$ directly into Shockley's equation yields:
   $$I_{DQ} = I_{DSS} \left( 1 - \frac{V_{GSQ}}{V_P} \right)^2 = I_{DSS} \left( 1 + \frac{V_{GG}}{V_P} \right)^2$$
3. **Drain-Source Loop:**
   $$V_{DSQ} = V_{DD} - I_{DQ} R_D$$

**Key Fact (Limitation):** Fixed-bias requires a dual power supply and provides **zero negative feedback** against device-to-device variations in $I_{DSS}$ and $V_P$.

---

## 12.3 Self-Bias Circuit for JFET/Depletion MOSFET

The **self-bias circuit** eliminates the negative supply $-V_{GG}$ by placing a **source resistor** $R_S$ between the source terminal and ground while tying the gate resistor $R_G$ directly to ground ($V_G = 0\text{ V}$).

### DC Analysis Equations ($n$-Channel JFET / D-MOSFET)
1. **Gate and Source Voltages:** Since $I_G = 0$, the gate sits at $V_G = -I_G R_G = 0\text{ V}$. The drain current $I_D = I_S$ flowing through $R_S$ raises the source voltage to $V_S = I_D R_S$, establishing a negative gate-to-source bias:
   $$V_{GS} = V_G - V_S = 0 - I_D R_S = -I_D R_S$$
2. **Coupled Nonlinear System:** Combining the linear bias equation $V_{GS} = -I_D R_S$ with Shockley's transfer equation gives:
   $$I_D = I_{DSS} \left( 1 - \frac{-I_D R_S}{V_P} \right)^2 = I_{DSS} \left( 1 + \frac{I_D R_S}{V_P} \right)^2$$
   *(Remember that $V_P < 0$ for an $n$-channel device, so $1 + \frac{I_D R_S}{V_P} = 1 - \frac{I_D R_S}{|V_P|} < 1$.)*
3. **Drain-Source Voltage ($V_{DSQ}$):**
   $$V_{DSQ} = V_{DD} - I_{DQ} (R_D + R_S)$$

**Key Fact (Why Self-Bias Does NOT Work for Enhancement MOSFETs):** An enhancement NMOS requires $V_{GSQ} > V_{tn} > 0$, whereas grounding the gate through $R_G$ forces $V_{GS} = -I_D R_S \le 0$, leaving an enhancement MOSFET permanently in cutoff ($I_D = 0$).

---


![Figure 12.6](./assets/Figure-12.6.png)
> *Figure 12.6: Self-bias circuit for an $n$-channel JFET / depletion MOSFET using source resistor $R_S$ to establish $V_{GS} = -I_D R_S$.*

## 12.4 Voltage-Divider Bias for JFET and MOSFET

The **voltage-divider bias circuit** applies a positive DC voltage $V_G$ to the gate via a resistive divider ($R_1, R_2$) across $V_{DD}$, combined with a source degeneration resistor $R_S$. It works universally for **enhancement MOSFETs**, **depletion MOSFETs**, and **JFETs**.

![Figure 12.2](./assets/Figure-12.2.png)
> *Figure 12.2: Universal FET bias circuits: (a) voltage-divider bias network with source resistor $R_S$, (b) drain-feedback bias circuit for enhancement MOSFETs, and (c) constant-current source biasing using a current mirror or tail sink $I_{SS}$.*

### DC Analysis Equations
1. **Gate Voltage ($V_G$):** Because $I_G = 0\text{ A}$, **no loading approximation is needed**—the voltage divider is exact:
   $$V_G = V_{DD} \left( \frac{R_2}{R_1 + R_2} \right)$$
2. **Gate-Source Bias Equation:** Writing KVL from gate to source ($V_S = I_D R_S$):
   $$V_{GS} = V_G - I_D R_S$$
3. **Operating Point ($I_{DQ}, V_{DSQ}$):**
   * **For Enhancement NMOS ($V_{tn} > 0$):** Substitute $V_{GS} = V_G - I_D R_S$ into the saturation square law:
     $$I_D = \frac{1}{2} K_n (V_G - I_D R_S - V_{tn})^2$$
     Ensure $V_G > V_{tn}$ so that $V_{GSQ} > V_{tn}$.
   * **For $n$-Channel JFET / D-MOSFET ($V_P < 0$):** Substitute $V_{GS} = V_G - I_D R_S$ into Shockley's equation:
     $$I_D = I_{DSS} \left( 1 - \frac{V_G - I_D R_S}{V_P} \right)^2$$
     For a JFET, verify that $V_{GSQ} = V_G - I_{DQ} R_S \le 0\text{ V}$ so the gate junction remains reverse-biased.
   * **Output Loop KVL:**
     $$V_{DSQ} = V_{DD} - I_{DQ} (R_D + R_S)$$

### Negative Feedback Stabilization Mechanism
If $I_D$ attempts to increase (due to a larger $K_n$ or $I_{DSS}$), the source voltage $V_S = I_D R_S$ rises. Since $V_G$ is rigidly fixed by $R_1$ and $R_2$, $V_{GS} = V_G - I_D R_S$ decreases, reducing $I_D$ and stabilizing the Q-point. Making $V_G \gg V_{OV}$ (or $V_G \gg |V_P|$) makes $I_{DQ} \approx \frac{V_G - V_{tn}}{R_S}$ nearly independent of transistor parameters.

---

## 12.5 Drain-Feedback Bias for Enhancement MOSFET

The **drain-feedback bias circuit** (Figure 12.2b) connects a large feedback resistor $R_G$ (typically $1\text{ M}\Omega$–$10\text{ M}\Omega$) directly between the **drain** and **gate** terminals of an enhancement MOSFET, with the source grounded ($V_S = 0$).

### DC Analysis Equations (Enhancement NMOS, $V_{tn} > 0$)
1. **Guaranteed Saturation Operation:** Because $I_G = 0\text{ A}$, there is zero DC voltage drop across $R_G$, forcing the gate and drain potentials to be identical:
   $$V_{GSQ} = V_{DSQ}$$
   Since $V_{tn} > 0$, we automatically have $V_{DSQ} = V_{GSQ} > V_{GSQ} - V_{tn}$, which **unconditionally guarantees saturation-region operation** whenever $V_{GSQ} > V_{tn}$.
2. **Coupled Equations:** Writing KVL along the drain supply path ($I_D$ flows through $R_D$ since $I_G = 0$):
   $$V_{DSQ} = V_{GSQ} = V_{DD} - I_{DQ} R_D$$
   Substituting into the saturation current equation gives:
   $$I_{DQ} = \frac{1}{2} K_n (V_{DD} - I_{DQ} R_D - V_{tn})^2$$
3. **Negative Feedback Action:** If $I_D$ increases, $V_{DS} = V_{DD} - I_D R_D$ drops, pulling $V_{GS} = V_{DS}$ downward and opposing the increase in $I_D$.

---

## 12.6 Biased with Constant-Current Source

In modern analog integrated circuits (ICs) and differential pairs, resistive source degeneration is replaced by an **active constant-current source** $I_{SS}$ (implemented via a BJT or MOSFET current mirror) connected to the source terminal (Figure 12.2c), with the gate biased at a fixed DC potential $V_G$ (often $0\text{ V}$ in dual-supply $\pm V_{DD}$ systems):

1. **Exact Current Fixing:** The current source rigidly enforces:
   $$I_{DQ} = I_{SS}$$
   completely independent of device parameters ($K_n, V_{tn}, I_{DSS}, V_P$) and temperature.
2. **Self-Adjusting Overdrive Voltage:** The source voltage $V_S$ automatically floats to whatever potential is required to establish the exact gate-to-source voltage needed to carry $I_{SS}$:
   $$V_{GSQ} = V_{tn} + \sqrt{\frac{2 I_{SS}}{K_n}} \implies V_{SQ} = V_G - V_{GSQ}$$
3. **Drain Voltage:**
   $$V_{DSQ} = V_{DD} - I_{SS} R_D - V_{SQ}$$

---


![Figure 12.7](./assets/Figure-12.7.png)
> *Figure 12.7: Enhancement MOSFET drain-feedback bias circuit ($R_G$ from drain to gate) and constant-current-source biasing topology.*

## 12.7 Graphical Solution using Shockley's Equation / Transfer Characteristic

Because FET transfer laws are quadratic (parabolic) while the gate-source bias equations are linear, plotting both curves on the same $(V_{GS}, I_D)$ axes provides an immediate **graphical solution** for the Q-point.

![Figure 12.3](./assets/Figure-12.3.png)
> *Figure 12.3: Graphical Q-point determination on the $(V_{GS}, I_D)$ plane: (a) intersection of the self-bias line $V_{GS} = -I_D R_S$ with Shockley's parabolic curve for an $n$-channel JFET, and (b) intersection of the voltage-divider bias line $V_{GS} = V_G - I_D R_S$ with the enhancement NMOS transfer curve.*

### Construction of the Two Curves
1. **Device Transfer Curve:**
   * **JFET / D-MOSFET:** Plot Shockley's parabola passing through $(V_P, 0)$, $(0.5\,V_P, 0.25\,I_{DSS})$, $(0.3\,V_P, 0.5\,I_{DSS})$, and $(0, I_{DSS})$.
   * **Enhancement MOSFET:** Plot $I_D = \frac{1}{2} K_n (V_{GS} - V_{tn})^2$ starting at $(V_{tn}, 0)$ and passing through known datasheet points $(V_{GS(\text{on})}, I_{D(\text{on})})$.
2. **External Bias Line:**
   * **Self-Bias ($V_{GS} = -I_D R_S$):** Straight line passing through the origin $(0, 0)$ and a second test point (e.g., $I_D = I_{DSS}/2 \implies V_{GS} = -I_{DSS} R_S / 2$).
   * **Voltage-Divider Bias ($V_{GS} = V_G - I_D R_S$):** Straight line with horizontal intercept $(V_G, 0)$ and vertical intercept $(0, V_G / R_S)$.
3. **Q-Point:** The intersection in the active quadrant gives $(V_{GSQ}, I_{DQ})$.

---

## 12.8 Mathematical Solution of Q-Point

Equating the linear bias relation $V_{GS} = V_G - I_D R_S$ (with $V_G = 0$ for self-bias) to the quadratic saturation drain current equation yields a **standard quadratic equation** in either $V_{GSQ}$ or $I_{DQ}$ that always produces **two mathematical roots**—only one of which is physically valid!

### 1. Enhancement MOSFET Analytical Quadratic Solution
Let $V_{\text{eff}} = V_G - V_{tn} > 0$. Substituting $V_{GS} - V_{tn} = V_{\text{eff}} - I_D R_S$ into $I_D = \frac{1}{2} K_n (V_{GS} - V_{tn})^2$:

$$I_D = \frac{1}{2} K_n \left( V_{\text{eff}}^2 - 2 V_{\text{eff}} R_S I_D + R_S^2 I_D^2 \right)$$

Rearranging into standard quadratic form $A I_D^2 + B I_D + C = 0$:

$$\left( \frac{1}{2} K_n R_S^2 \right) I_D^2 - \left( K_n V_{\text{eff}} R_S + 1 \right) I_D + \left( \frac{1}{2} K_n V_{\text{eff}}^2 \right) = 0$$

* **Root Selection Criterion:** Of the two roots $I_{D1}$ and $I_{D2}$ given by the quadratic formula, select the **smaller current root** that satisfies:
  $$V_{GSQ} = V_G - I_{DQ} R_S > V_{tn} \iff I_{DQ} < \frac{V_G - V_{tn}}{R_S}$$
  *(The larger mathematical root corresponds to the non-physical left branch of the parabola where $V_{GSQ} < V_{tn}$ and must always be rejected.)*

### 2. JFET / Depletion-MOSFET Analytical Quadratic Solution
Substituting $V_{GS} = V_G - I_D R_S$ into $I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_P}\right)^2$:

$$I_D = I_{DSS} \left[ \left(1 - \frac{V_G}{V_P}\right) + \left(\frac{R_S}{V_P}\right) I_D \right]^2$$

* **Root Selection Criterion ($n$-Channel, $V_P < 0$):** Select the root satisfying $V_P < V_{GSQ} \le 0$ (for JFET) and $0 < I_{DQ} \le I_{DSS}$ (for JFET).

### 3. Mandatory Post-Calculation Saturation Check
After solving for $(V_{GSQ}, I_{DQ})$ and computing $V_{DSQ} = V_{DD} - I_{DQ}(R_D + R_S)$, always verify that the transistor actually lies in saturation:
* **Enhancement NMOS:** $V_{DSQ} \ge V_{GSQ} - V_{tn}$
* **$n$-Channel JFET / D-MOSFET:** $V_{DSQ} \ge V_{GSQ} - V_P$

If this inequality fails, the device is operating in the **triode (ohmic) region**, and $I_{DQ}$ must be recomputed using the triode-region drain current equation.

---


![Figure 12.8](./assets/Figure-12.8.png)
> *Figure 12.8: Graphical $Q$-point solution for a JFET self-bias circuit at the intersection of Shockley's square-law curve and the bias line $V_{GS} = -I_D R_S$.*

## 12.9 DC Load Line for FET Circuits

Just as in BJT circuits, applying KVL around the drain-source output loop yields the **FET DC load line** on the $(V_{DS}, I_D)$ output characteristics:

$$V_{DD} - I_D R_D - V_{DS} - I_D R_S = 0 \implies I_D = -\frac{1}{R_D + R_S} V_{DS} + \frac{V_{DD}}{R_D + R_S}$$

![Figure 12.4](./assets/Figure-12.4.png)
> *Figure 12.4: FET DC load line on the $(V_{DS}, I_D)$ output characteristics showing intercepts $(V_{DD}, 0)$ and $(0, V_{DD}/(R_D + R_S))$, the parabolic saturation-triode boundary $V_{DS,\text{sat}} = V_{GS} - V_{tn}$, and the Q-point inside the saturation region.*

### Key Intercepts and Boundaries
* **Cutoff Intercept ($I_D = 0$):** $V_{DS,\text{cutoff}} = V_{DD}$.
* **Vertical Axis Intercept ($V_{DS} = 0$):** $I_{D,\max} = \frac{V_{DD}}{R_D + R_S}$ (note that unlike a BJT, a FET cannot reach $V_{DS} = 0$ at high current because the channel enters the triode region once $V_{DS} < V_{GS} - V_{tn}$).
* **Slope:** $-\frac{1}{R_D + R_S}$.

---

## 12.10 Biasing PMOS and PNP Transistors

Complementary $p$-type devices (**PMOS**, **$p$-channel JFET**, and **PNP BJT**) operate identically to their $n$-type counterparts except that **all terminal voltage polarities and DC current directions are reversed**.

![Figure 12.5](./assets/Figure-12.5.png)
> *Figure 12.5: Conventional positive-supply biasing of complementary $p$-channel / PNP transistors: (a) PMOS voltage-divider bias with source connected to $+V_{DD}$ through $R_S$ and drain to ground through $R_D$, and (b) PNP BJT voltage-divider bias with emitter connected to $+V_{CC}$ through $R_E$.*

### Two Equivalent Schematic Conventions
1. **Negative Supply Convention (Upside-Down Mirror):** The source/emitter is placed at the bottom (ground) and the drain/collector connects to a negative supply $-V_{DD}$ or $-V_{CC}$.
2. **Positive Supply Convention (Standard Industrial Practice — Shown in Figure 12.5):**
   * The **Source (PMOS)** or **Emitter (PNP)** is placed at the **top** connected to the positive supply rail ($+V_{DD}$ or $+V_{CC}$) through $R_S$ or $R_E$.
   * The **Drain (PMOS)** or **Collector (PNP)** is placed at the **bottom** connected to ground through $R_D$ or $R_C$.
   * DC current flows **downward** from $+V_{DD}$ ($+V_{CC}$) through $R_S$ ($R_E$) $\rightarrow$ channel/transistor $\rightarrow$ $R_D$ ($R_C$) $\rightarrow$ ground.

### Key DC Equations (Positive Supply Convention)
* **PMOS Voltage-Divider Bias ($V_{tp} < 0$, so $|V_{tp}| > 0$):**
  1. $V_G = V_{DD} \left(\frac{R_2}{R_1 + R_2}\right)$
  2. $V_S = V_{DD} - I_D R_S \implies V_{SG} = V_S - V_G = V_{DD} - V_G - I_D R_S$
  3. Saturation equation: $I_D = \frac{1}{2} K_p (V_{SG} - |V_{tp}|)^2$ (requires $V_{SG} > |V_{tp}|$)
  4. Output loop: $V_{SDQ} = V_{DD} - I_{DQ} (R_S + R_D)$ (requires $V_{SDQ} \ge V_{SGQ} - |V_{tp}|$)
* **PNP Voltage-Divider Bias ($V_{EB,\text{on}} \approx 0.7\text{ V}$ for Si):**
  1. $V_{\text{Th}} = V_{CC} \left(\frac{R_2}{R_1 + R_2}\right)$, $R_{\text{Th}} = R_1 \parallel R_2$
  2. Emitter-base loop: $V_{CC} - I_E R_E - V_{EB} - I_B R_{\text{Th}} - V_{\text{Th}} = 0 \implies I_{BQ} = \frac{V_{CC} - V_{\text{Th}} - V_{EB}}{R_{\text{Th}} + (\beta + 1)R_E}$
  3. Output loop: $V_{ECQ} = V_{CC} - I_{CQ} R_C - I_{EQ} R_E \approx V_{CC} - I_{CQ}(R_C + R_E)$

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[11-BJT-DC-Biasing-and-Thermal-Stability|← Previous]] | [[13-BJT-Single-Stage-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]
