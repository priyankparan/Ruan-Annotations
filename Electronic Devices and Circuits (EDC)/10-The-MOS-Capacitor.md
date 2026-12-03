---
subject: "Solid State Electronic Devices"
topic: 10
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[09-Bipolar-Junction-Transistors|← Previous]] | [[11-Field-Effect-Transistors-MOSFET|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 10. The MOS Capacitor

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((The MOS Capacitor))
    MOS Structure
      Gate Oxide Semiconductor Stack
      Metal and Semiconductor Work Functions
      "Work Function Difference $$\Phi_{ms}$$"
      Ideal MOS Flat-Band Diagram
    Ideal MOS Operating Regimes
      Accumulation
      Depletion
      Inversion
      Surface Potential and Band Bending
      Strong Inversion Threshold Condition
      "Maximum Depletion Width $$W_{d,\max}$$"
      Semiconductor Charge and Electrostatics
    Capacitance-Voltage Characteristics
      "Oxide Capacitance $$C_{\text{ox}}$$"
      "Depletion Capacitance $$C_d$$"
      Low-Frequency Quasi-Static C-V
      High-Frequency C-V
      Deep Depletion
      p-Type vs n-Type C-V Curves
    Real MOS Capacitor
      "Flat-Band Voltage $$V_{FB}$$"
      "Four Oxide Charges $$Q_f, Q_{it}, Q_m, Q_{ot}$$"
      C-V Shifts and Stretch-Out
      Polysilicon Gate Depletion
      Quantum Inversion Layer Effects
    Threshold Voltage
      "Ideal and Real $$V_T$$ Equations"
      Substrate Body Effect
      Threshold Adjustment Implants
      Enhancement vs Depletion Devices
    Oxide Reliability and CCDs
      Dielectric Breakdown and TDDB
      Fowler-Nordheim and Direct Tunneling
      C-V and Conductance Characterization
      Charge-Coupled Devices CCD
```

---

## 10.1 Metal-Oxide-Semiconductor Structure

The **Metal-Oxide-Semiconductor (MOS) capacitor** is a two-terminal sandwich forming the electrostatic heart of every MOSFET and CMOS integrated circuit. Analyzing how an applied gate voltage modulates the surface carrier density of an MOS capacitor establishes the exact foundation for MOSFET threshold voltage, capacitance, and current-voltage equations.

### 10.1.1 Structure of MOS capacitor

An MOS capacitor consists of three vertically stacked layers:
1. **Gate Electrode:** Historically aluminum ($\text{Al}$), replaced in classical VLSI by degenerately doped $n^+$ or $p^+$ **polysilicon**, and in modern nanoscale CMOS by **metal gates** ($\text{TiN}$, $\text{TaN}$, $\text{W}$) contacted at the top terminal ($G$).
2. **Insulating Gate Dielectric:** An ultra-thin, thermally grown **silicon dioxide ($\text{SiO}_2$)** layer (or high-$\kappa$ hafnium-based dielectric stack) of thickness $t_{\text{ox}}$ and permittivity $\varepsilon_{\text{ox}} = \varepsilon_0 \varepsilon_{r,\text{ox}}$ ($\varepsilon_{r,\text{ox}} \approx 3.9$ for $\text{SiO}_2$), blocking DC current between gate and substrate.
3. **Semiconductor Substrate (Body):** A uniformly doped $p$-type (acceptor density $N_a$) or $n$-type (donor density $N_d$) crystalline silicon wafer contacted on the backside by an ohmic **body/bulk terminal ($B$)**.

By convention, gate voltage $V_G$ (or $V_{GB}$) is measured at the gate electrode with the substrate/body grounded ($V_B = 0$).

### 10.1.2 Metal and semiconductor work functions

To align energy bands across the gate–oxide–semiconductor stack:
* **Gate Work Function ($q\Phi_m$):** Energy difference $E_{\text{vac}} - E_{Fm}$ for the gate material. For an $n^+$ polysilicon gate where $E_{Fm} \approx E_c$, $\Phi_m \approx \chi_{\text{Si}} = 4.05\text{ V}$; for a $p^+$ polysilicon gate where $E_{Fm} \approx E_v$, $\Phi_m \approx \chi_{\text{Si}} + E_g/q \approx 5.17\text{ V}$.
* **Semiconductor Work Function ($q\Phi_s$):** Energy difference $E_{\text{vac}} - E_{Fs}$ in the neutral bulk silicon:
  $$q\Phi_s = q\chi + (E_c - E_i) + (E_i - E_{Fs}) = q\chi + \frac{E_g}{2} + q\phi_F$$
  where the **bulk Fermi potential** $\phi_F$ (also denoted $\psi_B$) measures the energy separation between the intrinsic level $E_i$ and the bulk Fermi level $E_{Fs}$ in volts:
  $$\phi_F = \frac{E_i - E_{Fs}}{q} = \begin{cases} +\dfrac{k_B T}{q}\ln\left(\dfrac{N_a}{n_i}\right) > 0, & p\text{-type substrate} \\[8pt] -\dfrac{k_B T}{q}\ln\left(\dfrac{N_d}{n_i}\right) < 0, & n\text{-type substrate} \end{cases}$$

### 10.1.3 Work function difference

The **gate-to-semiconductor work function difference** $\Phi_{ms}$ is defined as:

$$\Phi_{ms} = \Phi_m - \Phi_s$$

For example, for an $n^+$ polysilicon gate ($\Phi_m \approx \chi$) on a $p$-type silicon substrate:

$$\Phi_{ms} = \chi - \left(\chi + \frac{E_g}{2q} + \phi_F\right) = -\left(\frac{E_g}{2q} + \phi_F\right) < 0$$

### 10.1.4 Ideal MOS band diagrams

An **ideal MOS capacitor** satisfies three idealized assumptions:
1. **Zero work-function difference:** $\Phi_{ms} = \Phi_m - \Phi_s = 0$ (so at $V_G = 0$, all energy bands are completely flat from the bulk up to the oxide interface).
2. **Zero oxide and interface charges:** $Q_f = Q_{it} = Q_m = Q_{ot} = 0$.
3. **Infinite oxide resistivity:** Zero DC leakage current through the dielectric ($J_{\text{ox}} = 0$), meaning the semiconductor remains in **thermal equilibrium** ($E_{Fs}$ is spatially flat throughout the semiconductor) at any constant DC gate bias $V_G$, even though $E_{Fm}$ shifts relative to $E_{Fs}$ by $-q V_G$.

---


![Figure 10.5](./assets/Figure-10.5.png)
> *Figure 10.5: Metal-Oxide-Semiconductor (MOS) capacitor cross-section and ideal equilibrium flat-band energy-band diagram.*

## 10.2 Ideal MOS Capacitor

Consider an ideal MOS capacitor on a **$p$-type substrate** ($N_a$, $\phi_F > 0$). Varying the DC gate voltage $V_G$ drives the semiconductor surface beneath the oxide through **three distinct electrostatic regimes**:

### 10.2.1 Accumulation

When a **negative voltage** is applied to the gate ($V_G < 0$):
* Negative charge $-Q_G$ accumulates on the metal gate, attracting positively charged mobile majority **holes** from the $p$-substrate to the $\text{Si/SiO}_2$ interface.
* On the energy-band diagram, $E_{Fm}$ rises above $E_{Fs}$ by $q|V_G|$, causing the semiconductor energy bands ($E_c, E_i, E_v$) to **bend upward** near the surface.
* Because $E_v(0)$ moves closer to the flat Fermi level $E_{Fs}$, the hole concentration at the surface $p(0) = n_i \exp\left(\frac{E_i(0) - E_{Fs}}{k_B T}\right)$ increases exponentially above the bulk doping $N_a$. This thin sheet of excess majority holes at the surface is an **accumulation layer**.

### 10.2.2 Depletion

When a **small positive voltage** is applied to the gate ($0 < V_G < V_T$):
* Positive charge $+Q_G$ on the gate repels mobile majority holes away from the $\text{Si/SiO}_2$ interface into the substrate.
* Uncovering immobile **negatively charged ionized acceptors ($-q N_a$)** creates a surface **depletion region** of width $W_d$ depleted of mobile carriers.
* On the energy-band diagram, $E_{Fm}$ drops below $E_{Fs}$ by $q V_G$, causing the semiconductor energy bands to **bend downward** near the surface so $E_i(0)$ approaches $E_{Fs}$.

### 10.2.3 Inversion

When a **larger positive voltage** is applied to the gate ($V_G > V_T$):
* The semiconductor energy bands bend downward so strongly that the intrinsic level $E_i(0)$ crosses **below** the bulk Fermi level $E_{Fs}$ ($E_i(0) < E_{Fs}$).
* Whenever $E_i(0) < E_{Fs}$, the surface electron concentration $n(0) = n_i \exp\left(\frac{E_{Fs} - E_i(0)}{k_B T}\right)$ exceeds the surface hole concentration $p(0)$: the surface has **inverted** from $p$-type to $n$-type!
* Once $E_i(0)$ drops as far below $E_{Fs}$ as $E_{Fs}$ lies below $E_i(\text{bulk})$ in the neutral bulk, the surface electron density equals the bulk acceptor density ($n(0) = N_a$), forming a conducting **strong inversion layer** of mobile electrons right at the $\text{Si/SiO}_2$ interface.

![Figure 10.1](./assets/Figure-10.1.png)
> *Figure 10.1: Energy-band diagrams and charge distributions of an ideal $p$-type MOS capacitor across its four operating states: (a) flat-band ($V_G = 0$), (b) accumulation ($V_G < 0$), (c) depletion ($0 < V_G < V_T$), and (d) strong inversion ($V_G > V_T$).*

### 10.2.4 Surface potential and band bending

Define the electrostatic potential $\psi(x)$ inside the semiconductor relative to the neutral bulk ($\psi(\infty) = 0$). The **surface potential** $\psi_s \equiv \psi(0)$ is the total potential drop across the semiconductor space-charge region, equal to the total downward band bending (in volts) from the bulk to the $\text{Si/SiO}_2$ interface ($x = 0$):

$$\psi_s = \frac{E_i(\text{bulk}) - E_i(0)}{q}$$

Using $\psi_s$, the carrier concentrations right at the interface ($x = 0$) are:

$$p(0) = N_a \exp\left(-\frac{q\psi_s}{k_B T}\right), \qquad n(0) = n_{p0} \exp\left(+\frac{q\psi_s}{k_B T}\right) = \frac{n_i^2}{N_a}\exp\left(+\frac{q\psi_s}{k_B T}\right)$$

| Surface Potential $\psi_s$ ($p$-Substrate) | Electrostatic Regime | Surface Carrier Condition | Dominant Semiconductor Charge |
| :--- | :--- | :--- | :--- |
| $\psi_s < 0$ | **Accumulation** | $p(0) > N_a \gg n(0)$ | Mobile majority holes ($+Q_{\text{acc}}$) |
| $\psi_s = 0$ | **Flat-Band** | $p(0) = N_a,\ n(0) = n_i^2/N_a$ | Zero net space charge ($Q_s = 0$) |
| $0 < \psi_s < \phi_F$ | **Depletion** | $N_a > p(0) > n_i > n(0)$ | Fixed ionized acceptors ($-q N_a W_d$) |
| $\psi_s = \phi_F$ | **Midgap (Intrinsic Surface)** | $n(0) = p(0) = n_i$ | Fixed ionized acceptors |
| $\phi_F < \psi_s < 2\phi_F$ | **Weak Inversion** | $n_i < n(0) < N_a$ | Fixed ionized acceptors (inversion charge still small) |
| $\psi_s \ge 2\phi_F$ | **Strong Inversion** | $n(0) \ge N_a > p(0)$ | Mobile inversion electrons ($Q_{\text{inv}}$) + pinned $Q_{d,\max}$ |

### 10.2.5 Threshold inversion condition

By universal convention, the **onset of strong inversion (threshold)** occurs when the surface potential reaches **twice the bulk Fermi potential**:

$$\psi_s = \psi_{s,\text{inv}} = 2\phi_F = \frac{2 k_B T}{q}\ln\left(\frac{N_a}{n_i}\right)$$

At $\psi_s = 2\phi_F$, $n(0) = \frac{n_i^2}{N_a}\exp\left(\frac{2 q \phi_F}{k_B T}\right) = \frac{n_i^2}{N_a}\left(\frac{N_a}{n_i}\right)^2 = N_a$.

> [!important] Key Fact
> **Depletion Width Pinning in Strong Inversion:** Because $n(0) \propto \exp(q\psi_s / k_B T)$ grows exponentially with $\psi_s$, once $\psi_s$ reaches $2\phi_F$, any further increase in gate voltage $V_G > V_T$ increases $\psi_s$ by only a tiny fraction of a volt ($\sim 2\text{–}3 V_T$) while packing huge numbers of additional mobile electrons into the thin inversion layer ($1\text{–}3\text{ nm}$ thick). Consequently, the surface potential is effectively **pinned at $\psi_s \approx 2\phi_F$** and the depletion region stops expanding, locking at its **maximum depletion width $W_{d,\max}$**.

### 10.2.6 Maximum depletion width

Applying the depletion approximation ($\rho_v(x) = -q N_a$ for $0 < x < W_d$) gives $\psi_s = \frac{q N_a W_d^2}{2\varepsilon_s}$. Setting $\psi_s = 2\phi_F$ yields the **maximum depletion width** $W_{d,\max}$ and **maximum depletion charge per unit area** $Q_{d,\max}$:

$$W_{d,\max} = \sqrt{\frac{2\varepsilon_s (2\phi_F)}{q N_a}} = \sqrt{\frac{4\varepsilon_s k_B T \ln(N_a / n_i)}{q^2 N_a}}$$

$$Q_{d,\max} = -q N_a W_{d,\max} = -\sqrt{4 q \varepsilon_s N_a \phi_F}$$

### 10.2.7 Charge distribution in the semiconductor

Overall charge neutrality of the MOS capacitor requires the gate charge per unit area $Q_G$ ($\text{C/cm}^2$) to balance the total semiconductor space charge per unit area $Q_s = Q_{\text{inv}} + Q_d + Q_{\text{acc}}$:

$$Q_G + Q_s = 0 \qquad \Longrightarrow \qquad Q_G = -Q_s = -(Q_{\text{inv}} + Q_d)$$

Meanwhile, the applied gate voltage $V_G$ distributes across two series voltage drops: the voltage across the oxide $V_{\text{ox}} = \mathcal{E}_{\text{ox}} t_{\text{ox}} = -\frac{Q_s}{C_{\text{ox}}}$, plus the semiconductor surface potential $\psi_s$:

$$V_G = V_{\text{ox}} + \psi_s = -\frac{Q_s}{C_{\text{ox}}} + \psi_s$$

where $C_{\text{ox}} = \frac{\varepsilon_{\text{ox}}}{t_{\text{ox}}}$ ($\text{F/cm}^2$) is the **gate oxide capacitance per unit area**.

### 10.2.8 Electric field and potential in depletion

In the depletion regime ($0 < \psi_s \le 2\phi_F$), integrating 1D Poisson's equation $\frac{d\mathcal{E}}{dx} = -\frac{q N_a}{\varepsilon_s}$ across $0 \le x \le W_d$ gives:

$$\mathcal{E}(x) = \frac{q N_a}{\varepsilon_s}(W_d - x), \qquad \psi(x) = \psi_s\left(1 - \frac{x}{W_d}\right)^2, \qquad \psi_s = \frac{q N_a W_d^2}{2\varepsilon_s}$$

At the $\text{Si/SiO}_2$ interface ($x = 0$), continuity of normal electric displacement $D_\perp = \varepsilon_{\text{ox}}\mathcal{E}_{\text{ox}} = \varepsilon_s \mathcal{E}_s(0)$ dictates that the electric field inside the $\text{SiO}_2$ ($\varepsilon_{r,\text{ox}} = 3.9$) is **$\varepsilon_{r,\text{Si}} / \varepsilon_{r,\text{ox}} = 11.7 / 3.9 = 3\times$ stronger** than the peak silicon surface field $\mathcal{E}_s(0)$.

---

## 10.3 Capacitance-Voltage Characteristics

Measuring small-signal differential capacitance $C = \frac{dQ_G}{dV_G}$ as a function of DC gate bias $V_G$ ($C\text{-}V$ profiling) is the single most powerful diagnostic for characterizing MOS devices.

### 10.3.1 Oxide capacitance

The **oxide capacitance per unit area** $C_{\text{ox}}$ represents the parallel-plate capacitance of the insulating dielectric layer:

$$C_{\text{ox}} = \frac{\varepsilon_{\text{ox}}}{t_{\text{ox}}}$$

In **accumulation** ($V_G < 0$ for $p$-substrate), a dense sheet of majority holes sits directly at $x = 0$, acting as the bottom capacitor plate so the total MOS capacitance equals $C_{\text{ox}}$:

$$C_{\text{acc}} = C_{\text{ox}}$$

### 10.3.2 Depletion capacitance

In **depletion** ($0 < V_G < V_T$), incremental charge changes $dQ_G$ are balanced by adding/removing ionized acceptors at the edge $x = W_d$ of the space-charge layer. Thus, the semiconductor behaves as a **depletion capacitance per unit area** $C_d = \frac{\varepsilon_s}{W_d}$ connected **in series** with $C_{\text{ox}}$:

$$\frac{1}{C(V_G)} = \frac{1}{C_{\text{ox}}} + \frac{1}{C_d(V_G)} \qquad \Longrightarrow \qquad C(V_G) = \frac{C_{\text{ox}} C_d}{C_{\text{ox}} + C_d} = \frac{C_{\text{ox}}}{1 + \dfrac{\varepsilon_{\text{ox}} W_d(V_G)}{\varepsilon_s t_{\text{ox}}}}$$

Expressing $W_d$ in terms of $V_G$ via $V_G = \frac{q N_a W_d}{C_{\text{ox}}} + \frac{q N_a W_d^2}{2\varepsilon_s}$ yields the explicit depletion $C\text{-}V$ curve:

$$C(V_G) = \frac{C_{\text{ox}}}{\sqrt{1 + \dfrac{2 C_{\text{ox}}^2 V_G}{q \varepsilon_s N_a}}}$$

As $V_G$ increases toward $V_T$, $W_d$ widens and $C(V_G)$ decreases monotonically until reaching its minimum at threshold ($W_d = W_{d,\max}$):

$$C_{\min} = \frac{C_{\text{ox}} C_{d,\min}}{C_{\text{ox}} + C_{d,\min}}, \qquad C_{d,\min} = \frac{\varepsilon_s}{W_{d,\max}}$$

### 10.3.3 Low-frequency C-V

In **strong inversion** ($V_G > V_T$), incremental gate charge $dQ_G$ is balanced by modulating the mobile inversion electrons $dQ_{\text{inv}}$ right at the $\text{Si/SiO}_2$ interface ($x = 0$). However, in a two-terminal MOS capacitor (with no $n^+$ source/drain reservoirs), inversion electrons can be supplied or removed **only via thermal generation-recombination** in the depletion region, which has a slow response time ($\tau_{\text{gen}} \sim 0.01\text{–}1\text{ s}$ in clean silicon):

* **Low-Frequency (Quasi-Static) Measurement ($f \lesssim 10\text{ Hz}$):** The AC signal period is much longer than $\tau_{\text{gen}}$, allowing inversion electrons to form and recombine in phase with the small-signal gate voltage. Consequently, the inversion layer screens the depletion region completely, and **capacitance rises back up to $C_{\text{ox}}$** for $V_G > V_T$.

### 10.3.4 High-frequency C-V

* **High-Frequency Measurement ($f \gtrsim 10\text{ kHz–}1\text{ MHz}$):** The AC gate signal oscillates far too rapidly for thermal generation-recombination to alter the inversion layer charge $Q_{\text{inv}}$. Instead, the AC charge modulation occurs at the edge of the fixed maximum depletion layer $x = W_{d,\max}$, locking the high-frequency inversion capacitance at its minimum plateau:

$$C_{\text{HF}}(V_G > V_T) = C_{\min} = \frac{C_{\text{ox}}}{1 + \dfrac{\varepsilon_{\text{ox}} W_{d,\max}}{\varepsilon_s t_{\text{ox}}}}$$

### 10.3.5 Deep depletion

If the DC gate voltage $V_G$ is swept rapidly from depletion into strong inversion faster than thermal generation can supply inversion electrons (pulsed $C\text{-}V$), no inversion layer forms to pin $\psi_s$ at $2\phi_F$. Instead, the depletion region continues expanding beyond $W_{d,\max}$ (**deep depletion**), causing $C(V_G)$ to keep falling below $C_{\min}$ until thermal generation or avalanche breakdown eventually populates the inversion layer.

### 10.3.6 C-V of p-type and n-type substrates

For an **$n$-type substrate** ($N_d$, $\phi_F < 0$), all voltage polarities mirror those of a $p$-type substrate:
* **Accumulation** (majority electrons at surface, $C = C_{\text{ox}}$) occurs at **positive gate bias** ($V_G > V_{\text{FB}}$).
* **Depletion** occurs as $V_G$ sweeps negatively.
* **Strong Inversion** (mobile holes at surface, $\psi_s \le -2|\phi_F|$) occurs at **negative gate bias** ($V_G < V_T < 0$).

![Figure 10.2](./assets/Figure-10.2.png)
> *Figure 10.2: Capacitance-voltage ($C\text{-}V$) characteristics of (a) a $p$-type MOS capacitor showing low-frequency (quasi-static), high-frequency, and deep-depletion branches, and (b) an $n$-type MOS capacitor showing mirrored bias polarity.*

---

## 10.4 Real MOS Capacitor

Practical MOS capacitors differ from the ideal model due to nonzero work-function difference $\Phi_{ms}$, four oxide/interface charge populations, polysilicon gate depletion, and quantum confinement in the inversion layer.

### 10.4.1 Flat-band voltage

The **flat-band voltage** $V_{\text{FB}}$ is the actual DC gate voltage required to achieve flat energy bands ($\psi_s = 0$, $Q_s = 0$) in a real MOS structure. Accounting for the work-function difference $\Phi_{ms}$ and the effective oxide charge sheet $Q_{\text{ox}}$ located at or near the $\text{Si/SiO}_2$ interface:

$$V_{\text{FB}} = \Phi_{ms} - \frac{Q_f + Q_m + Q_{ot} + Q_{it}(\psi_s = 0)}{C_{\text{ox}}}$$

More generally, for an arbitrary spatial distribution of bulk oxide charge $\rho_{\text{ox}}(x)$ across $0 \le x \le t_{\text{ox}}$ (measured from the gate at $x = 0$ to the silicon interface at $x = t_{\text{ox}}$):

$$V_{\text{FB}} = \Phi_{ms} - \frac{1}{C_{\text{ox}}}\int_0^{t_{\text{ox}}} \frac{x}{t_{\text{ox}}}\rho_{\text{ox}}(x)\, dx$$

Notice the weighting factor $x / t_{\text{ox}}$: charges sitting right at the $\text{Si/SiO}_2$ interface ($x = t_{\text{ox}}$) exert $100\%$ of their image charge on the silicon channel, whereas charges right against the metal gate ($x = 0$) induce image charge solely in the gate and cause zero flat-band shift.

### 10.4.2 Fixed oxide charge

$Q_f$ is a positive, bias-independent sheet of structural charge located within $\sim 2\text{ nm}$ of the $\text{Si/SiO}_2$ interface. Because $Q_f > 0$, it attracts extra electrons to the silicon surface and shifts $V_{\text{FB}}$ negatively by $-\frac{Q_f}{C_{\text{ox}}}$.

### 10.4.3 Interface trap charge

$Q_{it}(\psi_s)$ resides in fast surface states distributed across the silicon band gap at the $\text{Si/SiO}_2$ boundary. Unlike $Q_f$, the occupancy of interface traps **changes dynamically** as surface potential $\psi_s$ sweeps from accumulation to inversion (acceptors fill with negative charge in the upper half of the gap; donors empty to positive charge in the lower half).

### 10.4.4 Mobile ionic charge

$Q_m$ consists of mobile alkali ions ($\text{Na}^+, \text{K}^+$) that drift under combined bias and elevated temperature (**bias-temperature stress, BTS**), causing unstable time-dependent shifts in $V_{\text{FB}}$ and $V_T$.

### 10.4.5 Oxide trapped charge

$Q_{ot}$ arises from electrons or holes captured in bulk oxide traps after hot-carrier injection or ionizing radiation, shifting $V_{\text{FB}}$ negatively (if trapped holes) or positively (if trapped electrons).

### 10.4.6 Effect of charges on C-V

* **Fixed, Mobile, and Oxide Trapped Charges ($Q_f, Q_m, Q_{ot}$):** Because these charges do not change with fast gate voltage sweeps, they produce a **rigid parallel horizontal translation** of the entire $C\text{-}V$ curve along the $V_G$ axis by $\Delta V_{\text{FB}} = -\Delta Q_{\text{ox}} / C_{\text{ox}}$.
* **Interface Trap Charge ($Q_{it}$):** Because interface traps continuously capture/emit charge as $V_G$ varies, they absorb part of the gate charge modulation and **stretch out (smear) the slope** of the $C\text{-}V$ curve across the depletion transition, while adding a parallel interface-trap capacitance $C_{it} = q^2 D_{it}$ at low frequencies.

![Figure 10.3](./assets/Figure-10.3.png)
> *Figure 10.3: Impact of non-idealities on high-frequency MOS $C\text{-}V$ curves: (a) rigid horizontal shift $\Delta V_{\text{FB}}$ caused by $\Phi_{ms}$ and positive fixed oxide charge $Q_f$, and (b) voltage stretch-out caused by interface trap states $D_{it}$.*

### 10.4.7 Polysilicon gate depletion

When a degenerately doped $n^+$ polysilicon gate ($N_{\text{poly}} \sim 10^{20}\text{ cm}^{-3}$) is biased positively into strong inversion on a $p$-substrate, the high positive electric field repels majority electrons slightly away from the $\text{poly-Si / SiO}_2$ interface, creating a thin **gate depletion layer** ($W_{\text{poly}} \sim 0.3\text{–}0.5\text{ nm}$). This adds a finite series capacitance $C_{\text{poly}} = \varepsilon_s / W_{\text{poly}}$ that reduces total gate capacitance in inversion and increases the **effective electrical oxide thickness** $t_{\text{ox,elec}} = t_{\text{ox}} + \frac{\varepsilon_{\text{ox}}}{\varepsilon_s} W_{\text{poly}}$—a key motivation for adopting **metal gates** in sub-$45\text{ nm}$ CMOS.

### 10.4.8 Quantum-mechanical effects in the inversion layer

In nanoscale MOSFETs with heavy channel doping and ultra-thin oxides, the steep triangular potential well at the $\text{Si/SiO}_2$ interface quantizes inversion electrons into discrete 2D subbands. Consequently:
1. The lowest occupied subband sits slightly above the classical conduction-band edge $E_c(0)$, increasing the effective surface potential needed for strong inversion and raising $V_T$ slightly.
2. The peak of the electron probability density $|\psi(x)|^2$ is displaced **away from the interface** by an average centroid distance $x_{\text{inv}} \approx 1\text{–}1.5\text{ nm}$ inside the silicon, adding a series inversion-layer centroid capacitance $\varepsilon_s / x_{\text{inv}}$ ($\sim 0.3\text{–}0.5\text{ nm}$ of extra equivalent oxide thickness).

---

## 10.5 Threshold Voltage

The **threshold voltage** $V_T$ (or $V_{\text{th}}$) is the minimum gate-to-body voltage required to induce strong inversion ($\psi_s = 2\phi_F$) at the semiconductor surface.

### 10.5.1 Threshold voltage of ideal and real MOS

At the threshold of strong inversion ($\psi_s = 2\phi_F$), the mobile inversion charge is still negligible compared to the fixed depletion charge ($|Q_{\text{inv}}| \ll |Q_{d,\max}|$), so $Q_s \approx Q_{d,\max} = -q N_a W_{d,\max}$.
* **Ideal MOS Threshold Voltage ($\Phi_{ms} = 0,\ Q_{\text{ox}} = 0$):**
  $$V_{T,\text{ideal}} = 2\phi_F - \frac{Q_{d,\max}}{C_{\text{ox}}} = 2\phi_F + \frac{\sqrt{4 q \varepsilon_s N_a \phi_F}}{C_{\text{ox}}}$$
* **Real MOS Threshold Voltage:** Adding the flat-band voltage $V_{\text{FB}} = \Phi_{ms} - \frac{Q_{\text{ox}}}{C_{\text{ox}}}$ gives the fundamental **MOS threshold voltage equation** (for an $n$-channel device on a $p$-type substrate):
  $$V_T = V_{\text{FB}} + 2\phi_F - \frac{Q_{d,\max}}{C_{\text{ox}}} = \Phi_{ms} - \frac{Q_{\text{ox}}}{C_{\text{ox}}} + 2\phi_F + \frac{\sqrt{4 q \varepsilon_s N_a \phi_F}}{C_{\text{ox}}}$$
  *(For a $p$-channel MOS on an $n$-type substrate, $\phi_F < 0$ and $Q_{d,\max} = +q N_d W_{d,\max} > 0$, so $V_T = V_{\text{FB}} - 2|\phi_F| - \frac{\sqrt{4 q \varepsilon_s N_d |\phi_F|}}{C_{\text{ox}}} < 0$.)*

### 10.5.2 Substrate bias (body effect)

In a MOSFET, when the substrate (body) terminal is reverse-biased relative to the source by $V_{SB} > 0$ (for an NMOS transistor, $V_B < V_S$), the surface-to-bulk potential required to reach strong inversion increases from $2\phi_F$ to $2\phi_F + V_{SB}$.

**Derivation of Body-Effect Threshold Shift ($\Delta V_T$):**
Replacing $2\phi_F$ with $2\phi_F + V_{SB}$ increases the maximum depletion charge magnitude to $|Q_{d,\max}(V_{SB})| = \sqrt{2 q \varepsilon_s N_a (2\phi_F + V_{SB})}$. Subtracting the zero-bias threshold voltage $V_{T0} = V_T(V_{SB} = 0)$ gives:

$$V_T(V_{SB}) = V_{T0} + \gamma \left(\sqrt{2\phi_F + V_{SB}} - \sqrt{2\phi_F}\right)$$

where $\gamma$ ($\text{V}^{1/2}$) is the **body-effect coefficient (body factor)**:

$$\gamma = \frac{\sqrt{2 q \varepsilon_s N_a}}{C_{\text{ox}}}$$

Because reverse body bias widens the depletion layer and increases negative fixed acceptor charge $|Q_d|$, a **more positive gate voltage is required to invert the channel** ($V_T$ increases with $V_{SB}$).

### 10.5.3 Threshold adjustment implants

Because $Q_f > 0$ and $n^+$ polysilicon gates naturally shift $V_T$ negatively, raw NMOS devices often end up with $V_T \le 0$ unless adjusted. Precision **ion implantation** of shallow dopants right beneath the $\text{Si/SiO}_2$ interface shifts $V_T$ controllably to any target value:
* **Boron ($p$-type) implant** (dose $D_I$, $\text{ions/cm}^2$) adds negative ionized acceptors $-q D_I$ inside the depletion region, shifting $V_T$ **positively** by $\Delta V_T = +\frac{q D_I}{C_{\text{ox}}}$.
* **Phosphorus or Arsenic ($n$-type) implant** adds positive ionized donors $+q D_I$, shifting $V_T$ **negatively** by $\Delta V_T = -\frac{q D_I}{C_{\text{ox}}}$.

### 10.5.4 Enhancement and depletion devices

* **Enhancement-Mode Device:** Normally OFF at $V_G = 0$ ($V_T > 0$ for NMOS; $V_T < 0$ for PMOS), requiring an active gate voltage exceeding $|V_T|$ to "enhance" (induce) a conducting channel.
* **Depletion-Mode Device:** Normally ON at $V_G = 0$ ($V_T < 0$ for NMOS; $V_T > 0$ for PMOS) due to a built-in surface channel implant, requiring an opposing gate bias to deplete the channel and turn the device OFF.

---


![Figure 10.6](./assets/Figure-10.6.png)
> *Figure 10.6: MOSFET threshold voltage $V_T$ energy-band diagram decomposing flat-band work-function difference $\\Phi_{ms}$, oxide charge $Q_f/C_{ox}$, surface potential $2\\phi_F$, and depletion charge $Q_d/C_{ox}$.*

## 10.6 Oxide Reliability and Characterization

### 10.6.1 Oxide breakdown and TDDB

* **Intrinsic Dielectric Breakdown:** Occurs instantaneously when the oxide electric field $\mathcal{E}_{\text{ox}} = V_{\text{ox}} / t_{\text{ox}}$ exceeds the critical dielectric strength of thermal $\text{SiO}_2$ ($\mathcal{E}_{\text{BD}} \approx 10\text{–}15\text{ MV/cm}$), triggering impact ionization and runaway thermal melting inside the oxide.
* **Time-Dependent Dielectric Breakdown (TDDB):** Even at operating fields well below $\mathcal{E}_{\text{BD}}$ ($\sim 3\text{–}6\text{ MV/cm}$), prolonged electrical stress progressively generates neutral point defects (oxygen vacancies) throughout the oxide. Once defect density reaches a critical percolation threshold, a conductive filament bridges gate to substrate, causing catastrophic oxide wear-out. Lifetime scales exponentially with reciprocal field ($\tau_{\text{BD}} \propto \exp(G / \mathcal{E}_{\text{ox}})$) or gate voltage.

### 10.6.2 Fowler-Nordheim and direct tunneling

Ideally an insulator, ultra-thin $\text{SiO}_2$ exhibits two quantum-mechanical tunneling leakage mechanisms under high gate fields:
1. **Fowler-Nordheim (FN) Tunneling:** At high oxide fields ($\mathcal{E}_{\text{ox}} \gtrsim 6\text{–}8\text{ MV/cm}$), the trapezoidal oxide barrier bends steeply into a **triangular barrier** whose effective tunneling width narrows below $t_{\text{ox}}$. Electrons tunnel from the silicon conduction band into the $\text{SiO}_2$ conduction band with current density:
   $$J_{\text{FN}} = A_{\text{FN}} \mathcal{E}_{\text{ox}}^2 \exp\left(-\frac{B_{\text{FN}}}{\mathcal{E}_{\text{ox}}}\right)$$
   Fowler-Nordheim tunneling is deliberately exploited to program and erase **EEPROM and Flash memory** cells.
2. **Direct Tunneling:** When $t_{\text{ox}}$ is scaled below $\sim 3\text{ nm}$, electrons tunnel directly through the **entire trapezoidal oxide barrier** even at low operating voltages ($1\text{ V}$). Direct tunneling current increases exponentially by roughly **one order of magnitude for every $0.2\text{ nm}$ reduction in $t_{\text{ox}}$**, forcing the industry transition to **high-$\kappa$ dielectrics** (such as $\text{HfO}_2$, $\varepsilon_r \approx 20\text{–}25$) that provide high capacitance $C_{\text{ox}}$ with a physically thicker tunneling barrier.

![Figure 10.4](./assets/Figure-10.4.png)
> *Figure 10.4: Gate oxide tunneling mechanisms: (a) Fowler-Nordheim (FN) tunneling through a steep triangular barrier at high oxide fields, and (b) direct quantum tunneling across the full trapezoidal barrier in ultra-thin oxides ($t_{\text{ox}} < 3\text{ nm}$).*

### 10.6.3 C-V and conductance measurement methods

* **High-Frequency / Quasi-Static $C\text{-}V$ Method (Castagné-Vapaille):** Comparing measured $C_{\text{LF}}(V_G)$ and $C_{\text{HF}}(V_G)$ directly extracts interface trap density $D_{it} = \frac{C_{\text{ox}}}{q}\left(\frac{C_{\text{LF}}/C_{\text{ox}}}{1 - C_{\text{LF}}/C_{\text{ox}}} - \frac{C_{\text{HF}}/C_{\text{ox}}}{1 - C_{\text{HF}}/C_{\text{ox}}}\right)$, while $C_{\text{ox}}$ gives $t_{\text{ox}}$, $C_{\min}$ gives substrate doping $N_a$, and the flat-band point gives $V_{\text{FB}}$ and $Q_f$.
* **AC Conductance Method (Nicollian-Goetzberger):** Measures the equivalent parallel conductance $G_p(\omega)/\omega$ across frequency; energy loss from interface-trap capture/emission peaks at $\omega \tau_{it} \approx 1.98$, providing the most sensitive measurement of $D_{it}$ down to $\sim 10^9\text{ cm}^{-2}\cdot\text{eV}^{-1}$.

### 10.6.4 Charge-coupled devices (MOS charge transfer)

A **Charge-Coupled Device (CCD)** is a linear or 2D array of closely spaced MOS capacitors operated in **deep depletion**. Photogenerated minority-carrier packets collected inside individual potential wells are shifted sequentially from pixel to pixel along the silicon surface by applying overlapping multi-phase clock pulses ($\phi_1, \phi_2, \phi_3$) to adjacent gates, transferring analog signal charge packets to an on-chip output sense amplifier with $> 99.999\%$ charge-transfer efficiency.

---

[[INDEX|← Syllabus]] | [[09-Bipolar-Junction-Transistors|← Previous]] | [[11-Field-Effect-Transistors-MOSFET|Next →]]