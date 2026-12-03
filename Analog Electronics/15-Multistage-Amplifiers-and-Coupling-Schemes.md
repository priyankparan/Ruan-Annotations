---
subject: "Analog Electronics"
topic: 15
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[14-MOSFET-Single-Stage-Amplifiers|← Previous]] | [[16-Amplifier-Frequency-Response|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 15. Multistage Amplifiers and Coupling Schemes

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Multistage Amplifiers))
    Cascading Principles
      Need for Multistage Gain
      Inter-Stage Loading Effect
      Overall Gain and Impedances
    Coupling Schemes
      RC-Coupled Amplifier
      Transformer-Coupled Amplifier
      Direct-Coupled Amplifier
    Compound Topologies
      Cascode CE-CB and CS-CG
      Darlington Pair CC-CC
      Sziklai Complementary Pair
    Comparison
      Coupling Method Trade-Offs
```

## 15.1 Need for Multistage Amplification

A single-stage BJT or MOSFET amplifier is rarely able to satisfy all specifications of a practical electronic system simultaneously—such as high voltage gain ($60\text{–}100\text{ dB}$), very high input resistance ($> 100\text{ k}\Omega$), very low output resistance ($< 50\text{ }\Omega$), wide bandwidth, and large undistorted output power swing.

### Fundamental Limitations of a Single Stage
1. **Insufficient Gain:** Increasing load resistance $R_C$ or $R_D$ to raise single-stage voltage gain ($A_v \approx -g_m R_C$) forces a larger DC voltage drop $I_{CQ} R_C$, pushing the transistor toward saturation or requiring impractically high supply voltages.
2. **Conflicting Impedance Requirements:** A high-gain CE or CS stage has moderate-to-high output resistance ($R_{\text{out}} \approx R_C$ or $R_D$), causing severe signal attenuation when driving low-impedance loads (such as an $8\text{ }\Omega$ loudspeaker or $50\text{ }\Omega$ coaxial cable).
3. **Functional Partitioning:** Cascading multiple specialized stages solves these trade-offs cleanly by assigning distinct roles to each stage:
   - **Input Stage:** High input impedance ($R_{\text{in}}$) and low noise (e.g., CC, CD, or differential pair).
   - **Intermediate Gain Stage(s):** High voltage amplification (e.g., CE, CS, or cascode).
   - **Output Buffer / Power Stage:** Low output impedance ($R_{\text{out}}$) and high current drive (e.g., CC emitter follower, CD source follower, or Class AB push-pull stage).

---

## 15.2 Cascading of Amplifier Stages

**Cascading** connects $N$ amplifier stages in series such that the output port of Stage $1$ feeds the input port of Stage $2$, the output of Stage $2$ feeds Stage $3$, and so on, up to Stage $N$ driving the external load $R_L$.

![Figure 15.1](./assets/Figure-15.1.png)
> *Figure 15.1: Block-level two-port cascade of* $N$ *amplifier stages between signal source* $(v_s, R_{\text{sig}})$ *and external load* $R_L$*, illustrating inter-stage voltage division between output resistance* $R_{\text{out},k}$ *and the subsequent stage's input resistance* $R_{\text{in},k+1}$*.*

### Signal Flow and Phase Relationship
- Each stage $k$ ($k = 1, 2, \dots, N$) is modeled by its unilateral small-signal two-port parameters: input resistance $R_{\text{in},k}$, open-circuit (unloaded) voltage gain $A_{vo,k}$, and output resistance $R_{\text{out},k}$.
- **Net Phase Shift:** Because the overall voltage gain is the product of individual stage gains, an **even number** of inverting (CE/CS) stages yields a **non-inverting** ($0^\circ$) overall output, whereas an **odd number** of inverting stages yields an **inverting** ($180^\circ$) overall output.

---

## 15.3 Loading Effect Between Cascaded Stages

When Stage $k$ is connected to Stage $k+1$, the input resistance $R_{\text{in},k+1}$ of Stage $k+1$ acts as the effective AC load resistance $R_{L,k}$ for Stage $k$:

$$R_{L,k} = R_{\text{in},k+1}$$

### Impact on Stage Gain
The **loaded voltage gain** $A_{v,k}$ of Stage $k$ is reduced below its unloaded open-circuit gain $A_{vo,k}$ by the inter-stage voltage divider formed by $R_{\text{out},k}$ and $R_{\text{in},k+1}$:

$$A_{v,k} = \frac{v_{\text{in},k+1}}{v_{\text{in},k}} = A_{vo,k} \left( \frac{R_{\text{in},k+1}}{R_{\text{out},k} + R_{\text{in},k+1}} \right)$$

For the final stage ($k = N$) connected to external load $R_L$:

$$A_{v,N} = \frac{v_{\text{out}}}{v_{\text{in},N}} = A_{vo,N} \left( \frac{R_L}{R_{\text{out},N} + R_L} \right)$$

> [!important] Key Fact
> Inter-stage loading can drastically degrade gain if a stage with high $R_{\text{out}}$ (such as a CE collector at $5\text{ k}\Omega$) directly drives a low-$R_{\text{in}}$ stage (such as a bypassed CE base with $r_\pi = 1\text{ k}\Omega$), losing over $83\%$ of the open-circuit gain! Inserting a high-$R_{\text{in}}$ buffer (CC/CD) or using FET stages ($R_{\text{in}} \to \infty$) eliminates inter-stage loading.

---


![Figure 15.8](./assets/Figure-15.8.png)
> *Figure 15.8: Two-stage cascaded amplifier equivalent model illustrating interstage loading ($R_{out1}$ forming a voltage divider with $R_{in2}$).*

## 15.4 Overall Voltage Gain, Current Gain, Input Impedance, Output Impedance

For an $N$-stage cascaded amplifier (with unilateral stages where reverse transmission is negligible):

1. **Overall Terminal Voltage Gain ($A_v$):**
   The product of the **loaded** voltage gains of all $N$ stages:
   $$A_v = \frac{v_{\text{out}}}{v_{\text{in},1}} = \prod_{k=1}^{N} A_{v,k} = A_{v,1} \cdot A_{v,2} \cdots A_{v,N}$$
   In decibels ($\text{dB}$), multiplication becomes addition:
   $$A_{v(\text{dB})} = 20 \log_{10} |A_v| = \sum_{k=1}^{N} 20 \log_{10} |A_{v,k}|$$

2. **Overall Source-to-Load Voltage Gain ($G_v$):**
   Including input voltage division with source resistance $R_{\text{sig}}$:
   $$G_v = \frac{v_{\text{out}}}{v_s} = \left( \frac{R_{\text{in},1}}{R_{\text{in},1} + R_{\text{sig}}} \right) A_v$$

3. **Overall Input Impedance ($R_{\text{in}}$):**
   Determined solely by the first stage (provided Stage 1 is unilateral):
   $$R_{\text{in}} = R_{\text{in},1}$$
   *(Exception: If Stage 1 is a CC emitter follower, its* $R_{\text{in},1}$ *depends on its emitter load* $R_{\text{in},2}$*.)*

4. **Overall Output Impedance ($R_{\text{out}}$):**
   Determined by the final stage looking back into its output terminals (with $v_s = 0$):
   $$R_{\text{out}} = R_{\text{out},N}$$
   *(Exception: If Stage* $N$ *is a CC emitter follower, its* $R_{\text{out},N}$ *depends on* $R_{\text{out},N-1}$ *of the preceding stage via* $r_e + \frac{R_{\text{out},N-1}}{\beta + 1}$*.)*

5. **Overall Current Gain ($A_i$):**
   Related to overall voltage gain by the universal two-port identity:
   $$A_i = \frac{i_L}{i_{\text{in},1}} = A_v \left( \frac{R_{\text{in}}}{R_L} \right)$$

---

## 15.5 RC-Coupled Amplifier: Circuit, Operation, Frequency Response, Advantages, Disadvantages

In an **RC-coupled multistage amplifier**, successive gain stages (typically CE or CS stages) are interconnected via a **coupling capacitor** $C_C$ connected between the output (collector/drain) of Stage 1 and the input (base/gate) biasing network of Stage 2.

![Figure 15.2](./assets/Figure-15.2.png)
> *Figure 15.2: (a) Two-stage RC-coupled BJT Common-Emitter amplifier showing inter-stage coupling capacitor* $C_{C2}$ *and emitter bypass capacitors* $C_{E1}, C_{E2}$*, and (b) midband small-signal equivalent circuit illustrating how* $R_{C1}$ *appears in parallel with* $R_{B2} = R_{12} \parallel R_{22}$ *and* $r_{\pi 2}$*.*

### Circuit Operation and Midband Gain
- **DC Isolation:** Capacitor $C_{C2}$ blocks the high DC collector voltage $V_{CQ1}$ of Stage 1 from disturbing the DC base bias voltage $V_{BQ2}$ of Stage 2, allowing each stage's Q-point to be designed independently.
- **Midband AC Coupling:** In the midband frequency range, $C_{C2}$ acts as a short circuit. The effective AC load seen by Stage 1's collector is:
  $$R'_{L1} = R_{C1} \parallel R_{12} \parallel R_{22} \parallel r_{\pi 2}$$
  giving Stage 1 loaded gain $A_{v1} = -g_{m1} R'_{L1}$ and Stage 2 loaded gain $A_{v2} = -g_{m2} (R_{C2} \parallel R_L)$, with overall non-inverting gain $A_v = A_{v1} A_{v2}$.

### Frequency Response Characteristics
- **Low-Frequency Roll-Off ($f < f_L$):** Coupling capacitors ($C_{C1}, C_{C2}, C_{C3}$) and emitter bypass capacitors ($C_{E1}, C_{E2}$) present rising capacitive reactance $X_C = \frac{1}{2\pi f C}$, attenuating low-frequency signals down to DC ($0\text{ Hz}$ gain $= 0$).
- **Midband Flat Region ($f_L < f < f_H$):** All coupling/bypass capacitors behave as shorts while internal transistor junction capacitances behave as opens, yielding constant gain.
- **High-Frequency Roll-Off ($f > f_H$):** Internal parasitic capacitances ($C_{be}, C_{bc}$ or $C_{gs}, C_{gd}$) and stray wiring capacitances shunt high-frequency signals to ground, causing gain to drop at $-20\text{ dB/decade}$ per dominant pole.

### Advantages and Disadvantages
- **Advantages:** Low cost, compact size (no bulky magnetic cores), flat gain across the entire audio/midband spectrum, and complete DC bias isolation between stages.
- **Disadvantages:** Cannot amplify DC or ultra-low-frequency signals ($f < f_L$); poor impedance matching into low-resistance loads ($R_L \ll R_C$); unsuitable for monolithic IC fabrication because large coupling/bypass capacitors consume excessive silicon die area.

---

## 15.6 Transformer-Coupled Amplifier: Circuit, Impedance Matching, Efficiency, Frequency Response

In a **transformer-coupled amplifier**, an iron-core or ferrite-core step-down/step-up transformer replaces the collector load resistor $R_C$ and inter-stage coupling capacitor $C_C$. The primary winding connects to the collector of Stage 1 and the secondary winding connects directly across the base-emitter junction of Stage 2 (or across the load $R_L$).

![Figure 15.3](./assets/Figure-15.3.png)
> *Figure 15.3: (a) Transformer-coupled amplifier stage with turns ratio* $N_1 : N_2$ *driving load* $R_L$*, and (b) reflected AC load resistance* $R'_L = (N_1/N_2)^2 R_L$ *and DC vs. AC load lines illustrating zero DC drop across the primary winding.*

### Impedance Matching Property
For an ideal transformer with primary-to-secondary turns ratio $a = \frac{N_1}{N_2}$, voltage and current transform as $v_1 = a v_2$ and $i_1 = \frac{i_2}{a}$. Consequently, a secondary load resistance $R_L$ appears at the primary terminals as a **reflected AC load resistance**:

$$R'_L = \left(\frac{N_1}{N_2}\right)^2 R_L = a^2 R_L$$

By selecting $a = \sqrt{\frac{R_{\text{out}}}{R_L}}$, maximum power transfer ($R'_L = R_{\text{out}}$) is achieved even when driving very low-impedance loads (e.g., matching a $2\text{ k}\Omega$ transistor collector to an $8\text{ }\Omega$ speaker using $a = \sqrt{2000/8} \approx 15.8 : 1$).

### High Collector Efficiency
Because the transformer primary winding has virtually zero DC resistance ($R_{\text{dc}} \approx 0$), the quiescent collector voltage sits at $V_{CEQ} \approx V_{CC}$ with zero DC power wasted in a collector resistor, boosting theoretical Class A power efficiency from $25\%$ to **$50\%$** (and enabling output swings up to $2 V_{CC}$).

### Frequency Response and Disadvantages
- **Frequency Response:** Gain drops at **low frequencies** because primary magnetizing reactance $X_{Lm} = 2\pi f L_m$ shunts the signal, and drops at **high frequencies** due to winding leakage inductance and inter-winding stray capacitance (often exhibiting a resonant peak before rolling off).
- **Disadvantages:** Bulky, heavy, expensive, susceptible to magnetic hum pickup, nonlinear core saturation, and impossible to integrate onto a silicon chip.

---

## 15.7 Direct-Coupled Amplifier: Circuit, DC Drift Problem, Application in ICs

In a **direct-coupled (DC-coupled) amplifier**, the output terminal of Stage 1 is wired **directly** to the input terminal of Stage 2 without any coupling capacitors or transformers, enabling amplification all the way down to **DC ($0\text{ Hz}$)**.

![Figure 15.4](./assets/Figure-15.4.png)
> *Figure 15.4: Two-stage direct-coupled NPN-PNP complementary amplifier cascade, illustrating DC level shifting without coupling capacitors to enable amplification down to* $0\text{ Hz}$*.*

### DC Level Shifting and Complementary Cascades
- Because Stage 1's collector sits at a positive DC potential $V_{C1} > 0$, directly connecting an identical NPN Stage 2 would forward-bias Stage 2's collector-base junction unless its emitter is elevated via a resistor/Zener level shifter or a **complementary PNP second stage** is used (where $V_{C1}$ biases the PNP base downward relative to $+V_{CC}$).

### The DC Drift Problem
- **Cause:** Because every stage has full gain at $f = 0\text{ Hz}$, any small thermal drift in the first stage's DC operating point—caused by $\Delta V_{BE} \approx -2\text{ mV}/^\circ\text{C}$, $\Delta I_{CO}$, or supply ripple—is indistinguishable from a true DC input signal and gets **amplified by all subsequent stages** ($A_{v,\text{total}}$), saturating the output stage.
- **Solution:** Differential amplifier topologies (Section 19) cancel first-order thermal drift via matched transistor pairs on the same silicon die.

### Application in Integrated Circuits (ICs)
- Because monolithic silicon ICs cannot fabricate large microfarad coupling or bypass capacitors, **virtually all operational amplifiers and analog ICs are direct-coupled**.

---

## 15.8 Cascode Configuration (CE-CB / CS-CG): High Bandwidth, Reduced Miller Effect, High $R_{\text{out}}$

The **cascode amplifier** is a two-transistor compound stage formed by cascading a **Common-Emitter (CE)** [or **Common-Source (CS)**] input stage directly into a **Common-Base (CB)** [or **Common-Gate (CG)**] output stage.

![Figure 15.5](./assets/Figure-15.5.png)
> *Figure 15.5: (a) BJT CE-CB cascode amplifier and (b) MOSFET CS-CG cascode amplifier, illustrating how the upper CB/CG stage clamps the drain/collector voltage swing of the lower CE/CS stage to suppress Miller capacitance multiplication and boost output resistance.*

### Operating Principle and Three Major Advantages
Consider the MOSFET CS-CG cascode ($M_1$ = CS input device, $M_2$ = CG upper device with gate held at fixed DC bias $V_{\text{BIAS}}$) or BJT CE-CB cascode ($Q_1$ = CE, $Q_2$ = CB):

1. **Elimination of Miller Capacitance Multiplication (Ultra-Wide Bandwidth):**
   - In a standalone CE/CS stage with large voltage gain $-A_v$, the feedback capacitance ($C_{bc}$ or $C_{gd}$) is multiplied at the input by $(1 + |A_v|)$ (Miller's theorem, Section 16), severely limiting high-frequency bandwidth.
   - In a cascode, the load seen by $Q_1$'s collector ($M_1$'s drain) is the low input resistance of the CB/CG stage ($R_{\text{in}2} = r_{e2} = \frac{1}{g_{m2}}$). Because $g_{m1} \approx g_{m2}$, the voltage gain across the lower transistor is only:
     $$A_{v1} = -g_{m1} \left(\frac{1}{g_{m2}}\right) \approx -1$$
   - Consequently, the Miller multiplication factor drops from $(1 + |A_v|)$ down to **$1 - (-1) = 2$**, extending the upper cutoff frequency $f_H$ dramatically while preserving the full voltage gain $A_v \approx -g_{m1} R'_L$ at the upper collector/drain!

2. **Very High Output Resistance ($R_{\text{out}}$):**
   - Looking into the collector/drain of the upper transistor $Q_2$ ($M_2$), the lower transistor $Q_1$ ($M_1$) acts as an emitter/source degeneration resistance equal to $r_{o1}$, multiplying the intrinsic output resistance by the intrinsic gain of the upper device:
     $$R_{\text{out,cascode}} \approx g_{m2} r_{o2} r_{o1} \quad (\text{MOSFET}), \qquad R_{\text{out,cascode}} \approx \beta_2 r_{o2} \quad (\text{BJT, limited by } r_{\pi 2})$$
   - This makes cascode stages ideal as **active loads** and **precision current mirrors** in analog ICs (Section 20).

3. **Higher Breakdown Voltage Handling:**
   - The total supply voltage is shared across two stacked transistors in series, doubling safe high-voltage operating capability.

---

## 15.9 Darlington Pair (CC-CC): Extremely High Current Gain and Input Resistance, $V_{BE}$ Penalty

The **Darlington pair** is a two-transistor compound configuration in which the **emitter** of the first transistor ($Q_1$) is directly connected to the **base** of the second transistor ($Q_2$), and both collectors are tied together ($C = C_1 = C_2$), forming a CC-CC cascade that behaves externally like a single super-$\beta$ three-terminal transistor ($B_1, C, E_2$).

![Figure 15.6](./assets/Figure-15.6.png)
> *Figure 15.6: Compound BJT configurations: (a) NPN Darlington pair (CC-CC) providing effective current gain* $\beta_D \approx \beta_1 \beta_2$ *and* $2 V_{BE}$ *turn-on drop, and (b) Sziklai (complementary feedback) pair combining an NPN and PNP transistor with a single* $1 V_{BE}$ *turn-on drop.*

### Derivation of Effective Parameters

1. **Composite Current Gain ($\beta_D$):**
   The emitter current of $Q_1$ feeds directly into the base of $Q_2$ ($I_{B2} = I_{E1} = (\beta_1 + 1)I_{B1}$). Summing both collector currents:
   $$I_C = I_{C1} + I_{C2} = \beta_1 I_{B1} + \beta_2 I_{B2} = \beta_1 I_{B1} + \beta_2 (\beta_1 + 1) I_{B1}$$
   Dividing by $I_{B1}$ gives the exact composite current gain $\beta_D$:
   $$\beta_D = \frac{I_C}{I_{B1}} = \beta_1 \beta_2 + \beta_1 + \beta_2 \approx \beta_1 \beta_2$$
   *(For two transistors with* $\beta = 100$*,* $\beta_D \approx 10,000$*!)*

2. **Extremely High Input Resistance ($R_{\text{in}}$):**
   When used as an emitter follower with emitter load $R_E$, the input resistance looking into $B_1$ is:
   $$R_{\text{in}} = r_{\pi 1} + (\beta_1 + 1)\left[ r_{\pi 2} + (\beta_2 + 1)R_E \right] \approx \beta_1 \beta_2 R_E$$
   reaching megaohm levels even with modest emitter resistors.

3. **Double Base-Emitter Voltage Penalty ($2 V_{BE}$) and Leakage Multiplication:**
   - **Turn-On Voltage Drop:** Because two base-emitter junctions are connected in series between $B_1$ and $E_2$, the composite turn-on voltage doubles to:
     $$V_{BE,\text{Darlington}} = V_{BE1} + V_{BE2} \approx 1.4\text{ V} \quad (\text{for Silicon})$$
   - **Thermal Drift & Leakage:** Both $V_{BE}$ temperature drift ($\approx -4\text{ mV}/^\circ\text{C}$) and collector-base leakage current ($I_{CEO} \approx \beta_1 \beta_2 I_{CBO1}$) are multiplied, and $Q_1$ operates at a much lower current than $Q_2$ ($I_{C1} \approx I_{C2}/\beta_2$), reducing $Q_1$'s bandwidth. Adding a bleed resistor between $B_2$ and $E_2$ speeds up turn-off and reduces leakage.

---

## 15.10 Sziklai Pair (Compound PNP-NPN Transistor)

The **Sziklai pair** (also called the **complementary Darlington** or **compound feedback pair**, Figure 15.6b) combines one **NPN** transistor ($Q_1$) and one **PNP** transistor ($Q_2$) in a local negative-feedback loop:
- The emitter of $Q_1$ (NPN) serves as the composite emitter ($E$), its base serves as the composite base ($B$), and its collector drives the base of $Q_2$ (PNP). The collector of $Q_2$ connects directly to $Q_1$'s emitter, while $Q_2$'s emitter serves as the composite collector ($C$).
- **Polarity Rule:** The composite device has the **same terminal polarity as the input transistor $Q_1$** (an NPN $Q_1$ driving a PNP $Q_2$ behaves as a high-gain NPN; a PNP $Q_1$ driving an NPN $Q_2$ behaves as a high-gain PNP).

### Key Advantages Over the Standard Darlington Pair
1. **Composite Current Gain:**
   $$\beta_{\text{Sziklai}} = \beta_1 \beta_2 + \beta_1 \approx \beta_1 \beta_2$$
2. **Single Base-Emitter Turn-On Drop ($1 V_{BE}$ Instead of $2 V_{BE}$):**
   Because only $Q_1$'s base-emitter junction lies in series between the composite base and composite emitter terminals, the turn-on threshold is only:
   $$V_{BE,\text{Sziklai}} = V_{BE1} \approx 0.7\text{ V} \quad (\text{half that of a Darlington pair!})$$
3. **Superior Thermal Stability and Linearity:**
   Because the high-current output transistor $Q_2$'s base-emitter junction lies outside the input control loop, output heating in $Q_2$ does not directly shift the composite $V_{BE}$ threshold—making Sziklai pairs popular in **quasi-complementary Class AB audio power output stages** (Section 18).

---


![Figure 15.7](./assets/Figure-15.7.png)
> *Figure 15.7: Sziklai pair (complementary compound PNP-NPN) transistor connection and its equivalent single high-$\\beta$ transistor representation.*

## 15.11 Comparison of Coupling Methods

| Coupling Scheme | Low-Frequency Response | Impedance Matching | DC Bias Isolation | Size, Cost & IC Compatibility | Primary Applications |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RC Coupling** | Poor below $f_L$ (blocked by $C_C$) | Poor (no turns-ratio transformation) | **Complete** (blocks DC completely) | Compact, low cost; **not** suitable for monolithic ICs | Discrete audio & general-purpose AC voltage amplifiers |
| **Transformer Coupling** | Poor at DC and very low frequencies | **Excellent** ($R'_L = (N_1/N_2)^2 R_L$) | **Complete** (galvanic isolation) | Bulky, heavy, expensive; impossible in ICs | RF tuned amplifiers, impedance matching, vintage power stages |
| **Direct Coupling** | **Down to DC ($0\text{ Hz}$)** | Moderate (uses emitter/source followers) | **None** (stages share DC levels; prone to DC drift) | **Ideal for ICs** (no capacitors or inductors required) | Operational amplifiers, differential stages, all analog ICs |

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[14-MOSFET-Single-Stage-Amplifiers|← Previous]] | [[16-Amplifier-Frequency-Response|Next →]] | [[CHEATSHEET|Cheat Sheet]]
