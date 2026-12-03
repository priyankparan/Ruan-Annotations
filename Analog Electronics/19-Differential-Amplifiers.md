---
subject: "Analog Electronics"
topic: 19
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[18-Power-Amplifiers-Large-Signal-Amplifiers|← Previous]] | [[20-IC-Biasing-Current-Mirrors-and-Active-Loads|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 19. Differential Amplifiers

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Differential Amplifiers))
    Fundamentals
      Common-Mode Noise Rejection
      Basic BJT Differential Pair
      "Input Decomposition $$v_{id}$$ and $$v_{icm}$$"
    Small-Signal Mode Analysis
      "Differential-Mode Gain $$A_d$$"
      "Common-Mode Gain $$A_{cm}$$"
      Common-Mode Rejection Ratio CMRR
      Tail Current Source Improvement
      Differential and Common-Mode R_in
    MOSFET Differential Pair
      Large-Signal DC Transfer Curves
      "MOSFET $$A_d,\; A_{cm}$$ and CMRR"
    IC Active Loads and Non-Idealities
      Current-Mirror Active Load
      DC Offset Voltage and Bias Currents
```

## 19.1 Need for Differential Amplification and Rejection of Common-Mode Noise

In analog integrated circuits (such as operational amplifiers), biomedical instrumentation (ECG/EEG), and industrial sensor interfaces, weak desired signals (microvolts to millivolts) are frequently accompanied by large interfering signals—such as $50/60\text{ Hz}$ mains hum, power-supply ripple, and DC thermal drift—that appear equally on both signal leads relative to ground.

A **differential amplifier** has two input terminals ($v_1$ and $v_2$) and amplifies **only the difference** between them ($v_{id} = v_1 - v_2$), while rejecting any signal common to both inputs ($v_{icm} = \frac{v_1 + v_2}{2}$):

$$v_{\text{out}} = A_d (v_1 - v_2) + A_{cm} \left(\frac{v_1 + v_2}{2}\right) = A_d v_{id} + A_{cm} v_{icm}$$

### Why Differential Amplifiers Dominate Analog ICs
1. **Superior Noise & Interference Immunity:** Any external electromagnetic interference coupled equally onto balanced twisted-pair sensor leads appears as a **common-mode signal** $v_{icm}$ and is strongly attenuated ($A_{cm} \to 0$).
2. **Elimination of DC Thermal Drift Without Coupling Capacitors:** As established in Section 15.7, direct-coupled single-ended stages amplify temperature-induced $\Delta V_{BE}$ drift alongside DC signals. In a monolithic differential pair fabricated side-by-side on the same silicon die, matched transistors experience identical temperature changes, so thermal drifts cancel out differentially.
3. **Biasing Without Large Bypass Capacitors:** The common emitter/source node serves as a **virtual AC ground** for differential signals, eliminating bulky bypass capacitors that cannot be integrated on a silicon chip.

---

## 19.2 Basic BJT Differential Pair Topology

The **basic BJT differential pair** (emitter-coupled pair) consists of two perfectly matched transistors $Q_1$ and $Q_2$ with identical collector load resistors $R_{C1} = R_{C2} = R_C$ connected to $+V_{CC}$, and their emitters tied together to a common **tail bias network**—either a large tail resistor $R_{EE}$ connected to $-V_{EE}$ or a constant tail current source $I_{EE}$.

![Figure 19.1](./assets/Figure-19.1.png)
> *Figure 19.1: (a) Basic BJT differential pair biased by tail resistor $R_{EE}$ (or constant tail current source $I_{EE}$) with dual inputs $v_1, v_2$ and differential output $v_{od} = v_{o1} - v_{o2}$, and (b) large-signal DC transfer characteristics ($I_{C1}/I_{EE}$ and $I_{C2}/I_{EE}$ vs. $v_{id}/V_T$) showing complete current steering for $|v_{id}| \gtrsim 4 V_T$.*

### Large-Signal DC Transfer Analysis (Current Steering)
Assuming matched transistors ($I_{S1} = I_{S2} = I_S$, $\alpha_1 = \alpha_2 = \alpha \approx 1$) biased by an ideal tail current source $I_{EE}$ ($I_{E1} + I_{E2} = I_{EE}$), KVL around the base-emitter loop gives $v_{id} = v_1 - v_2 = V_{BE1} - V_{BE2}$. Using $I_{C1} = \alpha I_S e^{V_{BE1}/V_T}$ and $I_{C2} = \alpha I_S e^{V_{BE2}/V_T}$:

$$\frac{I_{C1}}{I_{C2}} = e^{\frac{V_{BE1} - V_{BE2}}{V_T}} = e^{\frac{v_{id}}{V_T}}$$

Combining this ratio with $I_{C1} + I_{C2} = \alpha I_{EE}$ yields the exact **hyperbolic tangent large-signal transfer equations**:

$$I_{C1} = \frac{\alpha I_{EE}}{1 + e^{-v_{id}/V_T}}, \qquad I_{C2} = \frac{\alpha I_{EE}}{1 + e^{+v_{id}/V_T}}$$

Taking the difference of the two collector currents gives:

$$I_{C1} - I_{C2} = \alpha I_{EE} \tanh\left(\frac{v_{id}}{2 V_T}\right)$$

**Key Facts:**
1. **Quiescent Point ($v_{id} = 0$):** Tail current splits equally: $I_{C1Q} = I_{C2Q} = \frac{\alpha I_{EE}}{2} \approx \frac{I_{EE}}{2}$, and $V_{C1Q} = V_{C2Q} = V_{CC} - \frac{\alpha I_{EE}}{2} R_C$.
2. **Linear Amplification Window:** Because $\tanh(x) \approx x$ for $|x| \ll 1$, the BJT differential pair is linear only for small differential inputs satisfying $|v_{id}| \ll 2 V_T \approx 52\text{ mV}$ (typically $|v_{id}| \le 10\text{ mV}$).
3. **Complete Current Steering:** For $|v_{id}| \ge 4 V_T \approx 104\text{ mV}$, over $98\%$ of the tail current $I_{EE}$ steers into one transistor while the other cuts off—the basis of Emitter-Coupled Logic (ECL) and Gilbert-cell analog multipliers.

---

## 19.3 Differential-Mode Operation and Differential Voltage Gain $A_d$

By superposition, any arbitrary pair of input voltages $(v_1, v_2)$ can be decomposed exactly into a pure **differential-mode input** $v_{id}$ and a pure **common-mode input** $v_{icm}$:

$$v_{id} = v_1 - v_2, \qquad v_{icm} = \frac{v_1 + v_2}{2} \iff v_1 = v_{icm} + \frac{v_{id}}{2}, \qquad v_2 = v_{icm} - \frac{v_{id}}{2}$$

![Figure 19.2](./assets/Figure-19.2.png)
> *Figure 19.2: Half-circuit decomposition of a symmetric differential pair: (a) differential-mode half-circuit with the common emitter node grounded (virtual AC ground) for anti-symmetric inputs $\pm v_{id}/2$, and (b) common-mode half-circuit with the tail resistance doubled to $2 R_{EE}$ for symmetric inputs $v_{icm}$.*

### Differential-Mode Half-Circuit Derivation
Apply pure anti-symmetric differential signals $v_1 = +\frac{v_{id}}{2}$ and $v_2 = -\frac{v_{id}}{2}$ ($v_{icm} = 0$):
1. **Virtual AC Ground at Common Emitter Node ($E$):** Because $Q_1$ and $Q_2$ are identical and driven by equal and opposite signals, the emitter current of $Q_1$ increases by $+\Delta i_e$ while the emitter current of $Q_2$ decreases by $-\Delta i_e$. The net signal current entering the tail impedance $R_{EE}$ is $+\Delta i_e - \Delta i_e = 0$, pinning the common emitter node $E$ at **$0\text{ V}$ (virtual AC ground)** regardless of the value of $R_{EE}$!
2. **Single-Ended and Differential Output Voltages:** Because node $E$ is at AC ground, each side reduces to a standard bypassed Common-Emitter half-circuit (with $g_{m1} = g_{m2} = g_m = \frac{I_{CQ}}{V_T}$ and $r_{o1} = r_{o2} = r_o$):
   $$v_{o1} = -g_m (R_C \parallel r_o) \left(+\frac{v_{id}}{2}\right), \qquad v_{o2} = -g_m (R_C \parallel r_o) \left(-\frac{v_{id}}{2}\right) = +g_m (R_C \parallel r_o) \left(\frac{v_{id}}{2}\right)$$
3. **Differential Voltage Gain ($A_d$):**
   * **Differential (Balanced) Output ($v_{od} = v_{o1} - v_{o2}$):**
     $$A_d = \frac{v_{od}}{v_{id}} = \frac{v_{o1} - v_{o2}}{v_{id}} = -g_m (R_C \parallel r_o) \approx -g_m R_C$$
   * **Single-Ended Output ($v_{o1}$ or $v_{o2}$ taken with respect to ground):**
     $$A_{d,\text{SE}} = \frac{v_{o1}}{v_{id}} = -\frac{1}{2} g_m (R_C \parallel r_o) \approx -\frac{1}{2} g_m R_C$$
     *(Taking a single-ended output from a resistive-load differential pair sacrifices half ($6\text{ dB}$) of the differential gain!)*

---

## 19.4 Common-Mode Operation and Common-Mode Voltage Gain $A_{cm}$

Now apply identical in-phase signals $v_1 = v_2 = v_{icm}$ ($v_{id} = 0$) to both inputs:

### Common-Mode Half-Circuit Derivation
1. **Splitting the Tail Impedance ($2 R_{EE}$):** By complete symmetry, $v_{o1} = v_{o2}$ and identical signal currents $i_{e1} = i_{e2} = i_e$ flow down through the common tail resistance $R_{EE}$, producing a common emitter voltage $v_e = (i_{e1} + i_{e2}) R_{EE} = 2 i_e R_{EE}$. Thus, each half-circuit sees an unbypassed emitter resistance equal to **$2 R_{EE}$** (Figure 19.2b).
2. **Common-Mode Gain ($A_{cm}$):**
   * **Differential Output ($v_{od} = v_{o1} - v_{o2}$):** In a perfectly matched differential pair, $v_{o1} = v_{o2}$, so:
     $$A_{cm,\text{diff}} = \frac{v_{o1} - v_{o2}}{v_{icm}} = 0 \quad (\text{ideally})$$
     *(If resistor mismatch $\Delta R_C$ exists between $R_{C1}$ and $R_{C2}$, $A_{cm,\text{diff}} \approx -\frac{\Delta R_C}{2 R_{EE}}$.)*
   * **Single-Ended Output ($v_{o1}$ or $v_{o2}$):** Applying the unbypassed Common-Emitter gain formula (Section 13.3) with $R_E = 2 R_{EE}$ (neglecting $r_o$):
     $$A_{cm,\text{SE}} = \frac{v_{o1}}{v_{icm}} = -\frac{\alpha R_C}{r_e + 2 R_{EE}} \approx -\frac{R_C}{2 R_{EE}} \quad (\text{for } 2 R_{EE} \gg r_e)$$

---


![Figure 19.6](./assets/Figure-19.6.png)
> *Figure 19.6: Differential-mode half-circuit (virtual ground at tail) versus common-mode half-circuit (tail resistor doubled to $2R_{EE}$).*

## 19.5 Common-Mode Rejection Ratio (CMRR) Definition and dB Conversion

The **Common-Mode Rejection Ratio ($\text{CMRR}$)** is the fundamental figure of merit quantifying a differential amplifier's ability to amplify differential signals while rejecting common-mode interference. It is defined as the ratio of the magnitude of differential voltage gain $\vert{}A_d\vert{}$ to the magnitude of common-mode voltage gain $\vert{}A_{cm}\vert{}$:

$$\text{CMRR} = \left\vert{} \frac{A_d}{A_{cm}} \right\vert{}$$

Expressed in **decibels ($\text{dB}$)**:

$$\text{CMRR}_{(\text{dB})} = 20 \log_{10} \left\vert{} \frac{A_d}{A_{cm}} \right\vert{} = A_{d(\text{dB})} - A_{cm(\text{dB})}$$

### Evaluation for Single-Ended Output BJT Differential Pair
Dividing $\vert{}A_{d,\text{SE}}\vert{} = \frac{\alpha R_C}{2 r_e}$ by $\vert{}A_{cm,\text{SE}}\vert{} = \frac{\alpha R_C}{r_e + 2 R_{EE}}$ yields:

$$\text{CMRR} = \frac{\alpha R_C / (2 r_e)}{\alpha R_C / (r_e + 2 R_{EE})} = \frac{r_e + 2 R_{EE}}{2 r_e} = \frac{1}{2} + \frac{R_{EE}}{r_e} \approx \frac{R_{EE}}{r_e} = g_m R_{EE}$$

*(Note: When $r_o$ is finite, the common-mode resistance looking into the collector also includes the Early-effect path through $r_o$, bounding maximum achievable single-ended CMRR to $\approx \frac{g_m r_o}{2}$ unless a differential output or active mirror load is used.)*

---

## 19.6 Techniques to Improve CMRR: Constant-Current Source Biasing (Tail Current)

From $\text{CMRR} \approx g_m R_{EE}$, maximizing $\text{CMRR}$ requires maximizing the small-signal AC tail resistance $R_{EE}$ without starving the transistors of DC bias current $I_{EE}$.

1. **Limitation of a Passive Tail Resistor ($R_{EE}$):**
   Increasing a passive resistor $R_{EE}$ for a fixed bias current $I_{EE}$ requires a proportionally larger negative power supply $V_{EE} = I_{EE} R_{EE} + V_{BE}$, which rapidly becomes impractical.
2. **Constant-Current Source Biasing (Active Tail Sink):**
   Replacing $R_{EE}$ with a **BJT or MOSFET constant-current source** (current mirror, Section 20) provides the required DC bias current $I_{EE}$ at a low voltage drop ($V_{CE,\text{sat}}$ or $V_{OV} \approx 0.2\text{ V}$), while presenting an **extremely high incremental AC output resistance** $R_{EE} = r_{o,\text{tail}}$ (tens of $\text{k}\Omega$ to $\text{M}\Omega$):
   $$\text{CMRR} \approx g_m r_{o,\text{tail}}$$
3. **Cascode Tail Current Source:**
   Using a **cascode current mirror** boosts $R_{EE}$ further to $g_m r_o^2$ (or $\beta r_o$), pushing $\text{CMRR}$ above $100\text{–}120\text{ dB}$ in precision instrumentation amplifiers.

---


![Figure 19.5](./assets/Figure-19.5.png)
> *Figure 19.5: Differential amplifier tail current-source biasing (replacing $R_{EE}$ with a BJT/MOSFET current source) to boost $R_{EE}$ and maximize CMRR.*

## 19.7 MOSFET Differential Pair: DC Transfer Characteristics, Small-Signal $A_d$, $A_{cm}$, and CMRR

Replacing the two BJTs with a matched pair of enhancement MOSFETs ($M_1, M_2$ with identical aspect ratios $(W/L)_1 = (W/L)_2 = W/L$ and threshold voltages $V_{tn1} = V_{tn2} = V_{tn}$) biased by a tail current source $I_{SS}$ forms the **MOSFET differential pair**—the input stage of virtually all CMOS operational amplifiers.

![Figure 19.3](./assets/Figure-19.3.png)
> *Figure 19.3: (a) Basic NMOS differential pair with matched drain resistors $R_D$ and tail current source $I_{SS}$, and (b) large-signal DC current-steering transfer curves ($i_{D1}/I_{SS}$ and $i_{D2}/I_{SS}$ vs. $v_{id}/V_{OV}$) illustrating complete current steering at $|v_{id}| = \sqrt{2}\,V_{OV}$.*

### 1. Large-Signal DC Transfer Characteristics
With $i_{D1} + i_{D2} = I_{SS}$ and $v_{id} = v_{GS1} - v_{GS2}$, using $v_{GS} = V_{tn} + \sqrt{\frac{2 i_D}{K_n}}$ (where $K_n = \mu_n C_{\text{ox}} \frac{W}{L}$):

$$\sqrt{i_{D1}} - \sqrt{i_{D2}} = \sqrt{\frac{K_n}{2}}\,v_{id}$$

Squaring and solving simultaneously with $i_{D1} + i_{D2} = I_{SS}$ yields the exact **MOSFET differential pair current equations**:

$$i_{D1} = \frac{I_{SS}}{2} + \frac{K_n}{4} v_{id} \sqrt{\frac{4 I_{SS}}{K_n} - v_{id}^2}, \qquad i_{D2} = \frac{I_{SS}}{2} - \frac{K_n}{4} v_{id} \sqrt{\frac{4 I_{SS}}{K_n} - v_{id}^2}$$

Letting $V_{OV} = \sqrt{\frac{I_{SS}}{K_n}}$ denote the quiescent overdrive voltage at $v_{id} = 0$ (where $I_{D1Q} = I_{D2Q} = \frac{I_{SS}}{2}$):
- **Complete Current Steering Threshold:** Unlike the BJT (which steers exponentially at $\pm 4 V_T \approx 104\text{ mV}$), a MOSFET differential pair steers $100\%$ of $I_{SS}$ into one transistor at a sharp, finite differential input voltage:
  $$\vert{}v_{id}\vert{}_{\max} = \sqrt{2}\,V_{OV} = \sqrt{\frac{2 I_{SS}}{K_n}}$$
- **Adjustable Linearity:** By designing for a larger $V_{OV}$ (smaller $W/L$ or larger $I_{SS}$), the linear input range of a MOSFET differential pair can be made much wider than that of a BJT pair.

### 2. Small-Signal $A_d$, $A_{cm}$, and $\text{CMRR}$ ($g_m = \frac{I_{SS}}{V_{OV}}$)
Applying half-circuit analysis (with tail source output resistance $R_{SS}$):
- **Differential-Mode Voltage Gain:**
  $$A_{d,\text{diff}} = \frac{v_{od}}{v_{id}} = -g_m (R_D \parallel r_o), \qquad A_{d,\text{SE}} = \frac{v_{o1}}{v_{id}} = -\frac{1}{2} g_m (R_D \parallel r_o)$$
- **Common-Mode Voltage Gain (Single-Ended Output):**
  $$A_{cm,\text{SE}} = \frac{v_{o1}}{v_{icm}} = -\frac{R_D}{2 R_{SS} + \frac{1}{g_m}} \approx -\frac{R_D}{2 R_{SS}} \quad (\text{for } 2 g_m R_{SS} \gg 1)$$
- **Common-Mode Rejection Ratio (Single-Ended Output):**
  $$\text{CMRR} = \left\vert{} \frac{A_{d,\text{SE}}}{A_{cm,\text{SE}}} \right\vert{} \approx \frac{\frac{1}{2} g_m R_D}{R_D / (2 R_{SS})} = g_m R_{SS}$$

---

## 19.8 Differential Input Impedance and Common-Mode Input Impedance

### 1. Differential Input Resistance ($R_{id}$)
Apply a differential input voltage $v_{id}$ directly between the two input terminals ($v_1 = +v_{id}/2$, $v_2 = -v_{id}/2$):
- **BJT Differential Pair:** Because the common emitter node is a virtual AC ground, the input current entering Base 1 and leaving Base 2 traverses $r_{\pi 1}$ and $r_{\pi 2}$ in series:
  $$R_{id} = \frac{v_{id}}{i_{b1}} = r_{\pi 1} + r_{\pi 2} = 2 r_\pi = \frac{2 \beta V_T}{I_{CQ}} = \frac{4 \beta V_T}{I_{EE}}$$
- **MOSFET Differential Pair:** Since $i_{g1} = i_{g2} = 0$ at low frequencies:
  $$R_{id} \to \infty$$

### 2. Common-Mode Input Resistance ($R_{icm}$)
Apply a common-mode input voltage $v_{icm}$ simultaneously to both inputs tied together ($v_1 = v_2 = v_{icm}$):
- **BJT Differential Pair:** In the common-mode half-circuit (with tail resistance $2 R_{EE}$), the input resistance looking into *each* base is $R_{icm,\text{half}} = r_\pi + (\beta + 1)(2 R_{EE}) \approx 2 \beta R_{EE}$. Because both bases are driven in parallel by $v_{icm}$, the total common-mode input resistance is half of one half-circuit:
  $$R_{icm} = \frac{1}{2} \left[ r_\pi + (\beta + 1)(2 R_{EE}) \right] = \frac{r_\pi}{2} + (\beta + 1) R_{EE} \approx \beta R_{EE}$$
  *(When $r_o$ is finite, the collector-base resistance $r_\mu \approx \beta r_o$ also appears in parallel with $R_{icm}$.)*
- **MOSFET Differential Pair:**
  $$R_{icm} \to \infty$$

---

## 19.9 Differential Pair with Active Load (Current Mirror Load) for High Gain and Single-Ended Output

Most operational amplifiers require a **single-ended output** referenced to ground to drive subsequent gain and output stages. As shown in Section 19.3, taking a single-ended output from a passively loaded differential pair wastes $50\%$ of the signal gain ($A_{d,\text{SE}} = -\frac{1}{2} g_m R_C$) and leaves a large common-mode feedthrough ($A_{cm,\text{SE}} \ne 0$).

Replacing the two passive collector/drain resistors with an **active current-mirror load** ($Q_3, Q_4$ in BJT or $M_3, M_4$ in CMOS) solves both problems simultaneously!

![Figure 19.4](./assets/Figure-19.4.png)
> *Figure 19.4: (a) BJT differential pair with PNP current-mirror active load ($Q_3, Q_4$) and (b) NMOS differential pair with PMOS current-mirror active load ($M_3, M_4$), illustrating differential-to-single-ended conversion delivering full differential gain $A_d = g_{m1}(r_{o2} \parallel r_{o4})$ at a single-ended output.*

### Differential-to-Single-Ended Conversion Mechanism (MOSFET or BJT)
Consider the NMOS differential pair ($M_1, M_2$) loaded by a PMOS current mirror ($M_3$ diode-connected, $M_4$ mirror output):
1. **Differential Input Action:** Applying $+v_{id}/2$ to $M_1$ and $-v_{id}/2$ to $M_2$ increases $M_1$'s downward drain current by $\Delta i_d = g_{m1}\frac{v_{id}}{2}$ and decreases $M_2$'s downward drain current by $\Delta i_d = g_{m1}\frac{v_{id}}{2}$.
2. **Current Mirror Action:** The diode-connected transistor $M_3$ conducts the increased current $I_{SS}/2 + \Delta i_d$ and **mirrors** an identical downward current $I_{SS}/2 + \Delta i_d$ out of $M_4$'s drain into the output node.
3. **Current Summing at the Single-Ended Output Node ($v_{\text{out}}$):** At the drain of $M_2$/$M_4$, $M_4$ pushes $+\Delta i_d$ *into* the output node while $M_2$ pulls $-\Delta i_d$ *out* of the output node (i.e., $M_2$ sinks $\Delta i_d$ less than quiescent, contributing another $+\Delta i_d$ into the output node!). Thus, the **entire differential signal current** $i_{\text{out}} = 2 \Delta i_d = g_{m1} v_{id}$ flows into the high output resistance $R_{\text{out}} = r_{o2} \parallel r_{o4}$:
   $$A_d = \frac{v_{\text{out}}}{v_{id}} = g_{m1} (r_{o2} \parallel r_{o4})$$
4. **Common-Mode Cancellation:** Under a common-mode input $v_{icm}$, equal currents flow in $M_1$ and $M_2$; $M_4$ mirrors $M_3$'s current and cancels $M_2$'s current change at the output node, yielding **$A_{cm} \approx 0$** even at a single-ended output!

---

## 19.10 Non-Ideal Characteristics: DC Offset Voltage, Input Bias Current, Input Offset Current

In practical differential amplifiers, tiny lithographic mismatches in transistor area ($W/L$ or emitter area $A_E$), doping concentration ($V_{tn}$ or $I_S$), and load resistors ($R_{C1} \ne R_{C2}$) create three DC input imperfections:

### 1. Input Offset Voltage ($V_{OS}$)
* **Definition:** When both input terminals are shorted directly to ground ($v_1 = v_2 = 0$), device mismatches cause a non-zero DC error voltage at the output. The **input offset voltage** $V_{OS}$ is the small differential DC voltage that must be applied between the two inputs to force the DC output voltage back to zero.
* **BJT Differential Pair Mismatch Formula:**
  $$V_{OS} = V_T \left( \frac{\Delta R_C}{R_C} + \frac{\Delta I_S}{I_S} \right)$$
  *(Typically $0.5\text{ mV}\text{ to }5\text{ mV}$ for BJT pairs.)*
* **MOSFET Differential Pair Mismatch Formula:**
  $$V_{OS} = \Delta V_{tn} + \frac{V_{OV}}{2} \left( \frac{\Delta R_D}{R_D} + \frac{\Delta (W/L)}{W/L} \right)$$
  *(Typically $2\text{ mV}\text{ to }15\text{ mV}$ for CMOS pairs—notice that biasing at small $V_{OV}$ minimizes geometry-mismatch offset.)*

### 2. Input Bias Current ($I_B$)
* **Definition:** The average of the two DC quiescent currents entering the two input terminals when the output is at zero:
  $$I_B = \frac{I_{B1} + I_{B2}}{2}$$
  * **BJT Differential Pair:** $I_B \approx \frac{I_{EE}}{2\beta}$ (typically $10\text{ nA}\text{ to }500\text{ nA}$).
  * **MOSFET / JFET Differential Pair:** $I_B \approx 0$ ($\text{fA}\text{ to }\text{pA}$ gate leakage).

### 3. Input Offset Current ($I_{OS}$)
* **Definition:** The magnitude of the difference between the two DC input bias currents caused by $\beta_1 \ne \beta_2$ mismatch:
  $$I_{OS} = \vert{}I_{B1} - I_{B2}\vert{} \approx I_B \left( \frac{\Delta \beta}{\beta} \right)$$
  *(Typically $10\%$ to $20\%$ of $I_B$ in BJT input stages.)*

---

![Figure 19.7](./assets/Figure-19.7.png)
> *Figure 19.7: Non-ideal differential amplifier model showing input offset voltage $V_{OS}$, input bias currents $I_{B1}, I_{B2}$, and input offset current $I_{OS}$.*


[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[18-Power-Amplifiers-Large-Signal-Amplifiers|← Previous]] | [[20-IC-Biasing-Current-Mirrors-and-Active-Loads|Next →]] | [[CHEATSHEET|Cheat Sheet]]
