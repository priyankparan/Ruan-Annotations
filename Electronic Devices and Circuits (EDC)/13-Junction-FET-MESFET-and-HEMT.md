---
subject: "Solid State Electronic Devices"
topic: 13
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[12-Advanced-and-Nanoscale-Devices|← Previous]] | [[14-Memory-and-Nonvolatile-Devices|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 13. Junction FET, MESFET, and HEMT

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((JFET MESFET and HEMT))
    Junction FET JFET
      Structure and Circuit Symbols
      Channel Conductance Modulation
      Pinch-Off and Pinch-Off Voltage Vp
      I-V Characteristics and Shockley Equation
      Linear Saturation Breakdown Regions
      Transconductance and Channel Length Modulation
      Gate Capacitance and Cutoff Frequency
    Metal-Semiconductor FET MESFET
      Schottky Gate Structure
      Depletion and Enhancement Modes
      I-V and Velocity Saturation
      High-Frequency GaAs and InP Performance
    High Electron Mobility Transistor HEMT
      Modulation-Doped Heterostructure
      2DEG Channel Physics
      HEMT I-V Characteristics
      Pseudomorphic HEMT pHEMT
      GaN HEMT Polarization Effects
      Microwave and Millimeter-Wave Applications
    Transistor Comparison
      BJT JFET MOSFET MESFET HEMT
      Input Impedance Speed Noise Power
```

---

## 13.1 Junction Field-Effect Transistor

Proposed by William Shockley in 1952, the **Junction Field-Effect Transistor (JFET)** is a unipolar, voltage-controlled transistor in which majority-carrier current flows through a bulk semiconductor channel whose cross-sectional thickness is modulated by the reverse-bias depletion width of one or two surrounding $p\text{-}n$ junctions (**gates**). Because current flows inside the bulk crystal away from the surface, JFETs exhibit exceptionally low $1/f$ flicker noise and very high DC input impedance.

### 13.1.1 JFET structure and symbols

1. **$n$-Channel JFET:** Consists of a lightly doped $n$-type semiconductor bar (donor density $N_d$, metallurgical half-height $a$ for a symmetric double-gate structure or full height $a$ for a single-sided structure) with ohmic **Source ($S$)** and **Drain ($D$)** contacts at opposite ends, and heavily doped $p^+$ **Gate ($G$)** regions diffused/implanted into the top and bottom sides (electrically tied together).
2. **$p$-Channel JFET:** Uses a $p$-type conducting channel ($N_a$) bounded by $n^+$ gate regions, with holes serving as majority carriers.
3. **IEEE Circuit Symbols:** Feature a vertical channel bar with source and drain leads emerging at right angles, and a perpendicular gate arrow pointing **inward** toward the channel for an **$n$-channel JFET** ($p^+$ gate to $n$-channel) and **outward** away from the channel for a **$p$-channel JFET**.

![Figure 13.1](./assets/Figure-13.1.png)
> *Figure 13.1: (a) Cross-sectional structure of a symmetric double-gate $n$-channel JFET showing channel half-thickness $a$, gate length $L$, and depletion width $h(x)$, alongside (b) standard IEEE circuit symbols for $n$-channel and $p$-channel JFETs.*

### 13.1.2 Operating principle and channel conductance

Consider an $n$-channel JFET with source grounded ($V_S = 0$). In normal operation, the gate-to-channel $p^+\text{-}n$ junction is kept **reverse-biased** ($V_{GS} \le 0$) so virtually zero DC gate current flows ($I_G \approx 0$):

* **At $V_{GS} = 0$ and $V_{DS} \approx 0$:** Only the equilibrium built-in depletion layers of width $h_0 = \sqrt{\frac{2\varepsilon_s V_{\text{bi}}}{q N_d}}$ encroach into the $n$-channel from top and bottom, leaving a wide, conductive neutral channel core of thickness $2(a - h_0)$ (for a symmetric double-gate device). Thus, a JFET is inherently a **normally-ON (depletion-mode)** device.
* **Increasing Reverse Gate Bias ($V_{GS} < 0$, $V_{DS} \approx 0$):** Making $V_{GS}$ more negative increases the reverse bias across the gate-channel junction to $V_{\text{bi}} - V_{GS} = V_{\text{bi}} + |V_{GS}|$, expanding the depletion width $h$:
  $$h(V_{GS}) = \sqrt{\frac{2\varepsilon_s (V_{\text{bi}} - V_{GS})}{q N_d}}$$
  As $h$ widens, the undepleted neutral channel cross-section $2[a - h(V_{GS})]$ narrows, decreasing the low-field **channel conductance** $G_{\text{ch}}$:
  $$G_{\text{ch}}(V_{GS}) = \frac{2 q \mu_n N_d W}{L}\big[a - h(V_{GS})\big] = G_0 \left[1 - \sqrt{\frac{V_{\text{bi}} - V_{GS}}{V_{P0}}}\right]$$
  where $G_0 = \frac{2 q \mu_n N_d W a}{L}$ is the metallurgical open-channel conductance and $V_{P0}$ is the internal pinch-off potential.

### 13.1.3 Pinch-off and pinch-off voltage

As reverse gate bias is increased until the top and bottom depletion layers meet in the center of the channel ($h = a$), the conducting channel is completely depleted of free carriers (**pinch-off**):

* **Internal Pinch-Off Potential ($V_{P0}$):** Setting $h = a$ gives the total junction reverse voltage required to fully deplete the channel:
  $$V_{P0} = \frac{q N_d a^2}{2\varepsilon_s}$$
* **External Gate-Source Pinch-Off (Cut-Off) Voltage ($V_P$ or $V_{GS(\text{off})}$):** Since the built-in potential $V_{\text{bi}}$ already supplies part of $V_{P0}$, the external gate-to-source voltage required to pinch off the channel at $V_{DS} = 0$ is:
  $$V_P = V_{GS(\text{off})} = V_{\text{bi}} - V_{P0} \qquad (\text{for } n\text{-channel JFET, } V_P < 0 \text{ since } V_{P0} > V_{\text{bi}})$$
  *(Note: Some texts define $V_P > 0$ as a positive magnitude $|V_{GS(\text{off})}| = V_{P0} - V_{\text{bi}}$; always check sign conventions carefully.)*

### 13.1.4 Current-voltage characteristics

When a positive drain voltage $V_{DS} > 0$ is applied alongside $V_{GS} \le 0$, the local channel potential $V(x)$ rises from $V(0) = 0$ at the source to $V(L) = V_{DS}$ at the drain. Consequently, the local reverse bias across the gate-channel junction at position $x$ is $V_{\text{bi}} - V_{GS} + V(x)$, making the depletion layer **wider near the drain than near the source** (a wedge-shaped channel):

1. **Linear (Ohmic) Region ($0 \le V_{DS} < V_{GS} - V_P$):** The neutral channel extends all the way from source to drain, and $I_D$ increases with $V_{DS}$ with decreasing slope as channel narrowing adds resistance.
2. **Saturation (Pinch-Off) Region ($V_{DS} \ge V_{GS} - V_P$):** When the drain-to-gate voltage reaches $V_{GD} = V_{GS} - V_{DS} = V_P$ (i.e., $V_{DS} = V_{DS,\text{sat}} = V_{GS} - V_P = V_{P0} - V_{\text{bi}} + V_{GS}$), the depletion layers meet right at the drain tip ($x = L$). For $V_{DS} > V_{DS,\text{sat}}$, the potential at the pinch-off point remains clamped at $V_{DS,\text{sat}}$ while excess drain voltage drops across a short depleted space-charge zone at the drain, locking drain current at its **saturation value** $I_{D,\text{sat}}$.
3. **Cut-Off Region ($V_{GS} \le V_P < 0$):** Channel is pinched off along its entire length even at $V_{DS} = 0$, so $I_D = 0$.

![Figure 13.2](./assets/Figure-13.2.png)
> *Figure 13.2: Wedge-shaped depletion-layer narrowing in an $n$-channel JFET under bias, alongside (a) output characteristics $I_D$ versus $V_{DS}$ showing linear, saturation, and breakdown regions, and (b) parabolic transfer characteristic $I_{D,\text{sat}}$ versus $V_{GS}$.*

### 13.1.5 Shockley equation

**Derivation of the Exact Gradual-Channel JFET $I\text{-}V$ Equation:**
Under the gradual channel approximation ($L \gg a$), the local depletion half-width at position $x$ is $h(x) = a\sqrt{\frac{V_{\text{bi}} - V_{GS} + V(x)}{V_{P0}}}$. The steady-state drift current $I_D$ through cross-sectional area $2W[a - h(x)]$ is:

$$I_D = 2 q \mu_n N_d W \big[a - h(x)\big] \frac{dV(x)}{dx} = 2 q \mu_n N_d W a \left[1 - \sqrt{\frac{V_{\text{bi}} - V_{GS} + V(x)}{V_{P0}}}\right] \frac{dV(x)}{dx}$$

Integrating from source ($x = 0, V = 0$) to drain ($x = L, V = V_{DS}$):

$$I_D = G_0 \left\{V_{DS} - \frac{2}{3} V_{P0}\left[\left(\frac{V_{\text{bi}} - V_{GS} + V_{DS}}{V_{P0}}\right)^{3/2} - \left(\frac{V_{\text{bi}} - V_{GS}}{V_{P0}}\right)^{3/2}\right]\right\}$$

Evaluating $I_D$ at saturation $V_{DS,\text{sat}} = V_{P0} - V_{\text{bi}} + V_{GS}$ (so $\frac{V_{\text{bi}} - V_{GS} + V_{DS,\text{sat}}}{V_{P0}} = 1$) yields the exact **saturation drain current**:

$$I_{D,\text{sat}} = G_0 V_{P0} \left[\frac{1}{3} - \left(\frac{V_{\text{bi}} - V_{GS}}{V_{P0}}\right) + \frac{2}{3}\left(\frac{V_{\text{bi}} - V_{GS}}{V_{P0}}\right)^{3/2}\right]$$

For circuit analysis, this exact $3/2$-power expression is approximated with $< 2\%$ error by the **Shockley square-law transfer equation**:

$$I_{D,\text{sat}} = I_{DSS} \left(1 - \frac{V_{GS}}{V_P}\right)^2, \qquad V_P \le V_{GS} \le 0$$

where $I_{DSS} = I_{D,\text{sat}}(V_{GS} = 0) = G_0 V_{P0}\left[\frac{1}{3} - \frac{V_{\text{bi}}}{V_{P0}} + \frac{2}{3}\left(\frac{V_{\text{bi}}}{V_{P0}}\right)^{3/2}\right]$ is the **drain-to-source saturation current with gate shorted to source** ($V_{GS} = 0$).

### 13.1.6 Linear, saturation, and breakdown regions

* **Linear Region ($0 \le V_{DS} < V_{GS} - V_P$):** Approximated cleanly by the quadratic JFET formula:
  $$I_D = \frac{I_{DSS}}{V_P^2}\left[2(V_{GS} - V_P)V_{DS} - V_{DS}^2\right]$$
* **Saturation Region ($V_{DS} \ge V_{GS} - V_P$):** Governed by $I_{D,\text{sat}} = I_{DSS}(1 - V_{GS}/V_P)^2 (1 + \lambda V_{DS})$.
* **Breakdown Region:** Because the gate-to-drain voltage is $V_{DG} = V_{DS} - V_{GS} = V_{DS} + |V_{GS}|$, avalanche breakdown occurs first at the **drain end of the gate junction** when $V_{DG}$ reaches the gate-drain breakdown voltage $BV_{DGO}$:
  $$BV_{DS} = BV_{DGO} - |V_{GS}|$$
  Thus, making $V_{GS}$ more negative *reduces* the maximum allowable drain-source voltage $BV_{DS}$.

### 13.1.7 Transconductance

Differentiating the Shockley saturation equation $I_D = I_{DSS}(1 - V_{GS}/V_P)^2$ with respect to $V_{GS}$ gives the JFET **transconductance** $g_m$:

$$g_m = \left.\frac{\partial I_D}{\partial V_{GS}}\right|_{V_{DS}} = -\frac{2 I_{DSS}}{V_P}\left(1 - \frac{V_{GS}}{V_P}\right) = g_{m0}\left(1 - \frac{V_{GS}}{V_P}\right) = g_{m0}\sqrt{\frac{I_D}{I_{DSS}}}$$

where $g_{m0} = -\frac{2 I_{DSS}}{V_P} = \frac{2 I_{DSS}}{|V_P|}$ is the maximum transconductance occurring at $V_{GS} = 0$. (In the linear region near $V_{DS} \approx 0$, $g_m \approx \frac{2 I_{DSS}}{V_P^2} V_{DS}$.)

### 13.1.8 Channel length modulation

In saturation, excess drain bias $V_{DS} - V_{DS,\text{sat}}$ widens the drain-end depleted zone by $\Delta L$, shortening the effective channel length to $L - \Delta L$ and imparting a finite output resistance $r_o = (\lambda I_D)^{-1}$.

### 13.1.9 Gate capacitance and cut-off frequency

Because the gate is a reverse-biased $p^+\text{-}n$ junction, input capacitance consists of gate-source and gate-drain depletion capacitances ($C_{gs}, C_{gd}$), yielding a unity-gain cutoff frequency:

$$f_T = \frac{g_m}{2\pi (C_{gs} + C_{gd})} \le \frac{G_0}{2\pi C_G} = \frac{q \mu_n N_d a^2}{2\pi \varepsilon_s L^2}$$

---

## 13.2 Metal-Semiconductor FET

A **Metal-Semiconductor Field-Effect Transistor (MESFET)** replaces the diffused $p^+\text{-}n$ gate junction of a JFET with a **rectifying Schottky metal-semiconductor barrier gate**, making it ideal for compound semiconductors ($\text{GaAs}, \text{InP}, \text{SiC}$) where high-temperature dopant diffusion and native gate oxides are problematic.

### 13.2.1 MESFET structure

A typical $\text{GaAs}$ MESFET is fabricated on a **semi-insulating (SI) undoped $\text{GaAs}$ substrate** ($\rho > 10^7\ \Omega\cdot\text{cm}$, which eliminates parasitic pad and substrate capacitances):

1. A thin $n$-type active channel layer ($t_{\text{ch}} \approx 50\text{–}150\text{ nm}$, $N_d \sim 10^{17}\text{ cm}^{-3}$) is formed on the SI substrate via epitaxy or selective ion implantation.
2. Alloyed ohmic **Source ($S$)** and **Drain ($D$)** contacts flank a narrow submicron **Schottky gate metal** stripe (typically $\text{Ti/Pt/Au}$ or $\text{Al}$, length $L \approx 0.1\text{–}0.5\ \mu\text{m}$), often recessed into a shallow etched trench (**recessed-gate MESFET**) to reduce source/drain access resistance.

### 13.2.2 Schottky gate operation

Applying gate-to-source voltage $V_{GS}$ modulates the depletion depth $h(x)$ beneath the Schottky barrier of built-in voltage $V_{\text{bi}}$:

$$h(x) = \sqrt{\frac{2\varepsilon_s \big[V_{\text{bi}} - V_{GS} + V(x)\big]}{q N_d}}$$

Unlike a JFET whose gate junction turns on strongly around $V_{GS} \approx +0.7\text{ V}$, a Schottky gate on $\text{GaAs}$ ($\Phi_{Bn} \approx 0.8\text{ V}$) remains rectifying up to $V_{GS} \approx +0.5\text{ to }+0.6\text{ V}$ before significant forward gate conduction occurs.

### 13.2.3 Depletion and enhancement MESFETs

* **Depletion-Mode MESFET (D-MESFET):** Channel thickness $a$ exceeds the equilibrium Schottky depletion width $h_0 = \sqrt{\frac{2\varepsilon_s V_{\text{bi}}}{q N_d}}$ ($V_{P0} > V_{\text{bi}} \implies V_T < 0$). The channel is normally ON at $V_{GS} = 0$ and requires $V_{GS} < V_T < 0$ to pinch off.
* **Enhancement-Mode MESFET (E-MESFET):** Channel thickness $a$ is etched thin enough that the zero-bias Schottky built-in potential **completely depletes the entire channel** at $V_{GS} = 0$ ($a \le h_0 \implies V_{P0} \le V_{\text{bi}}$, so $V_T > 0$). Applying a small positive gate bias ($0 < V_T < V_{GS} \lesssim 0.6\text{ V}$) shrinks the Schottky depletion layer below $a$ and opens a conducting bulk channel—enabling low-power **Direct-Coupled FET Logic (DCFL)** without negative level-shifting supplies.

### 13.2.4 I-V characteristics

Long-channel MESFETs follow the same gradual-channel and Shockley square-law equations as JFETs ($I_{D,\text{sat}} = I_{DSS}(1 - V_{GS}/V_T)^2$), with $V_T = V_{\text{bi}} - \frac{q N_d a^2}{2\varepsilon_s}$.

### 13.2.5 Velocity saturation in short-gate MESFETs

Because microwave MESFETs use submicron gate lengths ($L < 0.5\ \mu\text{m}$) in $\text{GaAs}$ where the critical velocity-saturation field is very low ($\mathcal{E}_{\text{sat}} \approx 3.2\text{ kV/cm}$), carriers reach saturation velocity $v_{\text{sat}}$ across virtually the entire channel at low $V_{DS}$. In this **saturated-velocity regime**, drain current scales **linearly** with gate voltage above $V_T$:

$$I_{D,\text{sat}} \approx q N_d v_{\text{sat}} W \big[a - h(V_{GS})\big] \approx \frac{\varepsilon_s v_{\text{sat}} W}{a}(V_{GS} - V_T)$$

yielding a constant transconductance $g_m \approx \frac{\varepsilon_s v_{\text{sat}} W}{a}$ and cutoff frequency $f_T \approx \frac{v_{\text{sat}}}{2\pi L}$.

### 13.2.6 High-frequency performance

Combining high electron velocity, low gate capacitance, semi-insulating substrate isolation, and absence of minority-carrier storage gives $\text{GaAs}$ MESFETs cutoff frequencies $f_T \sim 30\text{–}100\text{ GHz}$ and low microwave noise figures.

### 13.2.7 Materials: GaAs and InP

* **$\text{GaAs}$:** Dominant commercial MESFET material due to $6\times$ higher electron mobility than $\text{Si}$, mature semi-insulating substrates, and low noise.
* **$\text{InP}$:** Offers even higher peak electron drift velocity ($v_{\text{peak}} \approx 2.5 \times 10^7\text{ cm/s}$) and higher thermal conductivity than $\text{GaAs}$ for millimeter-wave applications.

---


![Figure 13.5](./assets/Figure-13.5.png)
> *Figure 13.5: GaAs MESFET device cross-section showing Schottky gate depletion region modulation of the $n$-type conducting channel.*

## 13.3 High Electron Mobility Transistor

The **High Electron Mobility Transistor (HEMT)**—also known as **MODFET** (Modulation-Doped FET), **TEGFET** (Two-Dimensional Electron Gas FET), or **HFET** (Heterostructure FET)—overcomes the fundamental mobility limit of MESFETs (where heavy channel doping $N_d \sim 10^{17}\text{ cm}^{-3}$ scatters electrons via ionized impurities) by confining electrons inside an **undoped quantum-well 2DEG channel**.

### 13.3.1 Modulation-doped heterostructure

A classic $\text{AlGaAs/GaAs}$ HEMT epitaxial stack grown by MBE or MOCVD consists of:

1. An **undoped high-purity $\text{GaAs}$ buffer/channel layer** grown on a semi-insulating $\text{GaAs}$ substrate.
2. An ultra-thin **undoped $\text{Al}_x\text{Ga}_{1-x}\text{As}$ spacer layer** ($d_{\text{sp}} \approx 2\text{–}8\text{ nm}$) that physically separates ionized donors from the channel to eliminate remote Coulomb scattering.
3. A **heavily doped $n^+\text{-Al}_x\text{Ga}_{1-x}\text{As}$ electron-supply (donor) layer** (or a planar **$\delta$-doped** silicon sheet) that supplies electrons and supports the gate depletion field.
4. A Schottky **metal gate** on top (often through a recessed $n^+\text{-GaAs}$ cap layer used to form low-resistance ohmic source/drain contacts).

![Figure 13.3](./assets/Figure-13.3.png)
> *Figure 13.3: Cross-sectional structure and conduction-band profile of a modulation-doped $\text{AlGaAs/GaAs}$ High Electron Mobility Transistor (HEMT), showing spatial separation between the $n^+\text{-AlGaAs}$ donor supply layer and the high-mobility 2DEG channel.*

### 13.3.2 2DEG channel

Because $\text{GaAs}$ has a larger electron affinity than $\text{AlGaAs}$ ($\Delta E_c \approx 0.22\text{–}0.30\text{ eV}$), electrons donated by the $n^+\text{-AlGaAs}$ layer spill across the spacer into the undoped $\text{GaAs}$ channel, forming a **two-dimensional electron gas (2DEG)** trapped in the triangular potential well at the $\text{AlGaAs/GaAs}$ interface:

* Sheet carrier density reaches $n_s \sim 10^{12}\text{ cm}^{-2}$ (and $> 10^{13}\text{ cm}^{-2}$ in $\text{AlGaN/GaN}$).
* Because the $\text{GaAs}$ channel is completely **undoped**, electrons travel without ionized-impurity scattering, achieving room-temperature mobilities $\mu_n \approx 8000\text{–}9000\text{ cm}^2/\text{V}\cdot\text{s}$ (and $> 100{,}000\text{ cm}^2/\text{V}\cdot\text{s}$ at $77\text{ K}$).

### 13.3.3 HEMT operation and I-V characteristics

Electrostatic control of the 2DEG sheet charge density $n_s(x)$ by the Schottky gate closely parallels a MOSFET where the wide-gap $\text{AlGaAs}$ barrier layer (thickness $d_b = d_{\text{doped}} + d_{\text{sp}}$, permittivity $\varepsilon_b$) acts as the "gate insulator":

$$Q_{2\text{DEG}}'(x) = -q n_s(x) = -C_b \big[V_{GS} - V_T - V(x)\big], \qquad C_b = \frac{\varepsilon_b}{d_b + \Delta d}$$

where $\Delta d \approx 8\text{ nm}$ accounts for the finite quantum-well subband centroid setback of the 2DEG from the interface, and the threshold voltage is:

$$V_T = \Phi_{Bn} - \frac{\Delta E_c}{q} - \frac{q N_d d_{\text{doped}}^2}{2\varepsilon_b}$$

Integrating along the channel yields MOSFET-like linear and saturation $I\text{-}V$ relations, transitioning at short gate lengths ($L < 0.2\ \mu\text{m}$) into the velocity-saturated expression:

$$I_{D,\text{sat}} \approx C_b W v_{\text{sat}} (V_{GS} - V_T)$$

> [!warning] Common Pitfall
> **Parallel Conduction (Parasitic MESFET Effect):** If $V_{GS}$ is driven too positive in a conventional HEMT, the conduction band of the $n^+\text{-AlGaAs}$ donor layer drops below the Fermi level, populating a secondary low-mobility parallel conduction path inside the doped $\text{AlGaAs}$ barrier that degrades $g_m$ and $f_T$. Using planar **$\delta$-doping** (a single atomic plane of donors) avoids parallel conduction in the barrier.

### 13.3.4 Pseudomorphic HEMT

In a **Pseudomorphic HEMT (pHEMT)**, the undoped $\text{GaAs}$ channel is replaced by an ultra-thin ($10\text{–}15\text{ nm}$, kept below the critical thickness $h_c$) strained layer of **$\text{In}_y\text{Ga}_{1-y}\text{As}$** ($y \approx 0.15\text{–}0.25$) sandwiched between $\text{AlGaAs}$ and $\text{GaAs}$:

* Adding indium shrinks the channel band gap, **increasing the conduction-band offset $\Delta E_c$** (which boosts 2DEG sheet density $n_s$ and suppresses real-space hot-electron transfer back into the barrier) while **lowering electron effective mass** and boosting peak velocity.
* $\text{InGaAs}$ pHEMTs on $\text{GaAs}$ and lattice-matched $\text{In}_{0.52}\text{Al}_{0.48}\text{As} / \text{In}_{0.53}\text{Ga}_{0.47}\text{As}$ HEMTs on $\text{InP}$ achieve $f_T > 600\text{ GHz}$ and $f_{\max} > 1\text{ THz}$ with ultra-low noise figures for satellite, radar, and millimeter-wave communications.

### 13.3.5 GaN HEMT and polarization effects

In wurtzite **$\text{Al}_x\text{Ga}_{1-x}\text{N} / \text{GaN}$ HEMTs** grown along the polar $[0001]$ ($c$-axis), the lack of crystal inversion symmetry and large lattice mismatch ($2.4\%$ between $\text{AlN}$ and $\text{GaN}$) generate intense **spontaneous polarization ($\mathbf{P}_{\text{SP}}$)** and **piezoelectric polarization ($\mathbf{P}_{\text{PE}}$)** fields:

* The abrupt discontinuity in total polarization across the $\text{AlGaN/GaN}$ heterointerface creates a huge positive fixed polarization sheet charge ($+\sigma_{\text{pol}} / q \sim 1\text{–}2 \times 10^{13}\text{ cm}^{-2}$).
* This positive polarization sheet attracts a dense **2DEG channel ($n_s \sim 10^{13}\text{ cm}^{-2}$, $10\times$ higher than $\text{AlGaAs/GaAs}$) completely without any intentional chemical donor doping**!
* Combined with $\text{GaN}$'s wide band gap ($3.4\text{ eV}$), high breakdown field ($3.3\text{ MV/cm}$), and high electron saturation velocity ($2.5 \times 10^7\text{ cm/s}$), **$\text{GaN}$ HEMTs** deliver unmatched RF power density ($> 10\text{ W/mm}$ for 5G/6G base stations and radar) and ultra-fast, low-loss high-voltage power switching ($650\text{–}1200\text{ V}$).

### 13.3.6 Microwave applications

HEMTs and pHEMTs are the premier active devices for **low-noise amplifiers (LNAs)** in radio astronomy, satellite receivers, and cellular front-ends (because the undoped 2DEG eliminates impurity scattering noise), as well as **high-efficiency microwave/millimeter-wave power amplifiers** ($\text{GaN}$ HEMTs).

---

## 13.4 Comparison of Transistors

### 13.4.1 BJT, JFET, MOSFET, MESFET, HEMT

| Device Type | Carrier Type & Transport | Control Mechanism | Typical Material System | Primary Application Niche |
| :--- | :--- | :--- | :--- | :--- |
| **BJT / HBT** | Bipolar (minority diffusion + drift) | Base-emitter junction current/voltage | $\text{Si}$, $\text{SiGe}$, $\text{GaAs}$, $\text{InP}$ | High-transconductance analog, precision bandgap references, RF power amplifiers |
| **JFET** | Unipolar (bulk majority drift) | Reverse-biased $p\text{-}n$ gate depletion | $\text{Si}$ | Ultra-low-noise audio/instrumentation preamps, high-impedance analog switches |
| **MOSFET** | Unipolar (surface inversion layer) | Insulated gate electric field | $\text{Si}$ (CMOS), $\text{SiC}$ (Power) | Digital VLSI microprocessors, memory, mixed-signal SoCs, power converters |
| **MESFET** | Unipolar (bulk majority drift) | Reverse-biased Schottky gate depletion | $\text{GaAs}$, $\text{InP}$, $\text{SiC}$ | Microwave amplifiers, RF switches, high-temperature electronics |
| **HEMT / pHEMT** | Unipolar (2DEG quantum well) | Schottky gate over modulation-doped barrier | $\text{AlGaAs/InGaAs}$, $\text{InAlAs/InGaAs}$, $\text{AlGaN/GaN}$ | Ultra-low-noise millimeter-wave LNAs, THz receivers, high-power RF & EV chargers |

### 13.4.2 Input impedance, speed, noise, and power capability

1. **DC Input Impedance:** Highest in **MOSFETs** ($> 10^{14}\ \Omega$, insulated oxide gate), very high in **JFETs / MESFETs / HEMTs** ($10^9\text{–}10^{12}\ \Omega$, reverse-biased gate junction), and lowest in **BJTs** ($r_\pi = \beta V_T / I_C \sim \text{k}\Omega$, continuous base current).
2. **Transconductance ($g_m$ per unit current):** Highest in **BJTs / HBTs** ($g_m = I_C / V_T \approx 38.7\text{ mS/mA}$, exponential control), moderate in **HEMTs** and **short-channel MOSFETs**, and lowest in **JFETs / long-channel MOSFETs** (quadratic control).
3. **Speed ($f_T, f_{\max}$):** Highest in **InP/InGaAs HEMTs & HBTs** ($f_{\max} > 1\text{ THz}$) and **scaled nanoscale Si FinFETs/SiGe HBTs** ($300\text{–}600\text{ GHz}$), followed by **GaAs pHEMTs/MESFETs**, with **silicon JFETs** limited to $\lesssim 1\text{ GHz}$.
4. **Noise Performance:**
   * **Low-Frequency ($1/f$) Noise:** Lowest in **JFETs** and **BJTs** (bulk conduction away from oxide surface traps); highest in **MOSFETs** (interface trapping/detrapping at $\text{Si/SiO}_2$).
   * **High-Frequency Microwave Noise:** Lowest in **HEMTs / pHEMTs** (scattering-free undoped 2DEG channel).
5. **High-Power & High-Voltage Capability:** Dominated at low/medium frequencies by **silicon Power MOSFETs, IGBTs, and Thyristors**, and at high voltages/high frequencies by wide-band-gap **$\text{SiC}$ MOSFETs** and **$\text{GaN}$ HEMTs**.

![Figure 13.4](./assets/Figure-13.4.png)
> *Figure 13.4: Performance comparison radar/map across BJT/HBT, JFET, Si CMOS MOSFET, GaAs MESFET, and GaAs/GaN HEMT technologies comparing cutoff frequency $f_T$, input impedance, low-frequency $1/f$ noise, and RF power density.*

---

[[INDEX|← Syllabus]] | [[12-Advanced-and-Nanoscale-Devices|← Previous]] | [[14-Memory-and-Nonvolatile-Devices|Next →]]