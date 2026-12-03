---
subject: "Analog Electronics"
topic: 20
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[19-Differential-Amplifiers|← Previous]] | [[21-Sinusoidal-Oscillators|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 20. IC Biasing, Current Mirrors, and Active Loads

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((IC Biasing and Active Loads))
    IC Design Philosophy
      Transistors vs Passive Resistors
    BJT Current Mirrors
      Basic Two-Transistor BJT Mirror
      Widlar Low-Current Source
      Wilson Current Mirror
      BJT Cascode Current Mirror
    MOSFET Current Mirrors
      "Basic MOSFET Mirror and $$W/L$$ Scaling"
      MOSFET Cascode and Wilson Mirrors
    Active Loads and Steering
      Enhancement Depletion Current-Source Loads
      Active-Load Voltage Gain
      Current-Steering Networks
```

## 20.1 IC Design Constraints: Preference for Transistors over Resistors and Capacitors

Discrete analog amplifiers rely heavily on large resistors ($10\text{ k}\Omega$ to $1\text{ M}\Omega$) and large microfarad coupling/bypass capacitors ($1\text{ }\mu\text{F}$ to $100\text{ }\mu\text{F}$). In monolithic silicon integrated circuits (ICs), however, the economics and physics of fabrication are completely inverted:

1. **Silicon Die Area Cost:** A single minimum-size MOSFET or BJT occupies only a few square micrometers ($\mu\text{m}^2$) of silicon area, whereas a diffused or polysilicon resistor of $50\text{ k}\Omega$ requires hundreds of times more die area, and an integrated MOS capacitor above a few tens of picofarads ($\text{pF}$) is prohibitively large.
2. **Poor Absolute Tolerance vs. Superior Matching:** Integrated resistors and capacitors suffer from wide absolute process tolerances ($\pm 15\%$ to $\pm 30\%$) across wafer runs, whereas two adjacent transistors fabricated side-by-side on the same die match in geometry ($W/L$ or emitter area $A_E$), threshold voltage ($V_{tn}$ or $V_{BE}$), and temperature to within **$0.1\%$ to $1\%$**.
3. **Design Paradigm:** Consequently, analog IC designers eliminate coupling/bypass capacitors via **direct-coupled differential stages**, replace high-value bias resistors with **current mirrors**, and replace collector/drain load resistors ($R_C, R_D$) with **active transistor loads** that achieve high small-signal incremental resistance ($r_o \sim 100\text{ k}\Omega\text{–M}\Omega$) at a small DC voltage drop.

---

## 20.2 Basic BJT Current Mirror: Operation, Current Transfer Ratio, Base-Current Error

A **current mirror** takes a single master reference current $I_{\text{REF}}$ (generated once on the chip by a precision resistor or bandgap reference) and replicates ("mirrors") it into one or more output branches as constant DC bias currents $I_O$, independent of load voltage variations.

![Figure 20.1](./assets/Figure-20.1.png)
> *Figure 20.1: (a) Basic two-transistor BJT current mirror with diode-connected input transistor $Q_1$ and output transistor $Q_2$, and (b) Widlar current source incorporating emitter degeneration resistor $R_E$ in $Q_2$ to generate microampere output currents without large resistors.*

### Operating Principle and Exact Current Transfer Ratio

In the **basic BJT current mirror** (Figure 20.1a), two matched NPN transistors $Q_1$ and $Q_2$ share a common base-emitter voltage ($V_{BE1} = V_{BE2} = V_{BE}$). Transistor $Q_1$ is **diode-connected** (its collector and base are shorted together, forcing $V_{CB1} = 0$, which keeps $Q_1$ strictly in the forward-active region).

1. **Equal Collector Currents (Neglecting Early Effect):** Because $Q_1$ and $Q_2$ are matched ($I_{S1} = I_{S2} = I_S$) and share identical $V_{BE}$:
   $$I_{C1} = I_{C2} = I_C = I_S e^{V_{BE}/V_T}$$
2. **Base-Current Error Derivation:** Applying KCL at the collector node of $Q_1$, the reference current $I_{\text{REF}}$ must supply $I_{C1}$ *plus* both base currents $I_{B1}$ and $I_{B2}$ (where $I_{B1} = I_{B2} = \frac{I_C}{\beta}$):
   $$I_{\text{REF}} = I_{C1} + I_{B1} + I_{B2} = I_C + \frac{I_C}{\beta} + \frac{I_C}{\beta} = I_C \left( 1 + \frac{2}{\beta} \right)$$
3. **Current Transfer Ratio ($I_O / I_{\text{REF}}$):** Since $I_O = I_{C2} = I_C$, solving for $I_O$ gives:
   $$\frac{I_O}{I_{\text{REF}}} = \frac{1}{1 + \frac{2}{\beta}} = \frac{\beta}{\beta + 2}$$
   - For high-$\beta$ NPN transistors ($\beta \ge 100$), $\frac{I_O}{I_{\text{REF}}} \approx 1 - \frac{2}{\beta}$ (within $2\%$ of unity).
   - For lateral PNP transistors in bipolar ICs where $\beta_p \approx 10\text{–}20$, the base-current error $\frac{2}{\beta}$ becomes severe ($10\%\text{–}20\%$).
4. **Effect of Finite Early Voltage ($V_A$) and Output Resistance:**
   Including the Early effect ($1 + V_{CE}/V_A$) modifies the transfer ratio to:
   $$\frac{I_O}{I_{\text{REF}}} = \frac{1 + \frac{V_{CE2}}{V_A}}{1 + \frac{V_{BE}}{V_A}} \left( \frac{1}{1 + \frac{2}{\beta}} \right)$$
   Looking into the collector of $Q_2$, the small-signal output resistance of the basic BJT mirror is simply:
   $$R_{\text{out}} = r_{o2} = \frac{V_A}{I_O}$$
   and the minimum output voltage required to keep $Q_2$ out of saturation (**compliance voltage**) is $V_{O,\min} = V_{CE2,\text{sat}} \approx 0.2\text{ V}\text{–}0.3\text{ V}$.

---

## 20.3 Widlar Current Source for Low Reference Currents

Generating a very small bias current (e.g., $I_O = 5\text{ }\mu\text{A}$) using a basic current mirror from a $15\text{ V}$ supply would require a massive reference resistor $R_{\text{REF}} \approx \frac{15\text{ V}}{5\text{ }\mu\text{A}} = 3\text{ M}\Omega$, consuming excessive silicon die area. The **Widlar current source** (Figure 20.1b) solves this by inserting a small **emitter degeneration resistor** $R_E$ in series with $Q_2$'s emitter while keeping $Q_1$'s emitter grounded.

### Derivation of the Widlar Design Equation

1. **Base-Emitter Loop KVL:**
   $$V_{BE1} = V_{BE2} + I_{E2} R_E \approx V_{BE2} + I_O R_E \implies V_{BE1} - V_{BE2} = I_O R_E$$
2. **Logarithmic Diode Difference:** Using $V_{BE1} = V_T \ln\left(\frac{I_{C1}}{I_S}\right)$ and $V_{BE2} = V_T \ln\left(\frac{I_O}{I_S}\right)$ (with $I_{C1} \approx I_{\text{REF}}$ for large $\beta$):
   $$V_T \ln\left( \frac{I_{\text{REF}}}{I_O} \right) = I_O R_E$$
   This transcendental equation allows a moderately sized resistor $R_E$ (a few $\text{k}\Omega$) to step down a milliampere reference current $I_{\text{REF}}$ into a microampere output current $I_O$!
3. **Boosted Output Resistance:** Because $R_E$ provides local emitter degeneration to $Q_2$, the small-signal output resistance of the Widlar current source increases significantly above $r_{o2}$ (from Section 13.3):
   $$R_{\text{out}} \approx r_{o2} \left( 1 + g_{m2} (R_E \parallel r_{\pi 2}) \right)$$

---


![Figure 20.6](./assets/Figure-20.6.png)
> *Figure 20.6: Widlar current source using emitter degeneration resistor $R_E$ on $Q_2$ to generate stable microampere reference currents.*

## 20.4 Wilson Current Mirror: High Output Resistance and Reduced Base-Current Error

The **Wilson current mirror** adds a third transistor $Q_3$ in a negative-feedback loop to simultaneously eliminate the $\frac{2}{\beta}$ base-current error and multiply the output resistance by $\frac{\beta}{2}$.

![Figure 20.2](./assets/Figure-20.2.png)
> *Figure 20.2: High-precision BJT current mirrors: (a) three-transistor Wilson current mirror utilizing negative feedback via $Q_3$ to reduce base-current error to $\mathcal{O}(2/\beta^2)$ and boost $R_{\text{out}}$ to $\frac{\beta r_{o3}}{2}$, and (b) four-transistor BJT cascode current mirror.*

### 1. Base-Current Error Cancellation ($\mathcal{O}(2/\beta^2)$)

In the Wilson mirror (Figure 20.2a), $Q_1$ and $Q_2$ share the same base voltage ($I_{C1} = I_{C2} = I_C$), $Q_2$ is diode-connected, and $Q_3$'s base is driven by $I_{\text{REF}}$ while its emitter supplies $I_{C2} + I_{B1} + I_{B2}$:

1. Emitter current of $Q_3$:
   $$I_{E3} = I_{C2} + I_{B1} + I_{B2} = I_C \left( 1 + \frac{2}{\beta} \right)$$
2. Base current of $Q_3$:
   $$I_{B3} = \frac{I_{E3}}{\beta + 1} = \frac{I_C (1 + 2/\beta)}{\beta + 1}$$
3. Collector current of $Q_3$ (output current $I_O = I_{C3} = \frac{\beta}{\beta + 1} I_{E3}$):
   $$I_O = \frac{\beta}{\beta + 1} I_C \left( 1 + \frac{2}{\beta} \right) = I_C \left( \frac{\beta + 2}{\beta + 1} \right)$$
4. Reference current $I_{\text{REF}} = I_{C1} + I_{B3}$:
   $$I_{\text{REF}} = I_C + \frac{I_C (\beta + 2)}{\beta (\beta + 1)} = I_C \left[ \frac{\beta^2 + 2\beta + 2}{\beta(\beta + 1)} \right]$$
5. Dividing $I_O$ by $I_{\text{REF}}$ yields:
   $$\frac{I_O}{I_{\text{REF}}} = \frac{\beta(\beta + 2)}{\beta^2 + 2\beta + 2} = \frac{1}{1 + \frac{2}{\beta(\beta + 2)}} \approx 1 - \frac{2}{\beta^2}$$
   **Key Fact:** For $\beta = 100$, the current error drops from $2\%$ (basic mirror) to $0.02\%$!

### 2. High Small-Signal Output Resistance ($R_{\text{out}}$)

Because $Q_1$ and $Q_2$ sense changes in $I_{E3}$ and feed back negatively to the base of $Q_3$, the output resistance looking into the collector of $Q_3$ is boosted to:

$$R_{\text{out}} \approx \frac{\beta r_{o3}}{2}$$

The trade-off is a higher minimum output compliance voltage: $V_{O,\min} = V_{BE2} + V_{CE3,\text{sat}} \approx 0.7\text{ V} + 0.2\text{ V} = 0.9\text{ V}$.

---

## 20.5 Cascode Current Mirror

The **BJT cascode current mirror** (Figure 20.2b) stacks two basic current mirrors ($Q_1\text{–}Q_2$ on the bottom, $Q_3\text{–}Q_4$ on top):

- **How It Works:** Diode-connected $Q_3$ holds the base of $Q_4$ at $2 V_{BE}$, which pins the collector of $Q_2$ at $V_{C2} = 2 V_{BE} - V_{BE4} = V_{BE} = V_{C1}$. Because $Q_1$ and $Q_2$ now operate at **identical collector-emitter voltages** ($V_{CE1} = V_{CE2} = V_{BE}$), Early-effect current mismatch is completely eliminated!
- **Output Resistance:** Looking into the collector of $Q_4$, $Q_2$ presents an emitter degeneration resistance $r_{o2} \gg r_{\pi 4}$, boosting $R_{\text{out}}$ to the fundamental BJT limit:
  $$R_{\text{out}} \approx \beta r_{o4}$$
- **Compliance Voltage:** $V_{O,\min} = V_{BE} + V_{CE4,\text{sat}} \approx 0.9\text{ V}$ (or $2 V_{CE,\text{sat}} \approx 0.4\text{ V}$ in a low-voltage wide-swing cascode).

---


![Figure 20.7](./assets/Figure-20.7.png)
> *Figure 20.7: BJT cascode current mirror stacking four transistors to achieve ultra-high output resistance $r_{out} \\approx \\beta r_o / 2$.*

## 20.6 Basic MOSFET Current Mirror and Transfer Ratio $W/L$ Scaling

In CMOS analog ICs, the **basic MOSFET current mirror** (Figure 20.3a) uses two matched enhancement NMOS transistors ($M_1, M_2$) sharing a common gate-to-source voltage $V_{GS1} = V_{GS2} = V_{GS}$. Transistor $M_1$ is diode-connected (gate shorted to drain, forcing $V_{DS1} = V_{GS1} > V_{GS1} - V_{tn}$), guaranteeing that $M_1$ always operates in **saturation**.

![Figure 20.3](./assets/Figure-20.3.png)
> *Figure 20.3: CMOS current mirror topologies: (a) basic NMOS current mirror with $(W/L)$ geometric scaling, (b) NMOS cascode current mirror providing $R_{\text{out}} \approx g_{m4} r_{o4} r_{o2}$, and (c) NMOS Wilson current mirror.*

### Exact Current Transfer Ratio and $W/L$ Geometric Scaling

Assuming $M_2$ is kept in saturation ($V_{\text{out}} = V_{DS2} \ge V_{GS} - V_{tn} = V_{OV}$):

1. Because MOSFET gates draw **zero DC current** ($I_{G1} = I_{G2} = 0$), there is **no base-current error** ($I_{D1} = I_{\text{REF}}$ exactly):
   $$I_{\text{REF}} = \frac{1}{2} \mu_n C_{\text{ox}} \left(\frac{W}{L}\right)_1 (V_{GS} - V_{tn})^2 (1 + \lambda V_{DS1})$$
   $$I_O = I_{D2} = \frac{1}{2} \mu_n C_{\text{ox}} \left(\frac{W}{L}\right)_2 (V_{GS} - V_{tn})^2 (1 + \lambda V_{DS2})$$
2. Taking the ratio $I_O / I_{\text{REF}}$ gives the **MOSFET current transfer ratio**:
   $$\frac{I_O}{I_{\text{REF}}} = \frac{(W/L)_2}{(W/L)_1} \left( \frac{1 + \lambda V_{DS2}}{1 + \lambda V_{DS1}} \right) \approx \frac{(W/L)_2}{(W/L)_1}$$
   **Key Design Feature:** By lithographically scaling the channel width-to-length ratios $(W/L)_2$ and $(W/L)_1$ (typically using identical channel length $L_1 = L_2$ to match $\lambda$ and lithographic edge effects, and connecting $M$ unit-sized transistors in parallel for $M_2$), a single reference current $I_{\text{REF}}$ can generate arbitrary scaled current multiples $I_O = M \cdot I_{\text{REF}}$ or fractional currents $I_O = \frac{1}{M} I_{\text{REF}}$.
3. **Output Resistance and Compliance Voltage:**
   $$R_{\text{out}} = r_{o2} = \frac{1}{\lambda I_O}, \qquad V_{O,\min} = V_{DS2,\text{sat}} = V_{GS} - V_{tn} = V_{OV}$$

---

## 20.7 MOSFET Cascode and Wilson Current Mirrors

Because short-channel MOSFETs have relatively low intrinsic output resistance $r_o = \frac{1}{\lambda I_O}$, CMOS analog ICs rely on **cascode** and **Wilson** mirror topologies to suppress channel-length modulation and achieve ultra-high $R_{\text{out}}$.

### 1. MOSFET Cascode Current Mirror (Figure 20.3b)

* **Operation:** Diode-connected $M_3$ biases the gate of cascode transistor $M_4$ so that $V_{DS2} = V_{DS1}$ when $(W/L)$ ratios are matched, eliminating channel-length modulation error ($I_O / I_{\text{REF}} = (W/L)_2 / (W/L)_1$ accurately).
* **Output Resistance:** Using the source-degenerated drain resistance formula (Section 14.2) with source resistance $R_S = r_{o2}$ (and including body effect $g_{mb4}$):
  $$R_{\text{out}} = r_{o4} + r_{o2} + (g_{m4} + g_{mb4}) r_{o4} r_{o2} \approx (g_{m4} + g_{mb4}) r_{o4} r_{o2} \approx g_{m4} r_{o4} r_{o2}$$
  This multiplies the output resistance by the intrinsic transistor gain $g_m r_o$ ($\sim 50\text{–}100\times$).
* **Compliance Voltage:** For the standard diode-connected cascode bias, $V_{O,\min} = V_{tn} + 2 V_{OV}$; using a **wide-swing cascode** bias ($V_{G4} = V_{tn} + 2 V_{OV}$), the minimum output compliance voltage drops to $V_{O,\min} = 2 V_{OV}$.

### 2. MOSFET Wilson Current Mirror (Figure 20.3c)

* Uses negative feedback through diode-connected $M_2$ and bottom mirror pair $M_1, M_2$ to regulate the gate of output device $M_3$, achieving a comparably high output resistance $R_{\text{out}} \approx g_{m3} r_{o3} r_{o1}$.

---


![Figure 20.8](./assets/Figure-20.8.png)
> *Figure 20.8: MOSFET cascode current mirror and MOSFET Wilson current mirror circuits for high-compliance IC biasing.*

## 20.8 Active Loads in IC Amplifiers: Enhancement Load, Depletion Load, and Current-Source Load

In monolithic IC amplifiers, passive drain/collector resistors ($R_D, R_C$) are replaced by **active transistor loads** that occupy minimal silicon area while presenting a high small-signal incremental resistance $R_L$ for large voltage gain.

![Figure 20.4](./assets/Figure-20.4.png)
> *Figure 20.4: NMOS Common-Source amplifiers with integrated active loads: (a) diode-connected enhancement NMOS load, (b) depletion-mode NMOS load ($V_{GS2} = 0$), and (c) complementary PMOS current-source load ($M_2$) achieving maximum intrinsic gain $A_v = -g_{m1}(r_{o1} \parallel r_{o2})$.*

### 1. Diode-Connected Enhancement Load (Figure 20.4a)

* An enhancement NMOS $M_2$ with gate tied to drain ($V_{GS2} = V_{DS2}$) acts as the load for CS driver $M_1$.
* **Small-Signal Resistance:** Looking into the source of diode-connected $M_2$ (with body effect $g_{mb2}$ and $r_{o2}$) presents a relatively **low** incremental resistance:
  $$R_{\text{load}} = \frac{1}{g_{m2} + g_{mb2} + 1/r_{o2}} \approx \frac{1}{g_{m2} + g_{mb2}}$$
* **Voltage Gain (Modest, Ratio-Controlled):**
  $$A_v = -g_{m1} R_{\text{load}} \approx -\frac{g_{m1}}{g_{m2} + g_{mb2}} = -\frac{1}{1 + \chi} \sqrt{\frac{(W/L)_1}{(W/L)_2}}$$
  Because gain depends on the square root of geometry ratios, achieving $A_v = -10$ requires $(W/L)_1 = 100\,(W/L)_2$, and output swing is limited below $V_{DD} - V_{tn}$.

### 2. Depletion-Mode Load (Figure 20.4b — Classic NMOS Logic/Analog)

* A depletion NMOS $M_2$ ($V_{tn2} < 0$) has its gate shorted to its source ($V_{GS2} = 0\text{ V}$), operating as a two-terminal constant-current load $I_{DSS2}$ with small-signal resistance $R_{\text{load}} = r_{o2} \parallel \frac{1}{g_{mb2}}$, achieving higher gain ($A_v \approx -\frac{g_{m1}}{g_{mb2}} \approx -10 \text{ to } -30$) and full rail-to-rail swing up to $V_{DD}$.

### 3. Complementary Current-Source Load (Figure 20.4c — Standard CMOS Analog IC)

* In CMOS technology, a **PMOS current-mirror transistor** $M_2$ biased by a fixed DC gate voltage $V_{\text{BIAS}}$ serves as a constant-current active load for NMOS driver $M_1$ (analogous to a PNP active load for an NPN CE stage).
* **Small-Signal Resistance:** Presents its full drain-source output resistance $R_{\text{load}} = r_{o2}$ while allowing the output voltage to swing nearly to $V_{DD} - \vert{}V_{OV2}\vert{}$.

---

## 20.9 Voltage Gain of CS/CE Amplifiers with Active Load: $A_v = -g_m (r_{o1} \parallel r_{o2})$

Consider a Common-Source NMOS amplifier $M_1$ loaded by a PMOS current-source load $M_2$ (or a Common-Emitter NPN stage $Q_1$ loaded by a PNP current-source load $Q_2$), as shown in Figure 20.4c.

### Small-Signal Gain Derivation

1. **AC Equivalent Circuit:** Since $M_2$'s gate is tied to a constant DC bias $V_{\text{BIAS}}$ (AC ground) and its source is tied to $+V_{DD}$ (AC ground), $v_{sg2} = 0$, so $M_2$'s dependent current source $g_{m2} v_{sg2} = 0$ (open circuit). Thus, $M_2$ reduces purely to its small-signal output resistance $r_{o2}$ connected from the output node to AC ground.
2. **Total Output Resistance ($R_{\text{out}}$):** Looking into the shared drain/collector output node, $r_{o1}$ (of the amplifying transistor) and $r_{o2}$ (of the active load) appear directly in parallel:
   $$R_{\text{out}} = r_{o1} \parallel r_{o2} = \frac{r_{o1} r_{o2}}{r_{o1} + r_{o2}}$$
3. **Midband Voltage Gain ($A_v$):**
   $$A_v = \frac{v_{\text{out}}}{v_{\text{in}}} = -g_{m1} (r_{o1} \parallel r_{o2})$$
   - **For CMOS ($M_1$ NMOS, $M_2$ PMOS, with $r_{o1} = \frac{1}{\lambda_n I_{DQ}}$ and $r_{o2} = \frac{1}{\lambda_p I_{DQ}}$):**
     $$A_v = -\frac{2}{V_{OV1} (\lambda_n + \lambda_p)}$$
     Typically $\vert{}A_v\vert{} \approx 30 \text{ to } 100$ ($30\text{–}40\text{ dB}$) in a single CMOS stage.
   - **For BJT ($Q_1$ NPN, $Q_2$ PNP, with $r_{o1} = \frac{V_{An}}{I_{CQ}}$ and $r_{o2} = \frac{V_{Ap}}{I_{CQ}}$):**
     $$A_v = -\frac{1}{V_T \left( \frac{1}{V_{An}} + \frac{1}{V_{Ap}} \right)} = -\frac{V_{An} \parallel V_{Ap}}{V_T}$$
     Typically $\vert{}A_v\vert{} \approx 1000 \text{ to } 3000$ ($60\text{–}70\text{ dB}$) in a single BJT active-loaded stage!
4. **Cascoded Active-Load Gain:** Replacing both $M_1$ and $M_2$ with cascode pairs increases $R_{\text{out}}$ to $(g_{m1} r_{o1}^2) \parallel (g_{m2} r_{o2}^2)$, boosting single-stage CMOS voltage gain to $A_v \sim (g_m r_o)^2 \approx 2000\text{–}10,000$ ($66\text{–}80\text{ dB}$).

---


![Figure 20.9](./assets/Figure-20.9.png)
> *Figure 20.9: Common-source / common-emitter IC amplifier using a $p$-type current-mirror active load to achieve high single-stage gain $A_v = -g_m(r_{o1} \\parallel r_{o2})$.*

## 20.10 Constant-Current Source Steering Networks in Analog ICs

A complete analog IC (such as an operational amplifier) contains dozens of differential pairs, active loads, level shifters, and output stages that all require tailored DC bias currents. A **current-steering network** distributes a single master reference current $I_{\text{REF}}$ across the entire chip using multiple matched mirror branches.

![Figure 20.5](./assets/Figure-20.5.png)
> *Figure 20.5: Multi-output CMOS current-steering network generating scaled sink currents ($I_1, I_2$) via NMOS mirrors ($M_1\text{–}M_3$) and scaled source currents ($I_3, I_4$) via a PMOS mirror ($M_4, M_5$) from a single master reference current $I_{\text{REF}}$.*

### Architecture and Operation

1. **Master Reference Branch ($M_1$):** Receives $I_{\text{REF}}$ (either from a supply-independent $V_{BE}/V_T$ bandgap/PTAT reference core or an external precision resistor) and establishes the master NMOS gate bias bus $V_{\text{BIAS},N}$.
2. **Multiple Current Sinks ($M_2, M_3, \dots$):** Any NMOS transistor whose source is tied to $V_{SS}$ (ground) and whose gate is connected to $V_{\text{BIAS},N}$ acts as a **current sink**, drawing a scaled tail or bias current:
   $$I_k = \frac{(W/L)_k}{(W/L)_1} I_{\text{REF}}$$
3. **Current Sources via Complementary Mirror ($M_4, M_5, \dots$):** One NMOS sink branch ($M_3$) feeds a diode-connected PMOS transistor ($M_4$) tied to $+V_{DD}$, establishing the master PMOS gate bias bus $V_{\text{BIAS},P}$. Any PMOS transistor ($M_5, \dots$) tied to $+V_{DD}$ and driven by $V_{\text{BIAS},P}$ acts as a **current source**, delivering scaled active-load or bias currents:
   $$I_j = \frac{(W/L)_j}{(W/L)_4} I_3$$

### Summary Comparison of Current Mirror Topologies

| Mirror Topology | Current Transfer Accuracy | Output Resistance ($R_{\text{out}}$) | Min Output Compliance ($V_{O,\min}$) | Best IC Application |
| :--- | :--- | :--- | :--- | :--- |
| **Basic BJT Mirror** | $\frac{1}{1 + 2/\beta}$ (moderate error) | $r_o$ | $V_{CE,\text{sat}}$ ($\approx 0.2\text{ V}$) | Simple low-voltage bias branches |
| **Widlar BJT Source** | Controlled by $I_O R_E = V_T \ln(I_{\text{REF}}/I_O)$ | $\approx r_o(1 + g_m R_E)$ | $V_{CE,\text{sat}} + I_O R_E$ | Microampere ($\mu\text{A}$) low-current sinks |
| **Wilson BJT Mirror** | $\frac{1}{1 + 2/\beta^2}$ (high accuracy) | $\approx \frac{\beta r_o}{2}$ | $V_{BE} + V_{CE,\text{sat}}$ ($\approx 0.9\text{ V}$) | Precision high-$R_{\text{out}}$ BJT mirrors |
| **Basic MOSFET Mirror** | $\frac{(W/L)_2}{(W/L)_1}$ (zero gate current) | $r_o$ | $V_{OV}$ ($\approx 0.15\text{–}0.3\text{ V}$) | General CMOS current steering |
| **Cascode MOSFET Mirror** | $\frac{(W/L)_2}{(W/L)_1}$ (Early-error free) | $\approx g_m r_o^2$ | $2 V_{OV}$ (wide-swing) | High-gain CMOS active loads & op-amps |

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[19-Differential-Amplifiers|← Previous]] | [[21-Sinusoidal-Oscillators|Next →]] | [[CHEATSHEET|Cheat Sheet]]
