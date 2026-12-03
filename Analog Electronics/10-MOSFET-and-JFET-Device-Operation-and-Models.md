---
subject: "Analog Electronics"
topic: 10
status: complete
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[09-BJT-Device-Operation-and-Models|← Previous]] | [[11-BJT-DC-Biasing-and-Thermal-Stability|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 10. MOSFET and JFET Device Operation and Models

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((MOSFET and JFET Operation))
    MOSFET Structure and Physics
      Enhancement and Depletion Types
      NMOS and PMOS Complementary Devices
      Operating Regions Cutoff Triode Saturation
      Drain Current and Transconductance
      Channel-Length Modulation
      Body Effect
    MOSFET Small-Signal Models
      "Hybrid-$$\pi$$ Model"
      T Model
    JFET Device Physics
      JFET Structure and Pinch-Off
      Shockley Equation and I-V Curves
    Device Comparison
      BJT vs MOSFET vs JFET Table
```

## 10.1 MOSFET Physical Structure (Enhancement and Depletion Types, NMOS/PMOS)

A **Metal-Oxide-Semiconductor Field-Effect Transistor (MOSFET)** is a four-terminal, **voltage-controlled**, **unipolar** semiconductor device in which an electric field applied across a thin insulating gate dielectric ($\text{SiO}_2$ or high-$\kappa$ oxide of thickness $t_{\text{ox}}$) modulates the conductivity of a semiconductor channel between two terminal regions.

![Figure 10.1](./assets/Figure-10.1.png)
> *Figure 10.1: Physical cross-sections and circuit symbols of enhancement-mode MOSFETs: (a) $n$-channel enhancement MOSFET (NMOS) fabricated in a $p$-type substrate with $n^+$ source/drain wells and induced $n$-inversion channel, and (b) $p$-channel enhancement MOSFET (PMOS) fabricated in an $n$-type well/substrate with $p^+$ source/drain regions.*

### Four Terminals and Physical Geometry
1. **Source ($S$):** Supplies majority carriers into the channel (electrons in NMOS; holes in PMOS).
2. **Drain ($D$):** Collects majority carriers leaving the channel.
3. **Gate ($G$):** Conductive polysilicon or metal electrode separated from the semiconductor channel by an ultra-thin insulating oxide layer ($C_{\text{ox}} = \frac{\varepsilon_{\text{ox}}}{t_{\text{ox}}}$, gate oxide capacitance per unit area). Because of this dielectric isolation, the steady-state DC gate current is essentially zero ($I_G = 0$).
4. **Body / Substrate ($B$):** The underlying semiconductor bulk. In discrete three-terminal MOSFETs, $B$ is internally tied to $S$; in integrated circuits (ICs), all NMOS substrates share the lowest supply rail ($V_{SS}$ or ground) and all PMOS $n$-wells share the highest supply rail ($V_{DD}$).
5. **Channel Dimensions:** Defined by **channel length** $L$ (distance between source and drain) and **channel width** $W$ (perpendicular width of the gate).

### Classification by Channel Type and Mode
1. **Enhancement-Mode MOSFET (E-MOSFET — Normally OFF):**
   - No physical conductive channel exists at $V_{GS} = 0\text{ V}$.
   - **NMOS ($n$-channel):** Fabricated in a $p$-type body with $n^+$ source and drain. Applying a positive gate-to-source voltage $V_{GS} > V_{tn}$ (where $V_{tn} > 0$ is the **threshold voltage**) repels holes and attracts mobile electrons to form an **$n$-type inversion layer** connecting drain and source.
   - **PMOS ($p$-channel):** Fabricated in an $n$-type body with $p^+$ source and drain. Applying a negative gate-to-source voltage $V_{GS} < V_{tp}$ (where $V_{tp} < 0$, i.e., $V_{SG} > |V_{tp}|$) induces a **$p$-type hole inversion channel**.
2. **Depletion-Mode MOSFET (D-MOSFET — Normally ON):**
   - A thin conductive channel is **physically implanted** between source and drain during fabrication, so drain current flows even at $V_{GS} = 0\text{ V}$.
   - **Depletion NMOS ($V_{tn} < 0$):** Applying positive $V_{GS} > 0$ *enhances* channel conductivity further, whereas applying negative $V_{GS} < 0$ *depletes* carriers until the channel pinches off completely at $V_{GS} = V_{tn} < 0$.

---

## 10.2 MOSFET Regions of Operation (Cutoff, Triode/Linear, Saturation)

Consider an $n$-channel enhancement MOSFET ($V_{tn} > 0$) with source grounded ($V_S = 0$) and body tied to source ($V_{BS} = 0$). Depending on the terminal voltages $V_{GS}$ and $V_{DS}$, the device operates in one of three regions:

![Figure 10.2](./assets/Figure-10.2.png)
> *Figure 10.2: Evolution of the induced $n$-channel profile in an enhancement NMOS device: (a) uniform channel at small $V_{DS}$ (deep triode), (b) tapered channel as $V_{DS}$ increases toward $V_{OV}$, (c) channel pinch-off at the drain edge when $V_{DS} = V_{GS} - V_{tn} = V_{OV}$, and (d) pinch-off point moving slightly toward the source in saturation ($V_{DS} > V_{OV}$).*

Define the **overdrive voltage** (effective gate voltage):
$$V_{OV} = V_{GS} - V_{tn}$$

### 1. Cutoff Region ($V_{GS} \le V_{tn}$, i.e., $V_{OV} \le 0$)
- No inversion channel forms between source and drain.
- The transistor behaves as an open switch between drain and source:
  $$I_D = 0$$
  *(In sub-micrometer ICs, a tiny exponential subthreshold leakage current flows for $V_{GS} < V_{tn}$.)*

### 2. Triode (Linear / Ohmic) Region ($V_{GS} > V_{tn}$ and $V_{DS} < V_{GS} - V_{tn} = V_{OV}$)
- A continuous inversion channel spans the entire distance from source ($x = 0$) to drain ($x = L$).
- Because the local channel-to-gate voltage is $V_{GS} - V(x)$—varying from $V_{GS}$ at the source to $V_{GD} = V_{GS} - V_{DS} > V_{tn}$ at the drain—the channel depth tapers slightly from source to drain.
- Both $V_{GS}$ and $V_{DS}$ control the drain current $I_D$. For very small $V_{DS} \ll 2 V_{OV}$ (**deep triode region**), the MOSFET acts as a linear voltage-controlled resistor:
  $$r_{DS(\text{on})} = \frac{1}{\mu_n C_{\text{ox}} \frac{W}{L} (V_{GS} - V_{tn})}$$

### 3. Saturation (Active) Region ($V_{GS} > V_{tn}$ and $V_{DS} \ge V_{GS} - V_{tn} = V_{OV}$)
- When $V_{DS}$ reaches $V_{DS,\text{sat}} = V_{GS} - V_{tn} = V_{OV}$, the gate-to-drain voltage drops to $V_{GD} = V_{tn}$, reducing the inversion charge density at the drain end to zero (**channel pinch-off**).
- For $V_{DS} > V_{OV}$, the pinch-off point moves slightly toward the source, while the voltage across the continuous part of the channel remains pinned at $V_{OV}$. Electrons reaching the pinch-off edge are swept rapidly across the drain depletion region by the lateral electric field.
- Ideally, $I_D$ becomes **independent of $V_{DS}$** (constant-current source behavior), making the saturation region the required operating mode for **linear analog amplification**.

### Summary of Bias Conditions (NMOS vs. PMOS)

| Operating Region | NMOS ($V_{tn} > 0$) | PMOS ($V_{tp} < 0$, $\|V_{tp}\| > 0$) |
| :--- | :--- | :--- |
| **Cutoff** | $V_{GS} \le V_{tn}$ | $V_{SG} \le \|V_{tp}\|$ |
| **Triode (Linear)** | $V_{GS} > V_{tn}$ and $V_{DS} < V_{GS} - V_{tn}$ | $V_{SG} > \|V_{tp}\|$ and $V_{SD} < V_{SG} - \|V_{tp}\|$ |
| **Saturation (Active)** | $V_{GS} > V_{tn}$ and $V_{DS} \ge V_{GS} - V_{tn}$ | $V_{SG} > \|V_{tp}\|$ and $V_{SD} \ge V_{SG} - \|V_{tp}\|$ |

---

## 10.3 Drain Current Equations and Transconductance Parameter

### Derivation of the Square-Law Drain Current Equations
Consider an incremental slice $dx$ of the inversion channel at distance $x$ from the source, where the channel potential relative to the source is $V(x)$ ($V(0) = 0$ and $V(L) = V_{DS}$):
1. **Mobile Inversion Charge per Unit Area:**
   $$|Q_n(x)| = C_{\text{ox}} \left[ V_{GS} - V(x) - V_{tn} \right]$$
2. **Drift Current Along the Channel:** With surface electron mobility $\mu_n$ and lateral electric field $\mathcal{E}_x = -\frac{dV(x)}{dx}$, the constant drain current $I_D$ flowing through cross-section width $W$ is:
   $$I_D = W \, |Q_n(x)| \, \mu_n \frac{dV(x)}{dx} = \mu_n C_{\text{ox}} W \left[ V_{GS} - V_{tn} - V(x) \right] \frac{dV(x)}{dx}$$
3. **Integrating from Source ($x = 0, V = 0$) to Drain ($x = L, V = V_{DS}$):**
   $$\int_0^L I_D \, dx = \mu_n C_{\text{ox}} W \int_0^{V_{DS}} \left( V_{GS} - V_{tn} - V \right) dV$$
   $$I_D L = \mu_n C_{\text{ox}} W \left[ (V_{GS} - V_{tn}) V_{DS} - \frac{1}{2} V_{DS}^2 \right]$$

Defining the **process transconductance parameter** $k'_n$ and the **device transconductance parameter** $K_n$ (or $\beta_n$):
$$k'_n = \mu_n C_{\text{ox}} \quad (\text{A/V}^2), \qquad K_n = k'_n \left(\frac{W}{L}\right) = \mu_n C_{\text{ox}} \left(\frac{W}{L}\right)$$

yields the exact **Triode-Region Drain Current Equation**:
$$I_D = k'_n \left(\frac{W}{L}\right) \left[ (V_{GS} - V_{tn}) V_{DS} - \frac{1}{2} V_{DS}^2 \right] = K_n \left[ V_{OV} V_{DS} - \frac{1}{2} V_{DS}^2 \right]$$

Setting $V_{DS} = V_{DS,\text{sat}} = V_{GS} - V_{tn} = V_{OV}$ at the pinch-off boundary yields the **Saturation-Region Square-Law Drain Current Equation**:
$$I_D = \frac{1}{2} k'_n \left(\frac{W}{L}\right) (V_{GS} - V_{tn})^2 = \frac{1}{2} K_n V_{OV}^2$$

*(For a **Depletion-Mode NMOS** with $V_{tn} < 0$, the exact same equations apply; letting $I_{DSS} = \frac{1}{2} K_n V_{tn}^2$ be the drain current at $V_{GS} = 0$, the saturation equation is often written in Shockley form as $I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_{tn}}\right)^2$.)*

![Figure 10.3](./assets/Figure-10.3.png)
> *Figure 10.3: Enhancement NMOS terminal characteristics: (a) output characteristics ($I_D$ vs $V_{DS}$) showing the parabolic boundary locus $V_{DS,\text{sat}} = V_{GS} - V_{tn}$ separating the triode and saturation regions, and (b) square-law transfer characteristic ($I_D$ vs $V_{GS}$) in saturation starting at $V_{tn}$.*

---

## 10.4 Channel-Length Modulation and Output Resistance

In a real MOSFET operating in saturation ($V_{DS} > V_{OV}$), increasing $V_{DS}$ widens the drain-to-body depletion region, which encroaches slightly into the channel and reduces the effective electrical channel length from $L$ to $L - \Delta L$. Because $I_D \propto \frac{1}{L - \Delta L}$ and $\Delta L \propto V_{DS}$, the drain current increases slightly with $V_{DS}$ in saturation rather than remaining perfectly flat.

![Figure 10.4](./assets/Figure-10.4.png)
> *Figure 10.4: Channel-length modulation in a MOSFET: upward-sloping saturation output curves ($I_D$ vs $V_{DS}$) extrapolated backward to intersect the negative $V_{DS}$ axis at $-V_A = -1/\lambda$.*

### Mathematical Model and Output Resistance ($r_o$)
Including the first-order linear factor $(1 + \lambda V_{DS})$ modifies the saturation drain current equation to:
$$I_D = \frac{1}{2} k'_n \left(\frac{W}{L}\right) (V_{GS} - V_{tn})^2 (1 + \lambda V_{DS})$$
where $\lambda$ is the **channel-length modulation parameter** ($\text{V}^{-1}$), which is inversely proportional to channel length ($\lambda \propto \frac{1}{L}$) and related to the MOSFET Early voltage $V_A$ by:
$$V_A = \frac{1}{\lambda}$$

Differentiating $I_D$ with respect to $V_{DS}$ at the quiescent point $Q(I_{DQ}, V_{DSQ})$ gives the **small-signal output resistance** $r_o$:
$$r_o = \left( \left. \frac{\partial I_D}{\partial V_{DS}} \right|_Q \right)^{-1} = \frac{1 + \lambda V_{DSQ}}{\lambda I_{DQ}} \approx \frac{1}{\lambda I_{DQ}} = \frac{V_A}{I_{DQ}}$$

> [!important] Key Fact
> Short-channel MOSFETs have larger $\lambda$ (smaller $V_A$) and therefore lower intrinsic output resistance $r_o$ than long-channel devices.

---

## 10.5 Body Effect (Threshold Voltage Variation)

In integrated circuits where many NMOS transistors share a common $p$-type substrate connected to the most negative rail ($V_{SS}$), the source terminal of a transistor (such as the upper device in a cascode or source follower) is often at a higher potential than the body ($V_{SB} > 0$).

### Physical Mechanism and Equation
1. A positive source-to-body reverse bias $V_{SB} > 0$ widens the depletion region beneath the channel, exposing additional fixed negatively charged acceptor ions.
2. To balance this extra immobile depletion charge before an inversion layer can form, a higher gate-to-source voltage is required—increasing the threshold voltage $V_{tn}$ according to:
   $$V_{tn} = V_{tn0} + \gamma \left( \sqrt{2\phi_f + V_{SB}} - \sqrt{2\phi_f} \right)$$
   where:
   - $V_{tn0}$ is the zero-bias threshold voltage at $V_{SB} = 0$.
   - $2\phi_f$ is the surface inversion potential ($\approx 0.6\text{ V}\text{–}0.8\text{ V}$ for Silicon).
   - $\gamma$ is the **body-effect parameter** (substrate-bias coefficient, typically $0.3\text{–}0.6\text{ V}^{1/2}$):
     $$\gamma = \frac{\sqrt{2 q \varepsilon_s N_A}}{C_{\text{ox}}}$$

### Small-Signal Body Transconductance ($g_{mb}$)
Because $V_{SB} = -V_{BS}$ modulates $V_{tn}$, an AC variation $v_{bs}$ modulates the drain current just like a second back-gate terminal:
$$i_d = g_m v_{gs} + g_{mb} v_{bs}$$
where the **body transconductance** $g_{mb}$ is:
$$g_{mb} = \left. \frac{\partial I_D}{\partial V_{BS}} \right|_Q = \chi \, g_m, \qquad \chi = \frac{\partial V_{tn}}{\partial V_{SB}} = \frac{\gamma}{2\sqrt{2\phi_f + V_{SBQ}}}$$
Typically $\chi \approx 0.1 \text{ to } 0.3$. When the body is tied directly to the source ($v_{bs} = 0$), the $g_{mb} v_{bs}$ source vanishes.

---


![Figure 10.7](./assets/Figure-10.7.png)
> *Figure 10.7: MOSFET body effect showing threshold voltage $V_{TH}$ increasing with reverse source-to-body voltage $V_{SB}$ and shifting the $I_D$-$V_{GS}$ curve right.*

## 10.6 MOSFET Small-Signal Models (Hybrid-$\pi$ and T Models)

For small AC signals ($|v_{gs}| \ll 2 V_{OV}$) superimposed on a saturation DC bias point $Q(I_{DQ}, V_{GSQ}, V_{DSQ})$, the MOSFET is modeled by linear small-signal circuits identical in form for both NMOS and PMOS.

![Figure 10.5](./assets/Figure-10.5.png)
> *Figure 10.5: Low-frequency small-signal MOSFET models (with $v_{bs} = 0$): (a) Hybrid-$\pi$ model with open-circuit gate ($r_\pi \to \infty$), dependent current source $g_m v_{gs}$, and output resistance $r_o$, and (b) T model with source resistance $1/g_m$.*

### Derivation of Small-Signal Transconductance ($g_m$)
Differentiating $I_D = \frac{1}{2} k'_n \frac{W}{L} (V_{GS} - V_{tn})^2$ with respect to $V_{GS}$ at $Q$ yields three equivalent expressions for $g_m$:
1. **In terms of Overdrive Voltage ($V_{OV}$):**
   $$g_m = \left. \frac{\partial I_D}{\partial V_{GS}} \right|_Q = k'_n \left(\frac{W}{L}\right) (V_{GSQ} - V_{tn}) = K_n V_{OV}$$
2. **In terms of Bias Current ($I_{DQ}$) and Geometry ($W/L$):**
   Substituting $V_{OV} = \sqrt{\frac{2 I_{DQ}}{k'_n (W/L)}}$ gives:
   $$g_m = \sqrt{2 k'_n \left(\frac{W}{L}\right) I_{DQ}} = \sqrt{2 K_n I_{DQ}}$$
3. **In terms of $I_{DQ}$ and $V_{OV}$ (Most Useful for Analog Design):**
   Dividing $I_{DQ} = \frac{1}{2} K_n V_{OV}^2$ into $g_m = K_n V_{OV}$ gives:
   $$g_m = \frac{2 I_{DQ}}{V_{OV}}$$

**Key Fact (MOSFET vs. BJT Transconductance):** At the same bias current $I_{DQ} = 1\text{ mA}$, a BJT has $g_m = \frac{I_{CQ}}{V_T} \approx 38.5\text{ mA/V}$, whereas a MOSFET (typically biased at $V_{OV} \approx 0.2\text{ V}$) has $g_m = \frac{2 I_{DQ}}{V_{OV}} = 10\text{ mA/V}$—roughly $4\times$ lower $g_m$ per unit current than a BJT.

### Hybrid-$\pi$ and T Equivalent Circuits ($v_{bs} = 0$)
- **Hybrid-$\pi$ Model:** Input gate-to-source port is an **open circuit** ($R_{\text{in}} = \infty$, $i_g = 0$ at low frequencies); output drain-to-source port consists of dependent source $g_m v_{gs}$ in parallel with $r_o = \frac{1}{\lambda I_{DQ}}$.
- **T Model:** Isolates a resistance $r_s = \frac{1}{g_m}$ in series with the source terminal, carrying signal current $i_s = g_m v_{gs}$ into the dependent drain current source $g_m v_{gs}$ (or $i_s$), with $r_o$ across drain-to-source.

---

## 10.7 JFET Structure, Pinch-Off Voltage, and I-V Characteristics

A **Junction Field-Effect Transistor (JFET)** is a three-terminal, **normally-ON (depletion-only)** unipolar transistor in which the width of a conductive semiconductor channel is controlled by reverse-biasing two PN junctions along its sides.

![Figure 10.6](./assets/Figure-10.6.png)
> *Figure 10.6: $n$-channel JFET: (a) physical structure showing $n$-type bar with $p^+$ gate regions and circuit symbol, (b) output characteristics ($I_D$ vs $V_{DS}$) showing pinch-off locus $V_{DS,\text{sat}} = V_{GS} - V_P$, and (c) Shockley parabolic transfer curve ($I_D$ vs $V_{GS}$) from $V_{GS} = V_P$ to $V_{GS} = 0$.*

### Physical Structure and Operation ($n$-Channel JFET)
- Consists of a bar of $n$-type semiconductor with **Ohmic contacts** at both ends forming the **Source ($S$)** and **Drain ($D$)**, and two heavily doped $p^+$ regions diffused into opposite sides and tied together to form the **Gate ($G$)**.
- **Strict Reverse-Bias Constraint:** Unlike a MOSFET (which has an insulating oxide layer), a JFET gate forms a **direct PN junction** with the channel. A JFET must **never** be forward-biased ($V_{GS} \le 0$ for $n$-channel; $V_{GS} \ge 0$ for $p$-channel), otherwise large gate current flows and destroys FET high-impedance operation.

### Pinch-Off Voltage ($V_P$) and Shockley's Equation
1. **At $V_{GS} = 0\text{ V}$:** As $V_{DS}$ increases from zero, the reverse bias across the gate-channel junction is largest near the drain ($V_{GD} = -V_{DS}$). When $V_{DS}$ reaches the positive **pinch-off voltage** $|V_P|$ (also denoted $V_{GS(\text{off})} = -|V_P| < 0$), the two $p^+\text{-}n$ depletion layers meet at the drain end, pinching off the channel and saturating the drain current at its maximum value **$I_{DSS}$** (*Drain-to-Source current with Gate Shorted to Source*).
2. **With Negative Gate Bias ($V_P < V_{GS} \le 0$):** Applying negative $V_{GS}$ pre-narrows the channel, so saturation occurs earlier at:
   $$V_{DS,\text{sat}} = V_{GS} - V_P = V_{GS} + |V_P|$$
   For $V_{GS} \le V_P$ ($V_P < 0$ for $n$-channel), the channel is completely pinched off even at $V_{DS} = 0$, placing the JFET in **cutoff** ($I_D = 0$).
3. **Shockley Transfer Equation (Saturation Region, $V_{DS} \ge V_{GS} - V_P$):**
   $$I_D = I_{DSS} \left( 1 - \frac{V_{GS}}{V_P} \right)^2 \left( 1 + \lambda V_{DS} \right)$$
4. **Small-Signal Transconductance ($g_m$):**
   Differentiating Shockley's equation with respect to $V_{GS}$ (neglecting $\lambda$):
   $$g_m = \left. \frac{\partial I_D}{\partial V_{GS}} \right|_Q = -\frac{2 I_{DSS}}{V_P} \left( 1 - \frac{V_{GSQ}}{V_P} \right) = g_{m0} \left( 1 - \frac{V_{GSQ}}{V_P} \right) = g_{m0} \sqrt{\frac{I_{DQ}}{I_{DSS}}}$$
   where $g_{m0} = -\frac{2 I_{DSS}}{V_P} = \frac{2 I_{DSS}}{|V_P|}$ is the maximum transconductance at $V_{GS} = 0$.

---

## 10.8 Comparison of BJT, MOSFET, and JFET Characteristics

| Characteristic / Parameter | BJT | MOSFET (Enhancement) | JFET |
| :--- | :--- | :--- | :--- |
| **Control Variable** | Base current $I_B$ (or $V_{BE}$) | Gate-source voltage $V_{GS}$ | Gate-source voltage $V_{GS}$ |
| **Charge Carriers** | Bipolar (electrons & holes) | Unipolar (majority carriers only) | Unipolar (majority carriers only) |
| **Input Gate/Base Current** | Significant ($I_B = I_C / \beta$) | Virtually zero ($I_G \approx 0$, oxide-insulated) | Very small reverse leakage ($I_G \sim \text{pA}\text{–}\text{nA}$) |
| **DC Input Resistance ($R_{\text{in}}$)** | Low-to-moderate ($r_\pi \sim \text{k}\Omega$) | Extremely high ($> 10^{12}\text{ }\Omega$) | Very high ($10^8\text{–}10^{10}\text{ }\Omega$) |
| **Normally ON or OFF?** | Normally OFF ($V_{BE} < 0.7\text{ V}$) | Normally OFF ($V_{GS} < V_{tn}$) | **Normally ON** ($I_D = I_{DSS}$ at $V_{GS} = 0$) |
| **Transfer Law (Active/Sat)** | Exponential: $I_C = I_S e^{V_{BE}/V_T}$ | Square-law: $I_D = \frac{1}{2} K_n (V_{GS} - V_{tn})^2$ | Square-law: $I_D = I_{DSS}(1 - V_{GS}/V_P)^2$ |
| **Transconductance ($g_m$)** | High: $g_m = \frac{I_{CQ}}{V_T}$ | Moderate: $g_m = \frac{2 I_{DQ}}{V_{OV}}$ | Moderate: $g_m = \frac{2\sqrt{I_{DSS} I_{DQ}}}{\|V_P\|}$ |
| **Thermal Coefficient** | Negative $V_{BE}$ TC ($\approx -2\text{ mV}/^\circ\text{C}$); prone to thermal runaway | Negative mobility TC at high $I_D$; self-limiting (no thermal runaway) | Negative mobility TC; self-limiting |
| **Noise Performance** | Low $1/f$ flicker noise | Higher $1/f$ surface-state noise | Lowest noise (bulk channel conduction) |
| **IC Integration Density** | Moderate | Highest (CMOS VLSI & analog ICs) | Low (discrete low-noise front ends) |

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[09-BJT-Device-Operation-and-Models|← Previous]] | [[11-BJT-DC-Biasing-and-Thermal-Stability|Next →]] | [[CHEATSHEET|Cheat Sheet]]
