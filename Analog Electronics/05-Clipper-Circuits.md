---
subject: "Analog Electronics"
topic: 5
status: complete
tags:
  - ec
  - analog-electronics
---

[[INDEX|← Syllabus]] | [[04-Rectifier-Filters|← Previous]] | [[06-Clamper-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 5. Clipper Circuits

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Clipper Circuits))
    Clipper Topologies
      Series Clippers Positive and Negative
      Shunt Clippers Positive and Negative
      Biased Clippers
      Double-Ended Two-Level Clippers
      Zener and Multi-Diode Clippers
    Practical Effects
      Diode Forward Drop V_gamma
    Analysis Methods
      Transfer Characteristic V_out vs V_in
      Output Waveform Sketching
    Non-Sinusoidal Inputs
      Square Wave Inputs
      Triangular Wave Inputs
```

## 5.1 Series Positive and Negative Clippers

A **clipper circuit** (also called a **diode limiter**) is a nonlinear wave-shaping network that removes ("clips" or "slices") a portion of an input voltage waveform above or below a specified threshold level without distorting the remaining unclipped part of the waveform. Clippers are built using diodes and resistors (plus optional DC reference voltage sources) and rely on the unilateral switching behavior of the diode.

In a **series clipper**, the diode $D$ is connected **in series** between the input source $v_{\text{in}}(t)$ and the load resistor $R_L$, with the output voltage $v_{\text{out}}(t)$ measured across $R_L$.

![Figure 5.1](./assets/Figure-5.1.png)
> *Figure 5.1: Unbiased series clipper circuits (ideal diode model): (a) series positive clipper circuit and input/output waveforms removing positive half-cycles, and (b) series negative clipper circuit and input/output waveforms removing negative half-cycles.*

### 1. Series Positive Clipper
* **Circuit Configuration:** The cathode of $D$ faces the input terminal $v_{\text{in}}(t)$ and the anode connects to the output node across $R_L$ (or equivalently, current flows from load toward input).
* **Operation (Ideal Diode, $V_\gamma = 0$):**
  * **Positive Half-Cycle ($v_{\text{in}} > 0$):** Diode $D$ is reverse-biased (OFF, open circuit). No current flows through $R_L$, so:
    $$v_{\text{out}}(t) = 0\text{ V}$$
  * **Negative Half-Cycle ($v_{\text{in}} < 0$):** Diode $D$ is forward-biased (ON, closed switch). The entire negative input transfers directly to the load:
    $$v_{\text{out}}(t) = v_{\text{in}}(t)$$
* **Result:** The positive half-cycles are clipped off at $0\text{ V}$, passing only the negative half-cycles.

### 2. Series Negative Clipper
* **Circuit Configuration:** Reversing the diode orientation so the anode faces $v_{\text{in}}(t)$ and the cathode connects to $R_L$.
* **Operation (Ideal Diode, $V_\gamma = 0$):**
  * **Positive Half-Cycle ($v_{\text{in}} > 0$):** Diode $D$ is forward-biased (ON, closed switch), passing the input directly to the output:
    $$v_{\text{out}}(t) = v_{\text{in}}(t)$$
  * **Negative Half-Cycle ($v_{\text{in}} < 0$):** Diode $D$ is reverse-biased (OFF, open circuit), blocking current through $R_L$:
    $$v_{\text{out}}(t) = 0\text{ V}$$
* **Result:** The negative half-cycles are clipped off at $0\text{ V}$ (identical in waveform to an ideal half-wave rectifier).

**Key Fact (Series vs. Shunt Trade-Off):** In a series clipper, when the diode is OFF, high-frequency signal leakage can still feed through the diode's junction capacitance $C_j$ to the output. Furthermore, the load current must pass directly through the diode during the unclipped interval.

---

## 5.2 Shunt Positive and Negative Clippers

In a **shunt (parallel) clipper**, a series current-limiting resistor $R$ is placed between $v_{\text{in}}(t)$ and the output node, while the diode $D$ is connected **in parallel (shunt)** across the output terminals (in parallel with any load $R_L \gg R$).

![Figure 5.2](./assets/Figure-5.2.png)
> *Figure 5.2: Unbiased shunt clipper circuits (ideal diode model): (a) shunt positive clipper clamping positive excursions to $0\text{ V}$, and (b) shunt negative clipper clamping negative excursions to $0\text{ V}$.*

### 1. Shunt Positive Clipper
* **Circuit Configuration:** Resistor $R$ is in series with $v_{\text{in}}$; diode $D$ is connected from the output node to ground with its **anode at the output** and **cathode at ground**.
* **Operation (Ideal Diode, $V_\gamma = 0$, $R_L \to \infty$):**
  * **Positive Half-Cycle ($v_{\text{in}} > 0$):** Diode $D$ turns ON and acts as a short circuit across the output terminals, clamping the output to ground while dropping $v_{\text{in}}$ across $R$:
    $$v_{\text{out}}(t) = 0\text{ V}$$
  * **Negative Half-Cycle ($v_{\text{in}} < 0$):** Diode $D$ turns OFF (open circuit). With no current flowing through $R$ (for $R_L \to \infty$), the full negative signal appears at the output:
    $$v_{\text{out}}(t) = v_{\text{in}}(t)$$

### 2. Shunt Negative Clipper
* **Circuit Configuration:** Reversing the shunt diode so its **cathode connects to the output** and **anode connects to ground**.
* **Operation (Ideal Diode, $V_\gamma = 0$, $R_L \to \infty$):**
  * **Positive Half-Cycle ($v_{\text{in}} > 0$):** Diode $D$ is OFF (open circuit), passing $v_{\text{out}}(t) = v_{\text{in}}(t)$.
  * **Negative Half-Cycle ($v_{\text{in}} < 0$):** Diode $D$ turns ON (short circuit to ground), clamping $v_{\text{out}}(t) = 0\text{ V}$.

**Key Fact (Effect of Finite Load Resistance $R_L$ in Shunt Clippers):** When a finite load resistor $R_L$ is connected across the output of a shunt clipper, during the diode OFF state $R$ and $R_L$ form a voltage divider, attenuating the unclipped output to:
$$v_{\text{out}}(t) = \left( \frac{R_L}{R + R_L} \right) v_{\text{in}}(t)$$
Thus, $R$ must be chosen much smaller than $R_L$ ($R \ll R_L$), yet large enough to limit peak diode current ($I_{D,\max} = \frac{V_m}{R}$) when the diode is ON. A standard geometric-mean design rule is $R = \sqrt{R_f R_L}$, where $R_f$ is the diode forward resistance.

---

## 5.3 Biased Clippers (Positive, Negative, Combinational)

Unbiased clippers always slice waveforms at the $0\text{ V}$ reference axis. To clip a waveform at an arbitrary non-zero DC voltage level $\pm V_B$, a **DC bias battery** $V_B$ is connected in series with the diode.

![Figure 5.3](./assets/Figure-5.3.png)
> *Figure 5.3: Biased shunt clipper configurations and resulting clipped sinusoidal waveforms (ideal diode model): (a) positive clipper biased at $+V_B$, (b) positive clipper biased at $-V_B$ (clipping everything above $-V_B$), (c) negative clipper biased at $-V_B$, and (d) negative clipper biased at $+V_B$ (clipping everything below $+V_B$).*

### 1. Biased Shunt Positive Clippers
* **Positive Bias ($+V_B$ in series with diode cathode to ground):**
  * The diode remains OFF as long as $v_{\text{in}}(t) < +V_B$, giving $v_{\text{out}}(t) = v_{\text{in}}(t)$.
  * Whenever $v_{\text{in}}(t) \ge +V_B$, the diode turns ON and clamps the output to the battery potential:
    $$v_{\text{out}}(t) = +V_B \qquad (v_{\text{in}} \ge +V_B)$$
* **Negative Bias ($-V_B$ in series with diode cathode to ground):**
  * The diode turns ON whenever $v_{\text{in}}(t) \ge -V_B$, clamping all portions of the signal above $-V_B$ to:
    $$v_{\text{out}}(t) = -V_B \qquad (v_{\text{in}} \ge -V_B)$$
  * Only excursions more negative than $-V_B$ pass unclipped ($v_{\text{out}} = v_{\text{in}}$ for $v_{\text{in}} < -V_B$).

### 2. Biased Shunt Negative Clippers
* **Negative Bias ($-V_B$ in series with diode anode to ground):**
  * The diode remains OFF for $v_{\text{in}}(t) > -V_B$ ($v_{\text{out}} = v_{\text{in}}$) and turns ON whenever $v_{\text{in}}(t) \le -V_B$, clamping the negative peaks at:
    $$v_{\text{out}}(t) = -V_B \qquad (v_{\text{in}} \le -V_B)$$
* **Positive Bias ($+V_B$ in series with diode anode to ground):**
  * The diode turns ON whenever $v_{\text{in}}(t) \le +V_B$, removing everything below $+V_B$ and leaving only the positive caps above $+V_B$.

### 3. Biased Series Clippers
In a **biased series clipper**, the DC bias source $V_B$ is placed in series with the shunt load resistor $R_L$. When the series diode is OFF, no current flows through $R_L$, so $v_{\text{out}}$ is held constant at the bias voltage $V_B$; when the series diode is ON, $v_{\text{out}}(t) = v_{\text{in}}(t)$. (If $V_B$ is instead placed in series with the main diode branch while $R_L$ goes to ground, then $v_{\text{out}} = 0$ when OFF and $v_{\text{out}}(t) = v_{\text{in}}(t) \pm V_B$ when ON.)

---

## 5.4 Double-Ended (Two-Level) Clippers

A **double-ended clipper** (also called a **two-level slicer** or **window limiter**) simultaneously clips both the positive peak at an upper threshold $+V_{B1}$ and the negative peak at a lower threshold $-V_{B2}$, converting a large-amplitude sine wave into a quasi-square (trapezoidal) wave.

![Figure 5.4](./assets/Figure-5.4.png)
> *Figure 5.4: Double-ended (two-level) parallel clipper using two oppositely oriented biased diode branches ($D_1, V_{B1}$ and $D_2, V_{B2}$), showing symmetrical/asymmetrical clipping of a sinusoidal input between $+V_{B1}$ and $-V_{B2}$.*

### Circuit Operation ($V_{B1} > 0$, $V_{B2} > 0$, Ideal Diodes)
Two shunt diode-battery branches are connected in parallel across the output node after series resistor $R$:
1. **Branch 1 ($D_1$ anode to output, cathode to $+V_{B1}$):** Conducts when $v_{\text{in}}(t) \ge +V_{B1}$ ($D_2$ is OFF), clamping $v_{\text{out}}(t) = +V_{B1}$.
2. **Branch 2 ($D_2$ cathode to output, anode to $-V_{B2}$):** Conducts when $v_{\text{in}}(t) \le -V_{B2}$ ($D_1$ is OFF), clamping $v_{\text{out}}(t) = -V_{B2}$.
3. **Linear Transmission Window ($-V_{B2} < v_{\text{in}}(t) < +V_{B1}$):** Both $D_1$ and $D_2$ are reverse-biased (OFF), so the input passes undistorted to the output:
   $$v_{\text{out}}(t) = v_{\text{in}}(t)$$

**Key Fact (Design Constraint):** For valid two-level clipping without destructive short-circuit current between the two DC bias supplies, the upper clamping threshold must always exceed the lower clamping threshold ($V_{\text{upper}} > V_{\text{lower}}$). Otherwise, both diodes turn ON simultaneously and short the two batteries together.

---

## 5.5 Clippers with Zener Diodes

DC reference batteries $V_{B1}$ and $V_{B2}$ are bulky and impractical in standard electronic circuits. Replacing biased diode-battery branches with **Zener diodes** provides compact, self-biased clipping levels defined by the Zener breakdown voltage $V_Z$ and forward cut-in voltage $V_\gamma$.

![Figure 5.5](./assets/Figure-5.5.png)
> *Figure 5.5: Zener diode clippers: (a) single shunt Zener clipper clamping positive excursions at $+V_Z$ and negative excursions at $-V_\gamma$, and (b) back-to-back series Zener pair ($Z_1, Z_2$) forming a bidirectional two-level clipper between $+(V_{Z1} + V_{\gamma 2})$ and $-(V_{Z2} + V_{\gamma 1})$.*

### 1. Single Shunt Zener Clipper
A single Zener diode $Z$ connected with its **cathode to the output** and **anode to ground** after series resistor $R$:
* **Positive Half-Cycle ($v_{\text{in}} \ge +V_Z$):** The Zener enters reverse breakdown and clamps the output at:
  $$v_{\text{out}}(t) = +V_Z$$
* **Intermediate Region ($-V_\gamma < v_{\text{in}} < +V_Z$):** The Zener is neither in breakdown nor forward-biased (OFF), so $v_{\text{out}}(t) = v_{\text{in}}(t)$.
* **Negative Half-Cycle ($v_{\text{in}} \le -V_\gamma$):** The Zener conducts like a standard forward-biased diode, clamping the negative excursion at:
  $$v_{\text{out}}(t) = -V_\gamma \quad (\approx -0.7\text{ V for Si})$$

### 2. Back-to-Back (Anti-Series) Zener Clipper
Connecting two Zener diodes $Z_1$ and $Z_2$ in **series opposition** (anode-to-anode or cathode-to-cathode) across the output creates a symmetric or asymmetric bidirectional clipper without any DC power supplies:
* **Positive Excursion ($v_{\text{in}} > 0$):** One Zener ($Z_1$) enters reverse breakdown ($V_{Z1}$) while the other ($Z_2$) is forward-biased ($V_{\gamma 2}$), clamping the positive peak at:
  $$V_{\text{clamp}+} = +(V_{Z1} + V_{\gamma 2})$$
* **Negative Excursion ($v_{\text{in}} < 0$):** $Z_2$ enters reverse breakdown ($V_{Z2}$) while $Z_1$ is forward-biased ($V_{\gamma 1}$), clamping the negative peak at:
  $$V_{\text{clamp}-} = -(V_{Z2} + V_{\gamma 1})$$
* **Linear Window:** For $-(V_{Z2} + V_{\gamma 1}) < v_{\text{in}}(t) < +(V_{Z1} + V_{\gamma 2})$, one of the two diodes is always OFF, passing $v_{\text{out}}(t) = v_{\text{in}}(t)$ unmodified.

---

## 5.6 Clippers with Two or More Diodes

Multi-diode clipper networks combine series and shunt diodes (or parallel branches with unequal thresholds) to create **piecewise-linear wave-shaping circuits** with multiple breakpoints—used in function generators to synthesize sine waves from triangular waves.

### Analysis Principles for Multi-Diode Clippers
1. **Determine Transition Breakpoints:** For each diode $D_k$, write the node voltage inequality $V_{Ak} - V_{Kk} = V_{\gamma k}$ assuming all other diodes are in their prior state.
2. **Order Breakpoints Along the $v_{\text{in}}$ Axis:** Sort the critical input voltages $V_{\text{in},1} < V_{\text{in},2} < \cdots < V_{\text{in},m}$ from $-\infty$ to $+\infty$.
3. **Evaluate Linear Slope in Each Interval:** Within each interval $(V_{\text{in},k}, V_{\text{in},k+1})$, replace ON diodes with $V_\gamma$ (plus $r_f$ if specified) and OFF diodes with open circuits, and find the linear voltage-divider gain $\frac{\Delta v_{\text{out}}}{\Delta v_{\text{in}}}$.

---


![Figure 5.8](./assets/Figure-5.8.png)
> *Figure 5.8: Double-ended (two-level) biased diode clipper circuit and its symmetrical/asymmetrical clipped output waveform.*

## 5.7 Effect of Diode Forward Drop on Clipping Levels

Using the **constant-voltage-drop (CVD) model** ($V_D = V_\gamma \approx 0.7\text{ V}$ for Silicon) shifts every clipping threshold by exactly $V_\gamma$ in the direction required to forward-bias the conducting diode:

1. **Unbiased Series Clippers:**
   * **Series Negative Clipper:** Diode conducts only when $v_{\text{in}} > V_\gamma$, reducing the passed positive peak to $V_m - V_\gamma$ and creating a dead band where $v_{\text{out}} = 0$ for $v_{\text{in}} \le V_\gamma$.
   * **Series Positive Clipper:** Diode conducts only when $v_{\text{in}} < -V_\gamma$, shifting the negative peak upward to $-(V_m - V_\gamma)$.
2. **Unbiased Shunt Clippers:**
   * **Shunt Positive Clipper:** Clamps positive excursions at $+V_\gamma$ (instead of $0\text{ V}$).
   * **Shunt Negative Clipper:** Clamps negative excursions at $-V_\gamma$ (instead of $0\text{ V}$).
3. **Biased Shunt Clippers:**
   * **Positive Clipper with Bias $V_B$:** Turns ON when $v_{\text{in}} - V_B \ge V_\gamma$, clamping the output at:
     $$V_{\text{clamp}} = V_B + V_\gamma$$
   * **Negative Clipper with Bias $V_B$:** Turns ON when $V_B - v_{\text{in}} \ge V_\gamma$, clamping the output at:
     $$V_{\text{clamp}} = V_B - V_\gamma$$

---

## 5.8 Transfer Characteristic ($V_{\text{out}}$ vs $V_{\text{in}}$) Method

The **Voltage Transfer Characteristic (VTC)** is a plot of instantaneous output voltage $v_{\text{out}}$ (vertical axis) versus instantaneous input voltage $v_{\text{in}}$ (horizontal axis). Because resistive-diode clippers are memoryless nonlinear circuits, the VTC completely characterizes the clipper for **any** input waveform shape.

![Figure 5.6](./assets/Figure-5.6.png)
> *Figure 5.6: Voltage transfer characteristic ($v_{\text{out}}$ vs $v_{\text{in}}$) and graphical waveform projection method for a double-ended biased clipper, showing unity-slope transmission ($m = 1$) inside the window $[-V_{L2}, +V_{L1}]$ and horizontal zero-slope clamping ($m = 0$) beyond the breakpoints.*

### Step-by-Step Procedure to Construct the VTC
1. **Sweep $v_{\text{in}}$ from $-\infty$ to $+\infty$:** Identify the exact breakpoint values of $v_{\text{in}}$ where each diode switches between OFF and ON.
2. **Determine Linear Segments:**
   * **Transmission Region (Diode OFF, $R_L \to \infty$):** $v_{\text{out}} = v_{\text{in}}$, which is a straight line passing through the origin with slope $\frac{dv_{\text{out}}}{dv_{\text{in}}} = +1$ ($45^\circ$). *(With finite $R$ and $R_L$, the slope is $\frac{R_L}{R + R_L}$.)*
   * **Clamping Region (Shunt Diode ON, ideal/CVD):** $v_{\text{out}} = V_{\text{clamp}}$ (constant), which is a horizontal line with slope $\frac{dv_{\text{out}}}{dv_{\text{in}}} = 0$. *(If diode forward resistance $r_f$ is included, the slope is $\frac{r_f}{R + r_f} \ll 1$.)*
3. **Verify Continuity at Breakpoints:** Because capacitive energy storage is absent, $v_{\text{out}}(v_{\text{in}})$ must be a **continuous piecewise-linear function**—adjacent line segments must meet cleanly at every breakpoint without vertical jumps.

---

## 5.9 Output Waveform Sketching

Once the VTC ($v_{\text{out}}$ vs $v_{\text{in}}$) is constructed, sketching the output waveform $v_{\text{out}}(t)$ for any time-varying input $v_{\text{in}}(t)$ is purely mechanical:

1. **Mark Clipping Threshold Lines on the Input Graph:** Draw horizontal dashed lines at every breakpoint voltage $V_{\text{in,break}}$ directly onto the $v_{\text{in}}(t)$ vs $t$ plot.
2. **Find Transition Instants ($t_1, t_2, \dots$):** Locate the exact times where $v_{\text{in}}(t)$ crosses each horizontal threshold line (e.g., for $v_{\text{in}}(t) = V_m \sin(\omega t)$, solve $V_m \sin(\omega t_k) = V_{\text{in,break}}$).
3. **Apply Segment Mapping:**
   * Whenever $v_{\text{in}}(t)$ lies inside a **flat (slope $= 0$) VTC region**, replace $v_{\text{out}}(t)$ with a flat horizontal line at $V_{\text{clamp}}$.
   * Whenever $v_{\text{in}}(t)$ lies inside a **unity-slope (slope $= 1$) VTC region**, copy the exact shape of $v_{\text{in}}(t)$ directly onto $v_{\text{out}}(t)$.

---


![Figure 5.9](./assets/Figure-5.9.png)
> *Figure 5.9: Step-by-step graphical waveform sketching of a biased clipper output directly from its $V_{out}$ vs. $V_{in}$ transfer characteristic.*

## 5.10 Clipper with Non-Sinusoidal Inputs (Square, Triangular)

Applying the VTC mapping method to non-sinusoidal periodic waveforms yields clean analytical shapes:

![Figure 5.7](./assets/Figure-5.7.png)
> *Figure 5.7: Output waveform responses of a biased double-ended clipper (thresholds $+V_{L1}$ and $-V_{L2}$) driven by (a) a symmetrical square-wave input of amplitude $\pm V_m$, and (b) a symmetrical triangular-wave input of amplitude $\pm V_m$ showing trapezoidal flattening.*

### 1. Square-Wave Input ($v_{\text{in}}(t) \in \{+V_m, -V_m\}$)
A square wave takes only two discrete voltage levels ($+V_m$ and $-V_m$) with instantaneous transitions:
* Simply evaluate the VTC at the two points $v_{\text{in}} = +V_m$ and $v_{\text{in}} = -V_m$:
  $$V_{\text{out,high}} = f_{\text{VTC}}(+V_m), \qquad V_{\text{out,low}} = f_{\text{VTC}}(-V_m)$$
* **Result:** The output remains a square wave (with the exact same period and duty cycle) whose upper and lower levels are clamped to $V_{\text{out,high}}$ and $V_{\text{out,low}}$.

### 2. Triangular-Wave Input (Peak-to-Peak $\pm V_m$)
A triangular wave varies linearly with time between $-V_m$ and $+V_m$:
* Whenever $\vert{}v_{\text{in}}(t)\vert{}$ exceeds the clipping threshold(s), the sharp triangular peaks are sliced flat, transforming the triangular wave into a **symmetrical or asymmetrical trapezoidal waveform**.
* Because the rising and falling edges inside the linear transmission window have constant slope $\frac{dv_{\text{in}}}{dt} = \pm \frac{4 V_m}{T}$, the clipping transition instants are solved linearly (without inverse trigonometric functions) as:
  $$t_{\text{clip}} = \left( \frac{V_{\text{thresh}}}{V_m} \right) \frac{T}{4}$$

---

[[INDEX|← Syllabus]] | [[04-Rectifier-Filters|← Previous]] | [[06-Clamper-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]
