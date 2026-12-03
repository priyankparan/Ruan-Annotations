---
subject: "Solid State Electronic Devices"
topic: 9
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[08-Special-Semiconductor-Diodes|← Previous]] | [[10-The-MOS-Capacitor|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 9. Bipolar Junction Transistors

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Bipolar Junction Transistors))
    Fundamentals of BJT Operation
      NPN and PNP Structures
      IEEE Circuit Symbols and Conventions
      Four Operating Modes
      Amplification Mechanism
      Active-Mode Carrier Flow and Band Diagram
    Minority Carrier Distributions and Currents
      Diffusion Equation Solutions
      Terminal Currents IE IB IC
      Emitter Injection Efficiency gamma
      Base Transport Factor alphaT
      Gains alpha and beta
      Leakage Currents ICBO and ICEO
    Coupled-Diode and Compact Models
      Ebers-Moll Coupled-Diode Model
      Transport Model and Reciprocity
      Charge-Control Model
      Gummel-Poon Model
    Switching Behavior
      Stored Charge in Cut-Off Active Saturation
      Switching Times td tr ts tf
      Schottky-Clamped Transistor
    Second-Order High-Current and Breakdown Effects
      Base Grading Drift Field
      Early Effect Base-Width Modulation
      Avalanche Breakdown and Punch-Through
      Webster Effect Emitter Crowding Kirk Effect
      Emitter Band-Gap Narrowing and Thermal Runaway
    Frequency Limitations
      Capacitances and Charging Delays
      Base Transit Time and Collector Delay
      Cutoff Frequency fT and fmax
      Device-Level Hybrid-Pi Model
    Heterojunction Bipolar Transistors
      HBT Band Diagram and Injection Efficiency
      Graded SiGe HBT and III-V HBTs
    BJT Structure and Fabrication
      Planar Epitaxial BJT and Buried Layer
      Lateral and Substrate PNP
      Polysilicon Emitter and Power BJTs
```

---

## 9.1 Fundamentals of BJT Operation

Invented at Bell Laboratories in 1947–1948 by Bardeen, Brattain, and Shockley, the **Bipolar Junction Transistor (BJT)** is a three-terminal semiconductor device whose operation depends simultaneously on **both majority and minority charge carriers** (hence *bipolar*). Unlike two isolated diodes placed back-to-back, the central **base** region of a BJT is made much narrower than the minority-carrier diffusion length ($W_B \ll L_B$), allowing minority carriers injected from the **emitter** to diffuse across the base and be swept into the **collector**.

### 9.1.1 Structure of PNP and NPN transistors

A BJT consists of three alternating doped semiconductor layers forming two closely coupled $p\text{-}n$ junctions—the **emitter-base (EB) junction** and the **collector-base (CB) junction**:

1. **$n\text{-}p\text{-}n$ Transistor:** Comprises a heavily doped $n^+$ **emitter**, a thin, moderately doped $p$-type **base**, and a larger, lightly doped $n^-$ **collector** ($N_{DE} \gg N_{AB} \gg N_{DC}$). Electrons are the primary current-carrying species injected from emitter to collector. Because electron mobility and diffusivity exceed those of holes ($\mu_n > \mu_p,\ D_n > D_p$), $n\text{-}p\text{-}n$ transistors offer superior high-frequency performance and dominate bipolar designs.
2. **$p\text{-}n\text{-}p$ Transistor:** Comprises a heavily doped $p^+$ **emitter**, a thin $n$-type **base**, and a lightly doped $p^-$ **collector** ($N_{AE} \gg N_{DB} \gg N_{AC}$), with holes serving as the primary transported carriers.

### 9.1.2 Circuit symbols and conventions

In standard IEEE schematic symbols, the arrow on the **emitter** terminal indicates the direction of conventional positive emitter current $I_E$ in the forward-active mode:
* **NPN symbol:** Emitter arrow points **outward** (away from the base).
* **PNP symbol:** Emitter arrow points **inward** (toward the base).

By Kirchhoff's Current Law (KCL), defining terminal currents $I_E, I_B, I_C$ as positive into their respective terminals (or taking $I_E$ out of the emitter for NPN) enforces exact current conservation at all times:

$$I_E = I_B + I_C \qquad (\text{for NPN with } I_E \text{ leaving emitter, } I_B, I_C \text{ entering})$$

### 9.1.3 Modes of operation: active, saturation, cut-off, inverse active

Because a BJT contains two $p\text{-}n$ junctions (EB and CB), each of which can be independently forward- or reverse-biased, the transistor exhibits **four distinct operating modes**:

| Operating Mode | Emitter-Base (EB) Junction | Collector-Base (CB) Junction | Physical Carrier Behavior | Primary Circuit Application |
| :--- | :--- | :--- | :--- | :--- |
| **Forward-Active** | Forward-biased | Reverse-biased | Emitter injects carriers into base; collector sweeps them out | Linear analog amplification, current sources |
| **Saturation** | Forward-biased | Forward-biased | Both junctions inject carriers into base; heavy excess charge storage | Closed digital switch (ON state, low $V_{CE,\text{sat}}$) |
| **Cut-Off** | Reverse-biased | Reverse-biased | Both junctions depleted; only tiny leakage currents flow | Open digital switch (OFF state) |
| **Inverse-Active** | Reverse-biased | Forward-biased | Collector acts as emitter and emitter as collector (low $\beta_R$) | Bidirectional analog switches, TTL multi-emitter input |

### 9.1.4 Amplification with BJTs

In the forward-active mode, a small change in base-emitter voltage $\Delta V_{BE}$ exponentially modulates the large emitter-to-collector diffusion current $I_C$, while the base terminal supplies only the tiny fraction of carriers lost to base recombination and reverse emitter back-injection ($I_B = I_C / \beta$). Passing $I_C$ through a large collector load resistor $R_C$ converts small input voltage variations $\Delta V_{BE}$ into large output voltage swings $\Delta V_{CE} = -\Delta I_C R_C$, achieving substantial current, voltage, and power gain.

### 9.1.5 Carrier flow in the active mode

Consider a forward-active **$n\text{-}p\text{-}n$ transistor** ($V_{BE} > 0$, $V_{CB} > 0$):

1. **Emitter Injection (**$I_{nE}$**):** Forward bias lowers the EB potential barrier, causing a large flux of electrons to inject from the heavily doped $n^+$ emitter into the $p$-type base.
2. **Base Back-Injection (**$I_{pE}$**):** Simultaneously, holes from the $p$-base inject backward into the $n^+$ emitter. Because $N_{DE} \gg N_{AB}$, $I_{pE} \ll I_{nE}$.
3. **Base Diffusion & Recombination (**$I_{rB}$**):** Injected electrons diffuse across the narrow quasi-neutral base ($0 \le x \le W_B$). A tiny fraction ($< 1\%$) recombines with majority holes in the base; the base terminal supplies majority holes ($I_{rB}$) to replenish those lost to recombination and back-injection ($I_B = I_{pE} + I_{rB}$).
4. **Collector Sweep-Out (**$I_{nC}$**):** Electrons reaching the edge of the reverse-biased CB depletion region ($x = W_B$) are immediately swept into the $n$-collector by the strong CB electric field, forming the main collector current $I_{nC}$.
5. **Collector Reverse Leakage (**$I_{CBO}$**):** Thermally generated electron-hole pairs in or near the reverse-biased CB junction add a small leakage component $I_{CBO}$.

![Figure 9.1](./assets/Figure-9.1.png)
> *Figure 9.1: Forward-active $n\text{-}p\text{-}n$ BJT structure, IEEE circuit symbols for NPN and PNP transistors, internal electron and hole current components ($I_{nE}, I_{pE}, I_{rB}, I_{nC}, I_{CBO}$), and equilibrium versus forward-active energy band diagrams.*

### 9.1.6 Band diagram of the BJT

* **Thermal Equilibrium ($V_{BE} = 0, V_{CB} = 0$):** The Fermi level $E_F$ is flat across emitter, base, and collector. The conduction band in the $p$-base sits higher than in the $n^+$ emitter by $q V_{\text{bi},EB}$ and higher than in the $n^-$ collector by $q V_{\text{bi},CB}$.
* **Forward-Active Mode ($V_{BE} > 0, V_{CB} > 0$):** Forward bias lowers the EB barrier to $q(V_{\text{bi},EB} - V_{BE})$, allowing electrons to diffuse smoothly over the reduced barrier into the base, while reverse bias increases the CB barrier to $q(V_{\text{bi},CB} + V_{CB})$, creating a steep potential drop at $x = W_B$ that sweeps every arriving electron rapidly into the collector.

## 9.2 Minority Carrier Distributions and Terminal Currents

To derive exact terminal currents for a uniform-base 1D $n\text{-}p\text{-}n$ BJT in the forward-active mode under low-level injection, we solve the steady-state minority-carrier diffusion equation separately in the quasi-neutral emitter, base, and collector regions.

### 9.2.1 Solution of the diffusion equation in each region

Define local spatial coordinates measured from the edges of the space-charge depletion layers:
* **Quasi-neutral base ($0 \le x \le W_B$):** Minority electrons $\Delta n_B(x) = n_B(x) - n_{B0}$ satisfy $\frac{d^2 (\Delta n_B)}{dx^2} - \frac{\Delta n_B}{L_B^2} = 0$, where $L_B = \sqrt{D_B \tau_B}$.
* **Quasi-neutral emitter ($0 \le x' \le W_E$ into emitter):** Minority holes $\Delta p_E(x') = p_E(x') - p_{E0}$ satisfy $\frac{d^2 (\Delta p_E)}{dx'^2} - \frac{\Delta p_E}{L_E^2} = 0$, where $L_E = \sqrt{D_E \tau_E}$.
* **Quasi-neutral collector ($0 \le x'' \le W_C$ into collector):** Minority holes $\Delta p_C(x'') = p_C(x'') - p_{C0}$ satisfy $\frac{d^2 (\Delta p_C)}{dx''^2} - \frac{\Delta p_C}{L_C^2} = 0$, where $L_C = \sqrt{D_C \tau_C}$.

Applying the **Law of the Junction** at both depletion boundaries gives the boundary conditions:

$$\Delta n_B(0) = n_{B0}\left(e^{q V_{BE}/k_B T} - 1\right), \qquad \Delta n_B(W_B) = n_{B0}\left(e^{-q V_{CB}/k_B T} - 1\right)$$

$$\Delta p_E(0) = p_{E0}\left(e^{q V_{BE}/k_B T} - 1\right), \qquad \Delta p_C(0) = p_{C0}\left(e^{-q V_{CB}/k_B T} - 1\right)$$

### 9.2.2 Excess minority carrier distribution in base

The general hyperbolic solution to $\frac{d^2 (\Delta n_B)}{dx^2} - \frac{\Delta n_B}{L_B^2} = 0$ satisfying $\Delta n_B(0)$ and $\Delta n_B(W_B)$ is:

$$\Delta n_B(x) = \frac{\Delta n_B(0)\sinh\left(\dfrac{W_B - x}{L_B}\right) + \Delta n_B(W_B)\sinh\left(\dfrac{x}{L_B}\right)}{\sinh\left(\dfrac{W_B}{L_B}\right)}$$

In the **forward-active mode** ($V_{BE} \gg k_B T / q$ and $V_{CB} \gg k_B T / q$), $\Delta n_B(0) \approx n_{B0} e^{q V_{BE}/k_B T}$ is large while $\Delta n_B(W_B) \approx -n_{B0} \approx 0$ (extracted completely by the reverse-biased collector). For a narrow base ($W_B \ll L_B$), $\sinh(u) \approx u$, so the excess minority carrier distribution across the base is **nearly linear**:

$$\Delta n_B(x) \approx \Delta n_B(0)\left(1 - \frac{x}{W_B}\right) = n_{B0}\left(e^{q V_{BE}/k_B T} - 1\right)\left(1 - \frac{x}{W_B}\right)$$

![Figure 9.2](./assets/Figure-9.2.png)
> *Figure 9.2: Minority-carrier concentration profiles across the emitter, base, and collector of an $n\text{-}p\text{-}n$ BJT in (a) forward-active mode (nearly linear profile in narrow base), (b) saturation mode (injection from both junctions), and (c) cut-off mode (extraction at both junctions).*

### 9.2.3 Terminal currents

Evaluating the minority diffusion currents at the junction edges ($I_{nE} = q A D_B \left.\frac{d(\Delta n_B)}{dx}\right|_{x=0}$, $I_{pE} = -q A D_E \left.\frac{d(\Delta p_E)}{dx'}\right|_{x'=0}$, $I_{nC} = q A D_B \left.\frac{d(\Delta n_B)}{dx}\right|_{x=W_B}$, and $I_{pC} = -q A D_C \left.\frac{d(\Delta p_C)}{dx''}\right|_{x''=0}$ for long emitter/collector regions $W_E \gg L_E,\ W_C \gg L_C$):

$$I_{nE} = \frac{q A D_B n_{B0}}{L_B}\left[\Delta n_B(0)\coth\left(\frac{W_B}{L_B}\right) - \Delta n_B(W_B)\operatorname{csch}\left(\frac{W_B}{L_B}\right)\right]$$

$$I_{pE} = \frac{q A D_E p_{E0}}{L_E}\left(e^{q V_{BE}/k_B T} - 1\right)$$

$$I_{nC} = \frac{q A D_B}{L_B}\left[\Delta n_B(0)\operatorname{csch}\left(\frac{W_B}{L_B}\right) - \Delta n_B(W_B)\coth\left(\frac{W_B}{L_B}\right)\right]$$

$$I_{pC} = -\frac{q A D_C p_{C0}}{L_C}\left(e^{-q V_{CB}/k_B T} - 1\right)$$

Summing the currents at each junction gives the total terminal currents $I_E = I_{nE} + I_{pE}$, $I_C = I_{nC} - I_{pC}$, and $I_B = I_E - I_C$.

### 9.2.4 Emitter injection efficiency

The **emitter injection efficiency** $\gamma$ is the fraction of total emitter current carried by desired minority carriers injected into the base ($I_{nE}$) rather than undesired carriers back-injected into the emitter ($I_{pE}$):

$$\gamma = \frac{I_{nE}}{I_{nE} + I_{pE}} = \frac{1}{1 + \dfrac{I_{pE}}{I_{nE}}} \approx \frac{1}{1 + \dfrac{D_E p_{E0} W_B}{D_B n_{B0} L_E}} = \frac{1}{1 + \dfrac{D_E N_{AB} W_B}{D_B N_{DE} L_E}}$$

*(For a short emitter* $W_E \ll L_E$*,* $L_E$ *is replaced by* $W_E$*.)* Achieving $\gamma \to 1$ requires **doping the emitter much more heavily than the base** ($N_{DE} \gg N_{AB}$).

### 9.2.5 Base transport factor

The **base transport factor** $\alpha_T$ is the fraction of injected minority carriers leaving the emitter ($I_{nE}$) that survive recombination in the base and successfully reach the collector ($I_{nC}$):

$$\alpha_T = \frac{I_{nC}}{I_{nE}} = \frac{1}{\cosh\left(\dfrac{W_B}{L_B}\right)} \approx 1 - \frac{W_B^2}{2 L_B^2} \qquad (\text{for } W_B \ll L_B)$$

Achieving $\alpha_T \to 1$ requires making the **neutral base width** $W_B$ **much smaller than the base minority-carrier diffusion length** $L_B = \sqrt{D_B \tau_B}$.

### 9.2.6 Current transfer ratio alpha

The **common-base forward current gain** $\alpha_F$ (relating $I_C$ to $I_E$ in the active mode) is the product of emitter injection efficiency and base transport factor:

$$\alpha_F = \gamma \, \alpha_T = \frac{I_{nC}}{I_E}$$

In well-designed transistors, $\gamma \approx 0.995$ and $\alpha_T \approx 0.998$, yielding $\alpha_F \approx 0.99\text{–}0.998$ (slightly less than unity).

### 9.2.7 Common-emitter gain beta

The **common-emitter DC current gain** $\beta_F$ (also denoted $h_{FE}$) relates collector current $I_C$ to base current $I_B$:

$$\beta_F = \frac{I_{nC}}{I_B} = \frac{\alpha_F}{1 - \alpha_F} \qquad \Longleftrightarrow \qquad \alpha_F = \frac{\beta_F}{\beta_F + 1}$$

Using the narrow-base approximations $\gamma \approx 1 - \frac{D_E N_{AB} W_B}{D_B N_{DE} L_E}$ and $\alpha_T \approx 1 - \frac{W_B^2}{2 L_B^2}$ gives an explicit design formula for $\beta_F$:

$$\frac{1}{\beta_F} \approx \frac{1}{\alpha_F} - 1 \approx \frac{D_E N_{AB} W_B}{D_B N_{DE} L_E} + \frac{W_B^2}{2 L_B^2}$$

Typical values of $\beta_F$ range from $50$ to $300$ for small-signal BJTs and $20$ to $100$ for high-voltage power BJTs.

### 9.2.8 Collector leakage currents ICBO and ICEO

1. **$I_{CBO}$ (Collector-Base Leakage with Emitter Open, $I_E = 0$):** When the emitter is open-circuited ($I_E = 0$) and the CB junction is reverse-biased, a small reverse saturation/generation current $I_{CBO}$ flows across the CB junction. Thus, in the active mode:

$$I_C = \alpha_F I_E + I_{CBO}$$

2. **$I_{CEO}$ (Collector-Emitter Leakage with Base Open, $I_B = 0$):** Substituting $I_E = I_C + I_B$ into $I_C = \alpha_F I_E + I_{CBO}$ gives:

$$I_C = \frac{\alpha_F}{1 - \alpha_F} I_B + \frac{1}{1 - \alpha_F} I_{CBO} = \beta_F I_B + (\beta_F + 1) I_{CBO}$$

Setting $I_B = 0$ shows that the open-base collector-emitter leakage current is amplified by $\beta_F + 1$:

$$I_{CEO} = (\beta_F + 1) I_{CBO}$$

> [!warning] Common Pitfall
> Never leave the base of a BJT floating (open-circuited) in high-temperature circuits: any thermal increase in $I_{CBO}$ is multiplied by $\beta_F + 1$, generating significant collector leakage current $I_{CEO}$ and self-heating.

### 9.2.9 Approximations of the terminal currents

In the forward-active mode ($V_{BE} > 4 V_T$, $V_{CB} > 0$) with $W_B \ll L_B$ and negligible leakage:

$$I_C \approx I_S \exp\left(\frac{q V_{BE}}{k_B T}\right), \qquad I_B = \frac{I_C}{\beta_F} \approx \frac{I_S}{\beta_F}\exp\left(\frac{q V_{BE}}{k_B T}\right), \qquad I_E = I_C + I_B = \frac{\beta_F + 1}{\beta_F} I_C$$

where the **BJT transport saturation current** $I_S$ is:

$$I_S = \frac{q A D_B n_{B0}}{W_B} = \frac{q A D_B n_i^2}{W_B N_{AB}} = \frac{q A D_B n_i^2}{Q_B / q}$$

Notice that $I_S$ is **inversely proportional to the total integrated majority-carrier base charge (Gummel number)** $G_B = \int_0^{W_B} N_{AB}(x)\, dx = N_{AB} W_B$—a general result that remains valid even when base doping $N_{AB}(x)$ is non-uniform!

## 9.3 Generalized Biasing and the Coupled-Diode Model

### 9.3.1 Coupled-diode (Ebers-Moll) model

Because the diffusion equation is linear in excess carrier concentrations $\Delta n_B(0)$ and $\Delta n_B(W_B)$, superposition holds across **all four operating modes** (active, saturation, cut-off, and inverse-active). In 1954, J. J. Ebers and J. L. Moll expressed the terminal currents for arbitrary junction voltages $V_{BE}$ and $V_{BC}$ as a linear superposition of two coupled ideal diodes:

$$I_E = I_{ES}\left(e^{q V_{BE}/k_B T} - 1\right) - \alpha_R I_{CS}\left(e^{q V_{BC}/k_B T} - 1\right)$$

$$I_C = \alpha_F I_{ES}\left(e^{q V_{BE}/k_B T} - 1\right) - I_{CS}\left(e^{q V_{BC}/k_B T} - 1\right)$$

$$I_B = I_E - I_C = (1 - \alpha_F) I_{ES}\left(e^{q V_{BE}/k_B T} - 1\right) + (1 - \alpha_R) I_{CS}\left(e^{q V_{BC}/k_B T} - 1\right)$$

where $I_{ES}$ and $I_{CS}$ are the emitter-base and collector-base diode saturation currents (with the other junction shorted), $\alpha_F$ is the forward common-base gain, and $\alpha_R$ is the **reverse (inverse) common-base gain** ($\alpha_R \approx 0.1\text{–}0.5$, $\beta_R = \frac{\alpha_R}{1 - \alpha_R} \approx 0.1\text{–}1$ because the collector is larger and more lightly doped than the emitter).

### 9.3.2 Transport form of the model

Defining $I_F = I_S (e^{q V_{BE}/k_B T} - 1)$ and $I_R = I_S (e^{q V_{BC}/k_B T} - 1)$ using the single common transport saturation current $I_S = \alpha_F I_{ES} = \alpha_R I_{CS}$ yields the **transport Ebers-Moll equations** used in SPICE:

$$I_C = (I_F - I_R) - \frac{I_R}{\beta_R}, \qquad I_E = (I_F - I_R) + \frac{I_F}{\beta_F}, \qquad I_B = \frac{I_F}{\beta_F} + \frac{I_R}{\beta_R}$$

**Saturation Voltage ($V_{CE,\text{sat}}$) Derivation:**
In saturation ($V_{BE} > 0, V_{BC} > 0$), solving the transport equations for $V_{BE}$ and $V_{BC}$ at forced circuit currents $I_C$ and $I_B$ gives the **collector-emitter saturation voltage** $V_{CE,\text{sat}} = V_{BE} - V_{BC}$:

$$V_{CE,\text{sat}} = \frac{k_B T}{q}\ln\left[\frac{\dfrac{1}{\alpha_R} + \dfrac{I_C}{I_B}\dfrac{1}{\beta_R}}{1 - \dfrac{I_C}{I_B}\dfrac{1}{\beta_F}}\right]$$

For typical silicon BJTs driven into hard saturation ($I_C / I_B = 10$, $\beta_F = 100$, $\beta_R = 0.5$), $V_{CE,\text{sat}} \approx 0.1\text{–}0.2\text{ V}$.

### 9.3.3 Reciprocity of coefficients

From the exact hyperbolic diffusion coefficients in Section 9.2.3, both $\alpha_F I_{ES}$ and $\alpha_R I_{CS}$ equal $\frac{q A D_B n_{B0}}{L_B \sinh(W_B / L_B)}$, establishing the fundamental **Ebers-Moll reciprocity relation**:

$$\alpha_F I_{ES} = \alpha_R I_{CS} = I_S$$

Thus, a 1D BJT is characterized by only **three independent DC parameters** ($I_S, \beta_F, \beta_R$) rather than four.

### 9.3.4 Charge-control model

Integrating the continuity equation across the base region relates instantaneous terminal currents directly to the **total excess minority carrier charge stored in the base** $Q_B(t) = q A \int_0^{W_B} \Delta n_B(x, t)\, dx$:

* In the **forward-active mode**, the triangular excess electron distribution $\Delta n_B(x) = \Delta n_B(0)(1 - x/W_B)$ stores total charge $Q_F = \frac{1}{2} q A W_B \Delta n_B(0)$, while collector current is $I_C = \frac{q A D_B \Delta n_B(0)}{W_B}$. Their ratio defines the **forward base transit time** $\tau_F$:

$$\tau_F = \frac{Q_F}{I_C} = \frac{W_B^2}{2 D_B}$$

* Recombination in the base occurs at rate $Q_F / \tau_{BF}$, where $\tau_{BF} = \beta_F \tau_F$ is the effective base minority-carrier lifetime. Adding displacement currents of the junction depletion capacitances $C_{je}$ and $C_{jc}$ yields the **large-signal charge-control equations**:

$$i_C(t) = \frac{Q_F(t)}{\tau_F} - \frac{dQ_{jc}}{dt}, \qquad i_B(t) = \frac{Q_F(t)}{\tau_{BF}} + \frac{dQ_F(t)}{dt} + \frac{dQ_{je}}{dt} + \frac{dQ_{jc}}{dt}$$

![Figure 9.3](./assets/Figure-9.3.png)
> *Figure 9.3: (a) Ebers-Moll coupled-diode equivalent circuit of an $n\text{-}p\text{-}n$ BJT, and (b) triangular base minority-charge components $Q_F$ and $Q_R$ in the charge-control model during saturation.*

### 9.3.5 Gummel-Poon model

The **Gummel-Poon model** extends Ebers-Moll into a comprehensive physics-based SPICE compact model by linking collector current directly to the total **majority-carrier base charge** $Q_B = Q_{B0} + Q_{je} + Q_{jc} + Q_{\text{diff}}$. Because $I_C \propto 1/Q_B$, the Gummel-Poon model automatically captures **Early base-width modulation** ($Q_{jc}$ varies with $V_{CB}$), **high-level injection $\beta$ roll-off** ($Q_{\text{diff}}$ increases $Q_B$ at high $I_C$), **low-current $\beta$ fall-off** (due to EB depletion-region recombination), and **transit-time $\tau_F$ variation**.

## 9.4 Switching Behavior

When a BJT operates as a digital switch driven between **cut-off** (OFF) and **saturation** (ON) by a base input pulse, finite transit and charge-storage delays limit maximum switching speed.

### 9.4.1 Cut-off, saturation, and active-region charge

* **Cut-Off State:** Both EB and CB junctions are reverse-biased ($V_{BE} < 0, V_{BC} < 0$); $Q_B \approx 0$, while depletion layers hold reverse-bias charges $Q_{je}$ and $Q_{jc}$.
* **Edge of Saturation ($I_B = I_{C,\text{sat}} / \beta_F$):** Base stored charge reaches $Q_{B,\text{EOS}} = \tau_F I_{C,\text{sat}}$.
* **Overdriven Saturation ($I_{B1} > I_{C,\text{sat}} / \beta_F$):** Because collector current is clamped by the external load at $I_{C,\text{sat}} \approx (V_{CC} - V_{CE,\text{sat}})/R_C$, the excess base drive $I_{B,\text{excess}} = I_{B1} - I_{C,\text{sat}}/\beta_F$ forward-biases the CB junction ($V_{BC} > 0$), injecting **excess saturation base charge** $Q_S = \tau_S I_{B,\text{excess}}$ (where $\tau_S$ is the saturation storage time constant).

### 9.4.2 Switching times: delay, rise, storage, fall

1. **Turn-On Time ($t_{\text{on}} = t_d + t_r$):**
   * **Delay Time ($t_d$):** Time required after applying forward base drive $I_{B1}$ to discharge the reverse-biased emitter-base and collector-base depletion capacitances ($C_{je}, C_{jc}$) from $V_{BE,\text{off}}$ up to the forward threshold ($V_{BE} \approx 0.7\text{ V}$) where collector current reaches $10\%$ of $I_{C,\text{sat}}$.
   * **Rise Time ($t_r$):** Time required for collector current to climb from $10\%$ to $90\%$ of $I_{C,\text{sat}}$ as active base charge $Q_F$ builds up.
2. **Turn-Off Time ($t_{\text{off}} = t_s + t_f$):**
   * **Storage Time ($t_s$):** When the base input switches to a reverse turn-off current $-I_{B2}$, collector current remains clamped at $I_{C,\text{sat}}$ until the **excess saturation charge $Q_S$** is completely removed from the base and collector ($V_{BC}$ returns to $0\text{ V}$). Solving $\frac{dQ_S}{dt} + \frac{Q_S}{\tau_S} = I_{B1} - \frac{I_{C,\text{sat}}}{\beta_F} - I_{B2}$ gives:

   $$t_s = \tau_S \ln\left(\frac{I_{B1} + I_{B2}}{\dfrac{I_{C,\text{sat}}}{\beta_F} + I_{B2}}\right)$$

   * **Fall Time ($t_f$):** Once $Q_S$ is depleted, the transistor re-enters the active region and $i_C(t)$ decays from $90\%$ down to $10\%$ of $I_{C,\text{sat}}$ as $Q_F$ is swept out and $C_{jc}$ charges back to $V_{CC}$.

![Figure 9.4](./assets/Figure-9.4.png)
> *Figure 9.4: BJT switching waveforms showing base input drive $i_B(t)$, collector current response $i_C(t)$, and the four switching intervals: delay time ($t_d$), rise time ($t_r$), saturation storage time ($t_s$), and fall time ($t_f$).*

### 9.4.3 Specifications for switching transistors

Switching BJTs are specified by $t_d, t_r, t_s, t_f$ at standardized test currents ($I_C / I_{B1} = 10$, $I_{B2} = I_{B1}$), low junction capacitances ($C_{ibo}, C_{obo}$), and gold/platinum lifetime-control doping to minimize $\tau_S$.

### 9.4.4 Schottky-clamped transistor

To eliminate the long storage time $t_s$ without sacrificing digital noise margins, a **Schottky barrier diode** (forward turn-on $V_{F,\text{SBD}} \approx 0.35\text{ V}$) is integrated directly in parallel across the base-collector junction (**Schottky-clamped BJT**, the foundation of **74LS/74S Schottky TTL** logic):
* Whenever the BJT approaches saturation ($V_{BC} \to +0.35\text{ V}$), the Schottky diode turns on first and shunts all excess base current directly into the collector.
* This clamps $V_{BC} \le 0.35\text{ V}$ (preventing the silicon CB $p\text{-}n$ junction at $\sim 0.65\text{ V}$ from forward-biasing), and because a Schottky diode stores **zero minority charge**, **storage time is virtually eliminated ($t_s \approx 0$)**.

## 9.5 Other Important Effects

### 9.5.1 Drift in the base region

In practical planar diffused/implanted BJTs, base acceptor doping $N_{AB}(x)$ decreases exponentially from the emitter side ($x = 0$) toward the collector side ($x = W_B$). From Section 3.6.4, this graded doping establishes a permanent **built-in aiding electric field** $\mathcal{E}_{\text{bi}} = \frac{k_B T}{q}\frac{1}{N_{AB}(x)}\frac{dN_{AB}(x)}{dx} < 0$ (pointing from collector to emitter) that accelerates minority electrons across the base by drift in addition to diffusion, cutting base transit time $\tau_F$ by a factor of $2\text{–}3$.

### 9.5.2 Base narrowing (Early effect)

Increasing the collector-base reverse bias $V_{CB}$ widens the CB space-charge layer, encroaching further into the lightly doped base and **reducing the effective neutral base width $W_B(V_{CB})$** (**base-width modulation** or the **Early effect**, discovered by James M. Early in 1952):

1. Because $I_C \propto 1 / W_B(V_{CB})$ and $\beta_F \propto 1 / W_B(V_{CB})$, increasing $V_{CE}$ (and hence $V_{CB}$) causes $I_C$ to slope upward linearly in the active region instead of remaining perfectly flat.
2. Extrapolating the active-region $I_C\text{–}V_{CE}$ curves backward to the negative voltage axis intersects at a common **Early voltage** $-V_A$ (typically $50\text{–}200\text{ V}$):

$$I_C(V_{BE}, V_{CE}) = I_S \exp\left(\frac{q V_{BE}}{k_B T}\right)\left(1 + \frac{V_{CE}}{V_A}\right)$$

3. This gives the BJT a finite **small-signal output resistance** $r_o$:

$$r_o = \left(\left.\frac{\partial I_C}{\partial V_{CE}}\right|_Q\right)^{-1} = \frac{V_A + V_{CE}}{I_C} \approx \frac{V_A}{I_C}$$

![Figure 9.5](./assets/Figure-9.5.png)
> *Figure 9.5: The Early effect (base-width modulation): (a) narrowing of neutral base width $W_B$ as $V_{CB}$ increases, and (b) resulting upward slope in common-emitter $I_C\text{–}V_{CE}$ output characteristics extrapolating back to the Early voltage $-V_A$.*

### 9.5.3 Avalanche breakdown and punch-through

Two physical mechanisms limit the maximum collector-emitter voltage a BJT can sustain:

1. **Avalanche Breakdown ($BV_{CBO}$ and $BV_{CEO}$):**
   * With the emitter open ($I_E = 0$), the CB junction breaks down via impact ionization at $BV_{CBO}$ (set by the lightly doped $n^-$ collector doping $N_{DC}$).
   * With the **base open** ($I_B = 0$), any primary avalanche-generated holes swept into the base cannot exit the open base terminal; instead, they forward-bias the EB junction, injecting $\beta_F$ additional electrons from the emitter that undergo further impact ionization. Breakdown occurs when $\alpha_F M = 1$ (instead of $M \to \infty$), yielding a significantly lower **open-base collector-emitter breakdown voltage** $BV_{CEO}$:

   $$BV_{CEO} = \frac{BV_{CBO}}{(\beta_F)^{1/m}} \qquad (m \approx 3\text{–}6)$$

2. **Punch-Through:** If the base is too thin or too lightly doped, increasing $V_{CB}$ expands the CB depletion layer all the way across the neutral base until it touches the EB depletion layer ($W_B \to 0$). Once the two space-charge regions merge, the EB barrier collapses directly under collector voltage control, causing an abrupt, uncontrolled surge in collector current.

### 9.5.4 Injection level and Webster effect

At **low collector currents**, recombination through traps in the EB space-charge layer consumes extra base current ($\propto e^{q V_{BE}/2 k_B T}$), causing $\beta_F$ to drop at very low $I_C$. At **high collector currents**, injected minority electron concentration $\Delta n_B(0)$ becomes comparable to background base doping $N_{AB}$ (**high-level injection**). Quasi-neutrality forces majority hole concentration in the base to increase ($p_B = N_{AB} + \Delta n_B$), which increases back-injection of holes into the emitter and causes $I_C$ to scale as $\exp(q V_{BE} / 2 k_B T)$ while $I_B$ continues scaling as $\exp(q V_{BE} / k_B T)$. Consequently, **$\beta_F$ rolls off sharply at high currents ($\beta_F \propto 1/I_C$)**—known as the **Webster effect**.

### 9.5.5 Emitter crowding and base resistance

Because base current $I_B$ must flow laterally through the thin, resistive $p$-base layer from the external base contact toward the center of the emitter stripe, it creates a lateral ohmic voltage drop $I_B r_b$ along the base. Consequently, the forward bias $V_{BE}(y)$ is highest right at the **outer edges of the emitter** nearest the base contact and drops toward the emitter center. At high currents, virtually all emitter injection crowds into the narrow emitter perimeter (**emitter current crowding**), accelerating high-level injection, localized heating, and effective intrinsic base resistance $r_b$.

### 9.5.6 Kirk effect

At very high collector current densities ($J_C > q N_{DC} v_{\text{sat}}$), the concentration of mobile electrons transiting the lightly doped $n^-$ collector depletion region ($n = J_C / (q v_{\text{sat}})$) exceeds the fixed positive donor doping $N_{DC}$. This mobile negative charge neutralizes the positive donor space charge, pushing the high-field region outward to the $n^- / n^+$ subcollector boundary and effectively **pushing the neutral base width $W_B$ into the collector** (**base push-out** or the **Kirk effect**). Base push-out sharply increases base transit time $\tau_F$, causing both **$\beta_F$ and cutoff frequency $f_T$ to plummet** at high current density.

### 9.5.7 Band-gap narrowing in the emitter

Because the emitter is degenerately doped ($N_{DE} \sim 10^{20}\text{ cm}^{-3}$), heavy-doping band-gap narrowing $\Delta E_{gE}$ (Section 3.3.7) increases the effective intrinsic carrier concentration in the emitter ($n_{ieE}^2 = n_i^2 e^{\Delta E_{gE}/k_B T}$), boosting undesired hole back-injection $I_{pE}$ by $\exp(\Delta E_{gE}/k_B T)$ and capping maximum achievable $\beta_F$ in homojunction BJTs.

### 9.5.8 Thermal effects and secondary breakdown

Unlike MOSFETs (whose mobility decreases with temperature, providing self-ballasting), a BJT's collector current at fixed $V_{BE}$ **increases exponentially with temperature** ($\frac{dV_{BE}}{dT} \approx -2\text{ mV/K}$). If one localized filament of a large power BJT becomes slightly hotter than surrounding areas, it draws a larger share of total collector current, heating further in a positive feedback loop (**thermal runaway**) until localized silicon melting shorts the collector to the emitter (**secondary breakdown**). Power BJTs prevent thermal runaway by splitting the emitter into many small fingers with integrated **emitter ballasting resistors**.

## 9.6 Frequency Limitations of Transistors

### 9.6.1 Capacitance and charging times

At high frequencies, BJT small-signal current gain rolls off due to four sequential time constants summing to the total **emitter-to-collector signal delay** $\tau_{ec}$:

$$\tau_{ec} = \tau_e + \tau_F + \tau_d + \tau_c$$

1. **Emitter Depletion-Layer Charging Time ($\tau_e$):** $\tau_e = r_e (C_{je} + C_{jc}) = \frac{k_B T}{q I_C}(C_{je} + C_{jc})$, which decreases inversely with bias current $I_C$.
2. **Base Transit Time ($\tau_F$):** Time required for minority carriers to diffuse/drift across the neutral base ($\tau_F = \frac{W_B^2}{2 D_B}$ for uniform base; $\frac{W_B^2}{\eta_a D_B}$ with $\eta_a \approx 2\text{–}5$ for graded base).
3. **Collector Depletion-Layer Transit Delay ($\tau_d$):** Time required for carriers to cross the CB space-charge layer of width $W_{CB}$ at saturation velocity $v_{\text{sat}}$: $\tau_d = \frac{W_{CB}}{2 v_{\text{sat}}}$ (the factor of $1/2$ arises from the Ramo-Shockley induced-current average).
4. **Collector RC Charging Time ($\tau_c$):** $\tau_c = (R_C + r_c) C_{jc}$, where $r_c$ is collector series resistance.

### 9.6.2 Base transit time and collector delay

In modern submicron RF BJTs with ultra-thin bases ($W_B \sim 20\text{–}50\text{ nm}$), $\tau_F$ is reduced to $\sim 0.3\text{–}1.5\text{ ps}$, making collector transit delay $\tau_d$ and emitter charging time $\tau_e$ comparable contributors to total delay $\tau_{ec}$.

### 9.6.3 Transit-time frequency fT

The **unity-gain cutoff frequency** $f_T$ is the frequency at which the magnitude of the short-circuit common-emitter small-signal current gain $|h_{fe}(j\omega)| = |\beta(j\omega)|$ drops to **unity ($1$ or $0\text{ dB}$)**:

$$h_{fe}(j\omega) = \frac{\beta_0}{1 + j\omega \beta_0 (C_\pi + C_\mu) / g_m} \qquad \Longrightarrow \qquad f_T = \frac{g_m}{2\pi (C_\pi + C_\mu)} = \frac{1}{2\pi \tau_{ec}}$$

where $g_m = \frac{q I_C}{k_B T}$ is the transconductance, $C_\pi = C_{je} + C_{de}$ ($C_{de} = g_m \tau_F$), and $C_\mu = C_{jc}$. Plotting $f_T$ versus $I_C$ shows $f_T$ rising linearly at low $I_C$ (as $\tau_e \propto 1/I_C$ shrinks), reaching a peak plateau ($f_{T,\text{peak}} = \frac{1}{2\pi(\tau_F + \tau_d + \tau_c)}$), and falling off at high $I_C$ due to the **Kirk effect**.

### 9.6.4 Maximum oscillation frequency fmax

The **maximum oscillation frequency** $f_{\max}$ is the frequency at which the **unilateral power gain** drops to unity ($0\text{ dB}$)—representing the absolute upper frequency limit for active power amplification or oscillation:

$$f_{\max} = \sqrt{\frac{f_T}{8\pi r_b C_{jc}}}$$

Maximizing $f_{\max}$ requires simultaneously maximizing $f_T$ and minimizing both intrinsic base spreading resistance $r_b$ and base-collector capacitance $C_{jc}$.

### 9.6.5 Small-signal hybrid-pi model (device level)

For small AC signals around a forward-active Q-point, the BJT is represented by the **device-level hybrid-$\pi$ equivalent circuit**:
* **Base spreading resistance ($r_b$):** Ohmic resistance between external base contact $B$ and intrinsic active base node $B'$.
* **Input resistance ($r_\pi$):** $r_\pi = \frac{\beta_0}{g_m} = \frac{\beta_0 V_T}{I_C}$.
* **Base-emitter capacitance ($C_\pi$):** $C_\pi = C_{je} + C_{de} = C_{je} + g_m \tau_F$.
* **Base-collector feedback capacitance ($C_\mu$):** $C_\mu = C_{jc}$ (Miller capacitance).
* **Controlled current source ($g_m v_{b'e}$):** $g_m = \frac{I_C}{V_T}$.
* **Early output resistance ($r_o$):** $r_o = \frac{V_A}{I_C}$.

![Figure 9.6](./assets/Figure-9.6.png)
> *Figure 9.6: (a) Device-level small-signal hybrid-$\pi$ equivalent circuit of a BJT including base spreading resistance $r_b$, $r_\pi$, $C_\pi$, $C_\mu$, $g_m v_{b'e}$, and $r_o$, and (b) common-emitter current gain $|h_{fe}(f)|$ roll-off showing $-3\text{ dB}$ bandwidth $f_\beta = f_T / \beta_0$ and unity-gain cutoff frequency $f_T$.*

## 9.7 Heterojunction Bipolar Transistors

### 9.7.1 HBT operation and band diagram

In a conventional homojunction BJT, achieving high $\beta_F$ forces $N_{DE} \gg N_{AB}$, which creates two severe performance bottlenecks: high base resistance $r_b$ (from light base doping) and emitter band-gap narrowing (from ultra-heavy emitter doping).

A **Heterojunction Bipolar Transistor (HBT)** (conceived by Herbert Kroemer in 1957) solves this fundamental trade-off by constructing the emitter from a **wider-band-gap semiconductor** ($E_{gE} > E_{gB}$, e.g., $N\text{-AlGaAs} / p^+\text{-GaAs}$ or $n\text{-Si} / p^+\text{-SiGe}$):
* In the forward-active energy band diagram, the valence-band offset $\Delta E_v$ presents an **extra energy barrier to holes** attempting to back-inject from the $p^+$-base into the $N$-emitter, while electrons injecting from emitter to base face a much smaller (or graded-away) conduction-band barrier.

### 9.7.2 Emitter injection efficiency improvement

Because back-injected hole current $I_{pE}$ is suppressed by the Boltzmann factor $\exp(-\Delta E_v / k_B T)$ (or $\exp(-\Delta E_g / k_B T)$ for a graded heterojunction), the emitter-to-base current ratio increases exponentially:

$$\frac{I_{nE}}{I_{pE}} \propto \frac{N_{DE}}{N_{AB}} \exp\left(\frac{\Delta E_g}{k_B T}\right)$$

> [!important] Key Fact
> Even a modest band-gap difference of $\Delta E_g = 0.18\text{ eV}$ provides an enhancement factor of $\exp(0.18 / 0.0259) \approx 1000\times$ at $300\text{ K}$! This allows HBT designers to invert the traditional doping hierarchy—doping the **base ultra-heavily** ($N_{AB} \sim 10^{19}\text{–}10^{20}\text{ cm}^{-3}$) to slash base resistance $r_b$ and prevent punch-through, while doping the **emitter lightly** ($N_{DE} \sim 10^{17}\text{–}10^{18}\text{ cm}^{-3}$) to minimize emitter-base depletion capacitance $C_{je}$ and avoid emitter band-gap narrowing.

### 9.7.3 Graded base and SiGe HBT

In a **Silicon-Germanium ($\text{SiGe}$) HBT**, a strained $\text{Si}_{1-x}\text{Ge}_x$ base layer is grown epitaxially on a silicon collector and capped with a silicon emitter. Typically, the germanium mole fraction $x$ is **linearly graded** across the base from $x \approx 0\%$ at the emitter edge to $x \approx 15\text{–}25\%$ at the collector edge:
* Because the band gap of $\text{SiGe}$ shrinks with increasing $\text{Ge}$ content ($\Delta E_g \approx 75\text{ meV}$ per $10\%\ \text{Ge}$), grading $\text{Ge}$ across $W_B$ tilts the conduction band edge downward toward the collector, creating a **strong built-in quasi-electric drift field** ($\mathcal{E}_{\text{drift}} = \frac{1}{q}\frac{\Delta E_g}{W_B} \sim 10\text{–}20\text{ kV/cm}$) that sweeps electrons across the base rapidly, pushing $f_T$ and $f_{\max}$ above $300\text{–}500\text{ GHz}$ while remaining $100\%$ compatible with standard silicon CMOS manufacturing (**BiCMOS**).

![Figure 9.7](./assets/Figure-9.7.png)
> *Figure 9.7: Energy-band diagrams of Heterojunction Bipolar Transistors: (a) abrupt wide-gap emitter $N\text{-AlGaAs} / p^+\text{-GaAs} / n\text{-GaAs}$ HBT showing valence-band hole barrier $\Delta E_v$, and (b) compositionally graded-base $\text{Si / Si}_{1-x}\text{Ge}_x\text{ / Si}$ HBT showing the aiding conduction-band drift slope across the base.*

### 9.7.4 III-V HBTs

Compound semiconductor HBTs—notably **$\text{AlGaAs/GaAs}$**, **$\text{InGaP/GaAs}$**, and **$\text{InP/InGaAs}$** HBTs—combine wide-gap emitters with ultra-high electron mobility and high breakdown fields, dominating cellular smartphone RF power amplifiers ($\text{InGaP/GaAs}$) and millimeter-wave/optical-fiber transceivers ($\text{InP/InGaAs}$, achieving $f_T > 700\text{ GHz}$).

### 9.7.5 Comparison with homojunction BJT

| Parameter / Feature | Homojunction Silicon BJT | $\text{SiGe}$ / III–V HBT | 
| :--- | :--- | :--- | 
| **Doping Hierarchy** | $N_{DE} \gg N_{AB} \gg N_{DC}$ | $N_{AB} \gg N_{DE} > N_{DC}$ (heavily doped base possible) | 
| **Base Sheet Resistance ($r_b$)** | Higher (limited by $\gamma$ requirement) | Very low (heavy base doping without $\beta$ loss) | 
| **EB Depletion Capacitance ($C_{je}$)** | High (due to $n^+$ emitter) | Low (due to lightly doped emitter) | 
| **Early Voltage ($V_A$)** | Moderate ($50\text{–}150\text{ V}$) | Very high ($> 200\text{–}1000\text{ V}$, resists base modulation) | 
| **Peak Cutoff Frequency ($f_T, f_{\max}$)** | $\sim 10\text{–}50\text{ GHz}$ | $300\text{–}700+\text{ GHz}$ | 

## 9.8 BJT Structure and Fabrication

### 9.8.1 Planar epitaxial BJT

Modern integrated-circuit BJTs are fabricated using a **planar epitaxial process** on a $p$-type silicon substrate:
1. A heavily doped $n^+$ **buried layer** is diffused/implanted into the $p$-substrate before growing a lightly doped $n^-$ epitaxial collector layer.
2. Deep $p^+$ **junction isolation** diffusions (or oxide-filled deep trenches) surround each transistor island, forming reverse-biased isolation diodes to the $p$-substrate.
3. Base ($p$), emitter ($n^+$), and collector sinker ($n^+$) regions are selectively implanted and annealed, followed by dielectric passivation and metal contacts.

### 9.8.2 Buried layer and isolation

Because the collector contact sits on the **top surface** of a planar IC wafer rather than the bottom, collector current must flow vertically down through the $n^-$ drift layer and then **laterally** to the collector contact. Without the low-resistance **$n^+$ buried layer** (and vertical $n^+$ **collector sinker**), lateral current flow through the lightly doped $n^-$ epilayer would create huge collector series resistance $r_c$, degrading saturation voltage $V_{CE,\text{sat}}$ and high-frequency $\tau_c$.

### 9.8.3 Lateral and substrate PNP

In standard NPN-optimized bipolar processes, complementary PNP transistors are realized without extra masking steps in two ways:
* **Lateral PNP:** Uses the standard $p$-base diffusion to form two adjacent $p$-regions (emitter and collector) separated laterally inside the $n^-$ epitaxial layer (which serves as the base). Because photolithographic spacing limits the lateral base width ($W_B \sim 1\text{–}3\ \mu\text{m}$), lateral PNPs have lower $\beta_F$ ($10\text{–}50$) and lower $f_T$ ($\sim 10\text{–}50\text{ MHz}$).
* **Substrate (Vertical) PNP:** Uses the $p$-base diffusion as emitter, the $n^-$ epilayer as base, and the underlying $p$-substrate as collector—useful only when the collector can be tied permanently to the most negative circuit supply.

### 9.8.4 Polysilicon emitter and self-aligned structures

Advanced high-speed BJTs deposit an *in-situ* doped $n^+$ **polysilicon emitter** directly over the base window. A thin interfacial oxide ($\sim 0.5\text{–}1\text{ nm}$) and lower hole mobility in polysilicon suppress hole back-injection $I_{pE}$ by $3\text{–}5\times$, boosting $\beta_F$ while allowing ultra-shallow emitter junctions ($< 30\text{ nm}$). **Double-polysilicon self-aligned structures** use sidewall oxide spacers to place the extrinsic $p^+$ polysilicon base contact within nanometers of the emitter edge, drastically cutting $r_b$ and $C_{jc}$.

### 9.8.5 Power BJT structures

Discrete **power BJTs** (capable of tens to hundreds of amperes and up to $1000+\text{ V}$) use a **vertical triple-diffused / epitaxial structure** where the entire backside of the die forms the collector contact, maximizing cross-sectional area, thermal heat-sinking, and breakdown voltage across a thick $n^-$ drift region, paired with an interdigitated comb-like emitter-base layout to prevent emitter current crowding.

![Figure 9.8](./assets/Figure-9.8.png)
> *Figure 9.8: Cross-sectional device structures of (a) an integrated planar epitaxial $n\text{-}p\text{-}n$ BJT with $n^+$ buried layer, $n^+$ collector sinker, and $p^+$ isolation, and (b) a complementary lateral $p\text{-}n\text{-}p$ transistor.*

---

[[INDEX|← Syllabus]] | [[08-Special-Semiconductor-Diodes|← Previous]] | [[10-The-MOS-Capacitor|Next →]]