---
subject: "Analog Electronics"
topic: 9
status: complete
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[08-Diode-Switching-Behavior-and-Applications|← Previous]] | [[10-MOSFET-and-JFET-Device-Operation-and-Models|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 9. BJT Device Operation and Models

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((BJT Operation and Models))
    Device Structure and Physics
      NPN and PNP Sandwich Structure
      Four Operating Modes
      Carrier Currents and Alpha Beta Relations
      Early Effect Base-Width Modulation
    Terminal Characteristics
      Common-Base CB Characteristics
      Common-Emitter CE Characteristics
      Common-Collector CC Characteristics
    Equivalent Circuit Models
      Large-Signal Ebers-Moll and DC Models
      "Small-Signal Hybrid-$$\pi$$ Model"
      Small-Signal T Model
      Two-Port h-Parameter Model
```

## 9.1 BJT Physical Structure and NPN/PNP Types

A **Bipolar Junction Transistor (BJT)** is a three-terminal, current-controlled semiconductor device constructed by forming two closely spaced PN junctions back-to-back within a single semiconductor crystal. It is termed *bipolar* because both majority and minority charge carriers (electrons and holes) participate directly in current conduction.

![Figure 9.1](./assets/Figure-9.1.png)
> *Figure 9.1: BJT physical cross-sections and IEEE circuit symbols: (a) $n\text{-}p\text{-}n$ transistor showing heavily doped emitter ($n^+$), thin lightly doped base ($p$), and moderately doped collector ($n$) with emitter arrow pointing outward; (b) $p\text{-}n\text{-}p$ transistor with emitter arrow pointing inward.*

### Three Terminal Regions and Doping Asymmetry

1. **Emitter ($E$):** **Heavily doped** ($n^+$ in NPN, $p^+$ in PNP) so that it injects a large concentration of majority carriers into the base when forward-biased.
2. **Base ($B$):** **Very thin** (physical width $W_B \ll L_B$, typically $< 1\text{ }\mu\text{m}$) and **lightly doped** so that almost all injected carriers diffuse across the base into the collector without recombining.
3. **Collector ($C$):** **Moderately doped** and physically the **largest region** in cross-sectional area so it can efficiently collect carriers and dissipate heat generated at the reverse-biased collector-base junction.

### NPN vs. PNP Polarity Conventions
- **NPN Transistor:** Electrons are injected from the $n^+$-emitter into the $p$-base and swept into the $n$-collector. Conventional current enters the collector ($I_C$) and base ($I_B$) and exits the emitter ($I_E$). The emitter arrow points **outward** (*Not Pointing iN*).
- **PNP Transistor:** Holes are injected from the $p^+$-emitter into the $n$-base and swept into the $p$-collector. Conventional current enters the emitter ($I_E$) and exits the base ($I_B$) and collector ($I_C$). The emitter arrow points **inward** (*Pointing iN*).

> [!important] Key Fact
> Because the emitter is heavily doped ($n^+$) while the collector is moderately doped ($n$), a BJT is **structurally asymmetric**. Swapping the emitter and collector leads yields very poor current gain ($\beta_R \ll \beta_F$) and a low emitter-base breakdown voltage ($BV_{EBO} \approx 5\text{–}8\text{ V}$).

---

## 9.2 BJT Modes of Operation (Cutoff, Active, Saturation, Reverse Active)

Because a BJT contains two PN junctions—the **Emitter-Base (EB) junction** and the **Collector-Base (CB) junction**—each independently biased in either forward or reverse, the device exhibits **four distinct operating modes**:

| Operating Mode | EB Junction | CB Junction | NPN Voltage Condition | Primary Application |
| :--- | :---: | :---: | :---: | :--- |
| **Cutoff** | Reverse | Reverse | $V_{BE} < V_\gamma$, $V_{BC} < 0$ | Digital switch OFF (open circuit) |
| **Forward-Active** | Forward | Reverse | $V_{BE} \approx 0.7\text{ V}$, $V_{CE} > V_{CE,\text{sat}}$ | Linear analog amplification |
| **Saturation** | Forward | Forward | $V_{BE} \approx 0.7\text{–}0.8\text{ V}$, $V_{CE} \approx 0.1\text{–}0.2\text{ V}$ | Digital switch ON (closed switch) |
| **Reverse-Active** | Reverse | Forward | $V_{BE} < 0$, $V_{BC} \approx 0.7\text{ V}$ | TTL multi-emitter input gates; analog switching |

### Summary of Terminal Behavior in Each Mode (NPN)
1. **Cutoff Mode:** Both junctions are reverse-biased. Virtually zero current flows ($I_B \approx 0$, $I_C \approx I_{CBO} \approx 0$, $I_E \approx 0$). The transistor acts as an open switch between collector and emitter.
2. **Forward-Active Mode:** The EB junction is forward-biased ($V_{BE} \approx 0.7\text{ V}$ for Si) and the CB junction is reverse-biased ($V_{CB} > 0$, i.e., $V_{CE} > V_{BE}$). The collector current is controlled linearly by the base current ($I_C = \beta I_B$) or exponentially by $V_{BE}$ ($I_C = I_S e^{V_{BE}/V_T}$), largely independent of $V_{CE}$.
3. **Saturation Mode:** Both EB and CB junctions are forward-biased ($V_{CE} < V_{BE}$, typically $V_{CE,\text{sat}} \approx 0.1\text{–}0.2\text{ V}$ for Silicon). Excess minority carriers flood the base from both junctions, so $I_C$ is no longer proportional to $I_B$ ($I_C < \beta I_B$) and is instead limited by the external collector circuit.
4. **Reverse-Active Mode:** The collector acts as the emitter and the emitter acts as the collector. Because of doping asymmetry, the reverse current gain $\beta_R$ is small (typically $0.1$ to $5$).

---


![Figure 9.7](./assets/Figure-9.7.png)
> *Figure 9.7: BJT four operating regions (Cutoff, Forward Active, Saturation, Reverse Active) mapped by emitter-base and collector-base junction bias polarities.*

## 9.3 Current Components in a BJT and $\alpha$/$\beta$ Relationships

Consider an NPN transistor biased in the **forward-active mode** ($V_{BE} > 0$, $V_{CB} > 0$).

![Figure 9.2](./assets/Figure-9.2.png)
> *Figure 9.2: Internal majority and minority carrier flow components ($I_{nE}$, $I_{pE}$, $I_{nC}$, $I_{B,\text{rec}}$, $I_{CBO}$) and external terminal current conventions ($I_E = I_C + I_B$) in an NPN transistor operating in the forward-active region.*

### Internal Carrier Current Components
1. **Emitter Current ($I_E$):** Consists of electrons injected from the $n^+$-emitter into the $p$-base ($I_{nE}$) plus a small number of holes injected from the $p$-base into the $n^+$-emitter ($I_{pE}$):
   $$I_E = I_{nE} + I_{pE}$$
2. **Base Current ($I_B$):** Consists of holes supplied by the external base terminal to replace holes injected into the emitter ($I_{pE}$) and holes lost to recombination with electrons inside the base ($I_{B,\text{rec}}$), minus the reverse leakage current $I_{CBO}$:
   $$I_B = I_{pE} + I_{B,\text{rec}} - I_{CBO}$$
3. **Collector Current ($I_C$):** Consists of the injected emitter electrons that successfully cross the base without recombining ($I_{nC} = I_{nE} - I_{B,\text{rec}}$) plus the thermally generated reverse saturation current $I_{CBO}$ across the reverse-biased CB junction:
   $$I_C = I_{nC} + I_{CBO} = \alpha_{\text{dc}} I_E + I_{CBO}$$

### Kirchhoff's Current Law (KCL) for the Entire Transistor
Summing all terminal currents entering/leaving the BJT yields the exact global current relation valid in **all** operating modes:

$$I_E = I_C + I_B$$

### Derivation of $\alpha$ and $\beta$ Relationships
1. **Common-Base DC Current Gain ($\alpha$ or $\alpha_F$):**
   Defined as the fraction of emitter current that reaches the collector (neglecting $I_{CBO}$):
   $$\alpha = \frac{I_{nC}}{I_E} = \underbrace{\left(\frac{I_{nE}}{I_{nE} + I_{pE}}\right)}_{\text{Emitter injection efficiency }\gamma_E} \cdot \underbrace{\left(\frac{I_{nC}}{I_{nE}}\right)}_{\text{Base transport factor }\alpha_T}$$
   Since $I_{nC}$ is slightly smaller than $I_E$, $\alpha$ is slightly less than unity (typically $\alpha \approx 0.98 \text{ to } 0.998$).
2. **Common-Emitter DC Current Gain ($\beta$ or $\beta_F$ or $h_{FE}$):**
   Defined as the ratio of DC collector current to DC base current (neglecting leakage):
   $$\beta = \frac{I_C}{I_B}$$
3. **Exact Algebraic Conversion Between $\alpha$ and $\beta$:**
   Substituting $I_C = \alpha I_E$ and $I_B = I_E - I_C = (1 - \alpha) I_E$ into $\beta = \frac{I_C}{I_B}$ gives:
   $$\beta = \frac{\alpha I_E}{(1 - \alpha) I_E} = \frac{\alpha}{1 - \alpha}$$
   Solving this equation for $\alpha$ in terms of $\beta$ yields:
   $$\alpha = \frac{\beta}{\beta + 1}$$
   Additionally, the emitter-to-base current ratio is:
   $$\frac{I_E}{I_B} = \beta + 1 = \frac{1}{1 - \alpha}$$

### Reverse Leakage Current Relation ($I_{CEO}$ vs. $I_{CBO}$)
When the base terminal is left open ($I_B = 0$), substituting $I_E = I_C$ into $I_C = \alpha I_E + I_{CBO}$ gives the collector-to-emitter leakage current with open base ($I_{CEO}$):

$$I_{CEO} = \alpha I_{CEO} + I_{CBO} \implies I_{CEO} = \frac{I_{CBO}}{1 - \alpha} = (\beta + 1) I_{CBO}$$

Thus, the complete active-mode collector current equation including leakage is:

$$I_C = \beta I_B + (\beta + 1) I_{CBO} = \beta I_B + I_{CEO}$$

---

## 9.4 Input and Output Characteristics (CE, CB, CC Configurations)

Because a BJT has three terminals, one terminal is chosen as the common reference between the input port and the output port, yielding three configurations: **Common-Base (CB)**, **Common-Emitter (CE)**, and **Common-Collector (CC)**.

![Figure 9.3](./assets/Figure-9.3.png)
> *Figure 9.3: Static terminal characteristic curves for an NPN BJT: (a) Common-Base input ($I_E$ vs $V_{EB}$) and output ($I_C$ vs $V_{CB}$) curves; (b) Common-Emitter input ($I_B$ vs $V_{BE}$) and output ($I_C$ vs $V_{CE}$) curves highlighting cutoff, active, saturation, and breakdown regions.*

### 1. Common-Base (CB) Configuration
- **Input Port:** Emitter-Base ($I_E$ vs. $V_{EB}$, parameterized by $V_{CB}$). Resembles a forward-biased PN diode curve with cut-in voltage $V_\gamma \approx 0.7\text{ V}$. Increasing $V_{CB}$ slightly widens the CB depletion layer, narrowing the effective base width and shifting the $I_E\text{-}V_{EB}$ curve slightly upward.
- **Output Port:** Collector-Base ($I_C$ vs. $V_{CB}$, parameterized by $I_E$).
  - **Active Region ($V_{CB} > 0$):** Horizontal lines where $I_C \approx \alpha I_E \approx I_E$, almost independent of $V_{CB}$.
  - **Cutoff Region ($I_E = 0$):** Bottom curve where $I_C = I_{CBO} \approx 0$.
  - **Saturation Region ($V_{CB} < 0$):** To the left of the vertical axis ($V_{CB} < 0$), the CB junction becomes forward-biased and $I_C$ drops rapidly to zero.

### 2. Common-Emitter (CE) Configuration
- **Input Port:** Base-Emitter ($I_B$ vs. $V_{BE}$, parameterized by $V_{CE}$). Exhibits an exponential diode-like curve ($V_{BE,\text{on}} \approx 0.7\text{ V}$ for Si). Increasing $V_{CE}$ slightly decreases $I_B$ for a fixed $V_{BE}$ due to the Early effect.
- **Output Port:** Collector-Emitter ($I_C$ vs. $V_{CE}$, parameterized by $I_B$).
  - **Saturation Region ($0 < V_{CE} < V_{CE,\text{sat}} \approx 0.2\text{ V}$):** Steeply rising linear-like region near the vertical axis where both junctions are forward-biased and $I_C$ increases sharply with $V_{CE}$.
  - **Active Region ($V_{CE} > V_{CE,\text{sat}}$):** Nearly horizontal equally spaced curves governed by $I_C \approx \beta I_B$, with a slight positive upward slope due to base-width modulation.
  - **Cutoff Region ($I_B \le 0$):** Region below the $I_B = 0$ curve where $I_C = I_{CEO} = (\beta + 1) I_{CBO} \approx 0$.
  - **Breakdown Region ($V_{CE} \ge BV_{CEO}$):** Rapid vertical surge in $I_C$ caused by avalanche multiplication across the CB junction.

### 3. Common-Collector (CC / Emitter-Follower) Configuration
- **Input Port:** Base-Collector ($I_B$ vs. $V_{BC}$, parameterized by $V_{EC}$). Since $V_{BC} = V_{EC} - V_{EB}$, the input curve shifts linearly with output voltage $V_{EC}$.
- **Output Port:** Emitter-Collector ($I_E$ vs. $V_{EC}$, parameterized by $I_B$). Nearly identical in shape to the CE output curves because $I_E = (\beta + 1)I_B \approx \beta I_B$ and $V_{EC} = V_{CE}$.

---

## 9.5 Early Effect and Base-Width Modulation

In an ideal BJT in the forward-active mode, $I_C$ is completely independent of $V_{CE}$, corresponding to an infinite output resistance ($r_o = \infty$). In a physical BJT, however, increasing the reverse bias $V_{CB}$ (and hence $V_{CE}$) widens the Collector-Base depletion region.

![Figure 9.4](./assets/Figure-9.4.png)
> *Figure 9.4: Early effect (base-width modulation): upward-sloping CE output characteristics ($I_C$ vs $V_{CE}$) extrapolated backward to intersect the negative voltage axis at the Early voltage $-V_A$.*

### Physical Mechanism (Base-Width Modulation)
1. As $V_{CE}$ increases, the CB depletion layer penetrates further into the lightly doped base, reducing the effective neutral base width $W_B$.
2. A narrower $W_B$ produces a steeper minority-carrier concentration gradient across the base and reduces base recombination.
3. Consequently, collector current $I_C$ increases linearly with $V_{CE}$ for a fixed $V_{BE}$ (or fixed $I_B$).

### Mathematical Formulation and Early Voltage ($V_A$)
James M. Early showed that when the linear active-region segments of the $I_C\text{-}V_{CE}$ curves are extrapolated backward into the second quadrant, they all converge at a single point on the negative $V_{CE}$ axis at $V_{CE} = -V_A$, where $V_A$ is the **Early voltage** (typically $50\text{ V} \text{ to } 200\text{ V}$).

Including the Early effect modifies the active-mode collector current equation to:

$$I_C = I_S e^{\frac{V_{BE}}{V_T}} \left( 1 + \frac{V_{CE}}{V_A} \right)$$

### Derivation of Small-Signal Output Resistance ($r_o$)
Differentiating $I_C$ with respect to $V_{CE}$ at a constant DC bias current $I_{CQ}$ yields the small-signal output conductance $g_o$:

$$g_o = \left. \frac{\partial I_C}{\partial V_{CE}} \right|_Q = \frac{I_S e^{V_{BEQ}/V_T}}{V_A} = \frac{I_{CQ}}{V_A + V_{CEQ}} \approx \frac{I_{CQ}}{V_A}$$

Taking the reciprocal gives the **small-signal output resistance** $r_o$:

$$r_o = \frac{V_A + V_{CEQ}}{I_{CQ}} \approx \frac{V_A}{I_{CQ}}$$

---

## 9.6 BJT Large-Signal Models and DC Equivalent Circuits

For large-signal and DC circuit analysis, the BJT is represented by exact exponential equations or simplified piecewise DC equivalent circuits.

### 1. Ebers–Moll Large-Signal Model
Valid across **all four operating regions**, the Ebers–Moll model represents the BJT using two back-to-back ideal diodes ($I_F, I_R$) coupled with two current-controlled current sources ($\alpha_F I_F, \alpha_R I_R$):

$$I_E = I_F - \alpha_R I_R, \qquad I_C = \alpha_F I_F - I_R$$

where $I_F = I_{ES}\left(e^{V_{BE}/V_T} - 1\right)$, $I_R = I_{CS}\left(e^{V_{BC}/V_T} - 1\right)$, and reciprocity guarantees $\alpha_F I_{ES} = \alpha_R I_{CS} = I_S$.

### 2. Simplified DC Equivalent Circuits (Piecewise-Linear)
- **Cutoff Mode:** Replace both BE and CE branches with **open circuits** ($I_B = 0, I_C = 0, I_E = 0$).
- **Forward-Active Mode:** Replace the BE junction with a constant DC voltage battery $V_{BE,\text{on}}$ ($\approx 0.7\text{ V}$ for Si, $0.3\text{ V}$ for Ge) and the CE port with a **current-controlled current source** $I_C = \beta I_B$.
- **Saturation Mode:** Replace the BE junction with a DC battery $V_{BE,\text{sat}}$ ($\approx 0.7\text{–}0.8\text{ V}$ for Si) and the CE port with a constant DC saturation battery $V_{CE,\text{sat}}$ ($\approx 0.1\text{–}0.2\text{ V}$ for Si).

---

## 9.7 BJT Small-Signal Hybrid-$\pi$ and T Models

When a BJT is biased at a quiescent point $Q(I_{CQ}, V_{CEQ})$ in the forward-active region and excited by small time-varying signals ($|v_{be}| \ll V_T \approx 26\text{ mV}$, typically $|v_{be}| \le 5\text{ mV}$), the nonlinear exponential characteristics linearize around $Q$. Both NPN and PNP transistors share the **exact same small-signal equivalent circuits**.

![Figure 9.5](./assets/Figure-9.5.png)
> *Figure 9.5: Low-frequency small-signal BJT equivalent models: (a) Hybrid-$\pi$ model ($r_\pi$, $g_m v_\pi$, $r_o$) and (b) T model ($r_e$, $\alpha i_e$ or $g_m v_\pi$, $r_o$).*

### Derivation of Small-Signal Parameters

1. **Transconductance ($g_m$):**
   Differentiating $I_C = I_S e^{V_{BE}/V_T}$ with respect to $V_{BE}$ at $Q$:
   $$g_m = \left. \frac{\partial I_C}{\partial V_{BE}} \right|_Q = \frac{I_{CQ}}{V_T}$$
   **Key Fact:** $g_m$ depends **only** on the DC collector bias current $I_{CQ}$ and thermal voltage $V_T$—it is completely independent of device geometry or $\beta$. At $T = 300\text{ K}$ ($V_T \approx 26\text{ mV}$), $g_m \approx 38.5\,I_{CQ}$ (e.g., $I_{CQ} = 1\text{ mA} \implies g_m \approx 38.5\text{ mA/V}$).

2. **Small-Signal Input Resistance Looking into Base ($r_\pi$):**
   Since $i_c = g_m v_\pi$ and $i_c = \beta i_b$ (where $v_\pi = v_{be}$):
   $$r_\pi = \frac{v_\pi}{i_b} = \frac{\beta}{g_m} = \frac{\beta V_T}{I_{CQ}}$$

3. **Small-Signal Emitter Resistance ($r_e$):**
   Looking into the emitter with the base grounded ($v_\pi = -v_e$, $i_e = i_c + i_b = (g_m + \frac{1}{r_\pi})v_\pi$):
   $$r_e = \frac{v_\pi}{i_e} = \frac{1}{g_m + 1/r_\pi} = \frac{V_T}{I_{EQ}} = \frac{\alpha}{g_m} = \frac{r_\pi}{\beta + 1}$$

4. **Small-Signal Output Resistance ($r_o$):**
   $$r_o = \frac{V_A}{I_{CQ}}$$

### 1. Hybrid-$\pi$ Model (Preferred for Common-Emitter & Common-Collector)
- Base-to-emitter resistor: $r_\pi$ carrying $i_b$ with terminal voltage $v_\pi$.
- Collector-to-emitter dependent source: $g_m v_\pi$ (equivalently $\beta i_b$) in parallel with $r_o$.

### 2. T Model (Preferred for Common-Base & Unbypassed Emitter Resistors)
- Emitter-to-base resistor: $r_e$ carrying emitter signal current $i_e$.
- Collector-to-base dependent source: $\alpha i_e$ (or $g_m v_\pi$), with $r_o$ connected between collector and emitter.

---

## 9.8 h-Parameter Model of BJT

The **hybrid ($h$-parameter) two-port network model** characterizes a linearized BJT at low frequencies by mixing impedance and admittance parameters, which makes them directly measurable on transistor curve tracers.

![Figure 9.6](./assets/Figure-9.6.png)
> *Figure 9.6: Two-port Common-Emitter $h$-parameter small-signal model showing input impedance $h_{ie}$, reverse voltage feedback ratio $h_{re} v_{ce}$, forward current gain $h_{fe} i_b$, and output admittance $h_{oe}$.*

### Two-Port Equations (Common-Emitter Configuration)
Taking input current $i_b$ and output voltage $v_{ce}$ as the independent variables:

$$v_{be} = h_{ie} i_b + h_{re} v_{ce}$$

$$i_c = h_{fe} i_b + h_{oe} v_{ce}$$

### Definitions and Exact Conversion to Hybrid-$\pi$ Parameters

| $h$-Parameter | Definition | Physical Meaning | Hybrid-$\pi$ Equivalent |
| :--- | :--- | :--- | :--- |
| **$h_{ie}$** | $\left.\frac{v_{be}}{i_b}\right\|_{v_{ce}=0}$ | Short-circuit input resistance | $r_\pi = \frac{\beta V_T}{I_{CQ}}$ |
| **$h_{re}$** | $\left.\frac{v_{be}}{v_{ce}}\right\|_{i_b=0}$ | Open-circuit reverse voltage feedback ratio | $\frac{r_\pi}{r_\mu} \approx 0$ ($\sim 10^{-4}$) |
| **$h_{fe}$** | $\left.\frac{i_c}{i_b}\right\|_{v_{ce}=0}$ | Short-circuit forward AC current gain | $\beta = g_m r_\pi$ |
| **$h_{oe}$** | $\left.\frac{i_c}{v_{ce}}\right\|_{i_b=0}$ | Open-circuit output conductance | $\frac{1}{r_o} = \frac{I_{CQ}}{V_A}$ |

*(For Common-Base and Common-Collector configurations, the second subscript changes to $b$ or $c$: $h_{ib}, h_{rb}, h_{fb}, h_{ob}$ and $h_{ic}, h_{rc}, h_{fc}, h_{oc}$.)*

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[08-Diode-Switching-Behavior-and-Applications|← Previous]] | [[10-MOSFET-and-JFET-Device-Operation-and-Models|Next →]] | [[CHEATSHEET|Cheat Sheet]]
