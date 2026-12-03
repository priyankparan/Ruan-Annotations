---
subject: "Solid State Electronic Devices"
topic: 16
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[15-Optoelectronic-Devices|← Previous]] | [[17-Integrated-Circuit-Fabrication-Technology|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 16. High-Frequency and High-Power Devices

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((High-Frequency and High-Power Devices))
    Microwave Two-Terminal Devices
      Tunnel Diode High-Frequency Limit
      IMPATT Avalanche and Transit Delay
      Gunn Transferred-Electron Oscillators
      Microwave Device Comparison
    Power Device Fundamentals
      Voltage Current Frequency Ratings
      Drift Region Punch-Through vs Non-Punch-Through
      Specific On-Resistance and Baliga FOM
      Conduction and Switching Losses
      Safe Operating Area SOA and Thermal Resistance
    Thyristors SCR Family
      Four-Layer PNPN Structure
      Two-Transistor Regenerative Model
      Forward Blocking and Conducting States
      Triggering Holding Latching Turn-Off
      GTO LASCR DIAC TRIAC SCS
    Unijunction Devices
      UJT Structure and Negative Resistance
      Intrinsic Stand-Off Ratio eta
      Programmable UJT PUT
    Power MOSFET and IGBT
      VDMOS and Trench UMOS Structures
      On-Resistance Components and Superjunction
      Body Diode and Parasitic BJT
      IGBT Structure Latch-Up and Turn-Off
      MOS-Controlled Thyristor MCT
    Wide-Band-Gap Power Devices
      Silicon Carbide SiC Devices
      Gallium Nitride GaN Devices
      Diamond and Ga2O3 Overview
      Material Figures of Merit and High-Temperature Operation
```

---

## 16.1 Tunnel and Transit-Time Devices

At microwave and millimeter-wave frequencies ($10\text{–}300+\text{ GHz}$), conventional three-terminal transistors face transit-time phase lag and parasitic capacitance roll-off. Two-terminal active microwave diodes overcome these barriers by generating AC negative differential resistance directly across a single active transit or tunneling region.

### 16.1.1 Tunnel diode (revisited)

As established in Section 8.3, a degenerately doped $p^+ n^+$ **Esaki tunnel diode** exhibits voltage-controlled **negative differential resistance (NDR)** ($-R_d = dV/dI < 0$) between peak voltage $V_P$ ($\sim 60\text{ mV}$) and valley voltage $V_V$ ($\sim 350\text{ mV}$). In high-frequency small-signal operation, its equivalent circuit consists of $-R_d$ in parallel with junction depletion capacitance $C_j$, both in series with package inductance $L_s$ and bulk/contact series resistance $R_s$.

Setting the real part of the total terminal impedance $Z_{\text{in}}(j\omega) = R_s + j\omega L_s + \frac{-R_d}{1 - j\omega R_d C_j}$ to zero defines the **resistive cutoff frequency** $f_{r0}$ above which the diode can no longer supply net AC power:

$$
f_{r0} = \frac{1}{2\pi R_d C_j}\sqrt{\frac{R_d}{R_s} - 1}
$$

Because quantum tunneling takes place on a sub-picosecond timescale ($\sim 10^{-13}\text{ s}$), tunnel diodes (and double-barrier Resonant Tunneling Diodes) operate up to sub-millimeter and terahertz frequencies, though limited to milliwatt output powers due to their narrow voltage swing ($V_V - V_P < 0.4\text{ V}$).

### 16.1.2 IMPATT operation and power

An **IMPATT** ($p^+ n i n^+$ Read-type) diode achieves high continuous-wave (CW) microwave power by combining two sequential $90^\circ$ phase delays relative to an applied RF voltage $v_{\text{RF}}(t) = V_1 \sin(\omega t)$:

1. **Avalanche Injection Delay ($\sim 90^\circ$):** Impact ionization in the narrow high-field $p^+\text{-}n$ avalanche zone grows exponentially throughout the positive RF half-cycle, peaking at $\omega t = \pi / 2$ ($90^\circ$ lag).
2. **Transit-Time Delay ($\sim 90^\circ\text{–}135^\circ$):** The generated electron pulse drifts at saturated velocity $v_{\text{sat}}$ across the intrinsic drift zone of width $W_d$, inducing a constant external terminal current throughout transit time $\tau_d = W_d / v_{\text{sat}} \approx T_{\text{RF}} / 2$.

Because terminal current flows primarily during the **negative half-cycle** of $v_{\text{RF}}(t)$, the device exhibits negative AC conductance and delivers watts of CW power at $10\text{–}100\text{ GHz}$ (and tens of milliwatts above $200\text{ GHz}$), albeit with higher phase noise caused by the statistical randomness of impact ionization.

### 16.1.3 Transferred-electron devices (Gunn)

A **Gunn diode** consists of a uniform $n$-type $\text{GaAs}$ or $\text{InP}$ layer biased above its intervalley transfer threshold ($\mathcal{E}_{\text{th}} \approx 3.2\text{ kV/cm}$ in $\text{GaAs}$, $\sim 10.5\text{ kV/cm}$ in $\text{InP}$). As hot electrons scatter from the high-mobility central $\Gamma$-valley into the heavy-mass, low-mobility satellite $L$-valleys, bulk drift velocity drops ($\frac{dv_d}{d\mathcal{E}} < 0$), nucleating high-field dipole space-charge domains that transit from cathode to anode at frequency $f_0 \approx v_{\text{dom}} / L$. Because no impact ionization occurs, Gunn oscillators provide ultra-clean, low-phase-noise local oscillators for radar, automotive cruise control ($77\text{ GHz}$), and millimeter-wave transceivers.

### 16.1.4 Microwave device comparison

| Device | Active Mechanism | Operating Voltage | Output Power Capability | Noise Figure | Typical Frequency Band |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tunnel / RTD** | Interband / resonant tunneling | Very low ($0.1\text{–}1\text{ V}$) | Low ($\mu\text{W–mW}$) | Low | $1\text{ GHz–}1\text{ THz}$ |
| **Gunn (TED)** | Bulk $\Gamma \to L$ intervalley transfer | Moderate ($5\text{–}15\text{ V}$) | Moderate ($10\text{ mW–}1\text{ W}$) | Low | $5\text{–}150\text{ GHz}$ |
| **IMPATT** | Avalanche + drift transit delay | High ($30\text{–}100\text{ V}$) | Highest among diodes ($1\text{–}10\text{ W}$ CW) | High | $10\text{–}300\text{ GHz}$ |
| **GaN HEMT** | 2DEG heterostructure FET | High ($28\text{–}50\text{ V}$) | Very high ($10\text{–}100+\text{ W}$) | Low–Moderate | $1\text{–}100\text{ GHz}$ |

---


![Figure 16.5](./assets/Figure-16.5.png)
> *Figure 16.5: Esaki tunnel diode energy-band diagrams and negative differential resistance (NDR) $I$-$V$ characteristic curve.*

## 16.2 Power Device Concepts

Power semiconductor devices function as high-efficiency electronic switches in motor drives, electric-vehicle traction inverters, grid converters, and switched-mode power supplies, handling voltages from tens of volts to $> 6.5\text{ kV}$ and currents from amperes to kiloamperes.

### 16.2.1 Power device requirements

An ideal power switch exhibits:
1. **OFF State (Forward/Reverse Blocking):** Zero leakage current while supporting high blocking voltage $V_{\text{BR}}$ ($600\text{ V–}6.5\text{ kV}$).
2. **ON State (Conduction):** Zero forward voltage drop $V_{\text{on}}$ and ultra-low specific on-resistance $R_{\text{on,sp}}$ ($\Omega\cdot\text{cm}^2$) to minimize $I^2 R$ conduction losses.
3. **Switching Transitions:** Instantaneous turn-on and turn-off ($t_{\text{on}}, t_{\text{off}} \to 0$) to minimize overlap switching power loss at high PWM frequencies ($20\text{ kHz–}1\text{ MHz}$).
4. **Ruggedness:** Wide Safe Operating Area (SOA) and low junction-to-case thermal resistance $R_{\theta JC}$.

### 16.2.2 Breakdown voltage and drift region design

To block a high reverse voltage $V_{\text{BR}}$ without avalanche breakdown, every power device incorporates a thick, lightly doped **epitaxial drift region** (thickness $W_d$, doping $N_D$). Integrating Poisson's equation $\frac{d\mathcal{E}}{dx} = \frac{q N_D}{\varepsilon_s}$ across the drift layer yields two standard design geometries:

1. **Non-Punch-Through (NPT) Drift Design:** The depletion layer terminates *inside* the drift layer just at breakdown ($W(V_{\text{BR}}) = W_d$), forming a **triangular electric field** peaking at $\mathcal{E}_{\text{crit}}$ at the blocking junction and falling to zero at $x = W_d$:
   $$V_{\text{BR,NPT}} = \frac{1}{2} \mathcal{E}_{\text{crit}} W_d, \qquad N_D = \frac{\varepsilon_s \mathcal{E}_{\text{crit}}}{q W_d} = \frac{\varepsilon_s \mathcal{E}_{\text{crit}}^2}{2 q V_{\text{BR}}}$$
2. **Punch-Through (PT) Drift Design:** A heavily doped $n^+$ **buffer (field-stop) layer** terminates the depletion region early ($W_d < W_{\text{NPT}}$), flattening the electric field into a **trapezoidal profile** across $W_d$. For the same peak field $\mathcal{E}_{\text{crit}}$, the trapezoidal area encloses nearly **twice the blocking voltage** for a given thickness $W_d$ (or achieves the same $V_{\text{BR}}$ with nearly half the drift thickness $W_d$, substantially reducing ON-state resistance!).

![Figure 16.1](./assets/Figure-16.1.png)
> *Figure 16.1: Electric-field profiles across the lightly doped drift region at avalanche breakdown comparing (a) a Non-Punch-Through (NPT) triangular field distribution and (b) a Punch-Through (PT) field-stop trapezoidal distribution achieving higher* $V_{\text{BR}}$ *for a thinner drift layer.*

### 16.2.3 Specific on-resistance and Baliga figure of merit

**Derivation of Ideal Specific On-Resistance and Baliga's Figure of Merit (BFOM):**
In a unipolar vertical power device (such as a Power MOSFET or Schottky diode) with an NPT drift region of thickness $W_d = \frac{2 V_{\text{BR}}}{\mathcal{E}_{\text{crit}}}$ and doping $N_D = \frac{\varepsilon_s \mathcal{E}_{\text{crit}}^2}{2 q V_{\text{BR}}}$, the ideal **specific on-resistance** $R_{\text{on,sp}} = R_{\text{on}} \cdot A$ ($\Omega\cdot\text{cm}^2$) of the drift region is:

$$
R_{\text{on,sp}} = \rho_d W_d = \frac{W_d}{q \mu_n N_D} = \frac{\left(\dfrac{2 V_{\text{BR}}}{\mathcal{E}_{\text{crit}}}\right)}{q \mu_n \left(\dfrac{\varepsilon_s \mathcal{E}_{\text{crit}}^2}{2 q V_{\text{BR}}}\right)} = \frac{4 V_{\text{BR}}^2}{\varepsilon_s \mu_n \mathcal{E}_{\text{crit}}^3}
$$

> [!important] Key Fact
> **The Unipolar Silicon Limit ($R_{\text{on,sp}} \propto V_{\text{BR}}^2$) & Baliga's Figure of Merit:** For a given semiconductor, ideal unipolar drift resistance grows with the **square** of the required breakdown voltage ($V_{\text{BR}}^{2.0\text{–}2.5}$), and is inversely proportional to **Baliga's Figure of Merit ($\text{BFOM} = \varepsilon_s \mu_n \mathcal{E}_{\text{crit}}^3$)**. Because critical breakdown field enters to the **third power** ($\mathcal{E}_{\text{crit}}^3$), wide-band-gap semiconductors like $4\text{H-SiC}$ and $\text{GaN}$ ($\mathcal{E}_{\text{crit}} \approx 10\times$ higher than $\text{Si}$) achieve $100\times$ to $500\times$ lower $R_{\text{on,sp}}$ than silicon at the same voltage rating!

### 16.2.4 Switching and conduction losses

Total average power dissipation $P_{\text{total}}$ in a power switch operating at switching frequency $f_{\text{sw}}$ with duty cycle $D$ is the sum of conduction loss and switching overlap loss:

$$
P_{\text{total}} = P_{\text{cond}} + P_{\text{sw}} = D \, I_{\text{rms}}^2 R_{\text{on}} + \frac{1}{2} V_{DC} I_L (t_{\text{on}} + t_{\text{off}}) f_{\text{sw}}
$$

### 16.2.5 Safe operating area

The **Safe Operating Area (SOA)** defines the boundary of simultaneous drain/collector voltage $V$ and current $I$ within which a power transistor can operate without failure, bounded by four physical limits: (1) maximum continuous current $I_{\max}$ (bond-wire fusing), (2) maximum thermal dissipation $P_{\max} = I V$ (junction temperature $T_{J,\max}$), (3) secondary thermal breakdown (in BJTs/IGBTs), and (4) maximum avalanche breakdown voltage $V_{\text{BR}}$.

### 16.2.6 Thermal resistance and heat flow

Steady-state heat conduction from the active semiconductor junction (temperature $T_J$) through the die attach, package case ($T_C$), and heatsink to ambient air ($T_A$) is modeled by an equivalent thermal Ohm's law using **thermal resistances** $R_{\theta}$ ($\text{K/W}$ or $^\circ\text{C/W}$):

$$
T_J - T_A = P_{\text{diss}} \, R_{\theta JA} = P_{\text{diss}} \big(R_{\theta JC} + R_{\theta CS} + R_{\theta SA}\big)
$$

---

## 16.3 Thyristors

**Thyristors**—led by the **Silicon Controlled Rectifier (SCR)**—are four-layer bistable latching power switches capable of blocking multi-kilovolt voltages and conducting thousands of amperes with very low forward drop via bilateral conductivity modulation.

### 16.3.1 Four-layer PNPN structure

An SCR consists of four alternating doped semiconductor layers forming three series $p\text{-}n$ junctions ($J_1, J_2, J_3$):

* **Anode ($A$):** Contacted to the outer $p_1$ layer.
* **Central Layers:** $n_1$ (thick, lightly doped blocking drift base) and $p_2$ (control base).
* **Cathode ($K$):** Contacted to the outer $n_2^+$ layer.
* **Gate ($G$):** Contacted to the inner $p_2$ layer to trigger turn-on.

### 16.3.2 Two-transistor model

Conceptualizing the middle $n_1$ and $p_2$ layers as split diagonally into two overlapping regions decomposes the $p_1\text{-}n_1\text{-}p_2\text{-}n_2$ structure into two regeneratively cross-coupled BJTs: a $p_1\text{-}n_1\text{-}p_2$ transistor ($Q_1$, gain $\alpha_1$) and an $n_1\text{-}p_2\text{-}n_2$ transistor ($Q_2$, gain $\alpha_2$), where the collector of each transistor drives the base of the other.

**Derivation of the SCR Regenerative Latching Condition:**
Applying $I_C = \alpha I_E + I_{CBO}$ to both transistors with total anode current $I_A = I_{E1}$ and cathode current $I_K = I_{E2} = I_A + I_G$:

$$
I_A = I_{C1} + I_{C2} = \alpha_1 I_A + I_{CBO1} + \alpha_2 (I_A + I_G) + I_{CBO2}
$$

Solving for the anode current $I_A$:

$$
I_A = \frac{\alpha_2 I_G + I_{CBO1} + I_{CBO2}}{1 - (\alpha_1 + \alpha_2)}
$$

> [!important] Key Fact
> **The Unity-Loop-Gain Latching Criterion ($\alpha_1 + \alpha_2 \to 1$):** At very low currents, $\alpha_1 + \alpha_2 \ll 1$ (because emitter injection efficiency $\gamma$ is low at tiny currents), so $I_A$ remains tiny (**forward-blocking state**). Once an external trigger pulse raises current enough that $\alpha_1 + \alpha_2 = 1$ (equivalently $\beta_1 \beta_2 = 1$), the denominator vanishes and $I_A$ shoots upward, driving **both transistors into hard saturation** (**forward-conducting latched state**) where the gate loses all control!

![Figure 16.2](./assets/Figure-16.2.png)
> *Figure 16.2: Thyristor (SCR) physics and characteristics: (a) four-layer* $p_1\text{-}n_1\text{-}p_2\text{-}n_2$ *structure and circuit symbol, (b) two-transistor regenerative* $p\text{-}n\text{-}p$ / $n\text{-}p\text{-}n$ *equivalent circuit, and (c) static* $I_A\text{–}V_{AK}$ *characteristic showing reverse blocking, forward blocking, breakover voltage* $V_{BO}$*, latching current* $I_L$*, and holding current* $I_H$*.*

### 16.3.3 Forward-blocking and forward-conducting states

1. **Reverse-Blocking State ($V_{AK} < 0$):** Junctions $J_1$ and $J_3$ are reverse-biased while $J_2$ is forward-biased; the thick $n_1$ layer supports the reverse blocking voltage up to reverse avalanche breakdown $V_{\text{BR}}$.
2. **Forward-Blocking (OFF) State ($V_{AK} > 0, I_G = 0$):** Junctions $J_1$ and $J_3$ are forward-biased while central junction $J_2$ is reverse-biased, blocking forward current until $V_{AK}$ reaches the **forward breakover voltage** $V_{BO}$.
3. **Forward-Conduction (ON) State:** Once triggered, both $Q_1$ and $Q_2$ saturate; junction $J_2$ becomes forward-biased alongside $J_1$ and $J_3$, flooding the $n_1$ and $p_2$ bases with dense electron-hole plasma so the entire four-layer device drops only $\sim 1.0\text{–}1.5\text{ V}$ at hundreds of amperes.

### 16.3.4 Triggering: gate, voltage, dv/dt, thermal, light

An SCR transitions from forward blocking to forward conduction whenever any mechanism momentarily boosts $\alpha_1 + \alpha_2 \ge 1$:
* **Gate Triggering (Normal):** Injecting positive gate current $I_G > 0$ forward-biases $J_3$, increasing $I_{E2}$ and raising $\alpha_2$ until $\alpha_1 + \alpha_2 = 1$ at a much lower anode voltage $V_{AK} < V_{BO}$.
* **Over-Voltage Breakover:** Raising $V_{AK} \to V_{BO}$ initiates avalanche multiplication at $J_2$ ($M(\alpha_1 + \alpha_2) = 1$).
* **Rate-of-Rise ($dv/dt$) Triggering:** A rapid positive anode voltage ramp $\frac{dv_{AK}}{dt}$ drives capacitive displacement current $i_C = C_{j2} \frac{dv_{AK}}{dt}$ across the depleted central junction $J_2$ directly into the $p_2$ base, falsely triggering turn-on (mitigated by **cathode shorts** and external $RC$ snubbers).
* **Thermal & Optical Triggering:** Elevated temperature increases $I_{CBO1} + I_{CBO2}$, while illuminating $J_2$ generates photocurrent $I_{\text{ph}}$ that triggers turn-on.

### 16.3.5 Holding and latching current

* **Latching Current ($I_L$):** The minimum anode current required immediately after gate-pulse removal to sustain regenerative conduction (turn-on threshold).
* **Holding Current ($I_H$):** The minimum anode current below which the latched SCR drops out of saturation ($\alpha_1 + \alpha_2 < 1$) and reverts to the forward-blocking state during turn-off (always $I_H < I_L$).

### 16.3.6 Turn-off mechanisms

Because a conventional SCR cannot be turned off via its gate, **commutation** requires reducing anode current $I_A < I_H$ for longer than the **circuit-commutated turn-off time** $t_q$ (typically $10\text{–}100\ \mu\text{s}$ to allow stored plasma in $n_1$ to recombine), either naturally at the AC mains zero-crossing (**natural/line commutation**) or via an auxiliary reverse-pulsing LC circuit (**forced commutation**).

### 16.3.7 Gate turn-off thyristor (GTO)

A **Gate Turn-Off Thyristor (GTO)** uses a highly interdigitated gate-cathode geometry allowing a large negative gate current pulse ($I_{G,\text{off}} \approx \frac{1}{3}\text{ to }\frac{1}{5} I_A$) to extract majority holes directly from the $p_2$ base, breaking the regenerative loop ($\alpha_1 + \alpha_2 < 1$) and turning off kiloampere currents without external commutation circuits.

### 16.3.8 Light-activated SCR

A **Light-Activated SCR (LASCR)** triggers directly via optical photons delivered through an optical fiber window onto the central $J_2$ junction, providing complete electrical isolation between low-voltage control electronics and multi-kilovolt HVDC grid converter valves.

### 16.3.9 Bidirectional devices: DIAC and TRIAC

* **DIAC (Diode AC Switch):** A symmetric two-terminal three-layer ($n\text{-}p\text{-}n$ or $p\text{-}n\text{-}p$) or five-layer ($p\text{-}n\text{-}p\text{-}n\text{-}p$) bidirectional breakover diode that blocks current in both polarities until $\vert{}V\vert{}$ exceeds symmetric breakover voltage $\pm V_{BO}$ ($\sim 30\text{ V}$), snapping back to trigger TRIAC gates cleanly.
* **TRIAC (Triode AC Switch):** Integrates two anti-parallel SCRs into a single three-terminal ($MT_1, MT_2, G$) monolithic chip capable of conducting and blocking in **both AC half-cycles** (quadrants I and III) under a single gate control, widely used in AC light dimmers, heaters, and fan speed controllers.

### 16.3.10 Silicon controlled switch

A **Silicon Controlled Switch (SCS)** brings external leads out from **all four semiconductor layers** (Anode, Anode Gate $G_A$, Cathode Gate $G_K$, and Cathode), enabling low-power triggering or turn-off from either gate terminal.

---

## 16.4 Unijunction and Related Devices

### 16.4.1 UJT structure and operation

A **Unijunction Transistor (UJT)** is a three-terminal single-junction relaxation-oscillator switch consisting of a lightly doped $n$-type silicon bar with ohmic **Base-1 ($B_1$)** and **Base-2 ($B_2$)** contacts at opposite ends (total interbase resistance $R_{BB} = R_{B1} + R_{B2} \approx 5\text{–}10\text{ k}\Omega$) and a single rectifying $p^+$ **Emitter ($E$)** alloyed/diffused into the bar closer to $B_2$:

1. With interbase supply voltage $V_{BB}$ applied between $B_2$ and $B_1$, voltage division sets the internal cathode potential at the emitter junction to $V_x = \eta V_{BB}$.
2. For $V_E < V_P = \eta V_{BB} + V_D$, the $p^+\text{-}n$ emitter junction is reverse-biased and $I_E \approx 0$.
3. Once $V_E$ reaches the **peak-point voltage** $V_P$, the $p^+$ emitter injects holes into the lower $R_{B1}$ half of the bar, flooding it via **conductivity modulation** so $R_{B1}$ collapses rapidly. As $I_E$ rises, $V_E$ drops sharply into a **negative differential resistance region** down to the **valley point** $(V_V, I_V)$, discharging an external timing capacitor cleanly into a thyristor gate.

### 16.4.2 Intrinsic stand-off ratio

The **intrinsic stand-off ratio** $\eta$ ($0.5 \le \eta \le 0.85$) is the geometric resistance divider ratio of the UJT bar:

$$
\eta = \frac{R_{B1}}{R_{B1} + R_{B2}} = \frac{R_{B1}}{R_{BB}}, \qquad V_P = \eta V_{BB} + V_D
$$

### 16.4.3 Programmable UJT

A **Programmable Unijunction Transistor (PUT)** is actually a small four-layer $p\text{-}n\text{-}p\text{-}n$ anode-gated thyristor whose intrinsic stand-off ratio $\eta = \frac{R_1}{R_1 + R_2}$ and peak firing voltage $V_P$ are "programmed" externally by two precision resistors $R_1$ and $R_2$ connected to its anode gate.

---

## 16.5 Power MOSFET and IGBT

### 16.5.1 VDMOS and trench MOSFET structures

Lateral IC MOSFETs waste silicon area and suffer gate-edge breakdown at high drain voltage. Modern discrete power MOSFETs arrange thousands of parallel micro-cells **vertically**:

1. **VDMOS (Vertical Double-Diffused MOS):** Sequential $p$-body and $n^+$ source diffusions are self-aligned to the same polysilicon gate window, setting a short lateral channel length $L$ ($< 1\ \mu\text{m}$) along the top surface while current turns downward through the **JFET neck region** between adjacent $p$-bodies and flows vertically through a thick, lightly doped $n^-$ epitaxial drift layer to the backside $n^+$ drain.
2. **Trench (UMOS) Power MOSFET:** Etches vertical U-shaped trenches into the silicon and fills them with gate oxide and polysilicon, orienting the inversion channel **vertically** along the trench sidewalls. UMOS completely eliminates the parasitic JFET neck resistance and allows much higher cell packing density, achieving ultra-low $R_{DS(\text{on})}$ for $20\text{–}200\text{ V}$ power converters.

### 16.5.2 On-resistance components

Total specific on-resistance $R_{DS(\text{on})}$ of a vertical power MOSFET is the sum of series resistive elements from source to drain:

$$
R_{DS(\text{on})} = R_{\text{source}} + R_{\text{ch}} + R_{\text{acc}} + R_{\text{JFET}} + R_{\text{drift}} + R_{\text{sub}}
$$

In low-voltage MOSFETs ($< 30\text{ V}$), channel resistance $R_{\text{ch}}$ and package/substrate resistance dominate; in high-voltage MOSFETs ($> 200\text{ V}$), the lightly doped drift resistance $R_{\text{drift}} \propto V_{\text{BR}}^2$ dominates over $90\%$ of total $R_{DS(\text{on})}$.

### 16.5.3 Body diode and parasitic BJT

Because the $p$-body and $n^+$ source are shorted together by the source metallization to prevent floating-body turn-on, every vertical power MOSFET inherently contains:
1. An anti-parallel **integral body diode** ($p$-body to $n^-$ drift), useful as a freewheeling diode in bridge inverters (though its slow reverse recovery can limit hard-switched bridge frequencies).
2. A **parasitic $n^+\text{-}p\text{-}n^-$ BJT** (emitter = $n^+$ source, base = $p$-body, collector = $n^-$ drift) shunted by lateral $p$-body spreading resistance $R_b$. Under extreme $dv/dt$ transients or unclamped inductive avalanche, current flowing laterally through $R_b$ can forward-bias the $n^+\text{-}p$ emitter-base junction ($I R_b > 0.7\text{ V}$), turning on the parasitic BJT and triggering destructive secondary breakdown.

### 16.5.4 Superjunction devices

**Superjunction (CoolMOS) MOSFETs** break through the classical $R_{\text{on,sp}} \propto V_{\text{BR}}^2$ silicon limit by replacing the uniformly doped $n^-$ drift region with alternating vertical **charge-balanced $n$-pillars and $p$-pillars** ($N_D W_n = N_A W_p$):
* **OFF State:** Adjacent $n$- and $p$-pillars deplete each other **laterally** at low reverse voltage, creating a uniform rectangular vertical electric field across the entire drift depth even with $10\times$ higher pillar doping!
* **ON State:** The heavily doped $n$-pillars conduct current with $5\text{–}10\times$ lower $R_{DS(\text{on})}$ at $600\text{–}900\text{ V}$, scaling $R_{\text{on,sp}}$ nearly **linearly** with $V_{\text{BR}}$ ($R_{\text{on,sp}} \propto V_{\text{BR}}^{1.2}$) instead of quadratically.

### 16.5.5 IGBT structure and operation

Above $\sim 600\text{ V}$, unipolar silicon Power MOSFETs suffer prohibitively high drift resistance ($R_{\text{drift}} \propto V_{\text{BR}}^2$). The **Insulated-Gate Bipolar Transistor (IGBT)** (invented by B. Jayant Baliga) merges the **insulated MOS gate drive** of a Power MOSFET with the **low-drop bipolar conductivity modulation** of a PIN rectifier/BJT simply by replacing the backside $n^+$ drain substrate of a VDMOS/UMOS with a **$p^+$ collector substrate**:

* **Equivalent Circuit:** A vertical $n$-channel MOSFET driving the base of a wide-base $p^+\text{-}n^-\text{-}p$ bipolar transistor (Darlington-like configuration).
* **ON-State Conductivity Modulation:** Applying $V_{GE} > V_T$ forms an $n$-channel that supplies electrons into the $n^-$ drift base, forward-biasing the backside $p^+\text{-}n^-$ junction. Holes inject massively from the $p^+$ collector into the $n^-$ drift region, flooding it with dense electron-hole plasma ($\Delta n \approx \Delta p \sim 10^{16}\text{–}10^{17}\text{ cm}^{-3}$) and slashing ON-state voltage drop to $V_{CE(\text{sat})} \approx 1.5\text{–}2.5\text{ V}$ even at $1200\text{–}6500\text{ V}$ ratings!

![Figure 16.3](./assets/Figure-16.3.png)
> *Figure 16.3: Cross-sectional device structures and equivalent circuits comparing (a) a vertical DMOS (VDMOS) Power MOSFET with integral body diode and (b) an Insulated-Gate Bipolar Transistor (IGBT) featuring a backside* $p^+$ *hole-injecting collector substrate.*

### 16.5.6 IGBT latch-up and turn-off

* **Parasitic Thyristor Latch-Up:** Because an IGBT has four layers ($p^+\text{-}n^-\text{-}p\text{-}n^+$), excessive lateral hole current flowing beneath the $n^+$ emitter through $p$-body resistance $R_b$ can turn on the upper parasitic $n^+\text{-}p\text{-}n^-$ BJT, latching the internal thyristor so the MOS gate loses turn-off control (suppressed using deep $p^+$ wells and trench-gate emitter designs).
* **Turn-Off Current Tail:** When $V_{GE}$ drops below $V_T$, the MOS electron channel cuts off immediately, dropping collector current rapidly at first; however, the remaining minority holes trapped inside the wide $n^-$ drift base must decay via recombination, producing a characteristic **turn-off current tail** that increases switching loss and limits IGBT switching frequencies to $\sim 5\text{–}40\text{ kHz}$ (shortened using $n^+$ field-stop buffer layers and lifetime control).

### 16.5.7 MOS-controlled thyristor

A **MOS-Controlled Thyristor (MCT)** integrates two complementary MOSFETs directly into a four-layer $p\text{-}n\text{-}p\text{-}n$ thyristor cell: an **ON-FET** that injects base current to trigger regenerative thyristor turn-on, and a high-conductance **OFF-FET** that shorts out one emitter-base junction to force gate-controlled turn-off, combining ultra-low thyristor forward drop with voltage-driven MOS gate control.

---

## 16.6 Wide-Band-Gap Semiconductors

Wide-band-gap (WBG) semiconductors ($E_g > 3\text{ eV}$) overcome the fundamental silicon limits in voltage rating, switching frequency, efficiency, and operating temperature.

### 16.6.1 Silicon carbide devices

**$4\text{H-SiC}$** ($E_g = 3.26\text{ eV}$, $\mathcal{E}_{\text{crit}} \approx 2.8\text{ MV/cm}$, thermal conductivity $\kappa \approx 4.5\text{ W/cm}\cdot\text{K}$) supports native thermal oxidation ($\text{SiO}_2$), enabling commercial **$\text{SiC}$ Schottky Barrier Diodes** (zero reverse recovery) and **$\text{SiC}$ Trench/Planar Power MOSFETs** rated at $650\text{ V–}3.3\text{ kV}$ that replace silicon IGBTs in EV drivetrains, solar inverters, and rail traction with $3\text{–}5\times$ lower switching losses.

### 16.6.2 Gallium nitride devices

**Wurtzite $\text{GaN}$** ($E_g = 3.40\text{ eV}$, $\mathcal{E}_{\text{crit}} \approx 3.3\text{ MV/cm}$) grown epitaxially on low-cost silicon wafers ($\text{GaN-on-Si}$) uses polarization-induced **$\text{AlGaN/GaN}$ lateral HEMTs** (made normally-OFF via a recessed $p\text{-GaN}$ gate cap or cascode configuration). Combining ultra-high 2DEG electron mobility ($\sim 2000\text{ cm}^2/\text{V}\cdot\text{s}$), tiny gate/output charges ($Q_G, Q_{\text{oss}}$), and **zero reverse recovery charge ($Q_{rr} = 0$)**, $\text{GaN}$ HEMTs switch at $100\text{ kHz–}10\text{ MHz}$ in compact fast chargers, data-center server PSUs, and LiDAR laser drivers ($100\text{–}650\text{ V}$).

### 16.6.3 Diamond and Ga2O3 (overview)

**Ultra-Wide-Band-Gap (UWBG)** materials push power scaling even further:
* **$\beta\text{-Ga}_2\text{O}_3$ (Gallium Oxide, $E_g \approx 4.8\text{ eV}$, $\mathcal{E}_{\text{crit}} \approx 8\text{ MV/cm}$):** Can be grown as large melt-pulled single-crystal wafers (CZ/EFG), offering $3\times$ higher BFOM than $\text{SiC}$ for multi-kilovolt unipolar devices, though limited by low thermal conductivity ($\sim 0.1\text{–}0.3\text{ W/cm}\cdot\text{K}$) and lack of shallow $p$-type dopants.
* **Synthetic Diamond ($E_g = 5.5\text{ eV}$, $\mathcal{E}_{\text{crit}} > 10\text{ MV/cm}$, $\kappa > 20\text{ W/cm}\cdot\text{K}$):** Exhibits the highest theoretical BFOM and thermal conductivity of any known material, though constrained by wafer size and deep dopant activation energies.

### 16.6.4 Material figures of merit

| Semiconductor | $E_g$ ($\text{eV}$) | $\mathcal{E}_{\text{crit}}$ ($\text{MV/cm}$) | $\mu_n$ ($\text{cm}^2/\text{V}\cdot\text{s}$) | $\kappa$ ($\text{W/cm}\cdot\text{K}$) | Normalized Unipolar $\text{BFOM} = \varepsilon_s \mu_n \mathcal{E}_{\text{crit}}^3$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Silicon ($\text{Si}$)** | $1.12$ | $0.30$ | $1400$ | $1.48$ | $1$ (Baseline) |
| **$4\text{H-SiC}$** | $3.26$ | $2.80$ | $900$ | $4.50$ | $\sim 440$ |
| **$\text{GaN}$ (2DEG)** | $3.40$ | $3.30$ | $2000$ | $2.10$ | $\sim 1400$ |
| **$\beta\text{-Ga}_2\text{O}_3$** | $4.80$ | $8.00$ | $250$ | $0.25$ | $\sim 2800$ |
| **Diamond** | $5.50$ | $10.0$ | $2200$ | $22.0$ | $> 20{,}000$ |

![Figure 16.4](./assets/Figure-16.4.png)
> *Figure 16.4: Specific on-resistance* $R_{\text{on,sp}}$ *versus breakdown voltage* $V_{\text{BR}}$ *comparing the unipolar silicon limit (*$\propto V_{\text{BR}}^2$*), silicon superjunction scaling, and wide-band-gap* $4\text{H-SiC}$ *and* $\text{GaN}$ *theoretical limits.*

### 16.6.5 High-temperature operation

Because intrinsic carrier concentration scales exponentially as $n_i(T) \propto T^{3/2}\exp\left(-\frac{E_g}{2 k_B T}\right)$, silicon devices fail around $175\text{–}200^\circ\text{C}$ as $n_i$ approaches background drift doping and thermal leakage triggers runaway. In $4\text{H-SiC}$ and $\text{GaN}$ ($E_g > 3.2\text{ eV}$), $n_i$ remains below $10^5\text{ cm}^{-3}$ even at $500^\circ\text{C}$, enabling reliable operation in harsh automotive, aerospace, and downhole geothermal environments ($250\text{–}500^\circ\text{C}$).

---


![Figure 16.6](./assets/Figure-16.6.png)
> *Figure 16.6: Unijunction transistor (UJT) and Silicon Controlled Rectifier (SCR / thyristor) four-layer $pnpn$ structure with latching $I$-$V$ curve.*

[[INDEX|← Syllabus]] | [[15-Optoelectronic-Devices|← Previous]] | [[17-Integrated-Circuit-Fabrication-Technology|Next →]]