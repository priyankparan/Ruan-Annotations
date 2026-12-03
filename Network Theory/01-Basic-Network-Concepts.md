---
subject: "Network Theory"
topic: 1
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Network-Theorems-DC-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 1. Basic Network Concepts

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Basic Network Concepts))
    Electrical Quantities and Topology
      Charge Current Voltage Power Energy
      Passive Sign Convention
      SI Units and Prefixes
      Node Branch Loop Mesh
      Lumped vs Distributed Parameters
    Classification of Elements
      Active vs Passive
      Linear vs Nonlinear
      Unilateral vs Bilateral
      Time-Variant vs Time-Invariant
    Passive Elements RLC
      Resistor and Ohms Law
      Inductor V-I and Flux
      Capacitor V-I and Charge
      Stored Energy in L and C
      Series and Parallel Combinations
      Conductance Susceptance Elastance
    Sources and Transformations
      Independent V and I Sources
      Dependent VCVS VCCS CCVS CCCS
      Source Transformation and Shifting
    Kirchhoffs Laws and Reduction
      KCL and KVL
      Voltage and Current Division
      Star-Delta Wye-Delta Conversion
      Balanced Bridge Condition
    Systematic Analysis and Duality
      Mesh and Supermesh Analysis
      Nodal and Supernode Analysis
      Matrix Inspection Form
      Planar Network Duality
    Basic Signals and Waveforms
      Periodic Average RMS Form Peak Factors
      Unit Step Ramp Impulse Singularity Functions
      Time Shifting Scaling and Pulse Synthesis
```

---

## 1.1 Introduction to Electrical Networks

Electric circuit theory models electromagnetic energy transfer and signal processing using interconnected idealized elements. Rather than solving Maxwell's field equations everywhere in three-dimensional space, circuit analysis aggregates distributed electromagnetic interactions into terminal voltages and currents.

### 1.1.1 Electric charge, current, voltage, and power

1. **Electric Charge ($q$):** The fundamental conserved property of matter responsible for electromagnetic interaction, measured in **coulombs ($\text{C}$)**. The elementary charge of a proton is $+e = 1.602 \times 10^{-19}\text{ C}$ and of an electron is $-e = -1.602 \times 10^{-19}\text{ C}$.
2. **Electric Current ($i(t)$):** The time rate of net flow of electric charge across a reference cross-sectional surface, measured in **amperes ($\text{A} = \text{C/s}$)**:
   $$i(t) = \frac{dq(t)}{dt} \qquad \Longleftrightarrow \qquad q(t) = \int_{-\infty}^{t} i(\tau)\, d\tau$$
   By universal convention, positive current direction represents the net flow direction of **positive charge** (opposite to the physical drift velocity of negatively charged conduction electrons).
3. **Voltage / Potential Difference ($v(t)$):** The work (energy) required per unit positive charge to move a test charge from reference point $b$ to point $a$, measured in **volts ($\text{V} = \text{J/C}$)**:
   $$v_{ab}(t) = \frac{dw}{dq}$$
   Voltage is strictly a two-point quantity ($v_{ab} = v_a - v_b = -v_{ba}$); specifying a single node voltage $v_a$ always implies measurement relative to a chosen ground/reference node ($v_{\text{ref}} = 0\text{ V}$).
4. **Instantaneous Power ($p(t)$):** The time rate of absorbing or delivering energy, measured in **watts ($\text{W} = \text{J/s}$)**:
   $$p(t) = \frac{dw}{dt} = \left(\frac{dw}{dq}\right)\left(\frac{dq}{dt}\right) = v(t)\, i(t)$$


![Figure 1.17](./assets/Figure-1.17.png)
> *Figure 1.17: Beginner intuition: conventional current versus electron flow, voltage as potential difference ($V_{AB} = V_A - V_B$), and reference ground node ($0\\text{ V}$).*

### 1.1.2 Energy and sign conventions

To assign unambiguous signs to power $p(t) = v(t)i(t)$ across any two-terminal element, circuit theory enforces the **Passive Sign Convention (PSC)**:

* **Rule:** Current reference arrow $i(t)$ enters the **positive (`+`) voltage reference terminal** and exits the **negative (`-`) voltage reference terminal**.
* **Interpretation:**
  * If $p(t) = v(t)i(t) > 0$, the element is **absorbing (consuming)** power from the rest of the circuit (e.g., a resistor dissipating heat, or a battery being charged).
  * If $p(t) = v(t)i(t) < 0$, the element is **delivering (supplying)** power to the rest of the circuit (e.g., an active battery or generator).
* **Energy ($w$):** Total energy absorbed or delivered over interval $[t_1, t_2]$, measured in **joules ($\text{J}$)**:
  $$w = \int_{t_1}^{t_2} p(t)\, dt = \int_{t_1}^{t_2} v(t)\, i(t)\, dt$$
  By the **Law of Conservation of Energy (Tellegen's power balance)**, the algebraic sum of instantaneous powers across all $b$ branches in any isolated electrical network is identically zero at every instant $t$:
  $$\sum_{k=1}^{b} p_k(t) = \sum_{k=1}^{b} v_k(t)\, i_k(t) = 0$$

![Figure 1.1](./assets/Figure-1.1.png)
> *Figure 1.1: Passive sign convention across a two-terminal network element showing (a) power absorption ($p = vi > 0$ when current enters the $+$ terminal) and (b) power delivery ($p = vi < 0$), alongside basic network topology definitions (node, branch, loop, and mesh).*

### 1.1.3 Units and SI prefixes

| Quantity | Symbol | SI Unit | Unit Symbol | Equivalent Base Units |
| :--- | :--- | :--- | :--- | :--- |
| **Charge** | $q, Q$ | Coulomb | $\text{C}$ | $\text{A}\cdot\text{s}$ |
| **Current** | $i, I$ | Ampere | $\text{A}$ | $\text{C/s}$ |
| **Voltage** | $v, V$ | Volt | $\text{V}$ | $\text{J/C} = \text{W/A}$ |
| **Resistance / Impedance** | $R, Z$ | Ohm | $\Omega$ | $\text{V/A}$ |
| **Conductance / Admittance** | $G, Y$ | Siemens | $\text{S}$ | $\text{A/V} = \Omega^{-1}$ |
| **Inductance** | $L$ | Henry | $\text{H}$ | $\text{Wb/A} = \text{V}\cdot\text{s/A}$ |
| **Capacitance** | $C$ | Farad | $\text{F}$ | $\text{C/V} = \text{A}\cdot\text{s/V}$ |
| **Power / Energy** | $p, P$ / $w, W$ | Watt / Joule | $\text{W}$ / $\text{J}$ | $\text{J/s}$ / $\text{N}\cdot\text{m}$ |

**Standard Engineering Prefixes:** femto ($\text{f}, 10^{-15}$), pico ($\text{p}, 10^{-12}$), nano ($\text{n}, 10^{-9}$), micro ($\mu, 10^{-6}$), milli ($\text{m}, 10^{-3}$), kilo ($\text{k}, 10^{3}$), mega ($\text{M}, 10^{6}$), giga ($\text{G}, 10^{9}$), tera ($\text{T}, 10^{12}$).

### 1.1.4 Circuit, network, node, branch, loop, and mesh

* **Network vs. Circuit:** An **electrical network** is any interconnection of electrical components; an **electric circuit** is a network containing at least one closed conducting path allowing continuous current flow.
* **Branch:** A single two-terminal element (resistor, capacitor, inductor, or source) connected between two nodes.
* **Node:** A point of connection where two or more branches meet. A **principal (essential) node** joins **three or more** branches.
* **Loop:** Any closed path in a network formed by starting at a node, passing through a sequence of branches without visiting any intermediate node more than once, and returning to the starting node.
* **Mesh:** A specialized loop in a **planar network** that **does not enclose any other loop or branch** inside its interior (analogous to a window pane).

### 1.1.5 Lumped and distributed parameters

* **Lumped-Parameter Assumption:** Valid when the largest physical dimension $d$ of a circuit is much smaller than the electromagnetic wavelength $\lambda = c/f$ of the highest operating frequency ($d \ll \lambda$, typically $d < \lambda/10$). Under this condition, signal propagation delay across wires is negligible, magnetic flux is confined inside discrete inductors, electric field energy is confined inside discrete capacitors, and resistive dissipation is concentrated in discrete resistors.
* **Distributed-Parameter Regime:** When $d \gtrsim \lambda/10$ (such as microwave transmission lines, high-speed PCB traces, and power grids), resistance, inductance, conductance, and capacitance are distributed continuously per unit length ($R', L', G', C'$), requiring partial differential wave equations (Telegrapher's equations).

---

## 1.2 Network Elements

### 1.2.1 Active and passive elements

* **Passive Elements:** Cannot deliver net positive energy over an infinite time interval; for any relaxed passive element ($w(-\infty) = 0$), total absorbed energy remains non-negative at all times:
  $$w(t) = \int_{-\infty}^{t} v(\tau)\, i(\tau)\, d\tau \ge 0 \qquad \forall\, t$$
  Examples: positive resistors ($R \ge 0$), inductors ($L \ge 0$), capacitors ($C \ge 0$), and ideal transformers.
* **Active Elements:** Capable of supplying net continuous average power ($w(t) < 0$ for some $t$) to an external load by converting non-electrical energy or external DC bias power into signal power. Examples: independent voltage/current sources, dependent sources, transistors (BJTs, FETs), operational amplifiers, and tunnel diodes (over their negative-resistance region).

### 1.2.2 Linear and nonlinear elements

An element is **linear** if its terminal excitation-response relation satisfies both **homogeneity (scaling)** ($f(\alpha x) = \alpha f(x)$) and **additivity** ($f(x_1 + x_2) = f(x_1) + f(x_2)$)—combined as the **superposition property**:

$$f(\alpha x_1 + \beta x_2) = \alpha f(x_1) + \beta f(x_2)$$

* **Linear Elements:** Constant resistance $v = Ri$, constant inductance $v = L\frac{di}{dt}$, constant capacitance $i = C\frac{dv}{dt}$, and linearly controlled dependent sources.
* **Nonlinear Elements:** Violate superposition—e.g., $p\text{-}n$ junction diodes ($i = I_0(e^{v/V_T} - 1)$), varistor resistors ($v = k i^3$), saturating ferromagnetic inductors ($\Phi(i)$ nonlinear), and voltage-dependent MOS capacitors.

### 1.2.3 Unilateral and bilateral elements

* **Bilateral (Bidirectional) Element:** Exhibits the exact same voltage-current relationship when current direction or terminal polarity is reversed ($v(-i) = -v(i)$). Examples: linear $R, L, C$ elements and transmission lines.
* **Unilateral (Unidirectional) Element:** Exhibits different terminal behavior when current or voltage polarity is reversed. Examples: semiconductor diodes, BJTs, MOSFETs, and SCRs.


![Figure 1.14](./assets/Figure-1.14.png)
> *Figure 1.14: Classification $v$-$i$ characteristic curves comparing linear vs. nonlinear elements and bilateral vs. unilateral elements.*

### 1.2.4 Lumped and distributed elements

* **Lumped Elements:** Two-terminal or multi-terminal components idealized as occupying a single mathematical point in space with zero propagation delay between terminals.
* **Distributed Elements:** Components whose physical length spans a significant fraction of a wavelength so current and voltage vary continuously along their spatial coordinates (e.g., coaxial cables, microstrip waveguides).


![Figure 1.16](./assets/Figure-1.16.png)
> *Figure 1.16: Lumped $R, L, C$ element model versus a distributed transmission-line model divided into differential $\\Delta x$ sections with per-unit-length $R', L', G', C'$.*

### 1.2.5 Time-variant and time-invariant elements

* **Time-Invariant Element:** Parameter values ($R, L, C$) remain constant with respect to time $t$, so shifting the input waveform by $t_0$ simply shifts the output waveform by $t_0$ ($x(t - t_0) \mapsto y(t - t_0)$).
* **Time-Variant Element:** Parameter value varies explicitly with time—such as a motor-driven variable capacitor $C(t)$, a carbon microphone $R(t)$, or a periodically switched modulator.

---

## 1.3 Passive Elements

### 1.3.1 Resistor and Ohm's law

A **resistor** models electrical energy dissipation (converting electrical energy irreversibly into heat). **Ohm's Law** states that the voltage across an ideal linear time-invariant resistor is directly proportional to the current flowing through it (under the passive sign convention):

$$v(t) = R\, i(t) \qquad \Longleftrightarrow \qquad i(t) = G\, v(t), \qquad G = \frac{1}{R}$$

For a uniform cylindrical conductor of length $\ell$, cross-sectional area $A$, resistivity $\rho$ ($\Omega\cdot\text{m}$), and conductivity $\sigma = 1/\rho$ ($\text{S/m}$):

$$R = \frac{\rho \ell}{A} = \frac{\ell}{\sigma A}$$

* **Instantaneous Power Dissipated:** Always non-negative for $R > 0$:
  $$p(t) = v(t)\, i(t) = i^2(t) R = \frac{v^2(t)}{R} \ge 0$$
* **Extreme Limits:**
  * **Short Circuit ($R = 0$):** $v(t) = 0$ for any finite current $i(t)$.
  * **Open Circuit ($R = \infty,\ G = 0$):** $i(t) = 0$ for any finite voltage $v(t)$.

### 1.3.2 Inductor and its V-I relation

An **inductor** stores energy in a **magnetic field** generated by electric current. By Faraday's law of electromagnetic induction, the voltage across a linear inductor of inductance $L$ ($\text{H}$) is proportional to the time rate of change of magnetic flux linkage $\lambda = N\Phi = L i(t)$:

$$v(t) = \frac{d\lambda(t)}{dt} = L\frac{di(t)}{dt}$$

Integrating from $t_0$ to $t$ yields the **current-voltage integral relation**:

$$i(t) = i(t_0) + \frac{1}{L}\int_{t_0}^{t} v(\tau)\, d\tau$$

* **Key Physical Properties of an Ideal Inductor:**
  1. **DC Behavior:** Under constant DC current ($\frac{di}{dt} = 0$), $v(t) = 0$ — an ideal inductor acts as a **short circuit to steady-state DC**.
  2. **Continuity of Inductor Current:** Because $v(t) = L\frac{di}{dt}$, an instantaneous jump in inductor current ($\frac{di}{dt} \to \infty$) would require an infinite terminal voltage. Therefore, **inductor current $i_L(t)$ cannot change instantaneously** in the absence of an infinite voltage impulse: $i_L(0^+) = i_L(0^-)$.

### 1.3.3 Capacitor and its V-I relation

A **capacitor** stores energy in an **electric field** between two conductors separated by a dielectric. Charge stored on the plates is proportional to applied voltage ($q(t) = C v(t)$), so differentiating with respect to time yields the current-voltage relation for a linear capacitor of capacitance $C$ ($\text{F}$):

$$i(t) = \frac{dq(t)}{dt} = C\frac{dv(t)}{dt}$$

Integrating from $t_0$ to $t$ yields the **voltage-current integral relation**:

$$v(t) = v(t_0) + \frac{1}{C}\int_{t_0}^{t} i(\tau)\, d\tau$$

* **Key Physical Properties of an Ideal Capacitor:**
  1. **DC Behavior:** Under constant DC voltage ($\frac{dv}{dt} = 0$), $i(t) = 0$ — an ideal capacitor acts as an **open circuit to steady-state DC**.
  2. **Continuity of Capacitor Voltage:** Because $i(t) = C\frac{dv}{dt}$, an instantaneous jump in capacitor voltage ($\frac{dv}{dt} \to \infty$) would require an infinite current impulse. Therefore, **capacitor voltage $v_C(t)$ cannot change instantaneously** in the absence of an infinite current impulse: $v_C(0^+) = v_C(0^-)$.

![Figure 1.2](./assets/Figure-1.2.png)
> *Figure 1.2: Terminal symbols, passive-sign-convention $v\text{-}i$ constitutive relations, and linear $v\text{-}i$, $\lambda\text{-}i$, and $q\text{-}v$ characteristic curves for (a) resistor $R$, (b) inductor $L$, and (c) capacitor $C$.*

### 1.3.4 Energy stored in inductors and capacitors

* **Magnetic Energy Stored in an Inductor ($w_L$):** Integrating instantaneous power $p_L(t) = v(t)i(t) = L i(t)\frac{di}{dt}$ from an unenergized state ($i(-\infty) = 0$) to current $i(t)$:
  $$w_L(t) = \int_{-\infty}^{t} L i(\tau)\frac{di(\tau)}{d\tau}\, d\tau = \int_{0}^{i(t)} L i'\, di' = \frac{1}{2} L i^2(t) \ge 0$$
* **Electric Energy Stored in a Capacitor ($w_C$):** Integrating instantaneous power $p_C(t) = v(t)i(t) = C v(t)\frac{dv}{dt}$ from $v(-\infty) = 0$ to voltage $v(t)$:
  $$w_C(t) = \int_{-\infty}^{t} C v(\tau)\frac{dv(\tau)}{d\tau}\, d\tau = \int_{0}^{v(t)} C v'\, dv' = \frac{1}{2} C v^2(t) = \frac{q^2(t)}{2C} \ge 0$$

> [!important] Key Fact
> Ideal inductors and capacitors are **lossless energy-storage elements**: they absorb energy during one portion of a cycle and return $100\%$ of that stored energy back to the circuit without dissipating heat.

### 1.3.5 Series and parallel combinations of R, L, C

| Passive Element | Series Combination ($n$ elements) | Parallel Combination ($n$ elements) |
| :--- | :--- | :--- |
| **Resistors ($R$)** | $R_{\text{eq}} = \sum_{k=1}^{n} R_k$ | $\dfrac{1}{R_{\text{eq}}} = \sum_{k=1}^{n} \dfrac{1}{R_k} \iff G_{\text{eq}} = \sum_{k=1}^{n} G_k$ |
| **Inductors ($L$, uncoupled)** | $L_{\text{eq}} = \sum_{k=1}^{n} L_k$ | $\dfrac{1}{L_{\text{eq}}} = \sum_{k=1}^{n} \dfrac{1}{L_k} \iff \Gamma_{\text{eq}} = \sum_{k=1}^{n} \Gamma_k$ |
| **Capacitors ($C$)** | $\dfrac{1}{C_{\text{eq}}} = \sum_{k=1}^{n} \dfrac{1}{C_k} \iff S_{\text{eq}} = \sum_{k=1}^{n} S_k$ | $C_{\text{eq}} = \sum_{k=1}^{n} C_k$ |

*(For two parallel resistors or inductors:* $R_{\text{eq}} = \frac{R_1 R_2}{R_1 + R_2}$*; for two series capacitors:* $C_{\text{eq}} = \frac{C_1 C_2}{C_1 + C_2}$*.)*


![Figure 1.8](./assets/Figure-1.8.png)
> *Figure 1.8: Series and parallel combinations of resistors ($R_{eq}$), inductors ($L_{eq}$), and capacitors ($C_{eq}$) with equivalent two-terminal reductions.*

### 1.3.6 Conductance, susceptance, and elastance

* **Conductance ($G$):** Reciprocal of resistance ($G = 1/R$), measured in **siemens ($\text{S}$)** (formerly mho, $\mho$).
* **Susceptance ($B$):** Imaginary part of complex admittance ($Y = G + jB$), measured in **siemens ($\text{S}$)** ($B_C = \omega C$ for a capacitor; $B_L = -1/(\omega L)$ for an inductor).
* **Elastance ($S$) & Inverse Inductance ($\Gamma$):** Reciprocal of capacitance ($S = 1/C$, measured in **darafs**, $\text{F}^{-1}$) and reciprocal of inductance ($\Gamma = 1/L$, measured in $\text{H}^{-1}$), useful in loop/nodal matrix formulations.

### 1.3.7 Practical elements and non-ideal behavior

Real physical components exhibit parasitic elements and operating limits:
* **Practical Resistor:** Includes small series lead inductance $L_s$ and parallel stray capacitance $C_p$, plus a temperature coefficient of resistance ($\text{TCR}$) and maximum power rating.
* **Practical Inductor:** Possesses finite copper winding resistance $R_w$ in series, inter-winding turn-to-turn capacitance $C_w$ in parallel, and ferromagnetic core saturation/hysteresis/eddy-current losses at high currents or frequencies.
* **Practical Capacitor:** Possesses finite dielectric leakage resistance $R_p$ in parallel (causing self-discharge), **Equivalent Series Resistance (ESR)** from plate/lead losses, and **Equivalent Series Inductance (ESL)** causing self-resonance at high frequencies.

---

## 1.4 Sources

### 1.4.1 Independent voltage and current sources

* **Ideal Independent Voltage Source:** Maintains a specified terminal voltage $v_s(t)$ across its terminals completely independent of the current $i(t)$ drawn by the connected network. Its internal resistance is **zero** ($R_s = 0$).
* **Ideal Independent Current Source:** Delivers a specified current $i_s(t)$ into the connected network completely independent of the terminal voltage $v(t)$ developed across it. Its internal resistance is **infinite** ($R_s = \infty$).

### 1.4.2 Dependent (controlled) sources: VCVS, VCCS, CCVS, CCCS

A **dependent (controlled) source**—represented by a **diamond-shaped symbol**—generates a terminal voltage or current whose value is proportional to a controlling voltage $v_x$ or controlling current $i_x$ elsewhere in the circuit (used to model transistors, op-amps, and transformers):

| Dependent Source Type | Abbreviation | Governing Equation | Gain Parameter & Units |
| :--- | :--- | :--- | :--- |
| **Voltage-Controlled Voltage Source** | **VCVS** | $v_s = \mu \, v_x$ | $\mu$: dimensionless voltage gain ($\text{V/V}$) |
| **Voltage-Controlled Current Source** | **VCCS** | $i_s = g_m \, v_x$ | $g_m$: transconductance ($\text{A/V} = \text{S}$) |
| **Current-Controlled Voltage Source** | **CCVS** | $v_s = r_m \, i_x$ | $r_m$: transresistance ($\text{V/A} = \Omega$) |
| **Current-Controlled Current Source** | **CCCS** | $i_s = \beta \, i_x$ | $\beta$: dimensionless current gain ($\text{A/A}$) |

![Figure 1.3](./assets/Figure-1.3.png)
> *Figure 1.3: Standard IEEE symbols for independent voltage/current sources, the four dependent sources (VCVS, VCCS, CCVS, CCCS), and practical source transformation between Thévenin ($v_s, R_s$) and Norton ($i_s, R_s$) models.*

### 1.4.3 Ideal and practical sources

* **Practical Voltage Source:** Modeled as an ideal voltage source $v_s$ in **series** with an internal resistance $R_s$, giving terminal voltage $v_L = v_s - i_L R_s$ (drooping linearly as load current increases).
* **Practical Current Source:** Modeled as an ideal current source $i_s$ in **parallel** with an internal resistance $R_p$, giving terminal current $i_L = i_s - \frac{v_L}{R_p}$.


![Figure 1.9](./assets/Figure-1.9.png)
> *Figure 1.9: Ideal versus practical voltage and current sources showing internal series/parallel resistance $R_s$ and their terminal $v$-$i$ characteristic curves.*

### 1.4.4 Source transformation

A practical voltage source ($v_s$ in series with $R_s$) and a practical current source ($i_s$ in parallel with $R_p$) are **externally equivalent** at terminals $a\text{-}b$ (producing identical $v_{ab}\text{-}i_{ab}$ terminal characteristics for *any* external load) if and only if:

$$R_p = R_s \equiv R, \qquad v_s = i_s R \quad \Longleftrightarrow \quad i_s = \frac{v_s}{R}$$

* **Proof:** Connecting an arbitrary load $R_L$ across $a\text{-}b$:
  * Voltage-source model gives $i_L = \frac{v_s}{R_s + R_L}$.
  * Current-source model gives $i_L = i_s \left(\frac{R_p}{R_p + R_L}\right) = \frac{i_s R_p}{R_p + R_L}$.
  Equating the two expressions for all $R_L$ requires $R_p = R_s$ and $v_s = i_s R_p$. *(Note: While externally identical, internal power dissipation inside $R_s$ and $R_p$ is NOT identical; source transformation also applies to dependent sources provided the controlling variable $v_x$ or $i_x$ lies outside the transformed pair.)*

### 1.4.5 Source shifting

When an ideal voltage source $V_s$ (with no series resistor) or ideal current source $I_s$ (with no parallel resistor) prevents direct source transformation, **source shifting** preserves KVL and KCL:
* **Voltage Source Shifting (E-Shift):** Pushing an ideal voltage source $V_s$ through a node places an identical voltage source $V_s$ in series with **every** branch connected to that node, maintaining the exact same potential differences between all remaining nodes.
* **Current Source Shifting (I-Shift):** Splitting a single ideal current source $I_s$ connected between nodes $a$ and $b$ into a closed loop of identical current sources $I_s$ passing through an intermediate node $c$ ($a \to c \to b$) preserves KCL at every node ($a, b,$ and $c$) while creating parallel resistors suitable for source transformation.


![Figure 1.11](./assets/Figure-1.11.png)
> *Figure 1.11: Source shifting transformations: $V$-shift pushing an independent voltage source through a node into parallel branches, and $I$-shift splitting a current source around a loop.*

### 1.4.6 Sources in series and parallel

* **Voltage Sources in Series:** Add algebraically ($v_{\text{eq}} = \sum v_{sk}$). Two ideal voltage sources with $v_{s1} \ne v_{s2}$ **cannot** be connected in parallel (violates KVL).
* **Current Sources in Parallel:** Add algebraically ($i_{\text{eq}} = \sum i_{sk}$). Two ideal current sources with $i_{s1} \ne i_{s2}$ **cannot** be connected in series (violates KCL).
* **Redundant Elements:** Any element connected in **parallel** with an ideal voltage source $v_s$ has its terminal voltage fixed at $v_s$ and does not affect the rest of the network; any element connected in **series** with an ideal current source $i_s$ carries fixed current $i_s$ and does not affect the rest of the network.

---

## 1.5 Kirchhoff's Laws

Formulated by Gustav Kirchhoff in 1845, **Kirchhoff's Current Law (KCL)** and **Kirchhoff's Voltage Law (KVL)** govern the topological interconnection constraints of all lumped circuits, independent of the specific element $v\text{-}i$ laws.

### 1.5.1 Kirchhoff's current law (KCL)

* **Statement:** Based on **conservation of electric charge** (no net charge accumulation at any lumped node or closed Gaussian surface), the algebraic sum of all currents entering (or leaving) a node or closed boundary is zero at every instant $t$:
  $$\sum_{k=1}^{n} i_k(t) = 0 \qquad \Longleftrightarrow \qquad \sum i_{\text{entering}}(t) = \sum i_{\text{leaving}}(t)$$

### 1.5.2 Kirchhoff's voltage law (KVL)

* **Statement:** Based on **conservation of energy** (conservative electrostatic field $\oint \mathbf{E}\cdot d\mathbf{l} = 0$), the algebraic sum of all branch voltages around any closed loop in a network is zero at every instant $t$:
  $$\sum_{k=1}^{m} v_k(t) = 0 \qquad \Longleftrightarrow \qquad \sum v_{\text{rises}}(t) = \sum v_{\text{drops}}(t)$$


![Figure 1.18](./assets/Figure-1.18.png)
> *Figure 1.18: Visual KCL node-junction arrow balance ($\\sum I_{\\text{in}} = \\sum I_{\\text{out}}$) and KVL closed-loop walk ($\\sum V_{\\text{rise}} = \\sum V_{\\text{drop}}$).*

### 1.5.3 Voltage and current division

1. **Voltage Division Rule (Series Resistors):** For $n$ resistors $R_1, R_2, \dots, R_n$ connected in series carrying the same current $i = \frac{v_{\text{in}}}{\sum_{j=1}^n R_j}$, the voltage across resistor $R_k$ is proportional to its resistance:
   $$v_k = \left(\frac{R_k}{R_1 + R_2 + \dots + R_n}\right) v_{\text{in}}$$
2. **Current Division Rule (Parallel Resistors):** For two resistors $R_1, R_2$ in parallel sharing total entering current $i_{\text{in}}$ (common voltage $v = i_{\text{in}} \frac{R_1 R_2}{R_1 + R_2}$), current splits inversely with resistance (directly with conductance $G_k = 1/R_k$):
   $$i_1 = \left(\frac{R_2}{R_1 + R_2}\right) i_{\text{in}} = \left(\frac{G_1}{G_1 + G_2}\right) i_{\text{in}}, \qquad i_2 = \left(\frac{R_1}{R_1 + R_2}\right) i_{\text{in}} = \left(\frac{G_2}{G_1 + G_2}\right) i_{\text{in}}$$
   For $n$ parallel conductances $G_1, \dots, G_n$:
   $$i_k = \left(\frac{G_k}{G_1 + G_2 + \dots + G_n}\right) i_{\text{in}}$$


![Figure 1.10](./assets/Figure-1.10.png)
> *Figure 1.10: Voltage divider circuit (series $R_1, R_2$) and current divider circuit (parallel $R_1, R_2$) with branch voltage and current division formulas.*

### 1.5.4 Series-parallel reduction

Complex ladder networks with a single source can be reduced stepwise from the load end back toward the source by repeatedly combining series and parallel groups into single equivalent resistances, finding the total source current, and then working forward using voltage and current division.


![Figure 1.15](./assets/Figure-1.15.png)
> *Figure 1.15: Step-by-step series-parallel and ladder resistance reduction compressing a multi-loop resistive network down to a single equivalent resistance $R_{eq}$.*

### 1.5.5 Limitations of Kirchhoff's laws

Kirchhoff's laws hold strictly only in the **lumped-parameter quasi-static regime** ($d \ll \lambda$):
* **KCL fails** at high frequencies if displacement current ($\varepsilon \frac{\partial \mathbf{E}}{\partial t}$) radiating into space or parasitic stray capacitance is omitted from the node boundary.
* **KVL fails** whenever a time-varying magnetic flux $\Phi_B(t)$ links the closed circuit loop ($\oint \mathbf{E}\cdot d\mathbf{l} = -\frac{d\Phi_B}{dt} \ne 0$), unless the induced EMF is explicitly modeled as a lumped inductor or mutual inductance voltage source.

---

## 1.6 Star-Delta Transformation

Many bridge and three-phase networks contain three-terminal subnetworks connected in either a **Delta ($\Delta$ / $\Pi$)** triangle or a **Star ($Y$ / $\text{T}$)** configuration that cannot be simplified by series-parallel reduction alone.

### 1.6.1 Delta to star conversion

**Derivation:**
Consider a $\Delta$ network with resistors $R_a$ (between nodes $2\text{–}3$), $R_b$ (between nodes $1\text{–}3$), and $R_c$ (between nodes $1\text{–}2$), and an equivalent $Y$ network with resistors $R_1, R_2, R_3$ connected to a common center star node $N$. Equating the terminal resistance measured between each pair of outer terminals (with the third terminal open-circuited) gives three equations:

$$R_{12} = R_1 + R_2 = \frac{R_c(R_a + R_b)}{R_a + R_b + R_c}$$

$$R_{23} = R_2 + R_3 = \frac{R_a(R_b + R_c)}{R_a + R_b + R_c}$$

$$R_{31} = R_3 + R_1 = \frac{R_b(R_a + R_c)}{R_a + R_b + R_c}$$

Subtracting the second equation from the sum of the first and third equations and dividing by $2$ yields $R_1$ (and cyclically $R_2, R_3$):

$$R_1 = \frac{R_b R_c}{R_a + R_b + R_c}, \qquad R_2 = \frac{R_a R_c}{R_a + R_b + R_c}, \qquad R_3 = \frac{R_a R_b}{R_a + R_b + R_c}$$

> [!tip] Tip
> **Mnemonic for $\Delta \to Y$:** Each Star resistor equals the **product of the two adjacent $\Delta$ resistors** connected to that terminal, divided by the **sum of all three $\Delta$ resistors**. For identical resistors ($R_a = R_b = R_c = R_\Delta$), $R_Y = R_\Delta / 3$.

### 1.6.2 Star to delta conversion

Multiplying pairs of the $\Delta \to Y$ equations and summing gives $R_1 R_2 + R_2 R_3 + R_3 R_1 = \frac{R_a R_b R_c (R_a + R_b + R_c)}{(R_a + R_b + R_c)^2} = \frac{R_a R_b R_c}{R_a + R_b + R_c}$. Dividing this sum by $R_1$, $R_2$, and $R_3$ respectively yields the **$Y \to \Delta$ conversion formulas**:

$$R_a = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_1}, \qquad R_b = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_2}, \qquad R_c = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_3}$$

> [!tip] Tip
> **Mnemonic for $Y \to \Delta$:** Each $\Delta$ resistor equals the **sum of all pairwise products of the $Y$ resistors**, divided by the **opposite $Y$ resistor**. For identical resistors ($R_1 = R_2 = R_3 = R_Y$), $R_\Delta = 3 R_Y$.

![Figure 1.4](./assets/Figure-1.4.png)
> *Figure 1.4: (a) Geometric overlay of Star ($Y$) and Delta ($\Delta$) three-terminal resistor networks illustrating node correspondence, and (b) Wheatstone bridge network with detector branch $R_G$ between nodes $a$ and $b$.*

### 1.6.3 Bridge networks and balanced bridge

In a **Wheatstone bridge** driven between top and bottom nodes with four bridge arms ($R_1, R_2$ on the left; $R_3, R_4$ on the right) and a detector/galvanometer branch $R_G$ bridging middle nodes $a$ and $b$:
* **Balanced Bridge Condition:** Zero voltage appears across the detector ($v_{ab} = 0$, $i_G = 0$) when the ratios of adjacent arms are equal:
  $$\frac{R_1}{R_2} = \frac{R_3}{R_4} \qquad \Longleftrightarrow \qquad R_1 R_4 = R_2 R_3$$
* When balanced, the central branch $R_G$ carries zero current and can be replaced by either an **open circuit** or a **short circuit** without altering any current or voltage in the network. When unbalanced ($R_1 R_4 \ne R_2 R_3$), replacing either the upper or lower $\Delta$ triangle with an equivalent $Y$ reduces the bridge immediately to series-parallel branches.

---

## 1.7 Mesh Analysis

**Mesh analysis** applies **Kirchhoff's Voltage Law (KVL)** systematically around each independent mesh of a **planar network** using fictitious circulating **mesh currents** as the unknown variables.

### 1.7.1 Mesh current method

For a planar network with $b$ branches and $n$ nodes, there are $M = b - n + 1$ independent meshes:
1. Assign a clockwise circulating mesh current $i_1, i_2, \dots, i_M$ to each inner mesh. (A branch belonging solely to mesh $k$ carries current $i_k$; a shared boundary branch between clockwise meshes $j$ and $k$ carries net current $i_j - i_k$.)
2. Write KVL around each mesh in terms of the mesh currents using Ohm's law, and solve the resulting $M \times M$ linear system.

### 1.7.2 Networks with current sources and supermesh

* **Case 1 (Current Source on an Outer Perimeter Branch):** If an independent current source $I_s$ lies on a branch belonging to **only one mesh** $k$, that mesh current is immediately fixed ($i_k = \pm I_s$), reducing the number of unknown mesh equations by $1$.
* **Case 2 (Current Source Shared Between Two Meshes — Supermesh):** If a current source $I_s$ lies on an interior branch shared between meshes $j$ and $k$, write a **constraint equation** relating the two mesh currents to $I_s$ ($i_j - i_k = I_s$), then temporarily open-circuit the current source to combine meshes $j$ and $k$ into one larger **supermesh** and write a single KVL equation around the perimeter of the supermesh.

### 1.7.3 Networks with dependent sources

Treat dependent sources initially like independent sources when writing mesh KVL equations, then add **auxiliary constraint equations** expressing every controlling variable ($v_x$ or $i_x$) strictly in terms of the mesh currents before solving.

### 1.7.4 Matrix form of mesh equations

For a linear resistive network with $M$ independent meshes and no dependent sources, mesh KVL equations assemble into the matrix equation:

$$\mathbf{R}_{\text{mesh}}\, \mathbf{I} = \mathbf{V}_s \qquad \Longleftrightarrow \qquad \begin{bmatrix} R_{11} & R_{12} & \cdots & R_{1M} \\ R_{21} & R_{22} & \cdots & R_{2M} \\ \vdots & \vdots & \ddots & \vdots \\ R_{M1} & R_{M2} & \cdots & R_{MM} \end{bmatrix} \begin{bmatrix} I_1 \\ I_2 \\ \vdots \\ I_M \end{bmatrix} = \begin{bmatrix} V_{s1} \\ V_{s2} \\ \vdots \\ V_{sM} \end{bmatrix}$$

### 1.7.5 Inspection method for mesh equations

When all mesh currents are chosen **clockwise** and no dependent sources or current sources are present, $\mathbf{R}_{\text{mesh}}$ and $\mathbf{V}_s$ can be written directly by visual inspection:
* **Diagonal element $R_{kk}$ (Self-Resistance):** Positive sum of all resistances around the perimeter of mesh $k$.
* **Off-diagonal element $R_{jk} = R_{kj}$ ($j \ne k$, Mutual Resistance):** **Negative** sum of all resistances shared directly between mesh $j$ and mesh $k$ (symmetric matrix: $\mathbf{R}_{\text{mesh}}^T = \mathbf{R}_{\text{mesh}}$).
* **Source vector entry $V_{sk}$:** Algebraic sum of all independent voltage rises encountered while traversing mesh $k$ clockwise.

---

## 1.8 Nodal Analysis

**Nodal analysis** applies **Kirchhoff's Current Law (KCL)** systematically at every non-reference node of **any** (planar or non-planar) network using **node-to-reference voltages** as the unknown variables.

### 1.8.1 Node voltage method

For a connected network with $n$ nodes:
1. Select one node (typically the node with the most connected branches or negative power rail) as the **reference (ground) node** ($v_0 = 0\text{ V}$), leaving $N = n - 1$ independent non-reference nodes with unknown node voltages $v_1, v_2, \dots, v_N$.
2. Express every branch current flowing from node $j$ to node $k$ through conductance $G_{jk}$ as $i_{jk} = G_{jk}(v_j - v_k)$, and apply KCL ($\sum i_{\text{leaving}} = \sum i_{\text{entering}}$) at each of the $N$ non-reference nodes.

### 1.8.2 Networks with voltage sources and supernode

* **Case 1 (Grounded Voltage Source):** If an independent voltage source $V_s$ connects node $k$ directly to the reference ground, node voltage $v_k$ is immediately known ($v_k = \pm V_s$), eliminating one equation.
* **Case 2 (Floating Voltage Source Between Two Non-Reference Nodes — Supernode):** If a voltage source $V_s$ connects two non-reference nodes $j$ and $k$, write the **voltage constraint equation** ($v_j - v_k = V_s$), then enclose both nodes and the voltage source inside a single closed Gaussian surface called a **supernode** and write one combined KCL equation summing all currents leaving the supernode boundary.

### 1.8.3 Networks with dependent sources

Write KCL at all non-reference nodes/supernodes as usual, then substitute auxiliary equations expressing each controlling variable ($v_x$ or $i_x$) in terms of the node voltages $v_1, \dots, v_N$.

### 1.8.4 Matrix form of nodal equations

For a linear resistive network with $N = n - 1$ non-reference nodes and no dependent sources, nodal KCL equations form:

$$\mathbf{G}_{\text{node}}\, \mathbf{V} = \mathbf{I}_s \qquad \Longleftrightarrow \qquad \begin{bmatrix} G_{11} & G_{12} & \cdots & G_{1N} \\ G_{21} & G_{22} & \cdots & G_{2N} \\ \vdots & \vdots & \ddots & \vdots \\ G_{N1} & G_{N2} & \cdots & G_{NN} \end{bmatrix} \begin{bmatrix} V_1 \\ V_2 \\ \vdots \\ V_N \end{bmatrix} = \begin{bmatrix} I_{s1} \\ I_{s2} \\ \vdots \\ I_{sN} \end{bmatrix}$$

### 1.8.5 Inspection method for nodal equations

When no voltage sources or dependent sources are present, $\mathbf{G}_{\text{node}}$ and $\mathbf{I}_s$ are written directly by inspection:
* **Diagonal element $G_{kk}$ (Self-Conductance):** Positive sum of all conductances connected directly to node $k$.
* **Off-diagonal element $G_{jk} = G_{kj}$ ($j \ne k$, Mutual Conductance):** **Negative** sum of all conductances connected directly between nodes $j$ and $k$ ($\mathbf{G}_{\text{node}}^T = \mathbf{G}_{\text{node}}$).
* **Source vector entry $I_{sk}$:** Algebraic sum of all independent current sources **entering** node $k$.

![Figure 1.5](./assets/Figure-1.5.png)
> *Figure 1.5: Illustration of topological exceptions in systematic network analysis: (a) a supermesh enclosing a shared current source $I_s$, and (b) a supernode enclosing a floating voltage source $V_s$.*

### 1.8.6 Choice between mesh and nodal analysis

1. **Equation Count:** Compare the number of independent meshes ($M = b - n + 1$, minus current sources) against the number of non-reference nodes ($N = n - 1$, minus voltage sources), and choose whichever yields fewer simultaneous equations.
2. **Planarity Requirement:** **Mesh analysis applies ONLY to planar circuits** (circuits that can be drawn on a flat plane with no crossing wires), whereas **nodal analysis applies universally to both planar and non-planar circuits** (and is used by SPICE circuit simulators).

---

## 1.9 Duality

Two electrical networks $\mathcal{N}$ and $\mathcal{N}^*$ are **duals** if the mesh KVL equations describing $\mathcal{N}$ have the exact same mathematical form as the nodal KCL equations describing $\mathcal{N}^*$ (with voltage and current interchanged).

### 1.9.1 Dual elements and dual relations

| Original Quantity / Element | Dual Quantity / Element | Original Equation | Dual Equation |
| :--- | :--- | :--- | :--- |
| **Voltage ($v$)** | **Current ($i$)** | $v = R i$ | $i = G v$ |
| **Resistance ($R$)** | **Conductance ($G$)** | $v = L \frac{di}{dt}$ | $i = C \frac{dv}{dt}$ |
| **Inductance ($L$)** | **Capacitance ($C$)** | $w_L = \frac{1}{2} L i^2$ | $w_C = \frac{1}{2} C v^2$ |
| **Series Connection** | **Parallel Connection** | $R_{\text{eq}} = R_1 + R_2$ | $G_{\text{eq}} = G_1 + G_2$ |
| **Open Circuit** | **Short Circuit** | $i = 0$ | $v = 0$ |
| **Mesh / Loop (KVL)** | **Node / Cut-Set (KCL)** | $\sum v_{\text{loop}} = 0$ | $\sum i_{\text{node}} = 0$ |
| **Thévenin Equivalent** | **Norton Equivalent** | $V_{\text{Th}}$ in series with $R_{\text{Th}}$ | $I_N$ in parallel with $G_N$ |

### 1.9.2 Dual networks and construction of the dual

To construct the exact dual $\mathcal{N}^*$ of any **planar** network $\mathcal{N}$ graphically (the **window-dot method**):
1. Place one **dual node** inside the interior of each independent mesh of $\mathcal{N}$, plus one **reference (ground) node** outside the outer perimeter of $\mathcal{N}$.
2. Draw a dashed line connecting adjacent dual nodes across every branch of $\mathcal{N}$ (crossing each branch exactly once).
3. Along each dashed crossing line, place the **dual element** corresponding to the crossed branch (e.g., $R \leftrightarrow G$, $L \leftrightarrow C$, $V_s \leftrightarrow I_s$), assigning reference polarities consistently (clockwise mesh current $\leftrightarrow$ positive node voltage).

### 1.9.3 Dual of planar networks

Because constructing a dual graph requires well-defined interior faces (meshes), **only planar networks possess exact dual networks**; non-planar graphs (such as Kuratowski's $K_5$ or $K_{3,3}$) have no planar dual.

![Figure 1.6](./assets/Figure-1.6.png)
> *Figure 1.6: Graphical window-dot construction of a planar dual network transforming a series $R\text{-}L\text{-}C$ voltage-driven circuit into its exact dual parallel $G\text{-}C\text{-}L$ current-driven circuit.*

---

## 1.10 Signal Waveforms and Basic Signals

### 1.10.1 Periodic and non-periodic waveforms

* **Periodic Signal:** A continuous-time signal $x(t)$ that repeats itself identically after a fundamental period $T > 0$ (fundamental frequency $f_0 = 1/T$, angular frequency $\omega_0 = 2\pi / T$):
  $$x(t + T) = x(t) \qquad \forall\, t \in (-\infty, \infty)$$
* **Non-Periodic (Aperiodic) Signal:** A signal for which no finite non-zero period $T$ exists (e.g., decaying exponentials, single pulses, step transients).

### 1.10.2 Average, RMS, and peak values

For a periodic waveform $x(t)$ with period $T$:
1. **Peak (Maximum) Value ($X_m$ or $X_p$):** Maximum instantaneous magnitude $\max |x(t)|$.
2. **Average (DC) Value ($X_{\text{avg}}$ or $X_{\text{DC}}$):** Arithmetic mean over one full period $T$ (for full-wave/half-wave rectified waveforms, averaged over the rectified period; for symmetric AC sinusoids, the full-cycle average is zero so the half-cycle rectified average $\frac{2}{\pi}X_m$ is quoted):
   $$X_{\text{avg}} = \frac{1}{T}\int_{0}^{T} x(t)\, dt$$
3. **Root-Mean-Square (RMS / Effective) Value ($X_{\text{rms}}$):** The equivalent DC value that delivers the exact same average power into a resistive load $R$ ($P_{\text{avg}} = I_{\text{rms}}^2 R = V_{\text{rms}}^2 / R$):
   $$X_{\text{rms}} = \sqrt{\frac{1}{T}\int_{0}^{T} x^2(t)\, dt}$$

### 1.10.3 Form factor and peak factor

* **Form Factor ($FF$):** Ratio of RMS value to average value (measures waveform flatness; $FF = 1$ for pure DC):
  $$FF = \frac{X_{\text{rms}}}{X_{\text{avg}}}$$
* **Peak (Crest) Factor ($PF$ or $CF$):** Ratio of peak value to RMS value ($PF = 1$ for pure DC or square wave):
  $$PF = \frac{X_m}{X_{\text{rms}}}$$

| Periodic Waveform | Peak Value | Average Value (Rectified) | RMS Value | Form Factor ($FF$) | Peak Factor ($PF$) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pure DC** | $V_m$ | $V_m$ | $V_m$ | $1.000$ | $1.000$ |
| **Symmetric Square Wave** | $V_m$ | $V_m$ | $V_m$ | $1.000$ | $1.000$ |
| **Full-Wave Sinusoid** | $V_m$ | $\dfrac{2}{\pi}V_m \approx 0.637 V_m$ | $\dfrac{V_m}{\sqrt{2}} \approx 0.707 V_m$ | $\dfrac{\pi}{2\sqrt{2}} \approx 1.111$ | $\sqrt{2} \approx 1.414$ |
| **Half-Wave Rectified Sine** | $V_m$ | $\dfrac{1}{\pi}V_m \approx 0.318 V_m$ | $\dfrac{V_m}{2} = 0.500 V_m$ | $\dfrac{\pi}{2} \approx 1.571$ | $2.000$ |
| **Triangular / Sawtooth Wave** | $V_m$ | $\dfrac{V_m}{2} = 0.500 V_m$ | $\dfrac{V_m}{\sqrt{3}} \approx 0.577 V_m$ | $\dfrac{2}{\sqrt{3}} \approx 1.155$ | $\sqrt{3} \approx 1.732$ |


![Figure 1.12](./assets/Figure-1.12.png)
> *Figure 1.12: Standard periodic waveforms (square, triangular, sawtooth, half-wave rectified, and full-wave rectified) annotated with their average, RMS, form factor, and peak factor values.*

### 1.10.4 Unit step, ramp, and impulse functions

Singularity functions model idealized switching actions, linear ramps, and impulsive excitations:

1. **Unit Step Function ($u(t)$):** Models a switch closing at $t = 0$:
   $$u(t) = \begin{cases} 0, & t < 0 \\ 1, & t > 0 \end{cases}$$
2. **Unit Ramp Function ($r(t)$):** Integral of the unit step function, increasing linearly at unit slope for $t \ge 0$:
   $$r(t) = \int_{-\infty}^{t} u(\tau)\, d\tau = t\, u(t) = \begin{cases} 0, & t < 0 \\ t, & t \ge 0 \end{cases}$$
3. **Unit Impulse (Dirac Delta) Function ($\delta(t)$):** Formalized as the distributional derivative of the unit step function, having zero width, infinite amplitude at $t = 0$, and unit area:
   $$\delta(t) = \frac{du(t)}{dt}, \qquad \delta(t) = 0 \text{ for } t \ne 0, \qquad \int_{-\infty}^{\infty} \delta(t)\, dt = 1$$

### 1.10.5 Singularity functions and their properties

* **Sifting (Sampling) Property of $\delta(t)$:** Multiplying any continuous function $f(t)$ by $\delta(t - t_0)$ extracts its exact value at $t = t_0$:
  $$\int_{-\infty}^{\infty} f(t)\, \delta(t - t_0)\, dt = f(t_0), \qquad f(t)\,\delta(t - t_0) = f(t_0)\,\delta(t - t_0)$$
* **Time Scaling & Even Symmetry of $\delta(t)$:**
  $$\delta(-t) = \delta(t), \qquad \delta(a t) = \frac{1}{|a|}\delta(t) \quad (a \ne 0)$$
* **Unit Doublet ($\delta'(t)$):** Derivative of the unit impulse, satisfying $\int_{-\infty}^{\infty} f(t)\,\delta'(t - t_0)\, dt = -f'(t_0)$.

### 1.10.6 Shifted and scaled signals

* **Time Shifting:** $x(t - t_0)$ shifts the waveform to the **right (delay)** by $t_0$ if $t_0 > 0$, and to the **left (advance)** by $|t_0|$ if $t_0 < 0$.
* **Time Scaling:** $x(a t)$ compresses the waveform horizontally in time by factor $a$ if $|a| > 1$, stretches it if $0 < |a| < 1$, and reflects it across the vertical axis if $a < 0$.


![Figure 1.13](./assets/Figure-1.13.png)
> *Figure 1.13: Signal transformations of a prototype waveform $x(t)$: time-shifted $x(t - t_0)$, time-reversed $x(-t)$, and time-scaled $x(at)$.*

### 1.10.7 Gate (pulse) and waveform synthesis from step functions

A rectangular **gate (pulse) function** $\Pi\left(\frac{t - t_c}{\tau}\right)$ of unit amplitude starting at $t = t_1$ and ending at $t = t_2 = t_1 + \tau$ is synthesized by subtracting two shifted unit step functions:

$$p(t) = u(t - t_1) - u(t - t_2)$$

Any piecewise-linear waveform can be synthesized systematically by marching from left to right and adding shifted step functions $A_k u(t - t_k)$ at every jump discontinuity $\Delta y = A_k$ and shifted ramp functions $m_k r(t - t_k)$ at every corner where the slope changes by $\Delta m = m_k$.

![Figure 1.7](./assets/Figure-1.7.png)
> *Figure 1.7: Fundamental singularity functions and waveform synthesis: (a) unit step $u(t)$, (b) unit ramp $r(t)$, (c) unit impulse $\delta(t)$, and (d) rectangular gate pulse $u(t - t_1) - u(t - t_2)$.*

---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Network-Theorems-DC-Circuits|Next →]]