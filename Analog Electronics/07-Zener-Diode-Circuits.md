---
subject: "Analog Electronics"
topic: 7
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[06-Clamper-Circuits|← Previous]] | [[08-Diode-Switching-Behavior-and-Applications|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 7. Zener Diode Circuits

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Zener Diode Circuits))
    Breakdown Physics
      Zener Breakdown Tunneling
      Avalanche Breakdown Multiplication
      Temperature Coefficient TC
    Terminal Characteristics
      Zener I-V Curve and Knee Current
      Piecewise-Linear Zener Model
    Shunt Voltage Regulator
      Line Regulation
      Load Regulation
      "Current Limits $$I_{ZK}$$ and $$I_{ZM}$$"
      Worst-Case Design Extremes
      "Power Dissipation $$P_Z$$"
    Other Applications
      Precision Voltage Reference
      Clipping and Surge Protection
```

## 7.1 Zener Breakdown vs Avalanche Breakdown

A **Zener diode** is a specially doped Silicon PN junction diode engineered to operate reliably and continuously in the **reverse breakdown region** without destructive failure. Whereas a conventional rectifier diode is designed with light doping to achieve a high reverse breakdown voltage ($V_{BR} > 50\text{–}1000\text{ V}$), a Zener diode uses heavy, tightly controlled doping concentrations to set a precise, sharp breakdown voltage $V_Z$ ranging from $1.8\text{ V}$ to over $200\text{ V}$.

Two distinct physical mechanisms govern reverse breakdown depending on the doping level and breakdown voltage $V_Z$:

### 1. Zener Breakdown (Quantum Tunneling, $V_Z < 5\text{ V}$)
* **Physical Cause:** In heavily doped junctions ($N_A, N_D \sim 10^{18}\text{–}10^{19}\text{ cm}^{-3}$), the depletion width $W$ is extremely narrow ($W < 10\text{ nm}$). Even a modest reverse voltage ($< 5\text{ V}$) establishes an intense electric field across the depletion layer ($\mathcal{E} \sim 10^6\text{ V/cm}$).
* **Mechanism:** This high electric field pulls valence electrons directly out of covalent bonds on the $p$-side and allows them to **quantum-mechanically tunnel** across the narrow forbidden energy gap into the $n$-side conduction band, producing a rapid surge in reverse current.
* **Temperature Effect:** Increasing temperature narrows the semiconductor bandgap $E_g$, making tunneling easier at a lower voltage—resulting in a **negative temperature coefficient** ($\text{TC} < 0$).

### 2. Avalanche Breakdown (Impact Ionization, $V_Z > 7\text{ V}$)
* **Physical Cause:** In more lightly doped junctions, the depletion region is wider and breakdown requires a higher reverse voltage ($V_Z > 7\text{ V}$).
* **Mechanism:** Thermally generated minority carriers entering the depletion region are accelerated by the electric field to high kinetic energies. Upon colliding with crystal lattice atoms, they knock valence electrons free (**impact ionization**), generating new electron-hole pairs. These secondary carriers also accelerate and ionize additional atoms in a cumulative chain reaction (**carrier multiplication**).
* **Temperature Effect:** Increasing temperature intensifies lattice vibrations (phonon scattering), shortening the mean free path of carriers between collisions. A higher electric field (and hence higher reverse voltage) is needed to achieve impact ionization—resulting in a **positive temperature coefficient** ($\text{TC} > 0$).

### Comparison of Breakdown Mechanisms

| Feature | Zener Breakdown | Avalanche Breakdown |
| :--- | :--- | :--- |
| **Typical Voltage Range** | $V_Z < 5\text{ V}$ | $V_Z > 7\text{ V}$ (Transition region: $5\text{ V}\text{–}7\text{ V}$) |
| **Doping Level & Depletion Width** | Heavy doping; ultra-narrow depletion width ($W < 10\text{ nm}$) | Moderate/light doping; wider depletion width |
| **Governing Physical Mechanism** | Direct quantum tunneling across bandgap | Carrier acceleration and impact ionization |
| **Sharpness of Knee** | More gradual ("softer") knee curve | Very sharp ("harder") breakdown knee |
| **Temperature Coefficient ($\text{TC}$)** | **Negative** ($\frac{dV_Z}{dT} < 0$) | **Positive** ($\frac{dV_Z}{dT} > 0$) |

---


![Figure 7.5](./assets/Figure-7.5.png)
> *Figure 7.5: Comparison of Zener breakdown (low $V_Z < 5\\text{ V}$, negative tempco) versus Avalanche breakdown ($V_Z > 6\\text{ V}$, positive tempco) in reverse $I$-$V$ characteristics.*

## 7.2 Zener I-V Characteristic

By convention, Zener diode analysis defines the **reverse Zener current** $I_Z = -I_D > 0$ (flowing into the cathode and out of the anode) and the **reverse Zener voltage** $V_Z = -V_D > 0$ (positive at the cathode relative to the anode) as positive quantities.

![Figure 7.1](./assets/Figure-7.1.png)
> *Figure 7.1: (a) Zener diode circuit symbol with bent cathode wings, (b) complete $I\text{-}V$ characteristic showing forward conduction ($V_D \approx 0.7\text{ V}$) and the third-quadrant reverse breakdown region bounded by knee current $I_{ZK}$ and maximum current $I_{ZM}$, and (c) piecewise-linear equivalent circuit ($V_{Z0}$ in series with dynamic resistance $r_z$) valid in breakdown.*

### Key Parameters on the Breakdown Curve
1. **Zener Knee Current ($I_{ZK}$):** The minimum reverse current required to keep the diode firmly inside the steep, linear breakdown region past the curved "knee." Below $I_{ZK}$, dynamic resistance rises rapidly and voltage regulation fails.
2. **Nominal Test Current ($I_{ZT}$):** The datasheet reference current at which the nominal breakdown voltage $V_{ZT}$ (often written simply $V_Z$) is specified.
3. **Maximum Zener Current ($I_{ZM}$):** The maximum permissible continuous reverse current limited by the package thermal dissipation rating $P_{Z,\max}$:
   $$I_{ZM} = \frac{P_{Z,\max}}{V_Z}$$
4. **Dynamic Zener Resistance ($r_z$ or $Z_Z$):** The reciprocal slope of the $I\text{-}V$ curve in the breakdown region:
   $$r_z = \frac{\Delta V_Z}{\Delta I_Z}$$
   For high-quality Zener diodes operating well above $I_{ZK}$, $r_z$ is small (typically $1\text{ }\Omega$ to $20\text{ }\Omega$).

### Piecewise-Linear Model in Breakdown
Inside the breakdown region ($I_{ZK} \le I_Z \le I_{ZM}$), the Zener diode is modeled as an ideal DC voltage source $V_{Z0}$ (the straight-line intercept on the voltage axis) in series with the small dynamic resistance $r_z$:

$$V_Z = V_{Z0} + I_Z r_z$$

When $r_z$ is negligible ($r_z \approx 0$), the **ideal Zener model** simplifies to a constant voltage source $V_Z = V_{Z0}$.

---

## 7.3 Zener Voltage Regulator

A **shunt Zener voltage regulator** maintains a nearly constant DC output voltage $V_L = V_Z$ across a load resistor $R_L$ despite variations in the unregulated DC input supply $V_{\text{in}}$ and variations in the load current $I_L$.

![Figure 7.2](./assets/Figure-7.2.png)
> *Figure 7.2: (a) Basic shunt Zener diode voltage regulator circuit with series current-limiting resistor $R_S$ and load $R_L$, and (b) small-signal AC/incremental equivalent circuit replacing the Zener with $r_z$ for deriving line and load regulation.*

### Fundamental Circuit Equations
The unregulated input supply $V_{\text{in}}$ connects through a **series current-limiting resistor** $R_S$ to the parallel combination of the reverse-biased Zener diode $Z$ and the load $R_L$:

1. **Thevenin Open-Circuit Check (Is the Zener in Breakdown?):**
   Before assuming the Zener is regulating, remove the Zener diode and compute the open-circuit Thevenin voltage $V_{\text{Th}}$ across the load terminals:
   $$V_{\text{Th}} = V_{\text{in}} \left( \frac{R_L}{R_S + R_L} \right)$$
   - If $V_{\text{Th}} \ge V_Z$ (more strictly, $I_Z \ge I_{ZK}$), the Zener is in **breakdown** and regulates the output.
   - If $V_{\text{Th}} < V_Z$, the Zener is **OFF** (open circuit, $I_Z = 0$), and the output follows the unregulated divider $V_L = V_{\text{Th}}$.

2. **Node Current Balance (KCL) in Regulation:**
   When regulating ($V_L = V_Z$), the total current $I_S$ flowing through the series resistor $R_S$ splits between the Zener diode and the load:
   $$I_S = \frac{V_{\text{in}} - V_L}{R_S} = I_Z + I_L, \qquad I_L = \frac{V_L}{R_L}$$
   Whenever $V_{\text{in}}$ rises or $I_L$ drops, the Zener absorbs the excess current ($I_Z \uparrow$) so that $V_L$ remains pinned near $V_Z$. Conversely, when $V_{\text{in}}$ drops or $I_L$ increases, $I_Z$ decreases to keep $I_L$ supplied.

---

## 7.4 Line Regulation

**Line regulation** measures the sensitivity of the regulated output voltage $V_L$ to small changes in the unregulated input voltage $V_{\text{in}}$ at a constant load resistance $R_L$.

### Derivation Using Incremental Zener Resistance ($r_z$)
Replacing the Zener diode with its incremental model ($V_{Z0} + I_Z r_z$) and taking small variations $\Delta V_{\text{in}}$ while keeping $R_L$ fixed (see Figure 7.2b):

1. The incremental input change $\Delta V_{\text{in}}$ sees a voltage divider formed by $R_S$ in series with the parallel combination $r_z \parallel R_L$:
   $$\Delta V_L = \Delta V_{\text{in}} \left( \frac{r_z \parallel R_L}{R_S + (r_z \parallel R_L)} \right)$$
2. Since $r_z \ll R_L$ in any practical regulator, $r_z \parallel R_L \approx r_z$, giving:
   $$\frac{\Delta V_L}{\Delta V_{\text{in}}} \approx \frac{r_z}{R_S + r_z}$$

### Standard Line Regulation Metrics
* **Line Regulation (in $\text{mV/V}$ or dimensionless ratio):**
  $$\text{Line Regulation} = \frac{\Delta V_L}{\Delta V_{\text{in}}} \approx \frac{r_z}{R_S + r_z}$$
* **Percentage Line Regulation (per volt of input change):**
  $$\%\,\text{Line Regulation} = \frac{\Delta V_L / V_{L,\text{nom}}}{\Delta V_{\text{in}}} \times 100\%$$

> [!important] Key Fact
> Smaller dynamic Zener resistance $r_z$ and larger series resistance $R_S$ yield tighter (smaller) line regulation.

---

## 7.5 Load Regulation

**Load regulation** measures the ability of the regulator to hold $V_L$ constant when the load current $I_L$ changes from no-load ($I_L = 0$, $R_L \to \infty$) to full-load ($I_L = I_{L,\max}$, $R_L = R_{L,\min}$) at a fixed input voltage $V_{\text{in}}$.

### Derivation Using Incremental Zener Resistance ($r_z$)
Setting $\Delta V_{\text{in}} = 0$ (grounding the input source in the incremental circuit) and treating an increase in load current $\Delta I_L$ as a current sink drawn from the output node:

1. Looking back into the regulator output terminals, the **output resistance** $R_{\text{out}}$ is the parallel combination of $R_S$ and $r_z$:
   $$R_{\text{out}} = R_S \parallel r_z = \frac{R_S r_z}{R_S + r_z} \approx r_z \quad (\text{since } r_z \ll R_S)$$
2. Therefore, an increase in load current $\Delta I_L$ causes the output voltage to drop by:
   $$\Delta V_L = - \Delta I_L \, R_{\text{out}} = - \Delta I_L (R_S \parallel r_z) \approx - \Delta I_L \, r_z$$

### Standard Load Regulation Metrics
* **Percentage Load Regulation:**
  $$\%\,\text{Load Regulation} = \frac{V_{L,\text{no-load}} - V_{L,\text{full-load}}}{V_{L,\text{full-load}}} \times 100\%$$
* **Output Impedance Form ($\text{mV/mA}$ or $\Omega$):**
  $$\text{Load Regulation} = \left| \frac{\Delta V_L}{\Delta I_L} \right| = R_S \parallel r_z \approx r_z$$

---


![Figure 7.6](./assets/Figure-7.6.png)
> *Figure 7.6: Zener voltage regulator under (a) line regulation (varying $V_{in}$ with fixed $R_L$) and (b) load regulation (varying $R_L$ with fixed $V_{in}$).*

## 7.6 Minimum and Maximum Zener Current Limits

For the shunt regulator to function safely without losing regulation or overheating the Zener diode, the Zener current $I_Z$ must remain strictly within two boundaries across all operating conditions:

$$I_{Z,\min} \le I_Z \le I_{Z,\max}$$

1. **Lower Limit ($I_{Z,\min}$ — Avoiding Dropout):**
   To keep the Zener out of the soft knee region and prevent output voltage collapse, $I_Z$ must never fall below the datasheet knee current $I_{ZK}$ (a standard conservative engineering rule sets $I_{Z,\min} = I_{ZK}$ or $0.1\,I_{Z,\max}$):
   $$I_Z \ge I_{Z,\min} \ge I_{ZK}$$
2. **Upper Limit ($I_{Z,\max}$ — Avoiding Thermal Destruction):**
   To prevent the junction temperature from exceeding its maximum rating, $I_Z$ must never exceed $I_{ZM}$:
   $$I_Z \le I_{Z,\max} \le I_{ZM} = \frac{P_{Z,\max}}{V_Z}$$

---

## 7.7 Worst-Case Design (Input and Load Extremes)

Suppose the unregulated input supply fluctuates within $V_{\text{in}} \in [V_{\text{in},\min}, V_{\text{in},\max}]$ and the load current varies within $I_L \in [I_{L,\min}, I_{L,\max}]$ (corresponding to $R_L \in [R_{L,\min}, R_{L,\max}]$). Designing the series resistor $R_S$ requires analyzing the **two worst-case corner conditions**:

```mermaid
flowchart TD
    A["Given: $$V_{\text{in}} \in [V_{\text{in},\min},\, V_{\text{in},\max}]$$
$$I_L \in [I_{L,\min},\, I_{L,\max}]$$, $$V_Z,\; I_{ZK},\; P_{Z,\max}$$"] --> B["Corner 1: Minimum Zener Current
Occurs at $$V_{\text{in},\min}$$ and $$I_{L,\max}$$"]
    A --> C["Corner 2: Maximum Zener Current
Occurs at $$V_{\text{in},\max}$$ and $$I_{L,\min}$$"]
    B --> D["Compute Upper Bound on R_S:
$$R_{S,\max} = \frac{V_{\text{in},\min} - V_Z}{I_{ZK} + I_{L,\max}}$$"]
    C --> E["Compute Lower Bound on R_S:
$$R_{S,\min} = \frac{V_{\text{in},\max} - V_Z}{I_{ZM} + I_{L,\min}}$$"]
    D --> F{"Feasibility Check:
Is $$R_{S,\min} \le R_{S,\max}$$?"}
    E --> F
    F -- "Yes" --> G["Select Standard Resistor $$R_S \in [R_{S,\min},\, R_{S,\max}]$$
Compute $$P_{R_S,\max} = \frac{(V_{\text{in},\max} - V_Z)^2}{R_S}$$"]
    F -- "No" --> H["Increase Zener Power Rating $$P_{Z,\max}$$
or Reduce Input/Load Variation Span"]
```

### 1. Worst-Case Minimum Zener Current (Determines $R_{S,\max}$)
The Zener receives the **least current** when the supply voltage is at its minimum ($V_{\text{in},\min}$) and the load draws its maximum current ($I_{L,\max} = V_Z / R_{L,\min}$):

$$I_{Z,\min} = \frac{V_{\text{in},\min} - V_Z}{R_S} - I_{L,\max} \ge I_{ZK}$$

Solving for the **maximum allowable series resistance** $R_{S,\max}$:

$$R_{S,\max} = \frac{V_{\text{in},\min} - V_Z}{I_{ZK} + I_{L,\max}}$$

*(If $R_S > R_{S,\max}$, the Zener drops out of breakdown at low line and heavy load.)*

### 2. Worst-Case Maximum Zener Current (Determines $R_{S,\min}$)
The Zener absorbs the **greatest current** when the supply voltage is at its maximum ($V_{\text{in},\max}$) and the load draws its minimum current ($I_{L,\min} = V_Z / R_{L,\max}$, or $I_{L,\min} = 0$ if the load can be disconnected):

$$I_{Z,\max} = \frac{V_{\text{in},\max} - V_Z}{R_S} - I_{L,\min} \le I_{ZM}$$

Solving for the **minimum allowable series resistance** $R_{S,\min}$:

$$R_{S,\min} = \frac{V_{\text{in},\max} - V_Z}{I_{ZM} + I_{L,\min}}$$

*(If $R_S < R_{S,\min}$, the Zener overheats and fails at high line and light/no load.)*

### 3. Valid Design Window
A single fixed resistor $R_S$ satisfies all operating extremes if and only if:

$$R_{S,\min} \le R_S \le R_{S,\max}$$

---

## 7.8 Power Dissipation in the Zener

Both the Zener diode and the series resistor $R_S$ dissipate substantial steady-state heat in a shunt regulator and must be rated for worst-case power dissipation:

1. **Worst-Case Zener Power Dissipation ($P_{Z,\text{worst}}$):**
   Occurs at $V_{\text{in},\max}$ and $I_{L,\min}$ (no-load condition if load is removable):
   $$P_{Z,\text{worst}} = V_Z \, I_{Z,\max} = V_Z \left( \frac{V_{\text{in},\max} - V_Z}{R_S} - I_{L,\min} \right)$$
   If $r_z$ is non-negligible, $P_{Z,\text{worst}} = V_{Z0} I_{Z,\max} + I_{Z,\max}^2 r_z$.

2. **Worst-Case Series Resistor Power Dissipation ($P_{R_S,\text{worst}}$):**
   Occurs at maximum input voltage $V_{\text{in},\max}$ (independent of load current as long as the Zener remains in regulation):
   $$P_{R_S,\text{worst}} = \frac{(V_{\text{in},\max} - V_Z)^2}{R_S}$$

3. **Thermal Derating:** Datasheet maximum power ratings ($P_{Z,\max}$, e.g., $500\text{ mW}$ or $1\text{ W}$) are specified at a reference ambient/lead temperature $T_0$ (usually $25^\circ\text{C}$ or $50^\circ\text{C}$) and must be derated linearly at higher ambient temperatures using the datasheet derating factor $D$ ($\text{mW}/^\circ\text{C}$):
   $$P_{Z,\max}(T_A) = P_{Z,\max}(T_0) - D\,(T_A - T_0)$$

---

## 7.9 Zener Temperature Coefficient

The **temperature coefficient ($\text{TC}$ or $\alpha_Z$)** quantifies the drift of the Zener breakdown voltage $V_Z$ with junction temperature $T$:

$$\text{TC} = \frac{\Delta V_Z}{\Delta T} \quad (\text{in }\text{mV}/^\circ\text{C}), \qquad \alpha_Z = \frac{1}{V_Z} \frac{\Delta V_Z}{\Delta T} \times 100\% \quad (\text{in }\%/^\circ\text{C})$$

![Figure 7.3](./assets/Figure-7.3.png)
> *Figure 7.3: Variation of Zener temperature coefficient ($\text{mV}/^\circ\text{C}$) as a function of nominal breakdown voltage $V_Z$, illustrating negative $\text{TC}$ below $5\text{ V}$ (Zener tunneling), near-zero $\text{TC}$ around $5.1\text{ V}\text{–}5.6\text{ V}$, and positive $\text{TC}$ above $6\text{ V}$ (avalanche multiplication).*

### Key Thermal Behavior Across Voltage Ratings
* **$V_Z < 5\text{ V}$ (Zener-dominated):** $\text{TC}$ is negative ($\approx -1\text{ to }-3\text{ mV}/^\circ\text{C}$).
* **$V_Z \approx 5.1\text{ V}\text{ to }5.6\text{ V}$ (Crossover region):** Zener tunneling and avalanche effects occur simultaneously in comparable proportions; their opposite temperature coefficients nearly cancel, producing a **near-zero temperature coefficient** ($\text{TC} \approx 0$).
* **$V_Z > 7\text{ V}$ (Avalanche-dominated):** $\text{TC}$ is positive and increases monotonically with $V_Z$ (e.g., $\approx +2\text{ mV}/^\circ\text{C}$ at $6.8\text{ V}$ up to $+10\text{ mV}/^\circ\text{C}$ at $12\text{ V}$ and higher).

### Temperature-Compensated Reference Diode
Because a forward-biased Silicon PN junction has a negative temperature coefficient of approximately $-2\text{ mV}/^\circ\text{C}$, connecting an avalanche Zener diode with $\text{TC} \approx +2\text{ mV}/^\circ\text{C}$ (typically $V_Z \approx 5.6\text{ V}\text{–}6.2\text{ V}$) in series with a forward-biased Silicon diode yields a **temperature-compensated voltage reference** ($V_{\text{ref}} \approx 6.2\text{ V}\text{–}6.9\text{ V}$) with an ultra-low net temperature drift ($< 0.05\text{ mV}/^\circ\text{C}$).

---

## 7.10 Zener as a Reference Element

In analog-to-digital converters (ADCs), precision linear regulators, comparators, and operational amplifier circuits, a Zener diode serves as a **stable DC voltage reference** ($V_{\text{ref}}$) rather than a high-current power regulator:

* **Buffering for Zero Load Variation:** Because load current changes $\Delta I_L$ degrade regulation through $\Delta V_L = -\Delta I_L r_z$, a precision Zener reference is always connected to a **high-impedance input** (such as the non-inverting terminal of an op-amp voltage follower) so that $I_L \approx 0$.
* **Constant-Current Biasing:** Instead of a simple resistor $R_S$ (which transmits input ripple via $\frac{r_z}{R_S + r_z}$), high-precision references bias the Zener with a **constant-current source** ($R_S \to \infty$), making line regulation virtually immune to supply fluctuations.
* **Selection:** Engineers typically choose a $5.6\text{ V}$ or $6.2\text{ V}$ Zener (or a dedicated temperature-compensated Zener IC like the 1N821–1N829 series) biased at its specified zero-TC test current $I_{ZT}$ ($\approx 7.5\text{ mA}$) to minimize both $r_z$ and thermal drift.

---

## 7.11 Zener in Clipping and Protection Circuits

Beyond DC voltage regulation, Zener diodes are extensively used for **waveform shaping** and **transient overvoltage protection**:

![Figure 7.4](./assets/Figure-7.4.png)
> *Figure 7.4: Zener protection and wave-shaping circuits: (a) unidirectional input overvoltage clamp protecting a sensitive IC/op-amp input between $-0.7\text{ V}$ and $+V_Z$, and (b) bidirectional back-to-back Zener transient voltage suppressor (TVS) across an AC or bipolar signal line.*

1. **Asymmetric / Symmetric Waveform Clipping:**
   As established in Section 5.5, a single shunt Zener clips positive peaks at $+V_Z$ and negative peaks at $-V_\gamma$ ($\approx -0.7\text{ V}$), while two back-to-back Zeners ($Z_1, Z_2$) create a bidirectional symmetrical/asymmetrical window clipper clamping between $+(V_{Z1} + V_{\gamma 2})$ and $-(V_{Z2} + V_{\gamma 1})$.
2. **Input Overvoltage & ESD Protection:**
   Placing a series current-limiting resistor $R_{\text{in}}$ followed by a shunt Zener (or back-to-back Zeners) at the input pin of a microcontroller, ADC, or operational amplifier prevents high-voltage spikes or electrostatic discharge (ESD) from exceeding the IC's absolute maximum supply rails.
3. **Transient Voltage Suppression (TVS):**
   Specialized large-area avalanche Zener diodes known as **TVS diodes** are placed across power supply rails and inductive switching nodes to absorb high-energy surge pulses (kilowatt peak pulse ratings for microseconds) and clamp voltage transients before downstream electronics are damaged.

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[06-Clamper-Circuits|← Previous]] | [[08-Diode-Switching-Behavior-and-Applications|Next →]] | [[CHEATSHEET|Cheat Sheet]]
