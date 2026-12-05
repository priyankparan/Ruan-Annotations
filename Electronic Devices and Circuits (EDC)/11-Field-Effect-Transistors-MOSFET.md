---
subject: "Solid State Electronic Devices"
topic: 11
status: complete
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[10-The-MOS-Capacitor|← Previous]] | [[12-Advanced-and-Nanoscale-Devices|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 11. Field-Effect Transistors: MOSFET

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Field-Effect Transistors MOSFET))
    Basic MOSFET Operation
      NMOS and PMOS Structures
      Circuit Symbols and Device Types
      Channel Formation
      Cut-Off Linear and Saturation Regions
      Output and Transfer Characteristics
    MOSFET I-V Characteristics
      Gradual Channel Approximation
      Square-Law Model
      Bulk-Charge Model
      Channel Length Modulation
      Transconductance gm and Output Conductance gds
      Subthreshold Conduction and Swing
      Body Effect on Drain Current
    Mobility and Velocity Effects
      Surface Scattering and Effective Mobility
      Vertical Gate-Field Degradation
      Velocity Saturation Short-Channel I-V
      Carrier Velocity Overshoot
    Short-Channel Effects
      Threshold Voltage Roll-Off
      Drain-Induced Barrier Lowering DIBL
      Charge Sharing
      Punch-Through
      Hot-Carrier Effects and GIDL
      Narrow-Width Effect
    Capacitances and High-Frequency Behavior
      Intrinsic Gate Capacitances
      Overlap Fringing and Junction Capacitances
      Small-Signal Equivalent Circuit
      Unity-Gain Cutoff Frequency fT
    MOSFET Scaling
      Constant-Field Dennard Scaling
      Constant-Voltage and Generalized Scaling
      Scaling Limits and Moores Law
    CMOS Structure and MOSFET Types
      N-Well P-Well Twin-Well Processes
      CMOS Cross-Section and Latch-Up
      Enhancement Depletion Power High-Voltage MOSFETs
```

---

## 11.1 Basic MOSFET Operation

The **Metal-Oxide-Semiconductor Field-Effect Transistor (MOSFET)** is a four-terminal voltage-controlled device (**Gate $G$, Drain $D$, Source $S$, and Body/Substrate $B$**) that modulates the electrical conductance of a thin surface inversion channel between source and drain via the vertical electric field of an insulated gate electrode. Because majority carriers carry all current along a single-polarity channel, the MOSFET is a **unipolar** transistor with ultra-high DC input impedance.

### 11.1.1 Structure of n-channel and p-channel MOSFETs

1. **$n$-Channel MOSFET (NMOS):** Fabricated in a $p$-type silicon substrate (or $p$-well) of acceptor doping $N_a$. Two heavily doped $n^+$ regions—the **source ($S$)** and **drain ($D$)**—are separated laterally by a channel of **effective metallurgical channel length $L$** and **channel width $W$**, overlaid by a thin gate dielectric ($t_{\text{ox}}$, capacitance $C_{\text{ox}} = \varepsilon_{\text{ox}}/t_{\text{ox}}$) and a conductive gate electrode ($G$). Under positive gate bias ($V_{GS} > V_T$), a conducting $n$-type electron inversion channel bridges source to drain, while the source-body and drain-body $p\text{-}n$ junctions remain reverse-biased ($V_{SB} \ge 0,\ V_{DB} \ge 0$) to isolate the device from the substrate.
2. **$p$-Channel MOSFET (PMOS):** Fabricated in an $n$-type substrate (or $n$-well) of donor doping $N_d$ with two heavily doped $p^+$ source/drain regions. Applying a negative gate bias ($V_{GS} < V_T < 0$, or $V_{SG} > |V_T|$) induces a conducting $p$-type hole inversion channel carrying holes from source to drain ($V_{DS} < 0$).

### 11.1.2 Symbols and device types

* **4-Terminal Device Symbols:** Explicitly show the substrate/body terminal $B$ with a $p\text{-}n$ junction arrow pointing **inward** toward the channel for **NMOS** ($p$-body to $n$-channel) and **outward** away from the channel for **PMOS** ($n$-body to $p$-channel), plus a broken 3-segment channel line for **enhancement-mode** (normally OFF) devices or a solid unbroken channel line for **depletion-mode** (normally ON) devices.
* **3-Terminal Schematic Symbols:** When the body is tied to the source (or power supply rail $V_{SS}/V_{DD}$), simplified symbols place an outward arrow on the **source** terminal for NMOS and an inward arrow on the **source** terminal for PMOS.

![Figure 11.1](./assets/Figure-11.1.png)
> *Figure 11.1: Cross-sectional device structure of an enhancement-mode $n$-channel MOSFET showing gate length $L$, width $W$, oxide thickness $t_{\text{ox}}$, depletion region, and inversion channel, alongside standard IEEE 4-terminal and 3-terminal circuit symbols for NMOS and PMOS.*

### 11.1.3 Channel formation

With source and body grounded ($V_S = V_B = 0$) and small drain bias ($V_{DS} \approx 0$):
* When $V_{GS} < V_T$, the surface is accumulated or depleted, and the source-to-drain path consists of two back-to-back $p\text{-}n$ junctions ($n^+\text{-}p\text{-}n^+$), blocking current.
* Once $V_{GS} > V_T$, the surface potential reaches $\psi_s = 2\phi_F$, forming a continuous **mobile electron inversion layer** connecting source and drain with sheet inversion charge density (for $V_{DS} \approx 0$):
  $$Q_{\text{inv}}'(0) = -C_{\text{ox}}(V_{GS} - V_T)$$

### 11.1.4 Linear (triode) region

When $V_{GS} > V_T$ and a small-to-moderate positive drain-to-source voltage $V_{DS} > 0$ is applied, electrons flow from source ($x = 0$) to drain ($x = L$), creating conventional positive drain current $I_D$ entering the drain:
* Along the channel, the local channel-to-source electrostatic potential $V(x)$ rises monotonically from $V(0) = 0$ at the source to $V(L) = V_{DS}$ at the drain.
* Consequently, the local gate-to-channel overdrive voltage $V_{GS} - V(x) - V_T$ decreases from source to drain, tapering the inversion charge density from $-C_{\text{ox}}(V_{GS} - V_T)$ at the source to $-C_{\text{ox}}(V_{GS} - V_{DS} - V_T)$ at the drain.
* As long as $V_{DS} < V_{GS} - V_T$ ($V_{GD} > V_T$), the inversion channel remains continuous all the way to the drain, and the MOSFET operates in the **linear (triode or non-saturation) region**.

### 11.1.5 Saturation region and pinch-off

As $V_{DS}$ is increased until $V_{DS} = V_{DS,\text{sat}} = V_{GS} - V_T$ (equivalently, $V_{GD} = V_T$), the local gate-to-channel overdrive right at the drain end ($x = L$) drops to zero, reducing the mobile inversion charge density at the drain edge to zero ($Q_{\text{inv}}'(L) \to 0$). This condition is called **channel pinch-off**:
* For $V_{DS} > V_{GS} - V_T$, the pinch-off point moves slightly toward the source ($x = L' < L$), leaving a narrow depleted high-field region ($L - L'$) between the pinched-off channel tip and the $n^+$ drain.
* Because the potential at the pinch-off point remains clamped at $V(L') = V_{GS} - V_T$, the voltage drop across the conducting channel ($0 \le x \le L'$) remains fixed at $V_{GS} - V_T$, and every electron reaching $x = L'$ is swept immediately across the drain depletion region into the drain. Hence, $I_D$ **saturates** at a nearly constant value $I_{D,\text{sat}}$ independent of further increases in $V_{DS}$ (neglecting channel-length modulation).

### 11.1.6 Cut-off

When $V_{GS} < V_T$, no strong inversion channel exists between source and drain, so ideal drain current is zero ($I_D = 0$, neglecting weak subthreshold diffusion leakage).

### 11.1.7 Output and transfer characteristics

* **Output Characteristics ($I_D$ vs. $V_{DS}$ for parametric steps of $V_{GS}$):** Shows the ohmic/linear rise for $V_{DS} < V_{GS} - V_T$, separated by the parabolic pinch-off locus $I_{D,\text{sat}} = \frac{1}{2}\mu_n C_{\text{ox}} \frac{W}{L} V_{DS,\text{sat}}^2$ from the flat saturation region ($V_{DS} \ge V_{GS} - V_T$).
* **Transfer Characteristics ($I_D$ and $\sqrt{I_D}$ vs. $V_{GS}$ at fixed $V_{DS}$):** In saturation, $\sqrt{I_{D,\text{sat}}}$ is a straight line with $V_{GS}$-axis intercept equal to $V_T$.

![Figure 11.2](./assets/Figure-11.2.png)
> *Figure 11.2: NMOS transistor electrical characteristics: (a) output characteristics $I_D$ versus $V_{DS}$ showing linear, pinch-off boundary, and saturation regimes, and (b) transfer characteristics $I_D$ and $\sqrt{I_D}$ versus $V_{GS}$ in saturation.*

## 11.2 MOSFET I-V Characteristics

### 11.2.1 Gradual channel approximation

To derive closed-form analytical $I\text{-}V$ equations, the **Gradual Channel Approximation (GCA)** assumes that the vertical gate electric field $\mathcal{E}_y$ (controlling inversion charge) is much larger than the lateral source-to-drain electric field $\mathcal{E}_x$ (driving current flow), i.e., $\left|\frac{\partial \mathcal{E}_x}{\partial x}\right| \ll \left|\frac{\partial \mathcal{E}_y}{\partial y}\right|$, valid for long-channel devices ($L \gg W_{d,\max}, t_{\text{ox}}$). Under GCA, 1D MOS electrostatics apply independently at each position $x$ along the channel.

### 11.2.2 Square-law model

**Derivation of the Shichman-Hodges Square-Law Equations:**
Assume uniform substrate doping $N_a$, constant surface electron mobility $\mu_n$, negligible diffusion current above threshold, and ignore the variation of bulk depletion charge $Q_d'(x)$ along the channel (approximating $Q_d'(x) \approx Q_{d,\max}$ everywhere so $V_T$ is constant along $x$). At position $x$ where the channel-to-source potential is $V(x)$, the local mobile inversion charge per unit area is:

$$Q_{\text{inv}}'(x) = -C_{\text{ox}}\big[V_{GS} - V(x) - V_T\big]$$

The steady-state drift drain current $I_D$ crossing any vertical slice of width $W$ at position $x$ is:

$$I_D = -W \, Q_{\text{inv}}'(x) \, v_d(x) = W \, \mu_n \, C_{\text{ox}}\big[V_{GS} - V(x) - V_T\big] \frac{dV(x)}{dx}$$

Separating variables and integrating from the source ($x = 0, V = 0$) to the drain ($x = L, V = V_{DS}$) with constant $I_D$:

$$\int_0^L I_D \, dx = \mu_n C_{\text{ox}} W \int_0^{V_{DS}} \big(V_{GS} - V_T - V\big)\, dV$$

$$I_D L = \mu_n C_{\text{ox}} W \left[(V_{GS} - V_T)V_{DS} - \frac{1}{2}V_{DS}^2\right]$$

Dividing by $L$ gives the **linear (triode) region drain current equation**:

$$I_D = \mu_n C_{\text{ox}} \frac{W}{L}\left[(V_{GS} - V_T)V_{DS} - \frac{1}{2}V_{DS}^2\right] = k_n' \frac{W}{L}\left[(V_{GS} - V_T)V_{DS} - \frac{1}{2}V_{DS}^2\right], \qquad V_{DS} \le V_{GS} - V_T$$

where $k_n' = \mu_n C_{\text{ox}}$ ($\text{A/V}^2$) is the **process transconductance parameter** and $\beta_n = k_n' (W/L)$ is the **device transconductance parameter**. At small $V_{DS} \ll 2(V_{GS} - V_T)$, the quadratic term vanishes and the MOSFET acts as a voltage-controlled linear resistor of on-resistance:

$$R_{\text{on}} = \left[\mu_n C_{\text{ox}} \frac{W}{L}(V_{GS} - V_T)\right]^{-1}$$

Evaluating $I_D$ at the pinch-off boundary $V_{DS} = V_{DS,\text{sat}} = V_{GS} - V_T$ yields the **saturation region square-law equation**:

$$I_{D,\text{sat}} = \frac{1}{2} \mu_n C_{\text{ox}} \frac{W}{L}(V_{GS} - V_T)^2, \qquad V_{DS} \ge V_{GS} - V_T$$

### 11.2.3 Bulk-charge model

In reality, because channel potential $V(x)$ reverse-biases the channel-to-substrate region along $x$, the depletion width $W_d(x) = \sqrt{\frac{2\varepsilon_s [2\phi_F + V(x)]}{q N_a}}$ widens toward the drain, increasing negative bulk depletion charge $|Q_d'(x)| = \sqrt{2 q \varepsilon_s N_a [2\phi_F + V(x)]}$ and locally raising threshold voltage toward the drain. Integrating $Q_{\text{inv}}'(x) = -C_{\text{ox}}[V_{GS} - V(x) - V_{\text{FB}} - 2\phi_F] - Q_d'(x)$ from $0$ to $V_{DS}$ yields the exact **bulk-charge model**:

$$I_D = \mu_n C_{\text{ox}} \frac{W}{L}\left\{\left(V_{GS} - V_{\text{FB}} - 2\phi_F - \frac{V_{DS}}{2}\right)V_{DS} - \frac{2}{3}\gamma \left[(2\phi_F + V_{DS})^{3/2} - (2\phi_F)^{3/2}\right]\right\}$$

Because bulk charge grows toward the drain, pinch-off occurs at a slightly lower drain voltage $V_{DS,\text{sat}} < V_{GS} - V_T$, reducing saturation current below the simple square-law prediction.

### 11.2.4 Channel length modulation

In saturation ($V_{DS} > V_{DS,\text{sat}}$), the excess drain voltage $V_{DS} - V_{DS,\text{sat}}$ drops across a drain depletion region of width $\Delta L \propto \sqrt{V_{DS} - V_{DS,\text{sat}}}$, shortening the effective conducting channel length to $L_{\text{eff}} = L - \Delta L$. Since $I_{D,\text{sat}} \propto 1/(L - \Delta L) \approx \frac{1}{L}(1 + \Delta L / L)$, drain current slopes slightly upward in saturation:

$$I_D = \frac{1}{2}\mu_n C_{\text{ox}} \frac{W}{L}(V_{GS} - V_T)^2 (1 + \lambda V_{DS})$$

where $\lambda \propto 1/L$ ($\text{V}^{-1}$) is the **channel-length modulation parameter** (analogous to $1/V_A$ in a BJT).

### 11.2.5 Transconductance and output conductance

1. **Transconductance ($g_m$):** Measures small-signal drain current modulation per unit gate-source voltage change at constant $V_{DS}$:
   $$g_m = \left.\frac{\partial I_D}{\partial V_{GS}}\right|_{V_{DS}} = \begin{cases} \mu_n C_{\text{ox}} \dfrac{W}{L} V_{DS}, & \text{Linear region} \\[6pt] \mu_n C_{\text{ox}} \dfrac{W}{L}(V_{GS} - V_T) = \sqrt{2 \mu_n C_{\text{ox}} \dfrac{W}{L} I_D} = \dfrac{2 I_D}{V_{GS} - V_T}, & \text{Saturation region} \end{cases}$$
2. **Output Conductance ($g_{ds}$) and Output Resistance ($r_o$):** Measures small-signal drain current variation per unit drain-source voltage change at constant $V_{GS}$:
   $$g_{ds} = \left.\frac{\partial I_D}{\partial V_{DS}}\right|_{V_{GS}} \approx \lambda I_D \qquad \Longrightarrow \qquad r_o = \frac{1}{g_{ds}} \approx \frac{1}{\lambda I_D}$$

### 11.2.6 Subthreshold conduction and swing

For gate voltages slightly below threshold ($V_{GS} < V_T$, weak inversion $\phi_F < \psi_s < 2\phi_F$), a small concentration of mobile electrons $n(0) \propto \exp(q\psi_s / k_B T)$ still exists at the surface. Because surface potential $\psi_s$ is nearly uniform along the channel when $V_{DS} > 3 V_T$, lateral electric field is negligible and current flows via **minority-carrier diffusion** from source to drain, decaying **exponentially** as $V_{GS}$ drops below $V_T$:

$$I_{D,\text{sub}} = I_{D0} \exp\left(\frac{q(V_{GS} - V_T)}{n k_B T}\right)\left(1 - e^{-q V_{DS}/k_B T}\right), \qquad n = 1 + \frac{C_d + C_{it}}{C_{\text{ox}}}$$

where $n \ge 1$ is the **subthreshold ideality (body-effect) factor** determined by the capacitive voltage divider between $C_{\text{ox}}$ and $C_d + C_{it}$.

The **Subthreshold Swing ($SS$)** (expressed in $\text{mV/decade}$) is the gate voltage reduction required to decrease subthreshold leakage current $I_{D,\text{sub}}$ by one order of magnitude ($10\times$):

$$SS \equiv \left(\frac{d\log_{10} I_{D,\text{sub}}}{dV_{GS}}\right)^{-1} = n \left(\frac{k_B T}{q}\right)\ln(10) = n \cdot 2.303 V_T$$

> [!important] Key Fact
> **The Boltzmann Thermionic Limit ($60\text{ mV/dec}$):** Even in an ideal MOSFET with zero depletion and interface capacitance ($C_d = C_{it} = 0 \implies n = 1$), the subthreshold swing at room temperature ($T = 300\text{ K}$) cannot be steeper than **$SS_{\min} = 2.303 \times 25.85\text{ mV} \approx 60\text{ mV/decade}$**. Practical planar MOSFETs exhibit $SS \approx 70\text{–}100\text{ mV/dec}$, preventing supply voltage $V_{DD}$ from scaling below $\sim 0.6\text{–}0.7\text{ V}$ without excessive OFF-state standby leakage power ($I_{\text{off}}$).

### 11.2.7 Body effect on drain current

Applying a reverse body-to-source bias $V_{SB} > 0$ increases $V_T(V_{SB}) = V_{T0} + \gamma(\sqrt{2\phi_F + V_{SB}} - \sqrt{2\phi_F})$, which reduces gate overdrive $V_{GS} - V_T$ and lowers $I_D$ in both linear and saturation regions. For small AC body voltage variations $v_{bs}$, this is modeled by a **body transconductance** $g_{mb}$:

$$g_{mb} = \left.\frac{\partial I_D}{\partial V_{BS}}\right|_{V_{GS}, V_{DS}} = -g_m \frac{\partial V_T}{\partial V_{BS}} = g_m \frac{\partial V_T}{\partial V_{SB}} = \frac{\gamma}{2\sqrt{2\phi_F + V_{SB}}} g_m = \chi_b g_m$$

where $\chi_b \approx 0.1\text{–}0.3$.


![Figure 11.6](./assets/Figure-11.6.png)
> *Figure 11.6: Long-channel enhancement MOSFET $I_D$-$V_{DS}$ output characteristics (cutoff, linear/triode, saturation) and $I_D$-$V_{GS}$ transfer curve.*

## 11.3 Mobility and Velocity Effects

### 11.3.1 Surface scattering and effective mobility

Carriers moving in a MOSFET inversion layer are confined within $1\text{–}3\text{ nm}$ of the $\text{Si/SiO}_2$ interface, undergoing **surface roughness scattering** against atomic-scale steps at the interface in addition to bulk phonon and Coulomb scattering. Consequently, the **effective channel mobility** $\mu_{\text{eff}}$ is roughly half of the bulk mobility ($\mu_{n,\text{eff}} \approx 400\text{–}600\text{ cm}^2/\text{V}\cdot\text{s}$ and $\mu_{p,\text{eff}} \approx 150\text{–}200\text{ cm}^2/\text{V}\cdot\text{s}$ in lightly doped silicon).

### 11.3.2 Mobility degradation with gate field

Increasing $V_{GS}$ increases the vertical transverse electric field $\mathcal{E}_{\text{eff}} = \frac{|Q_d'| + \eta |Q_{\text{inv}}'|}{\varepsilon_s}$, pressing inversion carriers more tightly against the rough $\text{Si/SiO}_2$ interface and degrading $\mu_{\text{eff}}$:

$$\mu_{\text{eff}}(V_{GS}) = \frac{\mu_0}{1 + \theta (V_{GS} - V_T)}$$

where $\theta \approx 0.05\text{–}0.2\text{ V}^{-1}$ is the empirical mobility degradation factor.

### 11.3.3 Velocity saturation and short-channel I-V

In short-channel MOSFETs ($L \lesssim 0.25\ \mu\text{m}$), the lateral electric field $\mathcal{E}_x \sim V_{DS}/L$ readily exceeds the critical saturation field $\mathcal{E}_{\text{sat}} = \frac{2 v_{\text{sat}}}{\mu_{\text{eff}}}$ ($\sim 2\text{–}4 \times 10^4\text{ V/cm}$ in $\text{Si}$), causing carriers to reach **velocity saturation** ($v_d \to v_{\text{sat}} \approx 10^7\text{ cm/s}$) **before** reaching classical pinch-off ($V_{DS,\text{sat}} < V_{GS} - V_T$):

$$I_{D,\text{sat}} = W \, C_{\text{ox}} \, v_{\text{sat}} \, (V_{GS} - V_T - V_{DS,\text{sat}}) \approx W \, C_{\text{ox}} \, v_{\text{sat}} \, (V_{GS} - V_T)$$

> [!important] Key Fact
> **Linear vs. Quadratic Scaling in Short-Channel MOSFETs:** Under complete velocity saturation, saturation drain current scales **linearly** with gate overdrive $(V_{GS} - V_T)$ rather than quadratically $(V_{GS} - V_T)^2$, becomes **independent of channel length $L$**, and yields a constant transconductance $g_m = W C_{\text{ox}} v_{\text{sat}}$.

### 11.3.4 Carrier velocity overshoot

In ultra-short-channel MOSFETs ($L < 50\text{ nm}$), carriers enter the high-field channel and exit into the drain within a time shorter than the energy relaxation time ($\tau_E \sim 0.1\text{–}0.3\text{ ps}$) required to emit optical phonons. As a result, carriers transiently accelerate to velocities **exceeding the steady-state bulk saturation velocity $v_{\text{sat}}$** (**velocity overshoot**), boosting nanoscale drive current above the simple velocity-saturation limit.


![Figure 11.7](./assets/Figure-11.7.png)
> *Figure 11.7: Carrier drift velocity saturation $v_d(E)$ in silicon and its linearizing effect on short-channel MOSFET $I_{D,\text{sat}}$ spacing.*

## 11.4 Short-Channel Effects

When the channel length $L$ becomes comparable to the source and drain depletion widths ($x_{dS} + x_{dD}$), two-dimensional electrostatic coupling from the drain and source terminals compromises gate control over the channel, producing **Short-Channel Effects (SCEs)**.

### 11.4.1 Threshold voltage roll-off

In a long-channel MOSFET, the gate controls virtually all depletion charge under the channel. In a short-channel device, the built-in depletion regions of the $n^+$ source and drain junctions already terminate part of the field lines originating from the ionized acceptors near the channel ends, leaving a trapezoidal (rather than rectangular) depletion charge controlled by the gate. Because the gate needs to support less depletion charge, **$V_T$ decreases rapidly as channel length $L$ shrinks** (**$V_T$ roll-off**).

### 11.4.2 Drain-induced barrier lowering

In a short-channel device, applying a high drain voltage $V_{DS}$ extends the drain depletion field laterally across the channel all the way to the **source-to-channel potential barrier**, pulling down the surface potential barrier at the source end. Lowering this injection barrier allows more electrons to thermionically surmount the barrier from source to channel even when $V_{GS} < V_T$, causing $V_T$ to drop further with increasing $V_{DS}$ and exponentially increasing subthreshold leakage current—a 2D electrostatic effect known as **Drain-Induced Barrier Lowering (DIBL)** (measured in $\text{mV/V}$, typically $30\text{–}100\text{ mV/V}$).

### 11.4.3 Charge sharing

Yau's **charge-sharing model** quantifies $V_T$ roll-off geometrically by approximating the gate-controlled depletion volume as a trapezoid of top width $L$ and bottom width $L' = L - 2\Delta L_s$:

$$\Delta V_T = -\frac{|Q_{d,\max}|}{C_{\text{ox}}}\frac{r_j}{L}\left(\sqrt{1 + \frac{2 W_{d,\max}}{r_j}} - 1\right)$$

showing that shallow source/drain junctions ($r_j$), thin oxides (high $C_{\text{ox}}$), and small depletion widths ($W_{d,\max}$) suppress $V_T$ roll-off.

### 11.4.4 Punch-through

If $V_{DS}$ is raised high enough in a very short, lightly doped channel, the drain depletion region expands until it merges directly with the source depletion region **beneath** the surface channel. Once the source-to-drain potential barrier collapses in the subsurface bulk, a large space-charge-limited current flows uncontrollably from source to drain that cannot be turned off by the gate (**punch-through breakdown**).

### 11.4.5 Hot-carrier effects

High lateral electric fields near the drain pinch-off region accelerate channel electrons to high kinetic energies (**hot electrons**):
1. **Impact Ionization & Substrate Current:** Hot electrons generate electron-hole pairs near the drain; holes are swept into the substrate as measurable **substrate current $I_{\text{sub}}$** (which can forward-bias the source-body junction and trigger snapback/latch-up).
2. **Gate Oxide Injection & Degradation:** A fraction of hot carriers surmounts the $\text{Si/SiO}_2$ barrier ($\sim 3.1\text{ eV}$), becoming trapped in the oxide ($Q_{ot}$) or breaking $\equiv\text{Si–H}$ interface bonds ($D_{it}$), causing permanent $V_T$ shift and $g_m$ degradation (**hot-carrier injection, HCI**).

### 11.4.6 Gate-induced drain leakage

When the gate is biased negatively ($V_{GS} \le 0$) in OFF state while the drain is at high positive supply voltage ($V_{DS} = V_{DD}$), a large vertical field develops across the gate-to-drain overlap region. This creates a deep-depletion layer in the $n^+$ drain edge steep enough for valence electrons to tunnel into the conduction band (**band-to-band tunneling**), producing undesirable OFF-state drain-to-substrate leakage current (**Gate-Induced Drain Leakage, GIDL**).

### 11.4.7 Narrow-width effect

When the channel width $W$ shrinks to submicron dimensions, the depletion region spreads laterally beneath the surrounding thick field oxide (LOCOS or STI edges), adding extra fringe depletion charge that the gate must support. Consequently, **$V_T$ increases as width $W$ becomes very narrow** (opposite in sign to short-channel $V_T$ roll-off).

![Figure 11.3](./assets/Figure-11.3.png)
> *Figure 11.3: Short-channel electrostatic effects in a scaled MOSFET: (a) trapezoidal charge sharing between source, drain, and gate depletion regions, and (b) Drain-Induced Barrier Lowering (DIBL) showing suppression of the source-to-channel potential barrier at high $V_{DS}$.*

## 11.5 MOSFET Capacitances and High-Frequency Behavior

### 11.5.1 Gate capacitances

Total intrinsic gate oxide capacitance is $C_{\text{ox,tot}} = C_{\text{ox}} W L$. Depending on the operating regime, this intrinsic capacitance partitions differently among the **Gate ($G$), Source ($S$), Drain ($D$), and Body ($B$)** terminals:

| Operating Regime | $C_{gb}$ (Gate-to-Body) | $C_{gs}$ (Gate-to-Source) | $C_{gd}$ (Gate-to-Drain) | Physical Explanation |
| :--- | :--- | :--- | :--- | :--- |
| **Cut-Off** ($V_{GS} < V_T$) | $\dfrac{C_{\text{ox}} W L \cdot C_d}{C_{\text{ox}} + C_d}$ | $C_{\text{ov}}$ (overlap only) | $C_{\text{ov}}$ (overlap only) | No channel; gate couples through oxide & depletion layer to body |
| **Linear** ($V_{DS} \ll V_{GS} - V_T$) | $0$ | $\frac{1}{2} C_{\text{ox}} W L + C_{\text{ov}}$ | $\frac{1}{2} C_{\text{ox}} W L + C_{\text{ov}}$ | Continuous channel screens body; split symmetrically between $S$ and $D$ |
| **Saturation** ($V_{DS} \ge V_{GS} - V_T$) | $0$ | $\frac{2}{3} C_{\text{ox}} W L + C_{\text{ov}}$ | $C_{\text{ov}}$ (overlap only) | Pinched-off drain decoupled from channel; integrating tapered charge gives $\frac{2}{3}$ to $S$ |

### 11.5.2 Overlap and fringing capacitances

Because source and drain dopants diffuse laterally by distance $L_{\text{ov}}$ beneath the gate edge, parasitic **gate-source and gate-drain overlap capacitances** exist in all operating regimes:

$$C_{gso} = C_{gdo} = C_{\text{ox}} W L_{\text{ov}} \equiv C_{\text{ov}} W$$

plus outer electrostatic fringing capacitance between the gate sidewall and source/drain electrodes. In saturation, $C_{gd} = C_{gdo}$ acts as a critical **Miller feedback capacitance** limiting high-frequency voltage gain.

### 11.5.3 Junction capacitances

The reverse-biased source-to-body and drain-to-body $p\text{-}n$ junctions contribute voltage-dependent **depletion capacitances** $C_{sb}$ and $C_{db}$, each consisting of a bottom-plate area component ($C_j A$) and a perimeter sidewall component ($C_{jsw} P$).

### 11.5.4 Small-signal model of the MOSFET

At high frequencies, the MOSFET is modeled by its transconductance generator $g_m v_{gs}$, body-effect generator $g_{mb} v_{bs}$, finite output resistance $r_o = (\lambda I_D)^{-1}$, and the five terminal capacitances $C_{gs}, C_{gd}, C_{gb}, C_{sb}, C_{db}$.

### 11.5.5 Cut-off frequency

Short-circuiting the drain to ground ($v_{ds} = 0$) and applying a small-signal AC current $i_g$ to the gate gives input current $i_g = j\omega(C_{gs} + C_{gd}) v_{gs}$ and output current $i_d = g_m v_{gs}$. Setting $|i_d / i_g| = 1$ yields the **unity-current-gain cutoff frequency** $f_T$:

$$f_T = \frac{g_m}{2\pi(C_{gs} + C_{gd})}$$

Substituting the long-channel saturation expressions $g_m = \mu_n C_{\text{ox}} \frac{W}{L}(V_{GS} - V_T)$ and $C_{gs} + C_{gd} \approx \frac{2}{3} C_{\text{ox}} W L$ highlights why scaling channel length $L$ downward dramatically increases transistor speed:

$$f_T \approx \frac{3 \mu_n (V_{GS} - V_T)}{4\pi L^2} \propto \frac{1}{L^2} \qquad (\text{long channel}), \qquad f_T \approx \frac{v_{\text{sat}}}{2\pi L} \propto \frac{1}{L} \qquad (\text{velocity-saturated})$$

![Figure 11.4](./assets/Figure-11.4.png)
> *Figure 11.4: (a) Variation of intrinsic MOSFET gate capacitances ($C_{gs}, C_{gd}, C_{gb}$) across cut-off, saturation, and linear regions, and (b) high-frequency small-signal equivalent circuit of a MOSFET.*

## 11.6 MOSFET Scaling

For over four decades, shrinking MOSFET dimensions according to systematic **scaling laws** simultaneously boosted circuit density, switching speed, and energy efficiency.

### 11.6.1 Constant-field scaling

Proposed by Robert Dennard and co-workers in 1974 (**Dennard Scaling**), **constant-field scaling** scales all lateral and vertical device dimensions ($L, W, t_{\text{ox}}, r_j$) **and** all operating voltages ($V_{DD}, V_T$) downward by a dimensionless scaling factor $\kappa > 1$, while increasing substrate doping by $\kappa$ ($N_a \to \kappa N_a$) so that **all internal electric fields remain constant**:

| Device / Circuit Parameter | Scaling Factor (Constant-Field $\kappa > 1$) | Constant-Voltage Scaling ($\kappa > 1$) |
| :--- | :--- | :--- |
| **Dimensions ($L, W, t_{\text{ox}}$)** | $1 / \kappa$ | $1 / \kappa$ |
| **Substrate Doping ($N_a$)** | $\kappa$ | $\kappa^2$ |
| **Supply & Threshold Voltage ($V_{DD}, V_T$)** | $1 / \kappa$ | $1$ (unchanged) |
| **Electric Field ($\mathcal{E}$)** | $1$ (constant) | $\kappa$ (increases!) |
| **Drain Current per Device ($I_D$)** | $1 / \kappa$ | $\kappa$ |
| **Gate Capacitance ($C_g = C_{\text{ox}} W L$)** | $1 / \kappa$ | $1 / \kappa$ |
| **Intrinsic Gate Delay ($\tau = C_g V_{DD} / I_D$)** | $1 / \kappa$ (faster) | $1 / \kappa^2$ (much faster) |
| **Power Dissipation per Device ($P = I_D V_{DD}$)** | $1 / \kappa^2$ | $\kappa$ |
| **Device Density (Transistors / Area)** | $\kappa^2$ | $\kappa^2$ |
| **Power Density ($P / \text{Area}$)** | $1$ (**constant!**) | $\kappa^3$ (thermal runaway!) |

### 11.6.2 Constant-voltage scaling

When system interface standards prevented $V_{DD}$ from scaling alongside geometry, **constant-voltage scaling** kept $V_{DD}$ fixed while shrinking $L, W, t_{\text{ox}}$ by $1/\kappa$. While switching delay improved as $1/\kappa^2$, internal electric fields grew by $\kappa$ (causing velocity saturation, hot-carrier reliability wear-out, and oxide breakdown) and **power density exploded as $\kappa^3$**, quickly hitting thermal dissipation limits.

### 11.6.3 Generalized scaling

**Generalized scaling** compromises between constant-field and constant-voltage rules by scaling dimensions by $1/\kappa$ and voltages by a smaller factor $1/\alpha_v$ ($1 < \alpha_v < \kappa$), allowing electric fields to rise moderately ($\kappa/\alpha_v$) while keeping power density manageable.

### 11.6.4 Scaling limits

Classical planar Dennard scaling stalled around the $90\text{–}65\text{ nm}$ technology nodes due to **non-scaling physical constants**:
1. **Thermal Voltage ($k_B T / q = 25.9\text{ mV}$):** Because the $60\text{ mV/dec}$ subthreshold swing does not scale with geometry, $V_T$ cannot be lowered below $\sim 0.25\text{–}0.35\text{ V}$ without exponential OFF-state leakage current, preventing $V_{DD}$ from scaling below $\sim 0.7\text{ V}$ (**the end of Dennard power-density scaling**).
2. **Gate Oxide Tunneling Limit:** Scaling $\text{SiO}_2$ below $\sim 1.2\text{ nm}$ ($\sim 4\text{ atomic layers}$) causes excessive direct-tunneling gate leakage, requiring **high-$\kappa$ / metal-gate (HKMG)** stacks.
3. **Random Dopant Fluctuations (RDF) & Short-Channel SCEs:** At nanometer channel volumes, statistical variations in the discrete number of dopant atoms cause severe $V_T$ mismatch, requiring undoped ultra-thin bodies (**FD-SOI** and **FinFETs**).

### 11.6.5 Moore's law and roadmap

Formulated by Gordon Moore in 1965 (and refined in 1975), **Moore's Law** observed that the number of components per integrated circuit doubles approximately every **18–24 months**, driven first by planar dimensional scaling and sustained in the nanoscale era through **equivalent scaling** (strained silicon, high-$\kappa$/metal gates, FinFETs, Gate-All-Around nanosheets, and 3D heterogeneous packaging).


![Figure 11.8](./assets/Figure-11.8.png)
> *Figure 11.8: Constant-field Dennard MOSFET scaling geometry and short-channel threshold-voltage roll-off / DIBL barrier lowering.*

## 11.7 CMOS Device Structure

**Complementary MOS (CMOS)** integrates both enhancement-mode **NMOS** and **PMOS** transistors onto the same silicon die. Because either the NMOS pull-down network or the PMOS pull-up network is OFF in any static logic state, static CMOS consumes **virtually zero steady-state DC power**.

### 11.7.1 n-well, p-well, and twin-well processes

* **$n$-Well Process:** Starts with a $p$-type substrate (hosting NMOS directly) and implants a deep $n$-well tub to house PMOS transistors.
* **$p$-Well Process:** Starts with an $n$-type substrate (hosting PMOS directly) and implants a $p$-well tub for NMOS.
* **Twin-Well (Twin-Tub) Process:** Starts with a lightly doped epitaxial substrate and independently implants **both** an $n$-well and a $p$-well, allowing the threshold voltages, body effects, and mobilities of NMOS and PMOS devices to be optimized independently without counter-doping compromises.

### 11.7.2 CMOS cross-section

Adjacent NMOS and PMOS transistors are electrically isolated laterally by **Shallow Trench Isolation (STI)**—oxide-filled trenches etched into the silicon—with well taps tying the $p$-well to $V_{SS}$ (ground) and the $n$-well to $V_{DD}$ so all well-to-substrate junctions remain reverse-biased.

### 11.7.3 Latch-up mechanism

Every bulk CMOS cross-section inherently contains a parasitic four-layer **$p^+\text{–}n\text{-}p\text{-}n^+$ thyristor (SCR)** structure formed by the $p^+$ source/drain of a PMOS, the $n$-well, the $p$-substrate, and the $n^+$ source/drain of an adjacent NMOS:
* These four layers constitute two cross-coupled parasitic BJTs: a vertical **$p\text{-}n\text{-}p$** transistor (emitter = PMOS $p^+$, base = $n$-well, collector = $p$-substrate) and a lateral **$n\text{-}p\text{-}n$** transistor (emitter = NMOS $n^+$, base = $p$-substrate, collector = $n$-well), shunted by finite well and substrate spreading resistances $R_{\text{well}}$ and $R_{\text{sub}}$.
* If a transient voltage spike or radiation event injects sufficient substrate/well current to forward-bias one emitter-base junction ($I R_{\text{sub}} \gtrsim 0.7\text{ V}$ or $I R_{\text{well}} \gtrsim 0.7\text{ V}$) **and** the product of their current gains satisfies $\beta_{npn} \beta_{pnp} > 1$, positive regenerative feedback locks both transistors into hard saturation, creating a low-impedance short circuit directly between $V_{DD}$ and $V_{SS}$ (**CMOS latch-up**) that persists until power is cycled or the chip burns out.

### 11.7.4 Latch-up prevention

1. **Frequent Well & Substrate Taps:** Place heavily doped $p^+$ and $n^+$ guard-ring substrate/well contacts close to every transistor to minimize $R_{\text{sub}}$ and $R_{\text{well}}$.
2. **Retrograde Wells & Epitaxial Substrates:** Grow a lightly doped $p^-$ epitaxial layer on a heavily doped $p^{++}$ substrate to shunt substrate currents into a low-resistance ground plane.
3. **Deep Trench Isolation / Silicon-on-Insulator (SOI):** Physically sever the parasitic lateral $n\text{-}p\text{-}n$ and vertical $p\text{-}n\text{-}p$ paths with deep oxide trenches or buried oxide layers (eliminating latch-up completely in SOI).

![Figure 11.5](./assets/Figure-11.5.png)
> *Figure 11.5: Twin-well CMOS cross-section showing Shallow Trench Isolation (STI), well taps, and the parasitic cross-coupled $p\text{-}n\text{-}p$ and $n\text{-}p\text{-}n$ bipolar transistors responsible for CMOS latch-up.*

### 11.7.5 Complementary device matching

Because bulk hole mobility is roughly $2.5\text{–}3\times$ lower than electron mobility ($\mu_n \approx 2.5\,\mu_p$), a symmetric CMOS inverter matches pull-up and pull-down drive currents ($I_{Dn} = |I_{Dp}|$) by sizing the PMOS channel width $(W/L)_p \approx 2.5\,(W/L)_n$ (though uniaxial compressive $\text{SiGe}$ strain in modern FinFETs nearly equalizes hole and electron mobilities).

## 11.8 MOSFET Types

### 11.8.1 Enhancement-mode MOSFET

Normally OFF at $V_{GS} = 0$ ($V_{Tn} > 0$, $V_{Tp} < 0$), serving as the universal building block of digital CMOS logic and analog circuits.

### 11.8.2 Depletion-mode MOSFET

Fabricated with a shallow donor implant beneath the gate oxide in an NMOS structure so a conductive $n$-channel exists even at $V_{GS} = 0$ ($V_{Tn} < 0$). Applying a negative gate bias ($V_{GS} < V_{Tn} < 0$) depletes the channel to turn the device OFF. Depletion-mode NMOS devices are widely used as current-source active loads and normally-ON power switches.

### 11.8.3 Power MOSFET

Lateral IC MOSFETs cannot sustain high voltages or high currents because drain-to-gate breakdown occurs across the thin gate oxide and lateral chip area is wasted. **Discrete Power MOSFETs** (such as **DMOS / VDMOS** and **Trench UMOS**) rotate current flow **vertically**:
* Thousands of parallel micro-cells on the top surface conduct current vertically down through a thick, lightly doped $n^-$ **epitaxial drift layer** (which supports $30\text{ V}$ to $> 1000\text{ V}$ in the OFF state) to a large backside drain contact, combining fast majority-carrier switching with low on-resistance $R_{DS(\text{on})}$.

### 11.8.4 High-voltage MOSFET structures

**Lateral Diffused MOS (LDMOS)** transistors integrate high-voltage power stages ($20\text{–}100\text{ V}$) onto planar BiCMOS/BCD chips by inserting a lightly doped lateral $n^-$ drift extension between the channel and the $n^+$ drain, graded with field plates to spread peak electric fields away from the gate edge.

---

![Figure 11.9](./assets/Figure-11.9.png)
> *Figure 11.9: Comparison of enhancement vs. depletion and $n$-channel vs. $p$-channel MOSFET cross-sections, transfer curves, and standard IEEE circuit symbols.*


[[INDEX|← Syllabus]] | [[10-The-MOS-Capacitor|← Previous]] | [[12-Advanced-and-Nanoscale-Devices|Next →]]