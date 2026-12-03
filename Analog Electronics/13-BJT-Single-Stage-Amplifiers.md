---
subject: "Analog Electronics"
topic: 13
status: complete
tags:
  - ec
  - analog-electronics
---

[[INDEX|← Syllabus]] | [[12-MOSFET-and-JFET-DC-Biasing|← Previous]] | [[14-MOSFET-Single-Stage-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 13. BJT Single-Stage Amplifiers
> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((BJT Single-Stage Amplifiers))
    AC Modeling Fundamentals
      AC Equivalent Circuit Construction
      Coupling and Bypass Capacitors
    Amplifier Topologies
      "Common Emitter Unbypassed $$R_E$$"
      "Common Emitter Bypassed $$R_E$$"
      Common Collector Emitter Follower
      Common Base Amplifier
    Small-Signal Derivations
      Input and Output Resistance
      Voltage Gain and Current Gain
      Loaded vs Open-Circuit Gain
    Large-Signal Swing and Comparison
      AC Load Line and Maximum Swing
      CE CC CB Comparison Table
```

## 13.1 Amplifier Fundamentals: AC Equivalent Circuit Construction

A **small-signal BJT amplifier** superimposes a weak time-varying AC input signal $v_s(t)$ onto the steady DC quiescent operating point $Q(I_{CQ}, V_{CEQ})$ established by the biasing network. Because the signal amplitude is small ($\vert{}v_{be}\vert{} \ll V_T \approx 26\text{ mV}$, typically $\vert{}v_{be}\vert{} \le 5\text{ mV}$), the nonlinear transistor behaves as a linear two-port network around $Q$, allowing the total response to be solved via **superposition** of a pure DC analysis and a pure AC small-signal analysis.

```mermaid
flowchart LR
    A["Complete Amplifier Circuit
(DC Sources + AC Source + Capacitors)"] --> B["Step 1: DC Bias Analysis
Open All Capacitors, Zero AC Sources"]
    B --> C["Find Quiescent Point Q
$$(I_{CQ},\, I_{EQ},\, V_{CEQ})$$"]
    C --> D["Compute Small-Signal Parameters
$$g_m = \frac{I_{CQ}}{V_T},\; r_\pi = \frac{\beta}{g_m},\; r_o = \frac{V_A}{I_{CQ}}$$"]
    D --> E["Step 2: Midband AC Equivalent
Short DC Supplies, Short Capacitors,
Substitute Hybrid-$$\pi$$ or T Model"]
    E --> F["Solve Linear Network for
$$R_{\text{in}},\, R_{\text{out}},\, A_v,\, A_i$$"]
```

### Step-by-Step Procedure to Construct the Midband AC Equivalent Circuit

1. **Determine the DC Q-Point:** Open-circuit all capacitors, deactivate all AC sources, and solve for $I_{CQ}$ and $V_{CEQ}$ (as detailed in Section 11).
2. **Calculate Small-Signal Parameters at $Q$:**
   $$g_m = \frac{I_{CQ}}{V_T}, \qquad r_\pi = \frac{\beta}{g_m} = \frac{\beta V_T}{I_{CQ}}, \qquad r_e = \frac{V_T}{I_{EQ}} = \frac{\alpha}{g_m}, \qquad r_o = \frac{V_A}{I_{CQ}}$$
3. **Deactivate All Independent DC Sources (AC Grounding):**
   - Replace every constant DC voltage source ($+V_{CC}$, $-V_{EE}$) with a **short circuit to ground** (since $\Delta V_{CC} = 0$). Any resistor tied to $+V_{CC}$ in the schematic is now tied to **AC ground**.
   - Replace every constant DC current source with an **open circuit** ($\Delta I = 0$).
4. **Short All Coupling and Bypass Capacitors:** In the **midband frequency range**, coupling and bypass capacitances are chosen large enough that their capacitive reactances $X_C = \frac{1}{2\pi f C}$ are negligible compared to surrounding resistances ($X_C \approx 0\text{ }\Omega$).
5. **Replace the BJT with Its Linear Small-Signal Model:** Substitute either the **hybrid-$\pi$ model** or the **T model** (valid identically for both NPN and PNP transistors) and redraw the linear network cleanly with input on the left and output on the right.

---

## 13.2 Role of Coupling and Bypass Capacitors

Capacitors serve two distinct frequency-selective roles that decouple the DC bias design from the AC signal path:

1. **Coupling (Blocking) Capacitors ($C_{C1}, C_{C2}$):**
   - Placed in series between the signal source $v_s$ and the amplifier input ($C_{C1}$), and between the amplifier output node and the external load $R_L$ ($C_{C2}$).
   - **At DC ($f = 0$, $X_C \to \infty$):** Act as open circuits, preventing the low DC internal resistance of the signal source $R_{\text{sig}}$ or external load $R_L$ from upsetting the DC bias voltages and Q-point.
   - **At Midband AC ($X_C \to 0$):** Act as short circuits, passing the AC signal unimpeded from source to amplifier and from amplifier to load.

2. **Bypass Capacitor ($C_E$):**
   - Connected directly in parallel across the emitter stabilization resistor $R_E$ to ground.
   - **At DC ($f = 0$):** Acts as an open circuit, preserving the full DC negative feedback of $R_E$ to stabilize the Q-point against $\beta$ and temperature drift.
   - **At Midband AC ($X_{C_E} \ll r_e$):** Acts as a short circuit across $R_E$, placing the emitter terminal at **AC ground**. This eliminates AC emitter degeneration and restores maximum small-signal voltage gain.

---


![Figure 13.7](./assets/Figure-13.7.png)
> *Figure 13.7: DC-to-AC small-signal equivalent construction: shorting DC voltage sources, opening DC current sources, and shorting coupling/bypass capacitors.*

## 13.3 Common Emitter (CE) Amplifier with Unbypassed Emitter Resistor

In a **Common Emitter (CE) amplifier**, the AC input signal is applied to the **base**, the amplified AC output is taken from the **collector**, and the **emitter** serves as the common terminal. When the emitter resistor $R_E$ is **unbypassed** (or partially bypassed, leaving an unbypassed segment $R_E$ in the AC path), the circuit exhibits **series-series current-sampling negative feedback (emitter degeneration)**.

![Figure 13.1](./assets/Figure-13.1.png)
> *Figure 13.1: Common-Emitter (CE) voltage-divider amplifier with unbypassed emitter resistor $R_E$: (a) complete schematic with coupling capacitors $C_{C1}, C_{C2}$, and (b) midband small-signal equivalent circuit using the T model (or hybrid-$\pi$ model) showing $R_B = R_1 \parallel R_2$ and total AC collector load $R'_L = R_C \parallel R_L$.*

### Derivation of Small-Signal Performance Parameters ($r_o \to \infty$)

Let $R_B = R_1 \parallel R_2$ denote the equivalent parallel bias resistance at the base, and let $R'_L = R_C \parallel R_L$ denote the total AC collector load resistance.

1. **Input Resistance Looking into the Base ($R_{ib}$) and Total Input Resistance ($R_{\text{in}}$):**
   Writing KVL from the base terminal through $r_\pi$ and $R_E$ to ground (noting that $i_e = (\beta + 1)i_b$):
   $$v_b = i_b r_\pi + (\beta + 1)i_b R_E = i_b \left[ r_\pi + (\beta + 1)R_E \right]$$
   Dividing by $i_b$ gives the **resistance reflection rule**: any resistance $R_E$ in the emitter branch appears multiplied by $(\beta + 1)$ when viewed from the base:
   $$R_{ib} = \frac{v_b}{i_b} = r_\pi + (\beta + 1)R_E = (\beta + 1)(r_e + R_E)$$
   Including the parallel bias network $R_B$:
   $$R_{\text{in}} = R_B \parallel R_{ib} = R_B \parallel \left[ r_\pi + (\beta + 1)R_E \right]$$

2. **Output Resistance ($R_{\text{out}}$):**
   Deactivating the input signal ($v_s = 0$):
   - When $r_o \to \infty$, looking into the collector yields simply:
     $$R_{\text{out}} = R_C$$
   - When finite output resistance $r_o$ is included, emitter degeneration boosts the resistance looking into the collector $R_{oc}$ to:
     $$R_{oc} = r_o \left[ 1 + \frac{g_m (R_E \parallel R_{\text{th,base}})}{1 + \frac{R_E \parallel R_{\text{th,base}}}{r_\pi}} \right] \approx r_o (1 + g_m R_E) \quad (\text{for } R_{\text{th,base}} \ll r_\pi)$$
     so $R_{\text{out}} = R_C \parallel R_{oc}$.

3. **Voltage Gain ($A_v = \frac{v_{\text{out}}}{v_b}$):**
   The AC output voltage at the collector is $v_{\text{out}} = -i_c R'_L = -\beta i_b (R_C \parallel R_L)$. Dividing by $v_b = i_b [r_\pi + (\beta + 1)R_E]$:
   $$A_v = \frac{v_{\text{out}}}{v_b} = -\frac{\beta (R_C \parallel R_L)}{r_\pi + (\beta + 1)R_E} = -\frac{\alpha (R_C \parallel R_L)}{r_e + R_E} \approx -\frac{R_C \parallel R_L}{r_e + R_E}$$
   When $R_E \gg r_e$ ($\alpha \approx 1$), the voltage gain simplifies to a ratio of external passive resistors:
   $$A_v \approx -\frac{R_C \parallel R_L}{R_E}$$
   **Key Fact (Benefits of Unbypassed $R_E$):** Although emitter degeneration reduces the magnitude of voltage gain, it (1) **increases input resistance** $R_{\text{in}}$, (2) **stabilizes voltage gain** against variations in $\beta$ and temperature ($g_m$), (3) **extends linear input signal range** (reducing harmonic distortion), and (4) **widens bandwidth**.

4. **Current Gain ($A_i = \frac{i_L}{i_{\text{in}}}$):**
   Using current division at the input ($i_b = i_{\text{in}} \frac{R_B}{R_B + R_{ib}}$) and at the output ($i_L = -i_c \frac{R_C}{R_C + R_L} = -\beta i_b \frac{R_C}{R_C + R_L}$, defined downward through $R_L$):
   $$A_i = \frac{i_L}{i_{\text{in}}} = -\beta \left( \frac{R_B}{R_B + R_{ib}} \right) \left( \frac{R_C}{R_C + R_L} \right)$$

---

## 13.4 Common Emitter (CE) Amplifier with Bypassed Emitter Resistor

Connecting a large **bypass capacitor** $C_E$ across $R_E$ shorts the emitter directly to AC ground ($R_E \to 0$ in the AC equivalent circuit), maximizing small-signal voltage gain.

![Figure 13.2](./assets/Figure-13.2.png)
> *Figure 13.2: Common-Emitter amplifier with bypassed emitter resistor ($C_E$ across $R_E$): (a) circuit schematic, and (b) midband hybrid-$\pi$ small-signal equivalent circuit showing emitter tied to AC ground and $r_o$ in parallel with $R_C \parallel R_L$.*

### Derivation of Small-Signal Parameters (Including Finite $r_o$)

Setting $R_E = 0$ in the AC equivalent circuit:

1. **Input Resistance ($R_{\text{in}}$):**
   $$R_{ib} = r_\pi, \qquad R_{\text{in}} = R_B \parallel r_\pi$$
2. **Output Resistance ($R_{\text{out}}$):**
   With $v_s = 0$, $v_\pi = 0 \implies g_m v_\pi = 0$ (open circuit), leaving $r_o$ directly in parallel with $R_C$:
   $$R_{\text{out}} = R_C \parallel r_o \approx R_C \quad (\text{when } r_o \gg R_C)$$
3. **Voltage Gain ($A_v = \frac{v_{\text{out}}}{v_b}$):**
   Since $v_\pi = v_b$ and $v_{\text{out}} = -g_m v_\pi (r_o \parallel R_C \parallel R_L)$:
   $$A_v = -g_m (r_o \parallel R_C \parallel R_L) = -\frac{\beta (r_o \parallel R_C \parallel R_L)}{r_\pi}$$
   When $r_o \gg (R_C \parallel R_L)$:
   $$A_v = -g_m (R_C \parallel R_L) = -\frac{R_C \parallel R_L}{r_e}$$
   **Key Fact (Phase Inversion):** The negative sign in $A_v$ signifies a **$180^\circ$ phase inversion** between the AC input voltage at the base and the AC output voltage at the collector.

---

## 13.5 Common Collector (CC) Amplifier (Emitter Follower)

In a **Common Collector (CC) amplifier**—universally known as an **Emitter Follower**—the AC input is applied to the **base**, the AC output is taken from the **emitter** across $R_E \parallel R_L$, and the **collector** is tied directly to AC ground ($+V_{CC}$).

![Figure 13.3](./assets/Figure-13.3.png)
> *Figure 13.3: Common-Collector (Emitter Follower) amplifier: (a) complete circuit schematic with output taken from the emitter via $C_{C2}$, and (b) midband small-signal equivalent circuit illustrating impedance transformation ($R_{\text{in}}$ boosted by $\beta + 1$, $R_{\text{out}}$ divided by $\beta + 1$).*

### Derivation of Small-Signal Parameters

Let $R'_E = R_E \parallel R_L \parallel r_o$ denote the total effective AC resistance from the emitter node to ground.

1. **Input Resistance ($R_{\text{in}}$):**
   Applying the resistance reflection rule from the emitter to the base:
   $$R_{ib} = r_\pi + (\beta + 1) R'_E = (\beta + 1)(r_e + R'_E)$$
   $$R_{\text{in}} = R_B \parallel R_{ib} = R_B \parallel \left[ r_\pi + (\beta + 1) R'_E \right]$$
   **Key Fact:** The CC configuration provides a **very high input resistance** (typically tens to hundreds of $\text{k}\Omega$), preventing loading of high-impedance signal sources.

2. **Voltage Gain ($A_v = \frac{v_{\text{out}}}{v_b}$):**
   The input base voltage is $v_b = i_b r_\pi + (\beta + 1)i_b R'_E$, and the output emitter voltage is $v_{\text{out}} = (\beta + 1)i_b R'_E$. Taking the ratio:
   $$A_v = \frac{(\beta + 1) R'_E}{r_\pi + (\beta + 1) R'_E} = \frac{R'_E}{r_e + R'_E} < 1$$
   When $R'_E \gg r_e$, $A_v \approx +1$ (**unity non-inverting voltage gain**, $0^\circ$ phase shift—hence the name *emitter follower*).

3. **Output Resistance ($R_{\text{out}}$):**
   To find the Thévenin output resistance $R_{\text{out}}$ looking back into the emitter terminal (excluding $R_L$, or including $R_E$ in parallel at the end):
   - Deactivate the independent source ($v_s = 0$), leaving the total source-plus-bias resistance $R'_{\text{sig}} = R_{\text{sig}} \parallel R_B$ connected from the base to AC ground.
   - Apply a test voltage $v_x$ at the emitter and measure the test current $i_x$ entering the emitter:
     $$v_\pi = -i_b (r_\pi + R'_{\text{sig}}) = -v_x \implies i_b = -\frac{v_x}{r_\pi + R'_{\text{sig}}}$$
     $$i_x = -i_e = -(\beta + 1)i_b = \frac{(\beta + 1) v_x}{r_\pi + R'_{\text{sig}}}$$
   - Dividing $v_x$ by $i_x$ yields the resistance looking into the emitter ($R_{oe}$):
     $$R_{oe} = \frac{v_x}{i_x} = \frac{r_\pi + R'_{\text{sig}}}{\beta + 1} = r_e + \frac{R_{\text{sig}} \parallel R_B}{\beta + 1}$$
   - Including the external emitter bias resistor $R_E$ in parallel (before $R_L$):
     $$R_{\text{out}} = R_E \parallel \left( r_e + \frac{R_{\text{sig}} \parallel R_B}{\beta + 1} \right)$$
   **Key Fact (Impedance Reflection Rule Looking into Emitter):** Any resistance in the base circuit appears **divided by $(\beta + 1)$** when viewed from the emitter, giving the emitter follower a **very low output resistance** (typically $5\text{ }\Omega$ to $50\text{ }\Omega$).

4. **Current Gain ($A_i = \frac{i_L}{i_{\text{in}}}$):**
   $$A_i = (\beta + 1) \left( \frac{R_B}{R_B + R_{ib}} \right) \left( \frac{R_E}{R_E + R_L} \right) \gg 1$$
   Although $A_v \approx 1$, the emitter follower delivers **high current gain and high power gain** ($A_p = A_v A_i \approx A_i$), making it the standard **unity-gain impedance buffer / output driver stage**.

---

## 13.6 Common Base (CB) Amplifier

In a **Common Base (CB) amplifier**, the **base** is held at AC ground (via a base bypass capacitor $C_B$), the AC input signal is applied to the **emitter**, and the amplified AC output is taken from the **collector**.

![Figure 13.4](./assets/Figure-13.4.png)
> *Figure 13.4: Common-Base (CB) amplifier: (a) complete circuit schematic with base bypass capacitor $C_B$ and emitter input coupling $C_{C1}$, and (b) midband T-model equivalent circuit demonstrating very low input resistance $r_e$ and non-inverting voltage gain.*

### Derivation of Small-Signal Parameters ($r_o \to \infty$)

Using the T model with the base grounded ($v_b = 0$):

1. **Input Resistance ($R_{\text{in}}$):**
   Looking directly into the emitter with the base at AC ground presents resistance $r_e$ in parallel with the emitter bias resistor $R_E$:
   $$R_{ie} = r_e = \frac{V_T}{I_{EQ}} = \frac{\alpha}{g_m}, \qquad R_{\text{in}} = R_E \parallel r_e \approx r_e$$
   **Key Fact:** Because $r_e = \frac{26\text{ mV}}{I_{EQ}}$ is typically $5\text{ }\Omega$ to $50\text{ }\Omega$, the CB amplifier has a **very low input resistance**, making it ideal as a **current buffer** or for matching $50\text{ }\Omega$ RF transmission lines.

2. **Output Resistance ($R_{\text{out}}$):**
   With the input signal deactivated ($v_s = 0$), the emitter is grounded through $R_{\text{sig}} \parallel R_E$, which forces $i_e = 0 \implies \alpha i_e = 0$ (open circuit), leaving:
   $$R_{\text{out}} = R_C \quad (\text{or } R_C \parallel r_o \text{ when } r_o \text{ is finite})$$

3. **Voltage Gain ($A_v = \frac{v_{\text{out}}}{v_e}$):**
   When an AC input voltage $v_e$ is applied to the emitter, the emitter current entering the emitter is $i_e = -\frac{v_e}{r_e}$, so the collector current is $i_c = \alpha i_e = -\frac{\alpha v_e}{r_e} = -g_m v_e$. The output voltage across $R'_L = R_C \parallel R_L$ is $v_{\text{out}} = -i_c R'_L = +g_m v_e R'_L$, giving:
   $$A_v = \frac{v_{\text{out}}}{v_e} = +g_m (R_C \parallel R_L) = +\frac{\alpha (R_C \parallel R_L)}{r_e}$$
   **Key Fact:** The CB amplifier provides **high non-inverting voltage gain** ($0^\circ$ phase shift) equal in magnitude to the bypassed CE amplifier, while offering superior high-frequency bandwidth (no Miller capacitance multiplication).

4. **Current Gain ($A_i = \frac{i_L}{i_{\text{in}}}$):**
   Since collector current equals $\alpha$ times emitter current:
   $$A_i = \alpha \left( \frac{R_E}{R_E + r_e} \right) \left( \frac{R_C}{R_C + R_L} \right) \le \alpha < 1$$
   The CB stage has **near-unity current gain** ($A_i \approx 1$).

---

## 13.7 Derivation of Input Resistance $R_{\text{in}}$, Output Resistance $R_{\text{out}}$, Voltage Gain $A_v$, and Current Gain $A_i$ for CE, CC, CB

To unify all three single-stage BJT configurations under a single systematic framework, any two-port midband amplifier is characterized by four terminal parameters:

1. **Input Resistance ($R_{\text{in}}$):**
   $$R_{\text{in}} = \left. \frac{v_{\text{in}}}{i_{\text{in}}} \right\vert_{\text{load } R_L \text{ connected}}$$
   *(Note: When $r_o \to \infty$, $R_{\text{in}}$ for CE and CB is independent of $R_L$, whereas for CC, $R_{\text{in}}$ depends directly on $R_L$ because $R'_E = R_E \parallel R_L$.)*

2. **Output Resistance ($R_{\text{out}}$):**
   $$R_{\text{out}} = \left. \frac{v_{\text{test}}}{i_{\text{test}}} \right\vert_{v_s = 0,\; R_L \text{ disconnected}}$$
   *(Defined looking back into the output port **before** connecting the external load $R_L$, with the independent signal source $v_s$ shorted while keeping its internal resistance $R_{\text{sig}}$ in place.)*

3. **Unloaded (Open-Circuit) Voltage Gain ($A_{vo}$) vs. Loaded Terminal Voltage Gain ($A_v$):**
   $$A_{vo} = \left. \frac{v_{\text{out}}}{v_{\text{in}}} \right\vert_{R_L \to \infty}, \qquad A_v = \left. \frac{v_{\text{out}}}{v_{\text{in}}} \right\vert_{R_L \text{ connected}}$$

4. **Current Gain ($A_i$):**
   By Ohm's law at the input port ($v_{\text{in}} = i_{\text{in}} R_{\text{in}}$) and output port ($v_{\text{out}} = i_L R_L$, taking $i_L$ as the current flowing into $R_L$ from the positive output terminal):
   $$A_i = \frac{i_L}{i_{\text{in}}} = A_v \left( \frac{R_{\text{in}}}{R_L} \right)$$
   This universal identity holds for **every** linear amplifier topology (CE, CC, CB, and FET stages) and provides an immediate cross-check between $A_v$, $A_i$, and $R_{\text{in}}$.

---


![Figure 13.8](./assets/Figure-13.8.png)
> *Figure 13.8: Small-signal hybrid-$\\pi$ equivalent circuits for Common-Emitter (CE), Common-Collector (CC), and Common-Base (CB) amplifiers showing $R_{in}, R_{out}, A_v$.*


![Figure 13.9](./assets/Figure-13.9.png)
> *Figure 13.9: Common-Emitter amplifier input sine wave versus $180^\\circ$ phase-inverted amplified output riding on $V_{CEQ}$, illustrating cutoff and saturation clipping.*

## 13.8 Loaded Voltage Gain vs Open-Circuit Voltage Gain

Representing the amplifier core by its unilateral two-port Thévenin equivalent—input resistance $R_{\text{in}}$, open-circuit voltage gain $A_{vo}$, and output resistance $R_{\text{out}}$—sandwiched between a practical signal source $(v_s, R_{\text{sig}})$ and an external load $R_L$ exposes two distinct loading attenuation factors:

![Figure 13.5](./assets/Figure-13.5.png)
> *Figure 13.5: Two-port small-signal voltage amplifier equivalent circuit connected between source $(v_s, R_{\text{sig}})$ and load $R_L$, illustrating input voltage division $\frac{R_{\text{in}}}{R_{\text{in}} + R_{\text{sig}}}$ and output voltage division $\frac{R_L}{R_L + R_{\text{out}}}$.*

1. **Input Loading Attenuation:**
   $$v_{\text{in}} = v_s \left( \frac{R_{\text{in}}}{R_{\text{in}} + R_{\text{sig}}} \right)$$
2. **Output Loading Attenuation:**
   $$v_{\text{out}} = (A_{vo} v_{\text{in}}) \left( \frac{R_L}{R_L + R_{\text{out}}} \right) \implies A_v = \frac{v_{\text{out}}}{v_{\text{in}}} = A_{vo} \left( \frac{R_L}{R_L + R_{\text{out}}} \right)$$
3. **Overall Source-to-Load Voltage Gain ($G_v = \frac{v_{\text{out}}}{v_s}$):**
   Multiplying the input divider, open-circuit gain, and output divider gives:
   $$G_v = \frac{v_{\text{out}}}{v_s} = \left( \frac{R_{\text{in}}}{R_{\text{in}} + R_{\text{sig}}} \right) A_{vo} \left( \frac{R_L}{R_L + R_{\text{out}}} \right)$$

> [!important] Key Fact
> To maximize overall voltage transfer $G_v$, a voltage amplifier should have $R_{\text{in}} \gg R_{\text{sig}}$ and $R_{\text{out}} \ll R_L$—explaining why a CC emitter follower (high $R_{\text{in}}$, low $R_{\text{out}}$) is frequently cascaded after a high-gain CE stage!

---

## 13.9 AC Load Line and Maximum Unclipped Output Signal Swing

When an amplifier drives an AC-coupled load $R_L$ and has a bypassed emitter resistor $R_E$, the total AC collector-to-emitter resistance $R_{\text{ac}}$ seen by the signal is **smaller** than the DC collector-to-emitter resistance $R_{\text{dc}}$:

$$R_{\text{dc}} = R_C + R_E, \qquad R_{\text{ac}} = R_C \parallel R_L \quad (\text{or } R_C \parallel R_L + R_{E,\text{unbypassed}})$$

Because $R_{\text{ac}} < R_{\text{dc}}$, the **AC load line** is **steeper** than the DC load line and pivots through the quiescent operating point $Q(V_{CEQ}, I_{CQ})$.

![Figure 13.6](./assets/Figure-13.6.png)
> *Figure 13.6: Comparison of the DC load line (slope $-1/R_{\text{dc}}$) and the steeper AC load line (slope $-1/R_{\text{ac}}$) intersecting at the Q-point $(V_{CEQ}, I_{CQ})$, illustrating asymmetric clipping when $Q$ is not centered on the AC load line and optimal Q-point placement for maximum unclipped peak swing.*

### Equation of the AC Load Line

Around the quiescent point $(V_{CEQ}, I_{CQ})$, instantaneous variations $\Delta v_{CE} = v_{CE} - V_{CEQ}$ and $\Delta i_C = i_C - I_{CQ}$ satisfy:

$$v_{CE} - V_{CEQ} = -(i_C - I_{CQ}) R_{\text{ac}} \implies i_C = -\frac{1}{R_{\text{ac}}} v_{CE} + \left( I_{CQ} + \frac{V_{CEQ}}{R_{\text{ac}}} \right)$$

* **AC Cutoff Voltage ($i_C = 0$):**
  $$V_{CE,\text{cutoff(ac)}} = V_{CEQ} + I_{CQ} R_{\text{ac}}$$
* **AC Saturation Current ($v_{CE} = V_{CE,\text{sat}} \approx 0$):**
  $$I_{C,\text{sat(ac)}} = I_{CQ} + \frac{V_{CEQ} - V_{CE,\text{sat}}}{R_{\text{ac}}} \approx I_{CQ} + \frac{V_{CEQ}}{R_{\text{ac}}}$$

### Maximum Unclipped Output Swing and Optimal Q-Point

1. **Positive-Going Output Peak Limit (Limited by Cutoff):**
   $$V_{\text{out,peak(+)}} = I_{CQ} R_{\text{ac}}$$
2. **Negative-Going Output Peak Limit (Limited by Saturation):**
   $$V_{\text{out,peak(-)}} = V_{CEQ} - V_{CE,\text{sat}} \approx V_{CEQ}$$
3. **Maximum Symmetrical Unclipped Peak Swing ($V_{\text{out,peak(max)}}$):**
   For an arbitrary Q-point, the maximum undistorted sinusoidal peak output amplitude is limited by the smaller of the two excursions:
   $$V_{\text{out,peak(max)}} = \min\left( V_{CEQ} - V_{CE,\text{sat}},\; I_{CQ} R_{\text{ac}} \right)$$
4. **Condition for Maximum Symmetrical Swing on the AC Load Line:**
   Equating the positive and negative swing limits ($V_{CEQ} = I_{CQ} R_{\text{ac}}$) and substituting $I_{CQ} = \frac{V_{CC} - V_{CEQ}}{R_{\text{dc}}}$ gives the optimal quiescent collector-emitter voltage:
   $$V_{CEQ,\text{opt}} = \left( \frac{R_{\text{ac}}}{R_{\text{dc}} + R_{\text{ac}}} \right) V_{CC}, \qquad I_{CQ,\text{opt}} = \frac{V_{CC}}{R_{\text{dc}} + R_{\text{ac}}}$$

---

## 13.10 Comparison Table of CE, CC, and CB Characteristics

| Characteristic / Parameter | Common Emitter (CE) | Common Collector (CC / Emitter Follower) | Common Base (CB) |
| :--- | :--- | :--- | :--- |
| **Input Terminal** | Base | Base | Emitter |
| **Output Terminal** | Collector | Emitter | Collector |
| **Common AC Ground Terminal** | Emitter | Collector | Base |
| **Voltage Gain ($A_v$)** | **High** ($-g_m R'_L$ bypassed; $-\frac{R'_L}{r_e + R_E}$ unbypassed) | **Unity** ($\approx +1$, always $< 1$) | **High** ($+g_m R'_L = +\frac{\alpha R'_L}{r_e}$) |
| **Phase Shift ($v_{\text{out}}$ vs. $v_{\text{in}}$)** | **$180^\circ$ (Inverting)** | **$0^\circ$ (Non-inverting)** | **$0^\circ$ (Non-inverting)** |
| **Current Gain ($A_i$)** | **High** ($\sim -\beta$) | **High** ($\sim \beta + 1$) | **Unity** ($\approx \alpha < 1$) |
| **Power Gain ($A_p = \vert{}A_v A_i\vert{}$)** | **Very High** (Highest of all three) | **Moderate / High** ($\approx \beta + 1$) | **Moderate** ($\approx \alpha \vert{}A_v\vert{}$) |
| **Input Resistance ($R_{\text{in}}$)** | **Moderate** ($R_B \parallel r_\pi$, typically $1\text{–}5\text{ k}\Omega$) | **Very High** ($R_B \parallel [r_\pi + (\beta+1)R'_E]$, $20\text{–}500\text{ k}\Omega$) | **Very Low** ($R_E \parallel r_e \approx r_e$, $5\text{–}50\text{ }\Omega$) |
| **Output Resistance ($R_{\text{out}}$)** | **High** ($R_C \parallel r_o \approx R_C$) | **Very Low** ($R_E \parallel \left[r_e + \frac{R_{\text{sig}} \parallel R_B}{\beta + 1}\right]$, $5\text{–}50\text{ }\Omega$) | **High** ($R_C \parallel r_o \approx R_C$) |
| **High-Frequency Bandwidth** | Moderate (limited by Miller effect on $C_{bc}$) | High | **Highest** (no Miller capacitance multiplication) |
| **Primary Application** | General-purpose voltage & power amplification | Impedance buffer, output driver, level shifter | High-frequency/RF amplifier, current buffer, cascode upper stage |

---

[[INDEX|← Syllabus]] | [[12-MOSFET-and-JFET-DC-Biasing|← Previous]] | [[14-MOSFET-Single-Stage-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]
