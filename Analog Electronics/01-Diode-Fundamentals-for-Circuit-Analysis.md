---
subject: "Analog Electronics"
topic: 1
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[INDEX|← Syllabus]] | ← Start | [[02-Special-Purpose-Diodes|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 1. Diode Fundamentals for Circuit Analysis

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Diode Fundamentals))
    Terminal Characteristics
      PN Junction I-V Curve
      Shockley Diode Equation
      Bias Regions and Breakdown
      Cut-in Voltage and Saturation Current
      Temperature Dependence
      Static vs Dynamic Resistance
    Circuit Models
      Ideal Diode Model
      Constant-Voltage-Drop Model
      Piecewise-Linear Model
      Small-Signal AC Model
    Network Analysis
      Method of Assumed States
      Load-Line and Q-Point
      Series and Parallel Diodes
      Multiple-Diode Networks
      Diode Logic Gates AND OR
    High-Frequency Effects
      Junction Capacitance
      Diffusion Capacitance
```

## 1.1 PN Junction Diode I-V Characteristic (Forward, Reverse, Breakdown)

A **PN junction diode** is a two-terminal, unilateral semiconductor device formed by joining $p$-type and $n$-type semiconductor regions. Its anode ($A$) connects to the $p$-side and its cathode ($K$) connects to the $n$-side. Because the carrier transport across the junction depends exponentially on the applied potential barrier, the diode exhibits a highly nonlinear current-voltage ($I\text{-}V$) relationship that permits current to flow easily in one direction while blocking it in the opposite direction.

![Figure 1.1](./assets/Figure-1.1.png)
> *Figure 1.1: Diode circuit symbol (anode $A$ and cathode $K$) alongside the complete piecewise terminal $I\text{-}V$ characteristic curve showing the forward-bias region ($V_D > 0$, sharp rise past $V_\gamma$), the reverse-bias leakage region ($-V_{BR} < V_D < 0$, current $\approx -I_S$), and the reverse breakdown region ($V_D \le -V_{BR}$).*

The terminal $I\text{-}V$ curve is divided into three distinct operating regions:
1. **Forward-Bias Region ($V_D > 0$):** Applying a positive voltage $V_D = V_A - V_K > 0$ reduces the built-in potential barrier across the depletion layer. For small forward voltages below the cut-in voltage $V_\gamma$, the diode current $I_D$ remains negligible. Once $V_D$ approaches and exceeds $V_\gamma$ ($\approx 0.7\text{ V}$ for Silicon at $300\text{ K}$), $I_D$ increases exponentially with $V_D$.
2. **Reverse-Bias Region ($-V_{BR} < V_D < 0$):** Applying a negative voltage ($V_D < 0$) widens the depletion region and increases the potential barrier, preventing majority-carrier diffusion. Only a tiny, nearly constant drift current of minority carriers—called the **reverse saturation current** $I_S$—flows from cathode to anode ($I_D \approx -I_S$).
3. **Reverse Breakdown Region ($V_D \le -V_{BR}$):** When the reverse voltage magnitude reaches the breakdown voltage $V_{BR}$ (also denoted $V_Z$ or PIV rating), the electric field inside the depletion region becomes large enough to initiate carrier multiplication (avalanche breakdown) or direct quantum tunneling (Zener breakdown). The reverse current rises sharply at a nearly constant voltage $-V_{BR}$. Unless external series resistance limits the current, excessive power dissipation ($P_D = |V_D I_D|$) destroys a standard rectifier diode.

---

## 1.2 Diode Equation and Ideality Factor Use

From first principles of carrier diffusion across a PN junction under low-level injection, the terminal current $I_D$ as a function of diode voltage $V_D$ across both the forward and non-breakdown reverse regions is governed by the **Shockley diode equation**:

$$I_D = I_S \left( e^{\frac{V_D}{\eta V_T}} - 1 \right)$$

where:
- $I_D$ is the net diode current flowing from anode to cathode ($\text{A}$).
- $I_S$ is the reverse saturation (scale) current ($\text{A}$).
- $V_D$ is the terminal voltage across the diode ($V_A - V_K$, in $\text{V}$).
- $\eta$ (sometimes written $n$) is the **ideality factor** (emission coefficient), a dimensionless empirical constant typically satisfying $1 \le \eta \le 2$.
- $V_T$ is the **thermal voltage**, defined from fundamental physical constants as:

$$V_T = \frac{k T}{q}$$

where $k = 1.380649 \times 10^{-23}\text{ J/K}$ is Boltzmann's constant, $q = 1.602176634 \times 10^{-19}\text{ C}$ is the elementary electron charge, and $T$ is the absolute junction temperature in Kelvin ($\text{K}$).

### Standard Values of Thermal Voltage $V_T$
- At $T = 290\text{ K}$ ($17^\circ\text{C}$): $V_T \approx 25.0\text{ mV}$.
- At room temperature $T = 300\text{ K}$ ($26.85^\circ\text{C}$):
  $$V_T = \frac{(1.38065 \times 10^{-23})(300)}{1.60218 \times 10^{-19}} \approx 25.85\text{ mV} \approx 26\text{ mV}$$

### Role of the Ideality Factor $\eta$
The parameter $\eta$ accounts for carrier recombination inside the depletion region versus pure diffusion in the neutral bulk regions:
- **$\eta \approx 1$:** Occurs when diffusion current dominates over depletion-region recombination (typical of Germanium diodes, modern integrated-circuit Silicon diodes at moderate currents, and base-emitter junctions of BJTs).
- **$\eta \approx 2$:** Occurs when carrier recombination in the space-charge (depletion) region dominates (typical of discrete Silicon diodes at low forward currents).
- At higher forward currents, discrete Silicon diodes transition from $\eta \approx 2$ toward $\eta \approx 1$ before high-level injection and bulk series resistance $r_B$ bend the curve away from pure exponential behavior.

Solving the Shockley equation for $V_D$ in terms of $I_D$ yields the logarithmic voltage-current relation:

$$V_D = \eta V_T \ln\left( \frac{I_D}{I_S} + 1 \right)$$

For forward bias where $I_D \gg I_S$, the "$+1$" term is negligible:

$$V_D \approx \eta V_T \ln\left( \frac{I_D}{I_S} \right)$$

Taking two operating points $(V_{D1}, I_{D1})$ and $(V_{D2}, I_{D2})$ on the exponential forward curve gives the **decade-voltage rule**:

$$V_{D2} - V_{D1} = \eta V_T \ln\left( \frac{I_{D2}}{I_{D1}} \right) = 2.3026\,\eta V_T \log_{10}\left( \frac{I_{D2}}{I_{D1}} \right)$$

At $T = 300\text{ K}$ ($2.3026\,V_T \approx 59.5\text{ mV} \approx 60\text{ mV}$), every tenfold ($1\text{ decade}$) increase in diode current $I_D$ increases $V_D$ by approximately $60\text{ mV}$ when $\eta = 1$ (or $120\text{ mV}$ when $\eta = 2$).

---


![Figure 1.13](./assets/Figure-1.13.png)
> *Figure 1.13: Shockley diode equation $I_D = I_S(e^{V_D/(nV_T)} - 1)$ plotted on linear and semi-log axes comparing ideality factors $n = 1$ (diffusion) and $n = 2$ (recombination).*

## 1.3 Forward and Reverse Bias Regions

The Shockley equation simplifies cleanly in the two primary operating regimes:

1. **Strong Forward Bias ($V_D \ge 4\eta V_T$, i.e., $V_D \gtrsim 0.1\text{ V}$ for $\eta = 1$ at $300\text{ K}$):**
   Since $e^{V_D / (\eta V_T)} \gg 1$, the $-1$ term inside the parentheses is negligible, reducing the diode equation to a pure exponential:
   $$I_D \approx I_S e^{\frac{V_D}{\eta V_T}}$$

2. **Reverse Bias ($V_D \le -4\eta V_T$, i.e., $V_D \lesssim -0.1\text{ V}$ for $\eta = 1$ at $300\text{ K}$):**
   Since $e^{V_D / (\eta V_T)} \ll 1$, the exponential term vanishes compared to $1$, yielding:
   $$I_D \approx I_S (0 - 1) = -I_S$$

> [!important] Key Fact
> In a practical diode, the actual reverse current $I_R = -I_D$ exceeds the theoretical diffusion saturation current $I_S$ because of **surface leakage current** (proportional to $V_R$) and **depletion-region carrier generation current** (proportional to $\sqrt{V_R}$). Thus, practical reverse current increases slightly with increasing reverse voltage $|V_D|$ rather than remaining strictly flat.

---


![Figure 1.10](./assets/Figure-1.10.png)
> *Figure 1.10: Forward-bias exponential conduction ($V > 0$) versus reverse-bias saturation ($-V_Z < V < 0$) and breakdown region on the PN junction $I$-$V$ curve.*


![Figure 1.14](./assets/Figure-1.14.png)
> *Figure 1.14: Physical PN-junction depletion-layer intuition: depletion barrier narrowing under forward bias versus widening under reverse bias.*

## 1.4 Cut-in (Threshold) Voltage

Because the forward current grows exponentially ($I_D \approx I_S e^{V_D/(\eta V_T)}$) with a very small prefactor $I_S$ ($10^{-15}\text{ A}$ to $10^{-6}\text{ A}$), the current remains virtually zero on a linear milliampere scale until $V_D$ reaches a narrow voltage window where $e^{V_D/(\eta V_T)}$ becomes large enough to compensate for the smallness of $I_S$.

The **cut-in voltage** (also called the **threshold voltage** $V_\gamma$, **knee voltage** $V_K$, or **turn-on voltage** $V_{D(\text{on})}$) is the forward voltage at which the diode begins to conduct appreciable current and the $I\text{-}V$ curve rises steeply.

| Semiconductor Material | Energy Bandgap $E_g$ ($300\text{ K}$) | Typical Saturation Current $I_S$ | Typical Cut-in Voltage $V_\gamma$ |
| :--- | :---: | :---: | :---: |
| **Germanium ($\text{Ge}$)** | $0.66\text{ eV}$ | $10^{-7}\text{ A} \text{ to } 10^{-5}\text{ A}$ | $0.2\text{ V} \text{ to } 0.3\text{ V}$ (standard: $0.3\text{ V}$) |
| **Silicon ($\text{Si}$)** | $1.12\text{ eV}$ | $10^{-15}\text{ A} \text{ to } 10^{-12}\text{ A}$ | $0.6\text{ V} \text{ to } 0.75\text{ V}$ (standard: $0.7\text{ V}$) |
| **Gallium Arsenide ($\text{GaAs}$)** | $1.42\text{ eV}$ | $\sim 10^{-18}\text{ A}$ | $1.0\text{ V} \text{ to } 1.2\text{ V}$ |

**Physical Interpretation:** A larger semiconductor bandgap $E_g$ produces a smaller intrinsic carrier concentration $n_i$, which yields a drastically smaller reverse saturation current $I_S$ and therefore requires a higher forward voltage $V_\gamma$ to achieve the same milliampere-level current.

---

## 1.5 Reverse Saturation Current

The **reverse saturation current** $I_S$ (also called the **scale current**) is determined by the physical geometry, doping concentrations, and material constants of the PN junction:

$$I_S = A q n_i^2 \left( \frac{D_p}{L_p N_D} + \frac{D_n}{L_n N_A} \right)$$

where:
- $A$ is the cross-sectional junction area ($\text{cm}^2$).
- $q$ is the elementary charge ($\text{C}$).
- $n_i$ is the intrinsic carrier concentration ($\text{cm}^{-3}$), which depends exponentially on temperature and bandgap:
  $$n_i^2 = B T^3 e^{-\frac{E_{g0}}{k T}}$$
- $D_p, D_n$ are the hole and electron diffusion coefficients ($\text{cm}^2/\text{s}$).
- $L_p, L_n$ are the hole and electron diffusion lengths ($\text{cm}$).
- $N_A, N_D$ are the acceptor and donor doping concentrations ($\text{cm}^{-3}$).

**Key Facts:**
1. $I_S$ is **strictly proportional to junction area $A$**. A high-current power rectifier diode has a much larger junction area than a small-signal switching diode, giving it a larger $I_S$ and consequently a slightly lower forward voltage drop at the same current.
2. $I_S$ is independent of the applied reverse voltage (prior to breakdown), which is why it is termed a *saturation* current.

---

## 1.6 Temperature Dependence of the Diode (Voltage Drop and Leakage)

Temperature variations strongly affect both reverse leakage and forward voltage drop because $I_S$ and $V_T$ are explicit functions of absolute temperature $T$.

### 1. Temperature Dependence of Reverse Saturation Current ($I_S$)
Since $I_S \propto n_i^2 \propto T^3 e^{-E_{g0}/(kT)}$, differentiating $\ln I_S$ with respect to $T$ gives the fractional rate of change of $I_S$:

$$\frac{1}{I_S}\frac{dI_S}{dT} = \frac{3}{T} + \frac{E_{g0}}{k T^2}$$

For Silicon at $T = 300\text{ K}$ ($E_{g0} \approx 1.21\text{ eV}$, $kT \approx 0.02585\text{ eV}$):

$$\frac{1}{I_S}\frac{dI_S}{dT} = \frac{3}{300} + \frac{1.21}{(0.02585)(300)} \approx 0.01 + 0.156 = 0.166\text{ K}^{-1} \quad (16.6\%/^\circ\text{C})$$

In practice, accounting for both diffusion and depletion-generation leakage components, the reverse current $I_S$ approximately **doubles for every $10^\circ\text{C}$ rise in temperature** (equivalently, increases by $\approx 7.2\%/^\circ\text{C}$):

$$I_S(T_2) \approx I_S(T_1) \cdot 2^{\frac{T_2 - T_1}{10}}$$

### 2. Temperature Dependence of Forward Voltage Drop ($V_D$)
At a constant forward current $I_D \gg I_S$, we have $V_D = \eta V_T \ln(I_D / I_S)$. Differentiating $V_D$ with respect to $T$ while holding $I_D$ constant (with $\eta \approx 1$):

$$\frac{dV_D}{dT} = \frac{dV_T}{dT}\ln\left(\frac{I_D}{I_S}\right) - V_T \left(\frac{1}{I_S}\frac{dI_S}{dT}\right)$$

Substituting $\frac{dV_T}{dT} = \frac{V_T}{T}$, $\ln(I_D/I_S) = \frac{V_D}{V_T}$, and $\frac{1}{I_S}\frac{dI_S}{dT} = \frac{3}{T} + \frac{E_{g0}}{k T^2}$:

$$\frac{dV_D}{dT} = \frac{V_D}{T} - V_T\left(\frac{3}{T} + \frac{E_{g0}}{k T^2}\right) = \frac{V_D - \frac{E_{g0}}{q} - 3V_T}{T}$$

Substituting standard room-temperature Silicon values ($T = 300\text{ K}$, $V_D \approx 0.70\text{ V}$, $E_{g0}/q \approx 1.21\text{ V}$, $3V_T \approx 0.078\text{ V}$):

$$\frac{dV_D}{dT} \approx \frac{0.70 - 1.21 - 0.078}{300} \approx -1.96\text{ mV}/^\circ\text{C} \approx -2\text{ mV}/^\circ\text{C}$$

![Figure 1.2](./assets/Figure-1.2.png)
> *Figure 1.2: Effect of temperature on the PN junction $I\text{-}V$ characteristic for $T_2 > T_1$: in forward bias, the curve shifts leftward by approximately $-2\text{ mV}/^\circ\text{C}$ at constant current; in reverse bias, the saturation current increases downward as $I_S$ doubles roughly every $10^\circ\text{C}$.*

> [!important] Key Fact
> Because $\frac{dV_D}{dT} \approx -2\text{ mV}/^\circ\text{C}$ is negative, a diode driven by a constant current source exhibits a linear decrease in forward voltage as temperature rises—the physical principle behind diode temperature sensors. Conversely, if a diode is driven by a *constant voltage source* without series current limiting, a rise in temperature increases $I_D$, which causes further self-heating and can trigger **thermal runaway**.

---

## 1.7 Static (DC) Resistance vs Dynamic (AC) Resistance

Because a diode is nonlinear, it does not possess a single constant ohmic resistance. Instead, two distinct resistance definitions are used depending on whether the analysis is DC (large-signal) or small-signal AC.

![Figure 1.3](./assets/Figure-1.3.png)
> *Figure 1.3: Geometric comparison on the forward $I\text{-}V$ curve at quiescent point $Q(V_{DQ}, I_{DQ})$: static DC resistance $R_D = V_{DQ}/I_{DQ}$ is the reciprocal slope of the secant line from the origin to $Q$, whereas dynamic AC resistance $r_d = dV_D/dI_D|_Q$ is the reciprocal slope of the tangent line at $Q$.*

### 1. Static (DC) Resistance ($R_D$)
At a steady DC operating point $Q = (V_{DQ}, I_{DQ})$, the **static resistance** is defined simply by Ohm's law as the ratio of total DC voltage to total DC current:

$$R_D = \frac{V_{DQ}}{I_{DQ}}$$

- **Forward bias:** $R_D$ is small (typically $10\text{ }\Omega$ to $100\text{ }\Omega$ at milliampere currents) and decreases as $I_{DQ}$ increases.
- **Reverse bias:** $R_D = \frac{V_R}{I_S}$ is extremely large (typically $\text{M}\Omega$ to $\text{G}\Omega$).

### 2. Dynamic (AC / Incremental) Resistance ($r_d$)
For small time-varying perturbations around the DC operating point $Q$, the **dynamic resistance** $r_d$ (also denoted $r_ac$) is the reciprocal of the slope of the $I\text{-}V$ curve evaluated at $Q$:

$$r_d = \left. \frac{dV_D}{dI_D} \right|_Q = \left( \left. \frac{dI_D}{dV_D} \right|_Q \right)^{-1}$$

Differentiating the Shockley equation $I_D = I_S \left( e^{V_D/(\eta V_T)} - 1 \right)$ with respect to $V_D$ gives the incremental conductance $g_d$:

$$g_d = \frac{dI_D}{dV_D} = \frac{I_S}{\eta V_T} e^{\frac{V_D}{\eta V_T}} = \frac{I_D + I_S}{\eta V_T}$$

Evaluating at $Q$ for forward bias where $I_{DQ} \gg I_S$ yields:

$$r_d = \frac{\eta V_T}{I_{DQ}}$$

At $T = 300\text{ K}$ ($V_T \approx 26\text{ mV}$):
- For $\eta = 1$: $r_d \approx \frac{26\text{ mV}}{I_{DQ}}$
- For $\eta = 2$: $r_d \approx \frac{52\text{ mV}}{I_{DQ}}$

> [!important] Key Fact
> In forward bias, $r_d$ is always significantly smaller than $R_D$ because the exponential curve is concave upward ($r_d \ll R_D$). In practical diodes at high currents, bulk semiconductor and contact resistance $r_B$ adds in series, making the total incremental resistance $r_d' = \frac{\eta V_T}{I_{DQ}} + r_B$.

---

## 1.8 Ideal Diode Model

Solving networks containing exponential diode equations yields transcendental equations that have no closed-form algebraic solution. To analyze diode circuits analytically, we approximate the exact exponential $I\text{-}V$ curve using progressively refined piecewise-linear models.

The **ideal diode model** treats the diode as a perfect voltage-controlled switch with zero forward voltage drop, zero forward resistance, and infinite reverse resistance:

- **Forward-Bias / ON State ($I_D > 0$):** Equivalent to a **closed switch** ($V_D = 0\text{ V}$, $R_{\text{ON}} = 0\text{ }\Omega$).
- **Reverse-Bias / OFF State ($V_D < 0$):** Equivalent to an **open switch** ($I_D = 0\text{ A}$, $R_{\text{OFF}} = \infty$).

![Figure 1.4](./assets/Figure-1.4.png)
> *Figure 1.4: Comparison of the four diode circuit models and their $I\text{-}V$ approximations: (a) Ideal diode model, (b) Constant-voltage-drop model ($V_\gamma$), (c) Piecewise-linear model ($V_\gamma$ in series with $r_{\text{avg}}$), and (d) Small-signal AC model ($r_d$ around Q-point).*

**When to use:** Ideal for first-pass qualitative analysis, rectifiers, clippers, clampers, and logic circuits where supply voltages are much larger than $0.7\text{ V}$ ($V_{\text{supply}} \gg V_\gamma$).

---

## 1.9 Constant-Voltage-Drop Model

The **constant-voltage-drop (CVD) model** (also called the **practical diode model** or **offset model**) accounts for the fixed cut-in voltage barrier $V_\gamma$ while assuming zero incremental resistance once conducting:

- **ON State ($I_D > 0$):** Equivalent to a **closed switch in series with a DC battery $V_\gamma$** opposing forward current ($V_D = V_\gamma$, typically $0.7\text{ V}$ for Si and $0.3\text{ V}$ for Ge).
- **OFF State ($V_D < V_\gamma$):** Equivalent to an **open switch** ($I_D = 0\text{ A}$).

> [!important] Key Fact
> The CVD model is the industry-standard workhorse for hand DC analysis of analog circuits because the diode forward voltage varies by only $\pm 60\text{ mV}$ per decade of current around $0.7\text{ V}$, giving accuracy within a few percent with minimal algebraic effort.

---

## 1.10 Piecewise-Linear Model

The **piecewise-linear (PWL) model** (or **complete diode model**) improves upon the CVD model by including a constant average forward bulk/dynamic resistance $r_{\text{avg}}$ (also denoted $r_f$ or $R_B$) to capture the slight upward slope of $V_D$ with increasing $I_D$:

- **ON State ($V_D \ge V_\gamma$, $I_D > 0$):** Equivalent to an **ideal diode in series with a DC battery $V_\gamma$ and resistor $r_{\text{avg}}$**:
  $$V_D = V_\gamma + I_D r_{\text{avg}}$$
- **OFF State ($V_D < V_\gamma$):** Equivalent to an **open switch** ($I_D = 0\text{ A}$), or optionally a very large reverse leakage resistor $R_R$ in parallel.

The value of $r_{\text{avg}}$ is obtained from the inverse slope of a straight line fitted to the operating range $(V_{D1}, I_{D1})$ to $(V_{D2}, I_{D2})$ on the datasheet curve:

$$r_{\text{avg}} = \frac{\Delta V_D}{\Delta I_D} = \frac{V_{D2} - V_{D1}}{I_{D2} - I_{D1}}$$

---

## 1.11 Small-Signal (Dynamic) Resistance Model

When a forward-biased diode carries a DC bias current $I_{DQ}$ superimposed with a small AC signal $v_d(t)$ such that the peak signal amplitude satisfies $|v_d(t)| \ll \eta V_T$ (i.e., $|v_d| \lesssim 5\text{ mV}$ for $\eta = 1$ at $300\text{ K}$), the exponential $I\text{-}V$ curve can be linearized via a first-order Taylor expansion around the quiescent point $Q(V_{DQ}, I_{DQ})$:

$$i_D(t) = I_S \left( e^{\frac{V_{DQ} + v_d(t)}{\eta V_T}} - 1 \right) \approx I_{DQ} e^{\frac{v_d(t)}{\eta V_T}} \approx I_{DQ} \left( 1 + \frac{v_d(t)}{\eta V_T} \right) = I_{DQ} + \frac{v_d(t)}{r_d}$$

Separating the DC component ($I_{DQ}$) and the AC signal component ($i_d(t) = i_D(t) - I_{DQ}$) yields the linear small-signal relation:

$$i_d(t) = \frac{v_d(t)}{r_d}, \qquad r_d = \frac{\eta V_T}{I_{DQ}}$$

### Two-Step Small-Signal Analysis Procedure
1. **DC Analysis:** Short all AC voltage sources, open all AC current sources, and solve for the quiescent current $I_{DQ}$ using the CVD or exponential model. Compute $r_d = \frac{\eta V_T}{I_{DQ}}$.
2. **Small-Signal AC Analysis:** Short all DC voltage sources, open all DC current sources, replace the forward-biased diode with a linear resistor $r_d$, and solve the resulting linear AC network for signal voltages and currents.

### Summary Comparison of Diode Models

| Diode Model | Forward-Bias Equivalent | Reverse-Bias Equivalent | Best Application |
| :--- | :--- | :--- | :--- |
| **Ideal Model** | Short circuit ($V_D = 0$) | Open circuit ($I_D = 0$) | First-pass analysis; large-signal circuits ($V \gg 0.7\text{ V}$) |
| **Constant-Voltage-Drop** | Battery $V_\gamma$ ($0.7\text{ V}$ Si) | Open circuit ($I_D = 0$) | General DC circuit analysis and biasing |
| **Piecewise-Linear** | Battery $V_\gamma$ + resistor $r_{\text{avg}}$ | Open circuit (or $R_R$) | High-current rectifiers and power circuits |
| **Small-Signal AC** | Linear resistor $r_d = \eta V_T / I_{DQ}$ | Open circuit (or $C_j$) | Small AC variations riding on a DC bias |

---


![Figure 1.9](./assets/Figure-1.9.png)
> *Figure 1.9: Comparison of diode circuit models: (a) Constant-voltage-drop model ($V_D = 0.7\\text{ V}$), (b) Piecewise-linear model ($V_\\gamma + r_f$), and (c) Small-signal dynamic resistance model ($r_d = nV_T/I_{DQ}$).*


![Figure 1.11](./assets/Figure-1.11.png)
> *Figure 1.11: Graphical interpretation of small-signal dynamic resistance $r_d = (dI_D/dV_D)^{-1}$ as the inverse slope of the tangent line at the operating $Q$-point.*

## 1.12 Method of Assumed States for Solving Diode Circuits

In circuits containing $N$ ideal or constant-voltage-drop diodes, each diode can be in one of two states (**ON** or **OFF**), giving $2^N$ possible state combinations. Because only one combination satisfies both Kirchhoff's laws and the diode terminal inequalities simultaneously, the **method of assumed states** provides a systematic deterministic algorithm:

```mermaid
flowchart TD
    A["Start: Circuit with N Diodes"] --> B["Assume a State (ON or OFF) for Each Diode"]
    B --> C["Replace ON Diodes with $$V_\gamma$$ Battery and OFF Diodes with Open Circuits"]
    C --> D["Solve Linear Circuit for $$I_D$$ (ON Diodes) and $$V_D$$ (OFF Diodes)"]
    D --> E{"Check Consistency:
1. Every ON diode has $$I_D > 0$$?
2. Every OFF diode has $$V_D < V_\gamma$$?"}
    E -- "Yes (All Valid)" --> F["Solution Found and Verified"]
    E -- "No (Contradiction)" --> G["Flip State of Violating Diode(s) and Repeat"]
```

### Consistency Conditions (Using the CVD Model with Threshold $V_\gamma$)
1. **For every diode assumed ON:** Replace it with a voltage source $V_D = V_\gamma$ (positive at anode, negative at cathode). After solving the linear network, verify that the resulting forward current satisfies:
   $$I_D > 0$$
2. **For every diode assumed OFF:** Replace it with an open circuit ($I_D = 0$). After solving the linear network, verify that the resulting open-circuit terminal voltage $V_D = V_A - V_K$ satisfies:
   $$V_D < V_\gamma$$
   *(For the ideal diode model, set $V_\gamma = 0\text{ V}$, requiring $I_D > 0$ for ON diodes and $V_D < 0$ for OFF diodes.)*

> [!important] Key Fact
> Because passive resistive networks with monotonic piecewise-linear elements have a **unique solution**, the moment any assumed combination satisfies all $N$ inequality checks simultaneously, no further combinations need to be tested.

---

## 1.13 Load-Line Analysis and Q-Point

When an exact solution using the nonlinear Shockley equation is required for a single-diode circuit, **load-line analysis** provides a direct graphical and iterative method.

Consider a DC voltage source $V_{DD}$ in series with a linear resistor $R$ and a diode (or any linear two-terminal subcircuit reduced to its Thévenin equivalent $V_{\text{Th}}, R_{\text{Th}}$).

![Figure 1.5](./assets/Figure-1.5.png)
> *Figure 1.5: Load-line construction for a diode in series with a Thévenin source $(V_{\text{Th}}, R_{\text{Th}})$: the straight DC load line with intercepts $(V_{\text{Th}}, 0)$ and $(0, V_{\text{Th}}/R_{\text{Th}})$ intersects the nonlinear diode $I\text{-}V$ curve at the unique quiescent operating point $Q(V_{DQ}, I_{DQ})$.*

Applying Kirchhoff's Voltage Law (KVL) around the loop gives the **DC load-line equation**:

$$V_{\text{Th}} - I_D R_{\text{Th}} - V_D = 0 \implies I_D = -\frac{1}{R_{\text{Th}}} V_D + \frac{V_{\text{Th}}}{R_{\text{Th}}}$$

### Construction of the Load Line
1. **Horizontal ($V_D$) Intercept ($I_D = 0$):** $V_D = V_{\text{Th}}$.
2. **Vertical ($I_D$) Intercept ($V_D = 0$):** $I_D = \frac{V_{\text{Th}}}{R_{\text{Th}}}$.
3. **Slope:** $-\frac{1}{R_{\text{Th}}}$.

The intersection of this straight load line with the device's nonlinear $I\text{-}V$ curve determines the **quiescent operating point (Q-point)** $(V_{DQ}, I_{DQ})$ that simultaneously satisfies both KVL and the diode physics.

### Analytical Iteration (Fixed-Point Method)
For numerical precision without plotting, $Q(V_{DQ}, I_{DQ})$ can be found iteratively by alternating between the load line and the logarithmic diode equation:

$$I_D^{(k)} = \frac{V_{\text{Th}} - V_D^{(k)}}{R_{\text{Th}}}, \qquad V_D^{(k+1)} = V_D^{(k)} + 2.3026\,\eta V_T \log_{10}\left( \frac{I_D^{(k)}}{I_D^{(k-1)}} \right)$$

Starting with an initial guess $V_D^{(0)} = 0.7\text{ V}$, this algorithm converges to sub-millivolt accuracy within two to three iterations.

---

## 1.14 Diodes in Series and Parallel

### 1. Diodes Connected in Series
Diodes are connected in series to increase the total **reverse breakdown voltage (PIV) rating** beyond that of a single device.
- **Forward Bias:** All $N$ identical diodes carry the same current $I_D$, and their forward voltage drops add:
  $$V_{D,\text{total}} = \sum_{k=1}^{N} V_{Dk} \approx N V_\gamma$$
- **Reverse Bias (Static Voltage Sharing Problem):** In reverse bias, all series diodes must carry the same reverse leakage current $I_R$. Due to manufacturing tolerances, the diode with the *lowest* leakage current $I_{S,\min}$ blocks almost the entire reverse voltage and can enter destructive breakdown prematurely.
- **Equalizing Resistors:** To force equal reverse voltage sharing, high-value **shunt equalizing resistors** $R_P$ (chosen so $I_{R_P} \gg \Delta I_S$) are placed in parallel with each diode. For dynamic switching transients, small shunt capacitors $C_P$ are also added to equalize junction capacitances.

![Figure 1.6](./assets/Figure-1.6.png)
> *Figure 1.6: (a) Series-connected diodes with shunt equalizing resistors $R_P$ to balance reverse breakdown voltage sharing, and (b) parallel-connected diodes with series ballast resistors $R_B$ to prevent thermal current hogging.*

### 2. Diodes Connected in Parallel
Diodes are connected in parallel to increase the **total forward current-carrying capability**.
- **Current Hogging and Thermal Runaway Problem:** Because individual diodes have slight variations in $I_S$ and $V_\gamma$—and because $\frac{dV_D}{dT} \approx -2\text{ mV}/^\circ\text{C}$ is negative—the diode with the slightly lower $V_\gamma$ conducts more current, heats up more, experiences a further drop in $V_\gamma$, and hogs an even larger fraction of the total current until it burns out.
- **Ballast Resistors:** Adding a small **series current-sharing (ballast) resistor** $R_B$ in series with each diode introduces negative feedback ($V_{\text{branch}} = V_D + I_D R_B$), forcing nearly equal current division across parallel branches.

---

## 1.15 Multiple-Diode Networks (Finding Which Diodes Conduct)

In networks where multiple diodes share common nodes and competing voltage sources, determining which diodes conduct relies on identifying **voltage clamping / priority rules** before applying the method of assumed states:

1. **Common-Anode Network (Competing Cathode Voltages):**
   When multiple diodes have their anodes tied together to a common pull-up resistor connected to $+V_{CC}$ and their cathodes connected to different voltages $V_1, V_2, \dots, V_N$:
   - The diode connected to the **lowest cathode voltage** $V_{\min} = \min(V_1, V_2, \dots, V_N)$ experiences the largest forward bias first and turns ON.
   - Once ON, it clamps the common anode node to $V_A = V_{\min} + V_\gamma$.
   - All other diodes with higher cathode voltages ($V_k > V_{\min}$) now have $V_{Dk} = (V_{\min} + V_\gamma) - V_k < V_\gamma$, forcing them **OFF**.

2. **Common-Cathode Network (Competing Anode Voltages):**
   When multiple diodes have their cathodes tied together to a common pull-down resistor connected to $-V_{EE}$ (or ground) and their anodes connected to different voltages $V_1, V_2, \dots, V_N$:
   - The diode connected to the **highest anode voltage** $V_{\max} = \max(V_1, V_2, \dots, V_N)$ turns ON first.
   - Once ON, it clamps the common cathode node to $V_K = V_{\max} - V_\gamma$.
   - All other diodes with lower anode voltages ($V_k < V_{\max}$) now have $V_{Dk} = V_k - (V_{\max} - V_\gamma) < V_\gamma$, forcing them **OFF**.

3. **Dissimilar Threshold Voltages (e.g., Silicon vs. Germanium in Parallel):**
   When a Silicon diode ($V_\gamma = 0.7\text{ V}$) and a Germanium diode ($V_\gamma = 0.3\text{ V}$) are connected in parallel in the same forward orientation, the Germanium diode turns ON first and clamps the parallel branch voltage to $0.3\text{ V}$. Because $0.3\text{ V} < 0.7\text{ V}$, the Silicon diode never reaches its cut-in voltage and remains **OFF**.

---

## 1.16 Diode Logic Gates (AND, OR)

Using positive logic—where logic LOW ($0$) is represented by $V_L = 0\text{ V}$ and logic HIGH ($1$) is represented by $V_H = +V_{CC}$—diodes and a single resistor implement basic **Diode Logic (DL)** gates.

![Figure 1.7](./assets/Figure-1.7.png)
> *Figure 1.7: Positive-logic diode gates: (a) two-input Diode OR gate with pull-down resistor $R$, and (b) two-input Diode AND gate with pull-up resistor $R$ connected to $+V_{CC}$.*

### 1. Diode OR Gate
In a **Diode OR gate**, the anodes connect to inputs $V_A, V_B$ and the common cathodes connect through a pull-down resistor $R$ to ground ($0\text{ V}$):
- When $V_A = 0\text{ V}$ and $V_B = 0\text{ V}$: Neither diode conducts ($I_D = 0$), so $V_{\text{out}} = 0\text{ V}$ (Logic $0$).
- When either $V_A = +V_{CC}$ or $V_B = +V_{CC}$ (or both): The diode(s) with HIGH input conduct and pull the output to:
  $$V_{\text{out}} = V_{CC} - V_\gamma \quad (\text{Logic } 1)$$

### 2. Diode AND Gate
In a **Diode AND gate**, the cathodes connect to inputs $V_A, V_B$ and the common anodes connect through a pull-up resistor $R$ to $+V_{CC}$:
- When either $V_A = 0\text{ V}$ or $V_B = 0\text{ V}$ (or both): The diode(s) connected to $0\text{ V}$ conduct and clamp the output to:
  $$V_{\text{out}} = 0\text{ V} + V_\gamma = V_\gamma \quad (\text{Logic } 0)$$
- Only when both $V_A = +V_{CC}$ and $V_B = +V_{CC}$: Neither diode is forward-biased, so no current flows through $R$ and $V_{\text{out}} = +V_{CC}$ (Logic $1$).

| Input $A$ | Input $B$ | Diode OR Output ($V_{\text{out}}$) | Diode AND Output ($V_{\text{out}}$) |
| :---: | :---: | :---: | :---: |
| $0\text{ V}$ ($0$) | $0\text{ V}$ ($0$) | $0\text{ V}$ ($0$) | $V_\gamma$ ($0$) |
| $0\text{ V}$ ($0$) | $V_{CC}$ ($1$) | $V_{CC} - V_\gamma$ ($1$) | $V_\gamma$ ($0$) |
| $V_{CC}$ ($1$) | $0\text{ V}$ ($0$) | $V_{CC} - V_\gamma$ ($1$) | $V_\gamma$ ($0$) |
| $V_{CC}$ ($1$) | $V_{CC}$ ($1$) | $V_{CC} - V_\gamma$ ($1$) | $V_{CC}$ ($1$) |

**Key Fact (Limitation of Diode Logic):** Because a diode OR gate degrades the HIGH level by $-V_\gamma$ and a diode AND gate degrades the LOW level by $+V_\gamma$ without providing power gain or signal restoration, cascading multiple DL stages progressively shrinks the noise margin. Consequently, pure diode logic is combined with transistors in **Diode-Transistor Logic (DTL)** to restore logic levels.

---

## 1.17 Diode Capacitances (Junction and Diffusion)

At high frequencies or during fast switching transients, charge storage inside the PN junction introduces two voltage- and current-dependent incremental capacitances connected in parallel across the diode terminals:

$$C_{\text{total}} = C_j + C_d$$

![Figure 1.8](./assets/Figure-1.8.png)
> *Figure 1.8: (a) High-frequency small-signal equivalent circuit of a PN junction diode showing $r_d$ in parallel with junction capacitance $C_j$ and diffusion capacitance $C_d$, and (b) variation of $C_j$ (dominant in reverse bias) and $C_d$ (dominant in forward bias) with applied diode voltage $V_D$.*

### 1. Junction (Depletion / Transition) Capacitance ($C_j$)
The depletion region acts like a parallel-plate capacitor whose dielectric is the carrier-depleted semiconductor of width $W$ and permittivity $\varepsilon_s$, bounded by conductive $p$- and $n$-neutral regions:

$$C_j = \frac{\varepsilon_s A}{W}$$

Because increasing reverse bias $V_R = -V_D$ widens the depletion width $W$, $C_j$ decreases nonlinearly with reverse voltage according to:

$$C_j(V_D) = \frac{C_{j0}}{\left( 1 - \frac{V_D}{V_0} \right)^m}$$

where:
- $C_{j0}$ is the zero-bias junction capacitance at $V_D = 0\text{ V}$ (typically a few $\text{pF}$).
- $V_0$ (or $\phi_B$) is the built-in junction barrier potential ($\approx 0.6\text{ V}$ to $0.9\text{ V}$ for Silicon).
- $m$ is the **grading coefficient**: $m = \frac{1}{2}$ for an abrupt (step) junction and $m = \frac{1}{3}$ for a linearly graded junction.

**Dominance:** $C_j$ is the **dominant capacitance in reverse bias** (where $C_d \approx 0$).

### 2. Diffusion (Storage) Capacitance ($C_d$)
Under forward bias, excess minority carriers (holes in the $n$-side, electrons in the $p$-side) are injected across the junction and stored in the neutral diffusion regions before recombining. The total stored excess minority charge $Q_d$ is proportional to the forward diode current $I_D$:

$$Q_d = \tau_T I_D$$

where $\tau_T$ is the **mean transit time** (carrier lifetime) of the diode (ranging from tens of picoseconds in high-speed switching diodes to microseconds in power rectifiers).

Differentiating the stored charge $Q_d$ with respect to terminal voltage $V_D$ defines the incremental **diffusion capacitance** $C_d$:

$$C_d = \frac{dQ_d}{dV_D} = \tau_T \frac{dI_D}{dV_D} = \frac{\tau_T}{r_d} = \frac{\tau_T I_{DQ}}{\eta V_T}$$

**Dominance:**
- In **reverse bias** ($I_D = -I_S \approx 0$), $C_d$ is virtually zero.
- In **forward bias** ($I_{DQ}$ in $\text{mA}$), $C_d$ increases **linearly with forward current $I_{DQ}$** (typically tens to hundreds of $\text{pF}$) and completely dominates over $C_j$.

---

![Figure 1.12](./assets/Figure-1.12.png)
> *Figure 1.12: Multi-diode network solved by the method of assumed states, showing ON/OFF diode replacements and node-voltage verification.*


[[INDEX|← Syllabus]] | ← Start | [[02-Special-Purpose-Diodes|Next →]] | [[CHEATSHEET|Cheat Sheet]]
