---
subject: "Analog Electronics"
topic: 24
status: complete
tags:
  - ec
  - analog-electronics
---

[[INDEX|← Syllabus]] | [[23-Operational-Amplifier-Fundamentals-and-Linear-IC-Applications|← Previous]] | End → | [[CHEATSHEET|Cheat Sheet]]

# 24. Nonlinear Op-Amp Circuits, Comparators, and Waveform Generators

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

```
mindmap
  root((Nonlinear Op-Amp Circuits))
    Comparators and Triggers
      Open-Loop Zero-Crossing and Voltage Comparators
      Schmitt Trigger Inverting and Non-Inverting
      Hysteresis Loop UTP LTP and V_H
      Window Detector
    Waveform Generators
      Astable Multivibrator Square-Wave Generator
      Monostable Multivibrator One-Shot
      Triangular and Sawtooth Wave Generators
    Precision and Nonlinear Shaping
      Precision Half-Wave and Full-Wave Rectifiers
      Precision Peak Detector and Clamper
      Logarithmic and Antilogarithmic Amplifiers
      555 Timer IC Astable and Monostable

```

## 24.1 Open-Loop Op-Amp Comparator and Zero-Crossing Detector

When an operational amplifier is operated **without negative feedback** (open-loop configuration), its enormous open-loop differential voltage gain ($A_{OL} \sim 10^5$) drives the output almost instantaneously into positive saturation ($+V_{\text{sat}} \approx +V_{CC} - 1\text{ V}$) or negative saturation ($-V_{\text{sat}} \approx -V_{EE} + 1\text{ V}$) whenever the differential input voltage $v_d = v_+ - v_-$ differs from zero by more than a few tens of microvolts ($\vert{}v_d\vert{} > \frac{V_{\text{sat}}}{A_{OL}} \approx 100\text{ }\mu\text{V}$).

![Figure 24.1](./assets/Figure-24.1.png)
> *Figure 24.1: Open-loop op-amp comparators: (a) non-inverting zero-crossing detector and voltage comparator with reference* $V_{\text{ref}}$*, (b) ideal step-like voltage transfer characteristic (*$v_o$ *vs.* $v_{\text{in}}$*), and (c) noise-induced multiple false transitions around* $V_{\text{ref}}$ *in a zero-hysteresis comparator.*

### 1. Non-Inverting Zero-Crossing Detector and Voltage Comparator

* **Zero-Crossing Detector (**$V_{\text{ref}} = 0\text{ V}$**):** Apply $v_{\text{in}}(t)$ to the non-inverting ($+$) input and tie the inverting ($-$) input directly to ground ($v_- = 0\text{ V}$):
  

  $$
  v_o(t) = \begin{cases} +V_{\text{sat}}, & v_{\text{in}}(t) > 0 \\ -V_{\text{sat}}, & v_{\text{in}}(t) < 0 \end{cases}
  $$

  
  Converts any periodic bipolar waveform (such as a sine wave) into a rectangular square wave synchronized to the input zero crossings.

* **General Voltage Level Comparator (**$V_{\text{ref}} \ne 0$**):** Replacing ground on the inverting pin with a fixed DC reference voltage $V_{\text{ref}}$ shifts the switching threshold to $v_{\text{in}} = V_{\text{ref}}$.

### 2. Inverting Comparator

Applying $v_{\text{in}}(t)$ to the inverting ($-$) input and $V_{\text{ref}}$ to the non-inverting ($+$) input inverts the output polarity ($v_o = +V_{\text{sat}}$ for $v_{\text{in}} < V_{\text{ref}}$, and $v_o = -V_{\text{sat}}$ for $v_{\text{in}} > V_{\text{ref}}$).

### 3. Major Limitation: Noise Chattering Around Threshold

If the input signal $v_{\text{in}}(t)$ changes slowly near $V_{\text{ref}}$ and carries superimposed high-frequency noise $v_n(t)$, the noisy signal crosses $V_{\text{ref}}$ multiple times during a single transition, causing rapid, spurious output oscillations (**chattering**, Figure 24.1c). Dedicated comparator ICs (such as LM311 or LM393) also provide open-collector/open-drain outputs and much faster slew rates than compensated op-amps.


![Figure 24.12](./assets/Figure-24.12.png)
> *Figure 24.12: Open-loop op-amp comparator intuition showing output snapping cleanly to $+V_{\text{sat}}$ when $V_+ > V_-$ and $-V_{\text{sat}}$ when $V_+ < V_-$.*

## 24.2 Schmitt Trigger (Regenerative Comparator): Inverting and Non-Inverting Configurations

A **Schmitt trigger** eliminates noise chattering by applying **positive (regenerative) feedback** from the output $v_o$ to the **non-inverting (**$+$**) input**. Positive feedback splits the single switching threshold into **two distinct threshold levels**—an **Upper Threshold Point (**$V_{\text{UTP}}$**)** for rising inputs and a **Lower Threshold Point (**$V_{\text{LTP}}$**)** for falling inputs—creating a clean **hysteresis loop**.

![Figure 24.2](./assets/Figure-24.2.png)
> *Figure 24.2: Regenerative Schmitt trigger circuits and hysteresis transfer characteristics (*$v_o$ *vs.* $v_{\text{in}}$*): (a) inverting Schmitt trigger with grounded reference showing clockwise hysteresis loop, and (b) non-inverting Schmitt trigger showing counter-clockwise hysteresis loop.*

### 1. Inverting Schmitt Trigger (Figure 24.2a)

* **Circuit:** Input $v_{\text{in}}(t)$ connects to the inverting ($-$) terminal; voltage divider $(R_1, R_2)$ feeds a fraction $\beta = \frac{R_1}{R_1 + R_2}$ of the saturated output $v_o \in \{+V_{\text{sat}}, -V_{\text{sat}}\}$ back to the non-inverting ($+$) terminal (with $R_1$ tied to ground or an offset reference $V_{\text{ref}}$).

* **Derivation of Threshold Voltages (for** $R_1$ **grounded):**

  1. Suppose initially $v_o = +V_{\text{sat}}$. The voltage divider sets the non-inverting threshold at:
     

     $$
     v_+ = +\beta V_{\text{sat}} = +\left(\frac{R_1}{R_1 + R_2}\right) V_{\text{sat}} \equiv V_{\text{UTP}}
     $$

     
     As $v_{\text{in}}$ rises, the output remains latched at $+V_{\text{sat}}$ until $v_{\text{in}}$ exceeds $V_{\text{UTP}}$, at which point regenerative positive feedback snaps $v_o$ abruptly to $-V_{\text{sat}}$.

  2. With $v_o = -V_{\text{sat}}$, the non-inverting threshold shifts downward to:
     

     $$
     v_+ = -\beta V_{\text{sat}} = -\left(\frac{R_1}{R_1 + R_2}\right) V_{\text{sat}} \equiv V_{\text{LTP}}
     $$

     
     As $v_{\text{in}}$ falls, the output remains latched at $-V_{\text{sat}}$ until $v_{\text{in}}$ drops below $V_{\text{LTP}}$, snapping $v_o$ back to $+V_{\text{sat}}$.

### 2. Non-Inverting Schmitt Trigger (Figure 24.2b)

* **Circuit:** Inverting ($-$) terminal is grounded ($v_- = 0\text{ V}$); input $v_{\text{in}}$ connects through $R_1$ and output $v_o$ connects through $R_2$ to the non-inverting ($+$) node.

* **Derivation of Threshold Voltages:** By superposition at the non-inverting node ($i_+ = 0$):
  

  $$
  v_+ = v_{\text{in}} \left(\frac{R_2}{R_1 + R_2}\right) + v_o \left(\frac{R_1}{R_1 + R_2}\right)
  $$

  
  Switching occurs whenever $v_+ = v_- = 0\text{ V}$:

  * When $v_o = -V_{\text{sat}}$, switching to $+V_{\text{sat}}$ occurs at the rising **Upper Threshold Point**:
    

    $$
    V_{\text{UTP}} = +\left(\frac{R_1}{R_2}\right) V_{\text{sat}}
    $$

  * When $v_o = +V_{\text{sat}}$, switching to $-V_{\text{sat}}$ occurs at the falling **Lower Threshold Point**:
    

    $$
    V_{\text{LTP}} = -\left(\frac{R_1}{R_2}\right) V_{\text{sat}}
    $$

    
    *(Note: Requires* $R_1 < R_2$ *so that* $\vert{}V_{\text{UTP}}\vert{} < V_{\text{sat}}$*.)*

## 24.3 Hysteresis Loop, UTP, LTP, and Noise Immunity

The **hysteresis voltage (dead-band width)** $V_H$ is defined as the voltage difference between the Upper Threshold Point and the Lower Threshold Point:

$$
V_H = V_{\text{UTP}} - V_{\text{LTP}}
$$

* **For Inverting Schmitt Trigger (symmetric** $\pm V_{\text{sat}}$**):**
  

  $$
  V_H = 2\beta V_{\text{sat}} = 2 \left(\frac{R_1}{R_1 + R_2}\right) V_{\text{sat}}
  $$

* **For Non-Inverting Schmitt Trigger (symmetric** $\pm V_{\text{sat}}$**):**
  

  $$
  V_H = 2 \left(\frac{R_1}{R_2}\right) V_{\text{sat}}
  $$

* **Center Voltage (**$V_{\text{ctr}}$**):** The midpoint of the hysteresis loop is $V_{\text{ctr}} = \frac{V_{\text{UTP}} + V_{\text{LTP}}}{2}$ (which equals $0\text{ V}$ for grounded reference, or shifts to $V_{\text{ctr}} = \frac{R_2}{R_1 + R_2} V_{\text{ref}}$ when $R_1$ is tied to $V_{\text{ref}}$).

### Noise Immunity Design Criterion

As long as the peak-to-peak amplitude of superimposed noise $V_{n(\text{pp})}$ is smaller than the hysteresis width ($V_{n(\text{pp})} < V_H$), a noisy crossing of $V_{\text{UTP}}$ immediately lowers the active threshold to $V_{\text{LTP}}$, preventing the noise from re-triggering the comparator and guaranteeing a single, clean output transition.


![Figure 24.8](./assets/Figure-24.8.png)
> *Figure 24.8: Schmitt trigger hysteresis transfer curve ($V_{out}$ vs. $V_{in}$) showing Upper Threshold Point (UTP), Lower Threshold Point (LTP), and noise immunity band.*

## 24.4 Window Detector (Two-Threshold Comparator)

A **window detector (window comparator)** indicates whether an input voltage $v_{\text{in}}(t)$ lies inside or outside a specified voltage window bounded by a lower threshold $V_L$ and an upper threshold $V_H$ ($V_L < V_H$):

1. **Architecture:** Uses **two open-collector/open-drain comparators** ($A_1, A_2$) whose outputs are wired together to a single pull-up resistor $R_P$ connected to $+V_{\text{CC}}$ (**wired-AND**):

   * **Upper Comparator (**$A_1$**):** $v_{\text{in}}$ applied to ($+$), $V_H$ applied to ($-$). Output pulls LOW if $v_{\text{in}} > V_H$.

   * **Lower Comparator (**$A_2$**):** $V_L$ applied to ($+$), $v_{\text{in}}$ applied to ($-$). Output pulls LOW if $v_{\text{in}} < V_L$.

2. **Output Logic:**
   

   $$
   v_o = \begin{cases} \text{HIGH } (+V_{CC}), & V_L < v_{\text{in}} < V_H \quad (\text{Inside Window}) \\ \text{LOW } (0\text{ V}), & v_{\text{in}} < V_L \text{ or } v_{\text{in}} > V_H \quad (\text{Outside Window}) \end{cases}
   $$


![Figure 24.9](./assets/Figure-24.9.png)
> *Figure 24.9: Op-amp window detector using two comparators and diode/logic ORing to detect whether $V_{in}$ lies inside $[V_L, V_H]$.*

## 24.5 Astable Multivibrator (Square-Wave Generator) Using Op-Amp

An **astable multivibrator** (free-running relaxation oscillator) has **no stable states**—it alternates continuously between $+V_{\text{sat}}$ and $-V_{\text{sat}}$, generating a periodic **square wave** at the output and an exponential **quasi-triangular wave** across its timing capacitor without requiring any external trigger pulse.

![Figure 24.3](./assets/Figure-24.3.png)
> *Figure 24.3: Op-amp astable multivibrator (square-wave generator): (a) circuit combining a positive-feedback Schmitt trigger (*$R_1, R_2$*) with a negative-feedback* $RC$ *timing network (*$R, C$*), and (b) steady-state capacitor voltage* $v_C(t)$ *oscillating between* $-\beta V_{\text{sat}}$ *and* $+\beta V_{\text{sat}}$ *alongside output square wave* $v_o(t)$*.*

### Circuit Operation and Period Derivation

The circuit combines an **inverting Schmitt trigger** (positive feedback divider $R_1, R_2$ with $\beta = \frac{R_1}{R_1 + R_2}$) and a **negative-feedback RC charging network** ($R$ from $v_o$ to $v_-$, capacitor $C$ from $v_-$ to ground):

1. **Positive Half-Period (**$v_o = +V_{\text{sat}}$**):**
   The non-inverting threshold sits at $V_{\text{UTP}} = +\beta V_{\text{sat}}$. Capacitor $C$ charges exponentially from its initial voltage $-\beta V_{\text{sat}}$ toward $+V_{\text{sat}}$ with time constant $\tau = RC$:
   

   $$
   v_C(t) = V_{\text{sat}} - \left( V_{\text{sat}} - (-\beta V_{\text{sat}}) \right) e^{-t / RC} = V_{\text{sat}} \left[ 1 - (1 + \beta) e^{-t / RC} \right]
   $$

2. **Switching Instant (**$t = T_1 = T/2$**):**
   At $t = T/2$, $v_C(t)$ reaches $V_{\text{UTP}} = +\beta V_{\text{sat}}$, flipping $v_o$ abruptly to $-V_{\text{sat}}$:
   

   $$
   \beta V_{\text{sat}} = V_{\text{sat}} \left[ 1 - (1 + \beta) e^{-T / (2RC)} \right] \implies (1 + \beta) e^{-T / (2RC)} = 1 - \beta
   $$

   
   Taking the natural logarithm of both sides:
   

   $$
   \frac{T}{2RC} = \ln\left( \frac{1 + \beta}{1 - \beta} \right) \implies T_1 = RC \ln\left( \frac{1 + \beta}{1 - \beta} \right)
   $$

3. **Total Oscillation Period (**$T$**) and Frequency (**$f_0$**):**
   By symmetry, the negative half-period $T_2$ (discharging from $+\beta V_{\text{sat}}$ down to $-\beta V_{\text{sat}}$) equals $T_1$, giving:
   

   $$
   T = T_1 + T_2 = 2 R C \ln\left( \frac{1 + \beta}{1 - \beta} \right) = 2 R C \ln\left( 1 + \frac{2 R_1}{R_2} \right)
   $$

   $$
   f_0 = \frac{1}{T} = \frac{1}{2 R C \ln\left( 1 + \frac{2 R_1}{R_2} \right)}
   $$

   
   *(Special Case: When* $R_1 = R_2$*,* $\beta = 0.5$*,* $\ln(3) \approx 1.0986$*, so* $T \approx 2.2\,RC$ *and* $f_0 \approx \frac{1}{2.2\,RC}$*.)*

## 24.6 Monostable Multivibrator (One-Shot) Using Op-Amp

A **monostable multivibrator (one-shot)** has **one stable state** ($v_o = +V_{\text{sat}}$) and **one quasi-stable state** ($v_o = -V_{\text{sat}}$). Upon receiving an external negative trigger pulse, it switches to $-V_{\text{sat}}$ for a precisely controlled pulse duration $T_p$ before automatically returning to $+V_{\text{sat}}$.

1. **Circuit Modification:** Built from the astable multivibrator by connecting a **clamping diode** $D_1$ across capacitor $C$ (anode to $v_-$, cathode to ground) and applying a differentiated negative trigger pulse via capacitor $C_t$ to $v_+$.

2. **Stable State:** With $v_o = +V_{\text{sat}}$, $C$ charges until $D_1$ turns ON and clamps $v_C = +V_\gamma \approx +0.7\text{ V}$. Since $v_+ = +\beta V_{\text{sat}} > V_\gamma$, the circuit remains indefinitely in $+V_{\text{sat}}$.

3. **Triggered Quasi-Stable Pulse (**$T_p$**):** A negative trigger spike momentarily pulls $v_+$ below $V_\gamma$, switching $v_o$ to $-V_{\text{sat}}$ ($v_+ = -\beta V_{\text{sat}}$) and reverse-biasing $D_1$. Capacitor $C$ discharges exponentially from $+V_\gamma$ toward $-V_{\text{sat}}$ until reaching $-\beta V_{\text{sat}}$ at $t = T_p$:
   

   $$
   T_p = R C \ln\left( \frac{1 + V_\gamma / V_{\text{sat}}}{1 - \beta} \right) \xrightarrow{V_\gamma \ll V_{\text{sat}}} R C \ln\left( \frac{1}{1 - \beta} \right) = R C \ln\left( 1 + \frac{R_1}{R_2} \right)
   $$

   
   *(For* $R_1 = R_2$*,* $\beta = 0.5 \implies T_p \approx 0.693\,RC$*.)*


![Figure 24.10](./assets/Figure-24.10.png)
> *Figure 24.10: Op-amp monostable multivibrator (one-shot) circuit and trigger/capacitor/output timing waveforms.*

## 24.7 Triangular Wave and Sawtooth Wave Generators

### 1. Two-Op-Amp Triangular-Wave Generator (Schmitt Trigger + Integrator Loop)

Whereas the single-op-amp astable produces an *exponential* capacitor waveform, cascading a **non-inverting Schmitt trigger** ($A_1$) and an **inverting Miller integrator** ($A_2$) in a closed loop generates a **precision linear triangular wave** ($v_{\text{tri}}$) alongside a **square wave** ($v_{\text{sq}}$).

![Figure 24.4](./assets/Figure-24.4.png)
> *Figure 24.4: Two-op-amp linear triangular- and square-wave generator: (a) closed loop combining a non-inverting Schmitt trigger (*$A_1$*) and an inverting Miller integrator (*$A_2$*), and (b) synchronized square-wave output* $v_{\text{sq}}(t)$ *and linear triangular output* $v_{\text{tri}}(t)$*.*

#### Derivation of Peak Amplitude and Frequency

1. **Peak Triangular Amplitude (**$V_{p,\text{tri}}$**):**
   The integrator output $v_{\text{tri}}(t)$ feeds the input of the non-inverting Schmitt trigger ($A_1$), whose switching thresholds are:
   

   $$
   V_{\text{UTP}} = +\left(\frac{R_1}{R_2}\right) V_{\text{sat}}, \qquad V_{\text{LTP}} = -\left(\frac{R_1}{R_2}\right) V_{\text{sat}}
   $$

   
   Hence, $v_{\text{tri}}(t)$ ramps linearly between $-V_{p,\text{tri}}$ and $+V_{p,\text{tri}}$ with peak amplitude:
   

   $$
   V_{p,\text{tri}} = \left(\frac{R_1}{R_2}\right) V_{\text{sat}}, \qquad V_{\text{pp,tri}} = 2 \left(\frac{R_1}{R_2}\right) V_{\text{sat}}
   $$

2. **Linear Ramp Rate and Oscillation Frequency (**$f_0$**):**
   During the half-period $T/2$ when $v_{\text{sq}} = -V_{\text{sat}}$, a constant current $I = \frac{V_{\text{sat}}}{R}$ charges capacitor $C$, causing $v_{\text{tri}}$ to ramp linearly upward by $\Delta v_{\text{tri}} = V_{\text{pp,tri}}$ at constant slope $\frac{dv_{\text{tri}}}{dt} = \frac{V_{\text{sat}}}{RC}$:
   

   $$
   \Delta v_{\text{tri}} = \left(\frac{V_{\text{sat}}}{RC}\right) \frac{T}{2} = 2 \left(\frac{R_1}{R_2}\right) V_{\text{sat}} \implies T = 4 R C \left(\frac{R_1}{R_2}\right)
   $$

   
   Inverting $T$ yields the exact **oscillation frequency**:
   

   $$
   f_0 = \frac{1}{T} = \frac{R_2}{4 R_1 R C}
   $$

### 2. Sawtooth Wave Generator (Asymmetric Duty-Cycle Ramp)

Replacing the single integrator resistor $R$ with two parallel branches containing oppositely oriented diodes ($R_{\text{charge}}$ with $D_1$, and $R_{\text{discharge}}$ with $D_2$, where $R_{\text{discharge}} \ll R_{\text{charge}}$) forces the capacitor to ramp slowly during $T_1 = 2 R_{\text{charge}} C (R_1/R_2)$ and fly back rapidly during $T_2 = 2 R_{\text{discharge}} C (R_1/R_2) \ll T_1$, converting the symmetric triangular wave into a **linear sawtooth sweep**.

## 24.8 Precision Rectifiers (Half-Wave and Full-Wave Super-Diodes)

Standard PN junction diodes cannot rectify weak signals smaller than $V_\gamma \approx 0.7\text{ V}$ (such as millivolt sensor outputs) and introduce a $0.7\text{ V}$ threshold offset on larger signals. Placing a diode **inside the negative-feedback loop** of an op-amp divides the effective diode threshold drop by the open-loop gain $A_{OL}$ ($\frac{0.7\text{ V}}{10^5} = 7\text{ }\mu\text{V}$), creating an **ideal "super-diode"** capable of rectifying microvolt signals with zero offset!

![Figure 24.5](./assets/Figure-24.5.png)
> *Figure 24.5: Op-amp precision rectifiers ("super-diodes"): (a) non-inverting precision half-wave rectifier with* $0\text{ V}$ *threshold, (b) non-saturating inverting precision half-wave rectifier using two steering diodes (*$D_1, D_2$*), and (c) precision full-wave rectifier (absolute-value circuit).*

### 1. Non-Inverting Precision Half-Wave Rectifier (Figure 24.5a)

* **Positive Input (**$v_{\text{in}} > 0$**):** The op-amp output $v_{oa}$ swings positive to $v_{\text{in}} + 0.7\text{ V}$, forward-biasing diode $D$ and closing the unity-gain feedback loop ($v_- = v_+ = v_{\text{in}}$):
  

  $$
  v_o(t) = v_{\text{in}}(t) \quad (v_{\text{in}} > 0)
  $$

* **Negative Input (**$v_{\text{in}} < 0$**):** The op-amp output $v_{oa}$ swings into negative saturation ($-V_{\text{sat}}$), reverse-biasing $D$ (open circuit), while $R_L$ pulls the output cleanly to $0\text{ V}$:
  

  $$
  v_o(t) = 0\text{ V} \quad (v_{\text{in}} < 0)
  $$

### 2. Non-Saturating Inverting Precision Half-Wave Rectifier (Figure 24.5b)

To prevent the op-amp from hitting saturation during the non-conducting half-cycle (which slows recovery due to slew-rate limits), two steering diodes ($D_1, D_2$) and feedback resistor $R_f$ are used:

* For $v_{\text{in}} > 0$: $D_1$ conducts and clamps the op-amp output at $-0.7\text{ V}$ (virtual ground $v_- = 0\text{ V}$), while $D_2$ is OFF, yielding $v_o = 0\text{ V}$ without saturation.

* For $v_{\text{in}} < 0$: $D_2$ conducts through $R_f$ and $D_1$ is OFF, yielding inverted half-wave output $v_o = -\left(\frac{R_f}{R_1}\right) v_{\text{in}} > 0$.

### 3. Precision Full-Wave Rectifier / Absolute-Value Circuit (Figure 24.5c)

Cascading the inverting half-wave rectifier ($A_1$, gain $-1$ for $v_{\text{in}} > 0$, output $0$ for $v_{\text{in}} < 0$) into a two-input inverting summing amplifier ($A_2$, summing $v_{\text{in}}$ with weight $-1$ and $v_{o1}$ with weight $-2$) produces:

$$
v_o(t) = -\left( v_{\text{in}} + 2 v_{o1} \right) = \begin{cases} -(v_{\text{in}} - 2 v_{\text{in}}) = +v_{\text{in}}, & v_{\text{in}} \ge 0 \\ -(v_{\text{in}} + 0) = -v_{\text{in}}, & v_{\text{in}} < 0 \end{cases} \implies v_o(t) = \vert{}v_{\text{in}}(t)\vert{}
$$

## 24.9 Precision Peak Detector and Clamper

1. **Precision Peak Detector:**
   Placing a hold capacitor $C_H$ at the output of a non-inverting precision half-wave rectifier (followed by a high-input-impedance op-amp voltage follower buffer) eliminates both the $0.7\text{ V}$ diode drop and capacitor discharge loading:
   

   $$
   v_o(t) = \max_{\tau \le t} v_{\text{in}}(\tau)
   $$

2. **Precision Clamper:**
   Connecting the diode of a passive RC clamper inside the negative-feedback loop of an op-amp (with the reference level $V_{\text{ref}}$ applied to the non-inverting terminal) pins the positive or negative waveform peak accurately to $V_{\text{ref}}$ without any $0.7\text{ V}$ diode offset error.


![Figure 24.11](./assets/Figure-24.11.png)
> *Figure 24.11: Precision op-amp peak detector and precision active diode clamper eliminating the $0.7\text{ V}$ diode drop error.*

## 24.10 Logarithmic and Antilogarithmic Amplifiers

By exploiting the exact exponential $I\text{-}V$ law of a Silicon PN junction or diode-connected BJT ($I_C = I_S e^{V_{BE}/V_T}$, valid over $6\text{ to }8$ decades of current in a BJT), op-amp circuits perform real-time **logarithmic compression** and **exponential expansion** (used in analog multipliers, RMS-to-DC converters, and dynamic range compressors).

![Figure 24.6](./assets/Figure-24.6.png)
> *Figure 24.6: Nonlinear analog function circuits using matched BJTs: (a) logarithmic amplifier with BJT in the feedback path, and (b) antilogarithmic (exponential) amplifier with BJT in the input path.*

### 1. Logarithmic Amplifier (Figure 24.6a)

* **Circuit:** Input voltage $v_{\text{in}} > 0$ connects through input resistor $R$ to the virtual ground ($v_- = 0\text{ V}$); a grounded-base NPN BJT $Q_1$ sits in the feedback path (collector at virtual ground $v_- = 0\text{ V}$, emitter at output $v_o$, so $V_{BE} = 0 - v_o = -v_o$).

* **Derivation:** Equating input resistor current $I_C = \frac{v_{\text{in}}}{R}$ to $I_S e^{V_{BE}/V_T} = I_S e^{-v_o / V_T}$ and solving for $v_o$:
  

  $$
  v_o = -V_T \ln\left( \frac{v_{\text{in}}}{I_S R} \right) \quad (v_{\text{in}} > 0)
  $$

  
  *(Practical log amplifiers use a second matched BJT and PTC resistor to cancel temperature variations in* $I_S$ *and* $V_T$*.)*

### 2. Antilogarithmic (Exponential) Amplifier (Figure 24.6b)

* **Circuit:** Swapping the positions of the BJT and resistor places $Q_1$ in the input path ($v_{\text{in}} < 0$ applied to the emitter, base grounded, collector at virtual ground $v_- = 0\text{ V} \implies V_{BE} = -v_{\text{in}} > 0$) and feedback resistor $R_f$ in the feedback loop. Because collector current $I_C$ flows into the NPN collector from node $v_-$, KCL at virtual ground requires $R_f$ to source $I_C$ from the output node $v_o$, giving a positive exponential output:
  

  $$
  v_o = +I_C R_f = +I_S R_f e^{-v_{\text{in}} / V_T} \quad (v_{\text{in}} < 0)
  $$

## 24.11 555 Timer IC: Internal Block Diagram, Astable and Monostable Modes

The **555 Timer IC** is a mixed-signal monolithic precision timing circuit capable of generating accurate time delays (monostable mode) and free-running square-wave oscillations (astable mode) from microseconds to hours, independent of supply voltage variations ($V_{CC} \in [4.5\text{ V}, 16\text{ V}]$).

![Figure 24.7](./assets/Figure-24.7.png)
> *Figure 24.7: 555 Timer IC: (a) internal functional block diagram showing the three* $5\text{ k}\Omega$ *voltage-divider resistors, upper and lower comparators, SR flip-flop, discharge transistor* $Q_d$*, and high-current output buffer; (b) monostable (one-shot) connection; and (c) astable (free-running oscillator) connection and capacitor waveforms.*

### 1. Internal Architecture (Figure 24.7a)

1. **Precision Three-Resistor Voltage Divider (**$5\text{ k}\Omega\text{–}5\text{ k}\Omega\text{–}5\text{ k}\Omega$**):** Connected between $+V_{CC}$ (Pin 8) and GND (Pin 1), establishing two exact ratiometric reference thresholds:

   * **Upper Threshold Reference (**$V_{\text{TH}}$**):** $\frac{2}{3} V_{CC}$ (fed to inverting pin of Upper Comparator 1).

   * **Lower Trigger Reference (**$V_{\text{TR}}$**):** $\frac{1}{3} V_{CC}$ (fed to non-inverting pin of Lower Comparator 2).

2. **Two Voltage Comparators:**

   * **Threshold Comparator (Pin 6):** Sets the SR flip-flop ($Q = 1$, output Pin 3 LOW) whenever $V_{\text{TH}} > \frac{2}{3} V_{CC}$.

   * **Trigger Comparator (Pin 2):** Resets the SR flip-flop ($Q = 0$, output Pin 3 HIGH) whenever $V_{\text{TR}} < \frac{1}{3} V_{CC}$.

3. **SR Flip-Flop, Discharge Transistor (**$Q_d$**), and Output Stage:**

   * When $Q = 1$: Output Pin 3 is **LOW** ($\approx 0\text{ V}$), and open-collector **Discharge Transistor** $Q_d$ (Pin 7) turns **ON** (shorting Pin 7 to ground).

   * When $Q = 0$: Output Pin 3 is **HIGH** ($\approx V_{CC}$), and Discharge Transistor $Q_d$ turns **OFF** (open circuit).

### 2. Monostable (One-Shot) Mode (Figure 24.7b)

* **Connections:** Resistor $R_A$ connects from $+V_{CC}$ to Pin 7 (Discharge) and Pin 6 (Threshold); timing capacitor $C$ connects from Pins 6 & 7 to GND.

* **Pulse Width Derivation:** When a negative trigger pulse ($< \frac{1}{3} V_{CC}$) hits Pin 2, output Pin 3 goes HIGH and $Q_d$ turns OFF. Capacitor $C$ charges from $0\text{ V}$ toward $+V_{CC}$ with time constant $\tau = R_A C$ until reaching $\frac{2}{3} V_{CC}$ at $t = T_p$:
  

  $$
  \frac{2}{3} V_{CC} = V_{CC} \left( 1 - e^{-T_p / (R_A C)} \right) \implies e^{-T_p / (R_A C)} = \frac{1}{3}
  $$

  $$
  T_p = R_A C \ln(3) \approx 1.0986\,R_A C \approx 1.1\,R_A C
  $$

### 3. Astable (Free-Running Oscillator) Mode (Figure 24.7c)

* **Connections:** $R_A$ connects between $+V_{CC}$ and Pin 7; $R_B$ connects between Pin 7 and Pins 2 & 6; capacitor $C$ connects from Pins 2 & 6 to GND. In steady state, $v_C(t)$ oscillates continuously between $\frac{1}{3} V_{CC}$ and $\frac{2}{3} V_{CC}$.

* **Charging Interval (**$t_{\text{HIGH}}$**, Output HIGH):** $Q_d$ is OFF; $C$ charges from $\frac{1}{3} V_{CC}$ to $\frac{2}{3} V_{CC}$ through $(R_A + R_B)$:
  

  $$
  t_{\text{HIGH}} = (R_A + R_B) C \ln(2) \approx 0.693 (R_A + R_B) C
  $$

* **Discharging Interval (**$t_{\text{LOW}}$**, Output LOW):** $Q_d$ is ON; $C$ discharges from $\frac{2}{3} V_{CC}$ down to $\frac{1}{3} V_{CC}$ through $R_B$ alone:
  

  $$
  t_{\text{LOW}} = R_B C \ln(2) \approx 0.693 R_B C
  $$

* **Total Period (**$T$**), Frequency (**$f_0$**), and Duty Cycle (**$D$**):**
  

  $$
  T = t_{\text{HIGH}} + t_{\text{LOW}} = 0.693 (R_A + 2 R_B) C, \qquad f_0 = \frac{1}{T} = \frac{1.44}{(R_A + 2 R_B) C}
  $$

  $$
  \text{Duty Cycle } D = \frac{t_{\text{HIGH}}}{T} \times 100\% = \left( \frac{R_A + R_B}{R_A + 2 R_B} \right) \times 100\% > 50\%
  $$

  
  *(Note: In the standard circuit,* $D$ *is always strictly greater than* $50\%$*; placing a bypass diode in parallel with* $R_B$ *allows charging through* $R_A$ *alone and discharging through* $R_B$ *alone, enabling* $D \le 50\%$*.)*

## 24.12 Analog Multiplier and Its Applications

An **analog multiplier** produces an output voltage proportional to the instantaneous product of two analog input voltages $v_x$ and $v_y$:

$$v_o = K \, v_x v_y = \frac{v_x v_y}{V_{\text{ref}}}$$

where $K = 1/V_{\text{ref}}$ is the scale factor (typically $K = 0.1\text{ V}^{-1}$, corresponding to $V_{\text{ref}} = 10\text{ V}$).

### 1. Realization Principles and Quadrants

* **Log-Antilog Multiplier (One-Quadrant):** Sums the outputs of two logarithmic amplifiers ($\ln v_x + \ln v_y = \ln(v_x v_y)$) and passes the sum through an antilogarithmic amplifier. Restricted to unipolar inputs ($v_x > 0, v_y > 0$).
* **Variable-Transconductance (Gilbert Cell) Multiplier (Four-Quadrant):** Uses a cross-coupled differential BJT pair whose tail current is linearly modulated by $v_y$ while $v_x$ drives the differential bases (with pre-distortion diodes to linearize the $\tanh$ transfer function). Operates across all four polarity quadrants of $(v_x, v_y)$ with wide bandwidth (e.g., AD633, MPY634).

### 2. Key Signal-Processing Applications

1. **Squaring and Frequency Doubling:** Tying both inputs together ($v_x = v_y = v_{\text{in}}$) yields $v_o = K v_{\text{in}}^2$. For a sinusoidal input $v_{\text{in}}(t) = V_m \cos(\omega t)$:
   $$v_o(t) = K V_m^2 \cos^2(\omega t) = \frac{K V_m^2}{2}\bigl[1 + \cos(2\omega t)\bigr]$$
   Removing the DC term with a coupling capacitor yields a pure second-harmonic sinusoid at $2\omega$.
2. **Analog Division:** Placing a multiplier in the negative-feedback path of an op-amp (with $v_z$ applied through $R$ to $v_-$, multiplier output $K v_x v_o$ fed back through $R$ to $v_-$, and $v_+ = 0\text{ V}$) forces $v_z + K v_x v_o = 0$:
   $$v_o = -\frac{v_z}{K v_x} \qquad (v_x > 0 \text{ to maintain negative feedback})$$
3. **Square-Root Extraction:** Connecting a squarer ($v_x = v_y = v_o$) in the negative-feedback path of an inverting op-amp (with a blocking diode to prevent latch-up to the wrong polarity) forces $v_z + K v_o^2 = 0$:
   $$v_o = -\sqrt{\frac{-v_z}{K}} \qquad (v_z < 0)$$
4. **Phase Detection and AM Modulation:** Multiplying two equal-frequency sinusoids $V_1 \cos(\omega t)$ and $V_2 \cos(\omega t + \phi)$ yields a DC component $\frac{K V_1 V_2}{2}\cos\phi$ proportional to phase error after low-pass filtering; multiplying a baseband message $m(t)$ by a carrier $\cos(\omega_c t)$ produces DSB-SC amplitude modulation.

## 24.13 Phase-Locked Loop (PLL 565 IC)

A **Phase-Locked Loop (PLL)** is a negative-feedback closed-loop control system that synchronizes the frequency and phase of an internal **Voltage-Controlled Oscillator (VCO)** to an incoming reference signal $v_i(t)$.

### 1. Functional Block Diagram

A monolithic PLL (such as the classic **NE/LM565**) consists of three cascaded blocks in a feedback loop:

1. **Phase Detector (PD):** Compares the input frequency/phase $f_i$ against the VCO output $f_o$ (typically via an analog multiplier or balanced switching mixer), generating an error voltage containing a low-frequency phase-difference term and a high-frequency sum component ($f_i + f_o$).
2. **Low-Pass Filter (LPF):** Suppresses the high-frequency ripple and noise, passing only the slowly varying DC **control voltage** $v_c(t)$ to the VCO. The LPF bandwidth directly governs dynamic capture behavior and noise rejection.
3. **Voltage-Controlled Oscillator (VCO):** Oscillates at an instantaneous frequency $f_o = f_{\text{free}} + K_v v_c$, shifting its frequency until $f_o = f_i$ with a small steady-state phase offset.

### 2. Operating States, Free-Running Frequency, Lock Range, and Capture Range

A PLL operates in three regimes: **free-running** (no input or input far outside range), **capture** (acquiring lock), and **phase-locked** (tracking $f_i = f_o$). For the **565 PLL IC** powered by dual supplies $\pm V_S$ (total supply span $V = (+V_S) - (-V_S)$) with external timing components $R_1, C_1$ and loop filter capacitor $C_2$ (with internal $R_2 = 3.6\text{ k}\Omega$):

* **Free-Running VCO Frequency ($f_{\text{out}}$):**
  $$f_{\text{out}} \approx \frac{1.2}{4 R_1 C_1} = \frac{0.3}{R_1 C_1}$$
* **Lock Range ($\Delta f_L$):** The maximum frequency band around $f_{\text{out}}$ over which an *already locked* PLL maintains tracking (determined purely by the DC loop gain, independent of $C_2$):
  $$\Delta f_L = \pm \frac{8 f_{\text{out}}}{V}$$
* **Capture Range ($\Delta f_C$):** The narrower frequency band around $f_{\text{out}}$ within which an *initially unlocked* PLL can acquire lock (reduced by the LPF attenuation of the beat frequency $|f_i - f_{\text{out}}|$):
  $$\Delta f_C = \pm \frac{1}{2\pi}\sqrt{\frac{2\pi \, f_L}{R_2 C_2}}, \qquad \Delta f_C \le \Delta f_L$$

> [!important] Key Fact
> The **capture range is always less than or equal to the lock range** ($\Delta f_C \le \Delta f_L$). Narrowing the LPF ($C_2$ larger) improves noise immunity and output spectral purity, at the expense of a smaller capture range and slower pull-in time.

### 3. Major Applications

* **FM Demodulation:** When locked to an FM carrier $f_i(t) = f_c + k_f m(t)$, the VCO frequency tracks $f_i(t)$ linearly, so the LPF control voltage $v_c(t) = \frac{f_i(t) - f_c}{K_v}$ directly recovers the original baseband message $m(t)$.
* **FSK Demodulation:** Shifts in carrier frequency between mark ($f_1$) and space ($f_2$) produce two distinct DC levels at $v_c(t)$, which a comparator converts cleanly into binary logic levels.
* **Frequency Synthesis (Multiplication):** Inserting a digital $\div N$ frequency divider between the VCO output and the phase detector forces $f_{\text{VCO}}/N = f_{\text{ref}}$, locking the VCO to an exact integer multiple $f_{\text{VCO}} = N f_{\text{ref}}$ of a crystal reference.

## 24.14 Voltage Regulators: Linear ICs (78xx/79xx, LM317) and SMPS Principles

A **voltage regulator** maintains a constant DC output voltage $V_o$ despite variations in unregulated input supply voltage $V_{\text{in}}$ and load current $I_L$. Key performance metrics are:

$$\text{Line Regulation} = \frac{\Delta V_o}{\Delta V_{\text{in}}}, \qquad \text{Load Regulation} = \frac{V_{o,\text{NL}} - V_{o,\text{FL}}}{V_{o,\text{FL}}} \times 100\%, \qquad R_o = -\frac{\Delta V_o}{\Delta I_L}$$

### 1. Linear IC Voltage Regulators

Linear series regulators use a **series pass transistor** driven by an internal error amplifier comparing a divided fraction of $V_o$ against a temperature-compensated **bandgap reference** ($V_{\text{ref}} \approx 1.25\text{ V}$), along with built-in current limiting and thermal shutdown.

* **Fixed Three-Terminal Regulators (`78xx` / `79xx` Series):**
  * `78xx` supplies fixed **positive** voltages ($+05\text{ V}, +09\text{ V}, +12\text{ V}, +15\text{ V}, +24\text{ V}$); `79xx` supplies fixed **negative** voltages ($-05\text{ V}$ to $-24\text{ V}$).
  * Requires $V_{\text{in}} \ge V_o + V_{\text{DO}}$, where $V_{\text{DO}} \approx 2\text{ V}$ is the **dropout voltage** (Low-Dropout or **LDO** regulators replace the NPN Darlington pass element with a PNP/PMOS transistor to reduce $V_{\text{DO}}$ to $0.1\text{–}0.5\text{ V}$).
* **Adjustable Three-Terminal Regulator (`LM317`):**
  Maintains a fixed $V_{\text{ref}} = 1.25\text{ V}$ between its `OUT` and `ADJ` pins using an external resistor divider ($R_1$ from `OUT` to `ADJ`, $R_2$ from `ADJ` to GND):
  $$V_o = V_{\text{ref}}\left(1 + \frac{R_2}{R_1}\right) + I_{\text{adj}} R_2 \approx 1.25\left(1 + \frac{R_2}{R_1}\right)$$
  where $I_{\text{adj}} \approx 50\text{ }\mu\text{A}$ is kept negligible by choosing $R_1 \approx 120\text{–}240\text{ }\Omega$.
* **Power Dissipation and Efficiency Limit:** Because the pass transistor conducts the full load current continuously in its active region, it dissipates $P_D = (V_{\text{in}} - V_o) I_L$, capping ideal linear efficiency at:
  $$\eta_{\text{linear}} \le \frac{V_o}{V_{\text{in}}}$$

### 2. Switched-Mode Power Supply (SMPS) Principles

Instead of dropping excess voltage across a dissipative active transistor, an **SMPS** operates a power MOSFET strictly as a **high-frequency switch** (either fully ON with $v_{DS} \approx 0$ or fully OFF with $i_D \approx 0$) driven by a **Pulse-Width Modulation (PWM)** controller of duty cycle $D = t_{\text{ON}} / T_s \in (0, 1)$, followed by a lossless reactive $LC$ energy-storage filter and freewheeling diode (or synchronous rectifier).

Applying **inductor volt-second balance** ($\langle v_L \rangle = 0$ over one switching period $T_s$) in **Continuous Conduction Mode (CCM)** yields the ideal DC conversion ratios for the three fundamental non-isolated topologies:

| Topology | Voltage Conversion Function | Ideal CCM Transfer Ratio $V_o / V_{\text{in}}$ | Polarity |
| :--- | :--- | :---: | :---: |
| **Buck (Step-Down)** | $V_o < V_{\text{in}}$ | $D$ | Non-inverting |
| **Boost (Step-Up)** | $V_o > V_{\text{in}}$ | $\dfrac{1}{1 - D}$ | Non-inverting |
| **Buck-Boost** | $V_o < V_{\text{in}}$ or $V_o > V_{\text{in}}$ | $-\dfrac{D}{1 - D}$ | Inverting |

### 3. Linear Regulator vs. SMPS Trade-Offs

| Parameter | Linear Regulator (`78xx` / `LM317` / LDO) | Switched-Mode Power Supply (SMPS) |
| :--- | :--- | :--- |
| **Efficiency** | Low when $V_{\text{in}} \gg V_o$ ($\eta \le V_o / V_{\text{in}}$) | High ($80\%\text{–}96\%$) across wide load/line ranges |
| **Output Voltage Range** | Step-down only ($V_o \le V_{\text{in}} - V_{\text{DO}}$) | Step-down, step-up, or inverting |
| **Output Noise & EMI** | Ultra-low ripple, zero switching EMI | Switching ripple and radiated/conducted EMI |
| **Thermal & Size** | Large heatsink required at high $I_L$ | Compact magnetics at high $f_s$, minimal heat |
| **Typical Use** | Low-noise analog/RF rails, post-regulation | Battery power, high-current digital/CPU rails |

---

[[INDEX|← Syllabus]] | [[23-Operational-Amplifier-Fundamentals-and-Linear-IC-Applications|← Previous]] | End → | [[CHEATSHEET|Cheat Sheet]]
