---
subject: "Analog Electronics"
topic: 14
status: complete
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[13-BJT-Single-Stage-Amplifiers|← Previous]] | [[15-Multistage-Amplifiers-and-Coupling-Schemes|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 14. MOSFET Single-Stage Amplifiers

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((MOSFET Single-Stage Amplifiers))
    Amplifier Topologies
      Common Source CS Resistive Load
      Common Source CS Source Degeneration
      Common Drain CD Source Follower
      Common Gate CG Amplifier
    Small-Signal Derivations
      Input and Output Resistance
      "Voltage Gain $$A_v$$"
      "Effect of Channel-Length Modulation $$r_o$$"
    Comparative Synthesis
      CS vs CD vs CG Table
      BJT vs MOSFET Amplifier Comparison
```

## 14.1 Common Source (CS) Amplifier with Resistive Load

A **MOSFET single-stage amplifier** biases an enhancement-mode (or depletion-mode) MOSFET at a quiescent point $Q(I_{DQ}, V_{GSQ}, V_{DSQ})$ strictly inside the **saturation region** ($V_{GSQ} > V_{tn}$, $V_{DSQ} \ge V_{GSQ} - V_{tn}$) and applies a small time-varying AC input signal ($\vert{}v_{gs}\vert{} \ll 2 V_{OV}$) to one terminal while taking the amplified AC output from another.

In the **Common Source (CS) amplifier with resistive load**, the AC input signal is applied to the **gate**, the amplified AC output is taken from the **drain**, and the **source** is connected directly to **AC ground** (either tied directly to ground in a dual-supply circuit or bypassed to ground via a large source bypass capacitor $C_S$ across $R_S$).

![Figure 14.1](./assets/Figure-14.1.png)
> *Figure 14.1: Common-Source (CS) amplifier with bypassed source resistor $R_S$: (a) voltage-divider biased schematic with coupling capacitors $C_{C1}, C_{C2}$ and source bypass capacitor $C_S$, and (b) midband small-signal hybrid-$\pi$ equivalent circuit showing open-circuit gate input ($R_G = R_1 \parallel R_2$), dependent source $g_m v_{gs}$, output resistance $r_o$, and total AC drain load $R'_L = R_D \parallel R_L$.*

### Midband Small-Signal Analysis

Let $R_G = R_1 \parallel R_2$ denote the equivalent parallel gate-biasing resistance, and let $R'_L = R_D \parallel R_L$ denote the total external AC resistance connected from drain to AC ground.

1. **Input Resistance ($R_{\text{in}}$):**
   Because the insulating gate oxide blocks all low-frequency AC gate current ($i_g = 0$), the input resistance looking directly into the gate terminal is infinite ($R_{ig} = \infty$). Therefore, the amplifier's total input resistance is determined solely by the external bias network:
   $$R_{\text{in}} = R_G = R_1 \parallel R_2$$
   *(In integrated-circuit CS stages where the gate is driven directly from a preceding stage without discrete bias resistors, $R_{\text{in}} \to \infty$.)*

2. **Output Resistance ($R_{\text{out}}$):**
   Deactivating the independent signal source ($v_s = 0$) sets $v_g = 0$ and $v_s = 0$, so $v_{gs} = 0$ and the dependent current source $g_m v_{gs} = 0$ (open circuit). Looking back into the drain terminal (before $R_L$):
   $$R_{\text{out}} = R_D \parallel r_o \approx R_D \quad (\text{when } r_o \gg R_D)$$

3. **Voltage Gain ($A_v = \frac{v_{\text{out}}}{v_{\text{in}}}$):**
   With $v_{gs} = v_{\text{in}}$, the dependent drain current $g_m v_{gs}$ flows upward out of the drain through the parallel combination $r_o \parallel R_D \parallel R_L = r_o \parallel R'_L$, producing:
   $$v_{\text{out}} = -g_m v_{\text{in}} (r_o \parallel R_D \parallel R_L)$$
   Dividing by $v_{\text{in}}$ yields the terminal midband voltage gain:
   $$A_v = \frac{v_{\text{out}}}{v_{\text{in}}} = -g_m (r_o \parallel R_D \parallel R_L)$$
   When $r_o \gg R'_L$:
   $$A_v \approx -g_m (R_D \parallel R_L) = -g_m R'_L$$

4. **Overall Source-to-Load Voltage Gain ($G_v = \frac{v_{\text{out}}}{v_s}$):**
   Accounting for input voltage division between $R_{\text{sig}}$ and $R_{\text{in}} = R_G$:
   $$G_v = \frac{v_{\text{out}}}{v_s} = \left( \frac{R_G}{R_G + R_{\text{sig}}} \right) \left[ -g_m (r_o \parallel R_D \parallel R_L) \right]$$

> [!important] Key Fact
> The Common Source amplifier provides **high inverting voltage gain** ($180^\circ$ phase shift) and **very high input resistance**, making it the MOSFET counterpart of the BJT Common Emitter amplifier.

---

## 14.2 Common Source (CS) Amplifier with Source Degeneration Resistor

Removing the source bypass capacitor $C_S$ (or leaving an unbypassed resistor $R_S$ between the source terminal and AC ground) introduces **series-series current-sampling negative feedback (source degeneration)** into the CS amplifier.

![Figure 14.2](./assets/Figure-14.2.png)
> *Figure 14.2: Common-Source amplifier with unbypassed source degeneration resistor $R_S$: (a) circuit schematic, and (b) midband small-signal T-model equivalent circuit illustrating the total source-branch resistance $1/g_m + R_S$ and reduced, stabilized voltage gain.*

### Derivation of Small-Signal Parameters ($r_o \to \infty$, $v_{bs} = 0$)

Using the MOSFET small-signal T model (Section 10.6), a resistance $\frac{1}{g_m}$ sits between gate and source, carrying downward source signal current $i_s = i_d$:

1. **Input Resistance ($R_{\text{in}}$):**
   Because $i_g = 0$ still holds at low frequencies, the input resistance remains unchanged:
   $$R_{\text{in}} = R_G = R_1 \parallel R_2$$

2. **Effective Transconductance ($G_m$):**
   Writing KVL from gate to ground through $\frac{1}{g_m}$ and $R_S$:
   $$v_{\text{in}} = v_{gs} + i_d R_S = i_d \left( \frac{1}{g_m} + R_S \right) \implies i_d = \frac{v_{\text{in}}}{\frac{1}{g_m} + R_S} = \left( \frac{g_m}{1 + g_m R_S} \right) v_{\text{in}}$$
   Thus, source degeneration reduces the effective transconductance by the **desensitivity factor** $(1 + g_m R_S)$:
   $$G_m = \frac{i_d}{v_{\text{in}}} = \frac{g_m}{1 + g_m R_S}$$

3. **Voltage Gain ($A_v = \frac{v_{\text{out}}}{v_{\text{in}}}$):**
   Since $v_{\text{out}} = -i_d (R_D \parallel R_L) = -G_m v_{\text{in}} R'_L$:
   $$A_v = -\frac{g_m (R_D \parallel R_L)}{1 + g_m R_S} = -\frac{R_D \parallel R_L}{\frac{1}{g_m} + R_S}$$
   When $g_m R_S \gg 1$ ($R_S \gg \frac{1}{g_m}$), the gain becomes independent of transistor parameters ($g_m$, $K_n$, $I_{DQ}$):
   $$A_v \approx -\frac{R_D \parallel R_L}{R_S}$$

4. **Output Resistance ($R_{\text{out}}$) Including Finite $r_o$:**
   When finite $r_o$ is included, source degeneration boosts the resistance looking into the drain ($R_{od}$) by the factor $(1 + g_m R_S)$ (or $(1 + (g_m + g_{mb})R_S)$ when body effect is present):
   $$R_{od} = r_o + R_S + g_m r_o R_S = r_o (1 + g_m R_S) + R_S \approx r_o (1 + g_m R_S)$$
   Hence, the total output resistance is:
   $$R_{\text{out}} = R_D \parallel R_{od} \approx R_D \parallel \left[ r_o (1 + g_m R_S) \right]$$

**Key Fact (Design Trade-Offs of Source Degeneration):** Adding $R_S$ sacrifices voltage gain by $(1 + g_m R_S)$ in exchange for: (1) **linearizing the transfer characteristic** (expanding maximum undistorted input signal swing by $(1 + g_m R_S)$), (2) **stabilizing gain** against process and temperature variations in $g_m$, (3) **increasing output resistance** $R_{od}$, and (4) **extending high-frequency bandwidth**.

---

## 14.3 Common Drain (CD) Amplifier (Source Follower)

In a **Common Drain (CD) amplifier**—universally known as a **Source Follower**—the AC input signal is applied to the **gate**, the AC output is taken from the **source** across $R_S \parallel R_L$, and the **drain** is tied directly to **AC ground** ($+V_{DD}$).

![Figure 14.3](./assets/Figure-14.3.png)
> *Figure 14.3: Common-Drain (Source Follower) amplifier: (a) circuit schematic with output taken from the source via $C_{C2}$, and (b) midband small-signal T-model equivalent circuit demonstrating high input impedance, low output impedance $1/g_m$, and near-unity non-inverting gain.*

### Derivation of Small-Signal Parameters (Including Finite $r_o$ and Body Effect)

Let $R'_S = R_S \parallel R_L \parallel r_o$ denote the total effective AC resistance from the source terminal to AC ground (with body tied to source, $v_{bs} = 0$).

1. **Input Resistance ($R_{\text{in}}$):**
   Because the gate draws zero low-frequency AC current ($i_g = 0$):
   $$R_{\text{in}} = R_G = R_1 \parallel R_2 \quad (\text{or } \infty \text{ if directly driven})$$

2. **Voltage Gain ($A_v = \frac{v_{\text{out}}}{v_{\text{in}}}$):**
   Using the T model (Figure 14.3b), the input voltage $v_{\text{in}}$ divides between $\frac{1}{g_m}$ and $R'_S$:
   $$v_{\text{out}} = v_{\text{in}} \left( \frac{R'_S}{\frac{1}{g_m} + R'_S} \right) \implies A_v = \frac{v_{\text{out}}}{v_{\text{in}}} = \frac{g_m R'_S}{1 + g_m R'_S} = \frac{R'_S}{\frac{1}{g_m} + R'_S} < 1$$
   When $g_m R'_S \gg 1$, $A_v \approx +1$ (**unity non-inverting voltage gain**, $0^\circ$ phase shift).
   *(Note: In an IC NMOS source follower where the body is tied to substrate ground rather than the source, $v_{bs} = -v_{\text{out}}$, which adds $g_{mb}$ in parallel with $1/R'_S$ and reduces the gain to $A_v = \frac{g_m}{g_m + g_{mb} + 1/R'_S} = \frac{1}{1 + \chi + \frac{1}{g_m R'_S}} \approx \frac{1}{1 + \chi} \approx 0.8\text{–}0.9$.)*

3. **Output Resistance ($R_{\text{out}}$):**
   Deactivating the input signal ($v_s = 0 \implies v_g = 0$) and looking back into the source terminal (before $R_L$, with $R_S$ and $r_o$ connected from source to AC ground):
   - A test voltage $v_x$ applied at the source produces $v_{gs} = -v_x$, driving downward current $g_m v_x$ through the dependent source plus $\frac{v_x}{R_S \parallel r_o}$ through the passive shunt resistors.
   - Thus, the resistance looking into the source terminal itself is $R_{os} = \frac{1}{g_m}$ (or $\frac{1}{g_m + g_{mb}}$ with body effect), and the total output resistance is:
     $$R_{\text{out}} = R_S \parallel r_o \parallel \frac{1}{g_m} \approx \frac{1}{g_m} \quad (\text{typically } 50\text{ }\Omega \text{ to } 500\text{ }\Omega)$$

> [!important] Key Fact
> Just like the BJT emitter follower, the MOSFET source follower has **near-infinite input resistance**, **low output resistance**, and **near-unity non-inverting gain**, making it the standard **output buffer** and **DC level shifter** ($V_S = V_G - V_{GSQ}$) in MOS analog circuits.

---

## 14.4 Common Gate (CG) Amplifier

In a **Common Gate (CG) amplifier**, the **gate** is held at **AC ground** (via a gate bypass capacitor $C_G$ or direct connection to a fixed DC bias rail), the AC input signal is applied to the **source**, and the amplified AC output is taken from the **drain**.

![Figure 14.4](./assets/Figure-14.4.png)
> *Figure 14.4: Common-Gate (CG) amplifier: (a) circuit schematic with gate held at AC ground via $C_G$ and input coupled into the source through $C_{C1}$, and (b) midband small-signal T-model equivalent circuit illustrating low input resistance $1/g_m$ and non-inverting voltage gain.*

### Derivation of Small-Signal Parameters ($r_o \to \infty$, $v_{bs} = 0$)

1. **Input Resistance ($R_{\text{in}}$):**
   Looking directly into the source terminal with the gate grounded ($v_g = 0$) presents the T-model resistance $\frac{1}{g_m}$ in parallel with the external source bias resistor $R_S$:
   $$R_{is} = \frac{1}{g_m}, \qquad R_{\text{in}} = R_S \parallel \frac{1}{g_m} \approx \frac{1}{g_m}$$
   **Key Fact:** Unlike the CS and CD configurations (which have $R_{ig} = \infty$), the CG amplifier has a **low input resistance** ($\frac{1}{g_m} \sim 50\text{ }\Omega\text{–}500\text{ }\Omega$), making it well-suited as a **current buffer** or for wideband impedance matching ($50\text{ }\Omega$ RF front ends).

2. **Output Resistance ($R_{\text{out}}$):**
   When $r_o \to \infty$, $R_{\text{out}} = R_D$. When finite $r_o$ is included and the source sees total resistance $R'_S = R_{\text{sig}} \parallel R_S$ to AC ground, the CG stage behaves identically to a degenerated CS stage looking into the drain:
   $$R_{\text{out}} = R_D \parallel \left[ r_o (1 + g_m R'_S) + R'_S \right] \approx R_D \parallel \left[ r_o (1 + g_m R'_S) \right]$$

3. **Voltage Gain ($A_v = \frac{v_{\text{out}}}{v_{\text{in}}}$):**
   Applying input voltage $v_{\text{in}}$ to the source with $v_g = 0$ gives $v_{gs} = -v_{\text{in}}$. The drain current flowing downward from the drain is $i_d = g_m v_{gs} = -g_m v_{\text{in}}$, so the output voltage across $R'_L = R_D \parallel R_L$ is $v_{\text{out}} = -i_d R'_L = +g_m v_{\text{in}} R'_L$:
   $$A_v = \frac{v_{\text{out}}}{v_{\text{in}}} = +g_m (R_D \parallel R_L) = +g_m R'_L$$
   *(When body effect is included,* $A_v = +(g_m + g_{mb})(R_D \parallel R_L)$*.)*

4. **Current Gain ($A_i = \frac{i_L}{i_{\text{in}}}$):**
   Because the drain signal current equals the source signal current ($i_d = i_s$ since $i_g = 0$):
   $$A_i = \left( \frac{R_S}{R_S + 1/g_m} \right) \left( \frac{R_D}{R_D + R_L} \right) \le 1$$
   The CG stage provides **near-unity non-inverting current gain** ($A_i \approx 1$) and **high non-inverting voltage gain** ($0^\circ$ phase shift).

---

## 14.5 Derivation of $R_{\text{in}}$, $R_{\text{out}}$, $A_v$ for CS, CD, CG Configurations

To summarize the exact small-signal network derivations across all three configurations (assuming $v_{bs} = 0$ and letting $R'_L = R_D \parallel R_L$ and $R'_S = R_S \parallel R_L$):

### 1. Common Source (CS)
* **Bypassed Source ($R_S = 0$ at AC):**
  $$R_{\text{in}} = R_G, \qquad R_{\text{out}} = R_D \parallel r_o, \qquad A_v = -g_m (r_o \parallel R_D \parallel R_L)$$
* **Unbypassed Source ($R_S \ne 0$ at AC):**
  $$R_{\text{in}} = R_G, \qquad R_{\text{out}} = R_D \parallel \left[ r_o (1 + g_m R_S) + R_S \right], \qquad A_v \approx -\frac{g_m (R_D \parallel R_L)}{1 + g_m R_S}$$

### 2. Common Drain (CD / Source Follower)
$$R_{\text{in}} = R_G, \qquad R_{\text{out}} = R_S \parallel r_o \parallel \frac{1}{g_m}, \qquad A_v = \frac{g_m (r_o \parallel R_S \parallel R_L)}{1 + g_m (r_o \parallel R_S \parallel R_L)}$$

### 3. Common Gate (CG)
$$R_{\text{in}} = R_S \parallel \frac{1}{g_m}, \qquad R_{\text{out}} = R_D \parallel \left[ r_o (1 + g_m R'_S) + R'_S \right], \qquad A_v \approx +g_m (R_D \parallel R_L)$$

---

## 14.6 Effect of Channel-Length Modulation $r_o$ on Gain

Because short-channel MOSFETs in modern analog ICs have significant channel-length modulation ($\lambda \propto 1/L$), their small-signal output resistance $r_o = \frac{1}{\lambda I_{DQ}}$ is often comparable to or smaller than external load resistances—and in active-loaded IC amplifiers ($R_D \to \infty$), $r_o$ sets the **fundamental upper bound on achievable voltage gain**.

### 1. Intrinsic Gain of a Single MOSFET ($A_0$)
Consider an ideal Common-Source amplifier loaded by an ideal infinite-impedance current source ($R_D \to \infty$, $R_L \to \infty$). Its open-circuit voltage gain magnitude is bounded by the **intrinsic gain** $A_0$:

$$A_0 = g_m r_o = \left( \frac{2 I_{DQ}}{V_{OV}} \right) \left( \frac{1}{\lambda I_{DQ}} \right) = \frac{2}{\lambda V_{OV}} = \frac{2 V_A}{V_{OV}}$$

**Key Design Insight:** Notice that $I_{DQ}$ cancels out of the product $g_m r_o$! To maximize intrinsic voltage gain $A_0 = \frac{2}{\lambda V_{OV}}$ in an IC MOSFET amplifier, a designer must:
1. Increase channel length $L$ (which decreases $\lambda \propto 1/L$ and increases $V_A \propto L$).
2. Bias the transistor at a small overdrive voltage $V_{OV} = V_{GSQ} - V_{tn}$ (typically $0.15\text{ V}\text{–}0.25\text{ V}$).

### 2. Exact Gain of Common-Gate Stage Including Finite $r_o$
When $r_o$ is finite in a Common-Gate stage driven by a source with internal resistance $R_{\text{sig}}$ (and external source bias resistor $R_S$ absorbed into $R_{\text{sig}}$), $r_o$ bridges directly between the output drain node and the input source node, modifying both $R_{\text{in}}$ and $A_v$:

$$R_{is} = \frac{r_o + R'_L}{1 + g_m r_o}, \qquad A_v = \frac{v_{\text{out}}}{v_s} = \frac{(g_m r_o + 1) R'_L}{r_o + R'_L + (g_m r_o + 1) R_{\text{sig}}}$$

When $R'_L \ll r_o$ and $g_m r_o \gg 1$, these reduce to the familiar approximations $R_{is} \approx \frac{1}{g_m}$ and $A_v \approx \frac{g_m R'_L}{1 + g_m R_{\text{sig}}}$.

---


![Figure 14.5](./assets/Figure-14.5.png)
> *Figure 14.5: MOSFET small-signal equivalent circuits for Common-Source (CS), Common-Drain (CD), and Common-Gate (CG) stages including channel-length modulation $r_o$.*

## 14.7 Comparison of CS, CD, CG Configurations

| Characteristic / Parameter | Common Source (CS) | Common Drain (CD / Source Follower) | Common Gate (CG) |
| :--- | :--- | :--- | :--- |
| **Input Terminal** | Gate | Gate | Source |
| **Output Terminal** | Drain | Source | Drain |
| **Common AC Ground Terminal** | Source | Drain | Gate |
| **Voltage Gain ($A_v$)** | **High** ($-g_m (r_o \parallel R'_L)$ bypassed; $-\frac{g_m R'_L}{1 + g_m R_S}$ unbypassed) | **Unity** ($\frac{g_m R'_S}{1 + g_m R'_S} < 1$) | **High** ($+g_m R'_L$ for $r_o \gg R'_L$) |
| **Phase Shift ($v_{\text{out}}$ vs. $v_{\text{in}}$)** | $180^\circ$ **(Inverting)** | $0^\circ$ **(Non-inverting)** | $0^\circ$ **(Non-inverting)** |
| **Current Gain ($A_i$)** | $\infty$ (at low frequency, $i_g = 0$) | $\infty$ (at low frequency, $i_g = 0$) | **Unity** ($\approx 1$) |
| **Input Resistance ($R_{\text{in}}$)** | **Very High** ($R_G$, or $\infty$ without divider) | **Very High** ($R_G$, or $\infty$ without divider) | **Low** ($R_S \parallel \frac{1}{g_m} \approx \frac{1}{g_m}$) |
| **Output Resistance ($R_{\text{out}}$)** | **High** ($R_D \parallel r_o$) | **Low** ($R_S \parallel r_o \parallel \frac{1}{g_m} \approx \frac{1}{g_m}$) | **High** ($R_D \parallel [r_o(1 + g_m R'_S)]$) |
| **High-Frequency Bandwidth** | Moderate (limited by Miller multiplication of $C_{gd}$) | High (no Miller multiplication of $C_{gd}$) | **Highest** (gate grounded; no Miller effect on $C_{gd}$) |
| **Primary Application** | Core voltage gain stage in analog & CMOS ICs | Unity-gain voltage buffer, output driver, level shifter | Current buffer, RF low-noise amplifier, cascode upper stage |

---

## 14.8 Comparison between BJT Single-Stage and MOSFET Single-Stage Amplifiers

| Design Metric | BJT Amplifiers (CE, CC, CB) | MOSFET Amplifiers (CS, CD, CG) | Engineering Implication |
| :--- | :--- | :--- | :--- |
| **Low-Frequency Input Resistance** | Finite ($r_\pi = \frac{\beta V_T}{I_{CQ}} \sim \text{k}\Omega$ for CE; $(\beta+1)R'_E$ for CC) | **Infinite** at gate ($i_g = 0$, limited only by external bias resistors) | MOSFETs draw zero DC/low-frequency input current and do not load high-impedance sensors |
| **Transconductance ($g_m$) at Same Bias Current** | $g_m = \frac{I_{CQ}}{V_T} \approx 38.5\,I_{CQ}$ (at $300\text{ K}$) | $g_m = \frac{2 I_{DQ}}{V_{OV}}$ (typically $4\times$ to $10\times$ lower than BJT) | BJTs achieve significantly higher voltage gain per milliampere of supply current |
| **Intrinsic Voltage Gain ($g_m r_o$)** | $\frac{V_A}{V_T} \approx 2000 \text{ to } 6000$ (very high) | $\frac{2}{\lambda V_{OV}} \approx 20 \text{ to } 200$ (moderate) | Single-stage BJT amplifiers achieve higher open-circuit gain than short-channel MOSFETs |
| **Linear Input Signal Range** | Narrow ($\vert{}v_\pi\vert{} \ll 2 V_T \approx 50\text{ mV}$) | Wider ($\vert{}v_{gs}\vert{} \ll 2 V_{OV} \approx 0.4\text{–}1.0\text{ V}$) | MOSFETs handle larger unclipped input swings with lower harmonic distortion |
| **Emitter / Source Resistance Reflection** | Reflected to base multiplied by $(\beta + 1)$ | Gate remains open circuit ($R_{ig} = \infty$) | Source degeneration reduces $A_v$ without changing $R_{\text{in}}$ |
| **Output Resistance of Follower (CC vs. CD)** | $r_e + \frac{R'_{\text{sig}}}{\beta + 1}$ (depends on source resistance $R_{\text{sig}}$) | $\frac{1}{g_m}$ (independent of source resistance $R_{\text{sig}}$) | MOSFET source follower output impedance is completely isolated from source impedance |
| **IC Fabrication & Scaling** | Larger area; requires isolation wells | Compact self-aligned CMOS; scales with Moore's law | MOSFETs dominate mixed-signal SoCs, switched-capacitor filters, and VLSI |

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[13-BJT-Single-Stage-Amplifiers|← Previous]] | [[15-Multistage-Amplifiers-and-Coupling-Schemes|Next →]] | [[CHEATSHEET|Cheat Sheet]]
