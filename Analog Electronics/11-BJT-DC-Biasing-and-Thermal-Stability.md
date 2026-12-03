---
subject: "Analog Electronics"
topic: 11
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[10-MOSFET-and-JFET-Device-Operation-and-Models|← Previous]] | [[12-MOSFET-and-JFET-DC-Biasing|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 11. BJT DC Biasing and Thermal Stability

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((BJT DC Biasing and Stability))
    Biasing Fundamentals
      Need for Q-Point
      DC Load Line and Maximum Swing
    Bias Topologies
      Fixed Base Bias
      Emitter-Stabilized Bias
      Voltage-Divider Self-Bias
      Collector-to-Base Feedback Bias
      Collector-Emitter Feedback Bias
    Bias Stability Analysis
      "Stability Factors $$S_{I_{CO}},\; S_{V_{BE}},\; S_\beta$$"
      Derivations Across Topologies
    Thermal Effects and Compensation
      Thermal Runaway Mechanism
      Thermal Resistance and Stability Condition
      Diode Thermistor Sensistor Compensation
      Topology Comparison Table
```

## 11.1 Need for Biasing and Operating Point (Q-Point)

To amplify an AC input signal faithfully without clipping or nonlinear distortion, a BJT must be established in the **forward-active region** ($V_{BE} \approx 0.7\text{ V}$ for Silicon, $V_{CE} > V_{CE,\text{sat}}$) before any time-varying AC signal is applied. **DC biasing** is the process of applying external DC supply voltages and resistive networks to set a steady quiescent DC collector current $I_{CQ}$ and quiescent collector-to-emitter voltage $V_{CEQ}$.

The ordered pair $Q = (V_{CEQ}, I_{CQ})$ on the Common-Emitter output characteristics is called the **quiescent operating point (Q-point)**.

### Why Q-Point Stabilization Is Essential
1. **Preventing Waveform Clipping:** If $Q$ drifts too close to the saturation region ($V_{CE} \approx 0.2\text{ V}$), the negative-going output voltage swing is clipped; if $Q$ drifts too close to the cutoff region ($I_C \approx 0$), the positive-going output voltage swing is clipped.
2. **Maintaining Constant Small-Signal Gain:** Because small-signal transconductance $g_m = \frac{I_{CQ}}{V_T}$ and input resistance $r_\pi = \frac{\beta V_T}{I_{CQ}}$ depend directly on $I_{CQ}$, any drift in $I_{CQ}$ alters the amplifier's voltage gain and input impedance.
3. **Device and Temperature Variations:** Manufacturing tolerances cause wide unit-to-unit spread in $\beta$ (often $50$ to $300$ for the same part number), while temperature rises increase leakage current $I_{CBO}$ and decrease $V_{BE}$ by $\approx -2\text{ mV}/^\circ\text{C}$. A well-designed bias network must hold $(V_{CEQ}, I_{CQ})$ nearly invariant despite variations in $\beta$ and temperature $T$.

---


![Figure 11.8](./assets/Figure-11.8.png)
> *Figure 11.8: DC load line on BJT output characteristics ($I_C$ vs. $V_{CE}$) showing centered $Q$-point versus cutoff and saturation clipping limits.*

## 11.2 Fixed-Bias (Base-Bias) Circuit

The **fixed-bias circuit** (or **base-bias circuit**) is the simplest DC biasing configuration, consisting of a single DC supply $V_{CC}$, a base resistor $R_B$, and a collector resistor $R_C$ (with coupling capacitors $C_1, C_2$ treated as open circuits at DC).

![Figure 11.1](./assets/Figure-11.1.png)
> *Figure 11.1: Elementary BJT DC bias topologies (with AC coupling capacitors shown): (a) fixed-bias (base-bias) circuit, and (b) emitter-stabilized bias circuit with emitter degeneration resistor $R_E$.*

### DC Analysis Equations
1. **Base-Emitter Loop (KVL):**
   $$V_{CC} - I_{BQ} R_B - V_{BE} = 0 \implies I_{BQ} = \frac{V_{CC} - V_{BE}}{R_B}$$
2. **Collector Current ($I_{CQ}$):** Assuming forward-active operation ($I_{CQ} < I_{C,\text{sat}}$):
   $$I_{CQ} = \beta I_{BQ} = \beta \left( \frac{V_{CC} - V_{BE}}{R_B} \right)$$
3. **Collector-Emitter Loop (KVL):**
   $$V_{CEQ} = V_{CC} - I_{CQ} R_C$$
4. **Saturation Check:** The maximum possible collector current at saturation ($V_{CE,\text{sat}} \approx 0\text{ V}$) is $I_{C,\text{sat}} = \frac{V_{CC}}{R_C}$. If $\beta I_{BQ} \ge I_{C,\text{sat}}$, the transistor is driven into **saturation** ($V_{CEQ} = V_{CE,\text{sat}} \approx 0.2\text{ V}$, $I_{CQ} = \frac{V_{CC} - V_{CE,\text{sat}}}{R_C}$).

**Key Fact (Major Drawback):** Because $I_{CQ} = \beta I_{BQ}$ is directly proportional to $\beta$, replacing a transistor with another whose $\beta$ is twice as large doubles $I_{CQ}$ and severely shifts $V_{CEQ}$. Thus, fixed-bias has the **worst bias stability** of all topologies and is never used for discrete linear amplifiers.

---

## 11.3 Emitter-Stabilized Bias (Emitter-Bias) Circuit

Adding an unbypassed (at DC) **emitter resistor** $R_E$ between the emitter terminal and ground introduces **DC negative feedback** that stabilizes the Q-point against variations in $\beta$ and temperature.

### DC Analysis Equations
1. **Base-Emitter Loop (KVL):** Using $I_E = (\beta + 1)I_B$:
   $$V_{CC} - I_B R_B - V_{BE} - (\beta + 1) I_B R_E = 0$$
   Solving for the quiescent base current $I_{BQ}$:
   $$I_{BQ} = \frac{V_{CC} - V_{BE}}{R_B + (\beta + 1) R_E}$$
2. **Collector Current ($I_{CQ}$):**
   $$I_{CQ} = \beta I_{BQ} = \frac{V_{CC} - V_{BE}}{\frac{R_B}{\beta} + \left(\frac{\beta + 1}{\beta}\right) R_E} \approx \frac{V_{CC} - V_{BE}}{R_E + R_B / \beta}$$
3. **Collector-Emitter Loop (KVL):**
   $$V_{CEQ} = V_{CC} - I_{CQ} R_C - I_{EQ} R_E \approx V_{CC} - I_{CQ} (R_C + R_E)$$
4. **Saturation Current:**
   $$I_{C,\text{sat}} = \frac{V_{CC}}{R_C + R_E}$$

### Negative Feedback Stabilization Mechanism
Suppose $\beta$ or temperature increases, causing $I_C$ and $I_E$ to rise. The voltage drop $V_E = I_E R_E$ across $R_E$ immediately increases, raising the emitter potential. Because $V_B = V_{CC} - I_B R_B$ cannot rise correspondingly, $V_{BE} = V_B - V_E$ decreases, reducing $I_B$ and opposing the original increase in $I_C$. If $(\beta + 1)R_E \gg R_B$, then $I_{CQ} \approx \frac{V_{CC} - V_{BE}}{R_E}$ becomes nearly independent of $\beta$.

---


![Figure 11.6](./assets/Figure-11.6.png)
> *Figure 11.6: Emitter-stabilized (fixed-bias with $R_E$) BJT biasing circuit showing negative feedback stabilization of $I_C$.*

## 11.4 Voltage-Divider Bias (Self-Bias) Circuit: Exact and Approximate Analysis

The **voltage-divider bias circuit** (also called **self-bias**) uses a resistive potential divider ($R_1, R_2$) across $V_{CC}$ to establish a stiff base voltage $V_B$, combined with an emitter resistor $R_E$ to fix the emitter current $I_E \approx \frac{V_B - V_{BE}}{R_E}$ independently of $\beta$. It is the most widely used discrete BJT biasing network.

![Figure 11.2](./assets/Figure-11.2.png)
> *Figure 11.2: Voltage-divider (self-bias) circuit: (a) complete amplifier schematic with divider resistors $R_1, R_2$, collector resistor $R_C$, emitter resistor $R_E$, and bypass capacitor $C_E$; (b) exact Thévenin DC equivalent circuit $(V_{\text{Th}}, R_{\text{Th}})$ seen looking left from the base terminal.*

### 1. Exact Analysis (Thévenin Equivalent Method)
Applying Thévenin's theorem to the input voltage divider ($V_{CC}, R_1, R_2$) looking left from the base terminal:

$$V_{\text{Th}} = V_{CC} \left( \frac{R_2}{R_1 + R_2} \right), \qquad R_{\text{Th}} = R_1 \parallel R_2 = \frac{R_1 R_2}{R_1 + R_2}$$

1. **Base Current ($I_{BQ}$):** Writing KVL around the Thévenin base-emitter loop:
   $$V_{\text{Th}} - I_{BQ} R_{\text{Th}} - V_{BE} - (\beta + 1) I_{BQ} R_E = 0 \implies I_{BQ} = \frac{V_{\text{Th}} - V_{BE}}{R_{\text{Th}} + (\beta + 1) R_E}$$
2. **Collector Current ($I_{CQ}$):**
   $$I_{CQ} = \beta I_{BQ} = \frac{\beta (V_{\text{Th}} - V_{BE})}{R_{\text{Th}} + (\beta + 1) R_E}$$
3. **Collector-Emitter Voltage ($V_{CEQ}$):**
   $$V_{CEQ} = V_{CC} - I_{CQ} R_C - I_{EQ} R_E \approx V_{CC} - I_{CQ} (R_C + R_E)$$

### 2. Approximate Analysis (Stiff Voltage-Divider Condition)
Looking into the base terminal of the transistor, the DC input resistance is $R_{\text{in,base}} = (\beta + 1)R_E \approx \beta R_E$. When $R_{\text{in,base}}$ is much larger than $R_2$, the base current loading on the divider is negligible ($I_B \ll I_{R2}$).

* **Standard Stiffness Criterion:**
  $$\beta R_E \ge 10\,R_2 \quad (\text{or } R_{\text{Th}} \ll (\beta + 1)R_E)$$
* **Approximate Equations (Valid when $\beta R_E \ge 10 R_2$):**
  1. $V_B \approx V_{\text{Th}} = V_{CC} \left( \frac{R_2}{R_1 + R_2} \right)$
  2. $V_E = V_B - V_{BE}$
  3. $I_{CQ} \approx I_{EQ} = \frac{V_E}{R_E} = \frac{V_B - V_{BE}}{R_E}$
  4. $V_{CEQ} = V_{CC} - I_{CQ} (R_C + R_E)$

> [!important] Key Fact
> Notice that $\beta$ disappears completely from the approximate equations—making $I_{CQ}$ and $V_{CEQ}$ virtually immune to transistor $\beta$ variations.

---

## 11.5 Collector-to-Base Feedback Bias Circuit

In the **collector-to-base feedback bias** (or **collector-feedback bias**) circuit, the base resistor $R_B$ is connected directly from the **collector terminal** to the base terminal rather than to $V_{CC}$, creating a negative feedback path from output voltage $V_C$ to base current $I_B$.

![Figure 11.3](./assets/Figure-11.3.png)
> *Figure 11.3: Feedback bias topologies: (a) collector-to-base feedback bias circuit with feedback resistor $R_B$ tied to the collector node, and (b) collector-emitter feedback bias combining collector-to-base feedback $R_B$ with emitter resistor $R_E$.*

### DC Analysis Equations
1. **Collector-Base-Emitter Loop (KVL):** Note that the current flowing through $R_C$ is $I'_C = I_C + I_B = I_E = (\beta + 1)I_B$:
   $$V_{CC} - (\beta + 1) I_B R_C - I_B R_B - V_{BE} = 0$$
2. **Base and Collector Currents:**
   $$I_{BQ} = \frac{V_{CC} - V_{BE}}{R_B + (\beta + 1) R_C}, \qquad I_{CQ} = \beta I_{BQ} = \frac{\beta (V_{CC} - V_{BE})}{R_B + (\beta + 1) R_C}$$
3. **Collector-Emitter Voltage ($V_{CEQ}$):**
   $$V_{CEQ} = V_{CC} - I_{EQ} R_C = V_{BE} + I_{BQ} R_B$$

### Negative Feedback Stabilization Mechanism
If $\beta$ or temperature increases, $I_C$ tends to rise, which increases the voltage drop $I_E R_C$ across $R_C$ and pulls the collector voltage $V_C = V_{CE}$ **downward**. A lower $V_C$ reduces the voltage across $R_B$ ($I_B = \frac{V_C - V_{BE}}{R_B}$), decreasing $I_B$ and counteracting the rise in $I_C$. Furthermore, because $V_{CE} = V_{BE} + I_B R_B > V_{BE}$ always holds in active operation, this circuit **can never enter hard saturation**.

---

## 11.6 Collector-Emitter Feedback Bias Circuit

Combining **collector-to-base feedback** ($R_B$) with an **emitter degeneration resistor** ($R_E$) produces the **collector-emitter feedback bias circuit** (Figure 11.3b), providing dual negative feedback stabilization with only three resistors:

1. **KVL Around Collector-Base-Emitter Loop:**
   $$V_{CC} - I_E R_C - I_B R_B - V_{BE} - I_E R_E = 0$$
2. **Base and Collector Currents ($I_E = (\beta + 1)I_B$):**
   $$I_{BQ} = \frac{V_{CC} - V_{BE}}{R_B + (\beta + 1)(R_C + R_E)}, \qquad I_{CQ} = \frac{\beta (V_{CC} - V_{BE})}{R_B + (\beta + 1)(R_C + R_E)}$$
3. **Collector-Emitter Voltage ($V_{CEQ}$):**
   $$V_{CEQ} = V_{CC} - I_{EQ} (R_C + R_E)$$

---


![Figure 11.7](./assets/Figure-11.7.png)
> *Figure 11.7: Collector-to-base (collector-emitter) feedback BJT bias circuit providing self-regulating base current.*

## 11.7 DC Load Line and Q-Point Selection for Maximum Symmetric Swing

For any BJT bias circuit whose collector-emitter loop reduces to $V_{CC} = V_{CE} + I_C R_{\text{dc}}$ (where $R_{\text{dc}} = R_C + R_E$ is the total DC resistance in the collector-emitter path, assuming $I_E \approx I_C$), plotting this linear KVL constraint onto the transistor's $I_C\text{-}V_{CE}$ output curves yields the **DC load line**:

$$I_C = -\frac{1}{R_{\text{dc}}} V_{CE} + \frac{V_{CC}}{R_{\text{dc}}}$$

![Figure 11.4](./assets/Figure-11.4.png)
> *Figure 11.4: DC load line plotted on Common-Emitter output characteristics ($I_C$ vs $V_{CE}$), showing the cutoff intercept $(V_{CC}, 0)$, saturation intercept $(0, V_{CC}/R_{\text{dc}})$, and the centered Q-point $(V_{CC}/2, I_{C,\text{sat}}/2)$ required for maximum unclipped symmetric output swing.*

### Intercepts and Q-Point Selection
1. **Cutoff End ($I_C = 0$):** $V_{CE,\text{cutoff}} = V_{CC}$.
2. **Saturation End ($V_{CE} \approx 0\text{ V}$):** $I_{C,\text{sat}} = \frac{V_{CC}}{R_{\text{dc}}}$.
3. **Slope:** $-\frac{1}{R_{\text{dc}}}$.
4. **Condition for Maximum Symmetric Output Swing (DC Load Line):**
   To allow equal positive and negative output voltage swings without hitting cutoff or saturation prematurely, the Q-point is placed at the **exact geometric center** of the DC load line:
   $$V_{CEQ} = \frac{V_{CC}}{2} \quad \left(\text{or } \frac{V_{CC} + V_{CE,\text{sat}}}{2}\right), \qquad I_{CQ} = \frac{I_{C,\text{sat}}}{2} = \frac{V_{CC}}{2 R_{\text{dc}}}$$
   *(Note: When an AC load* $R_L$ *is coupled to the collector and* $R_E$ *is bypassed at AC, the **AC load line** is steeper than the DC load line; centering* $Q$ *on the AC load line is derived in Section 13.9.)*

---

## 11.8 Bias Stability Definitions: $S(I_{CO})$, $S(V_{BE})$, $S(\beta)$

In the forward-active region, the collector current $I_C$ is a function of three temperature- and device-dependent parameters: reverse saturation current $I_{CO}$ (same as $I_{CBO}$), base-emitter threshold voltage $V_{BE}$, and current gain $\beta$:

$$I_C = f(I_{CO}, V_{BE}, \beta)$$

Taking the total differential of $I_C$ for small parameter variations yields:

$$\Delta I_C = \left(\frac{\partial I_C}{\partial I_{CO}}\right) \Delta I_{CO} + \left(\frac{\partial I_C}{\partial V_{BE}}\right) \Delta V_{BE} + \left(\frac{\partial I_C}{\partial \beta}\right) \Delta \beta = S(I_{CO})\,\Delta I_{CO} + S(V_{BE})\,\Delta V_{BE} + S(\beta)\,\Delta \beta$$

This defines the **three bias stability factors** (where **smaller** magnitudes indicate **better** stability):

1. **Leakage-Current Stability Factor ($S$ or $S(I_{CO})$):**
   $$S(I_{CO}) = \left. \frac{\partial I_C}{\partial I_{CO}} \right\vert_{V_{BE},\,\beta\text{ const}} \approx \frac{\Delta I_C}{\Delta I_{CO}}$$
   *(Ideal minimum value is* $S(I_{CO}) = 1$*; worst-case open-base value is* $\beta + 1$*.)*
2. **Base-Emitter Voltage Stability Factor ($S(V_{BE})$ or $S'$):**
   $$S(V_{BE}) = \left. \frac{\partial I_C}{\partial V_{BE}} \right\vert_{I_{CO},\,\beta\text{ const}} \approx \frac{\Delta I_C}{\Delta V_{BE}} \quad (\text{units: }\text{A/V or mA/V})$$
3. **Current-Gain Stability Factor ($S(\beta)$ or $S''$):**
   $$S(\beta) = \left. \frac{\partial I_C}{\partial \beta} \right\vert_{I_{CO},\,V_{BE}\text{ const}} \approx \frac{\Delta I_C}{\Delta \beta} \quad (\text{units: }\text{A or mA})$$

---

## 11.9 Stability Factor Derivation for Various Bias Circuits

### General Master Formula for $S(I_{CO})$
Starting from the exact active-mode collector current relation:

$$I_C = \beta I_B + (\beta + 1) I_{CO}$$

Differentiating both sides implicitly with respect to $I_C$ (holding $\beta$ constant):

$$1 = \beta \frac{\partial I_B}{\partial I_C} + (\beta + 1) \frac{\partial I_{CO}}{\partial I_C} = \beta \frac{\partial I_B}{\partial I_C} + \frac{\beta + 1}{S(I_{CO})}$$

Solving for $S(I_{CO})$ yields the **general stability factor formula**:

$$S(I_{CO}) = \frac{\beta + 1}{1 - \beta \left( \dfrac{\partial I_B}{\partial I_C} \right)}$$

### Derivation for Each Bias Topology

1. **Fixed-Bias Circuit:**
   Since $I_B = \frac{V_{CC} - V_{BE}}{R_B}$ is completely independent of $I_C$, $\frac{\partial I_B}{\partial I_C} = 0$, giving:
   $$S(I_{CO}) = \beta + 1$$
   *(Worst possible stability: any leakage current change is amplified by* $\beta + 1$*.)*

2. **Voltage-Divider Bias & Emitter-Stabilized Bias:**
   Writing KVL around the Thévenin base-emitter loop using $I_E = I_C + I_B$:
   $$V_{\text{Th}} - I_B R_{\text{Th}} - V_{BE} - (I_C + I_B) R_E = 0 \implies I_B = \frac{V_{\text{Th}} - V_{BE} - I_C R_E}{R_{\text{Th}} + R_E}$$
   Differentiating $I_B$ with respect to $I_C$ gives $\frac{\partial I_B}{\partial I_C} = -\frac{R_E}{R_{\text{Th}} + R_E}$. Substituting into the master formula:
   $$S(I_{CO}) = \frac{\beta + 1}{1 + \beta \left( \dfrac{R_E}{R_{\text{Th}} + R_E} \right)} = (\beta + 1) \left[ \frac{1 + R_{\text{Th}}/R_E}{(\beta + 1) + R_{\text{Th}}/R_E} \right]$$
   - When $R_{\text{Th}} \ll R_E$ ($R_{\text{Th}}/R_E \to 0$), $S(I_{CO}) \to 1$ (ideal stability).
   - For emitter-stabilized bias, replace $R_{\text{Th}}$ with $R_B$.

3. **Collector-to-Base Feedback Bias:**
   From KVL: $V_{CC} - (I_C + I_B) R_C - I_B R_B - V_{BE} = 0 \implies \frac{\partial I_B}{\partial I_C} = -\frac{R_C}{R_B + R_C}$. Substituting into the master formula:
   $$S(I_{CO}) = \frac{\beta + 1}{1 + \beta \left( \dfrac{R_C}{R_B + R_C} \right)}$$

4. **Summary of $S(V_{BE})$ and $S(\beta)$ for Voltage-Divider Bias:**
   Differentiating $I_C = \frac{\beta (V_{\text{Th}} - V_{BE}) + (\beta + 1)(R_{\text{Th}} + R_E)I_{CO}}{R_{\text{Th}} + (\beta + 1)R_E}$ directly yields:
   $$S(V_{BE}) = \frac{-\beta}{R_{\text{Th}} + (\beta + 1)R_E} \approx -\frac{1}{R_E + R_{\text{Th}}/\beta}$$
   $$S(\beta) = \frac{I_{CQ} (R_{\text{Th}} + R_E)}{\beta \left[ R_{\text{Th}} + (\beta + 1)R_E \right]} \approx \frac{I_{CQ}}{\beta} \left( \frac{R_{\text{Th}} + R_E}{R_{\text{Th}} + \beta R_E} \right)$$

---

## 11.10 Thermal Runaway Concept and Thermal Resistance

**Thermal runaway** is a destructive self-reinforcing positive feedback loop in which an increase in BJT junction temperature $T_J$ causes an increase in collector power dissipation $P_D$, which further elevates $T_J$ until the semiconductor junction melts and fails.

```mermaid
flowchart LR
    A["Junction Temperature $$T_J$$ Increases"] --> B["$$I_{CO}$$ Doubles Every $$10^\circ\text{C}$$
and $$V_{BE}$$ Drops by $$-2\text{ mV}/^\circ\text{C}$$"]
    B --> C["Collector Current $$I_C$$ Increases"]
    C --> D["Collector Power Dissipation
$$P_D = V_{CE} I_C$$ Increases"]
    D --> E["Further Heat Generation Raises $$T_J$$"]
    E --> A
```

### Thermal Resistance ($\theta_{JA}$)
In steady state, the temperature rise of the transistor junction above the ambient air temperature $T_A$ is proportional to the average collector power dissipation $P_D = V_{CEQ} I_{CQ}$:

$$T_J - T_A = \theta_{JA} P_D \implies \frac{dT_J}{dP_D} = \theta_{JA}$$

where $\theta_{JA}$ is the **junction-to-ambient thermal resistance** (in $^\circ\text{C/W}$), equal to the sum of internal junction-to-case ($\theta_{JC}$), case-to-sink ($\theta_{CS}$), and sink-to-ambient ($\theta_{SA}$) thermal resistances:

$$\theta_{JA} = \theta_{JC} + \theta_{CS} + \theta_{SA}$$

---


![Figure 11.9](./assets/Figure-11.9.png)
> *Figure 11.9: Thermal runaway positive-feedback loop linking power dissipation $P_D$, junction temperature $T_J$, reverse saturation current $I_{CBO}$, and collector current $I_C$.*

## 11.11 Condition to Prevent Thermal Runaway

Thermal runaway is prevented if and only if the rate at which heat can be removed from the junction to the ambient environment exceeds the rate at which electrical power dissipation generates heat with rising junction temperature:

$$\frac{dP_D}{dT_J} < \frac{1}{\theta_{JA}}$$

### Derivation of the Biasing Condition ($V_{CEQ} < \frac{1}{2} V_{CC}$)
For a BJT biased with total DC series resistance $R_{\text{dc}} = R_C + R_E$, the quiescent power dissipation is:

$$P_D = V_{CEQ} I_{CQ} = (V_{CC} - I_{CQ} R_{\text{dc}}) I_{CQ} = V_{CC} I_{CQ} - I_{CQ}^2 R_{\text{dc}}$$

Differentiating $P_D$ with respect to $T_J$ using the chain rule:

$$\frac{dP_D}{dT_J} = \frac{dP_D}{dI_{CQ}} \cdot \frac{dI_{CQ}}{dT_J} = (V_{CC} - 2 I_{CQ} R_{\text{dc}}) \frac{dI_{CQ}}{dT_J}$$

Since $I_{CQ}$ always increases with temperature ($\frac{dI_{CQ}}{dT_J} > 0$) and $\theta_{JA} > 0$:
- If $V_{CC} - 2 I_{CQ} R_{\text{dc}} \le 0$, then $\frac{dP_D}{dT_J} \le 0 < \frac{1}{\theta_{JA}}$ is **unconditionally satisfied** regardless of $\theta_{JA}$!
- Noting that $I_{CQ} R_{\text{dc}} = V_{CC} - V_{CEQ}$, the condition $V_{CC} - 2(V_{CC} - V_{CEQ}) \le 0$ simplifies directly to:

$$V_{CEQ} \le \frac{V_{CC}}{2}$$

> [!important] Key Fact
> Biasing a BJT at or below the midpoint of the DC load line ($V_{CEQ} \le \frac{1}{2}V_{CC}$) guarantees unconditional protection against thermal runaway, because any temperature-induced rise in $I_{CQ}$ reduces $V_{CEQ}$ rapidly enough that net power dissipation $P_D = V_{CEQ} I_{CQ}$ actually decreases!

---

## 11.12 Diode, Thermistor, and Sensistor Bias Compensation Networks

When extreme temperature variations occur (e.g., $-55^\circ\text{C}$ to $+125^\circ\text{C}$), resistive stabilization alone is augmented with **nonlinear temperature-compensating elements** that track and cancel the temperature drift of $V_{BE}$ and $I_{CO}$:

![Figure 11.5](./assets/Figure-11.5.png)
> *Figure 11.5: Temperature compensation techniques for BJT bias stability: (a) forward-biased diode compensation canceling $V_{BE}(T)$ drift, (b) reverse-biased diode compensation canceling $I_{CO}(T)$ leakage drift, and (c) NTC thermistor compensation in the lower voltage-divider leg.*

1. **Diode Compensation for $V_{BE}$ Drift:**
   A forward-biased Silicon diode $D$ (matched to the transistor material) is connected in series with the lower voltage-divider resistor $R_2$ (or emitter leg). Because both the diode voltage $V_D$ and the transistor $V_{BE}$ decrease at the exact same rate ($\approx -2\text{ mV}/^\circ\text{C}$), their thermal drifts cancel out in KVL:
   $$I_E = \frac{V_{\text{Th}} + V_D(T) - V_{BE}(T)}{R_{\text{Th}}/(\beta + 1) + R_E} \approx \text{constant}$$
2. **Diode Compensation for $I_{CO}$ Drift:**
   A reverse-biased Silicon diode $D$ (matched in saturation current to the CB junction) is connected from the base to ground. As temperature rises, the diode conducts reverse leakage $I_S(T) \approx I_{CO}(T)$, diverting the excess temperature-induced base leakage current away from the BJT base.
3. **Thermistor (NTC) Compensation:**
   A **Negative Temperature Coefficient (NTC) thermistor** $R_T$ (whose resistance decreases exponentially with temperature) is placed in parallel with $R_2$ (or in series with $R_E$). As temperature rises, $R_T$ decreases, pulling down the base voltage $V_B$ to counteract the drop in $V_{BE}$ and rise in $I_{CO}$.
4. **Sensistor (PTC) Compensation:**
   A **sensistor** (a heavily doped Silicon resistor with a **Positive Temperature Coefficient (PTC)** of $\approx +0.7\%/^\circ\text{C}$) is placed in the upper divider leg $R_1$ or in parallel with $R_E$. As temperature rises, the sensistor resistance increases, lowering $V_B$ (or increasing emitter degeneration) to stabilize $I_{CQ}$.

---

## 11.13 Comparison of BJT Bias Topologies

| Bias Topology | Stability Factor $S(I_{CO})$ | Sensitivity to $\beta$ | Component Count | Typical Application |
| :--- | :---: | :---: | :---: | :--- |
| **Fixed-Bias (Base Bias)** | $\beta + 1$ (Worst) | Very High ($I_C \propto \beta$) | $2$ resistors | Digital switching circuits only |
| **Emitter-Stabilized Bias** | $\dfrac{\beta + 1}{1 + \frac{\beta R_E}{R_B + R_E}}$ (Moderate) | Moderate | $3$ resistors | Simple low-cost discrete stages |
| **Voltage-Divider (Self-Bias)** | $\dfrac{\beta + 1}{1 + \frac{\beta R_E}{R_{\text{Th}} + R_E}} \to 1$ (Best) | Very Low (for $\beta R_E \ge 10 R_2$) | $4$ resistors | Standard discrete linear amplifiers |
| **Collector-to-Base Feedback** | $\dfrac{\beta + 1}{1 + \frac{\beta R_C}{R_B + R_C}}$ (Good) | Low-to-Moderate | $2$ resistors | Simple self-stabilizing stages; never saturates |
| **Collector-Emitter Feedback** | $\dfrac{\beta + 1}{1 + \frac{\beta (R_C + R_E)}{R_B + R_C + R_E}}$ (Very Good) | Low | $3$ resistors | High-stability compact discrete amplifiers |

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[10-MOSFET-and-JFET-Device-Operation-and-Models|← Previous]] | [[12-MOSFET-and-JFET-DC-Biasing|Next →]] | [[CHEATSHEET|Cheat Sheet]]
