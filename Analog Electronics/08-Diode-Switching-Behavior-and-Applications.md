---
subject: "Analog Electronics"
topic: 8
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[07-Zener-Diode-Circuits|← Previous]] | [[09-BJT-Device-Operation-and-Models|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 8. Diode Switching Behavior and Applications

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Diode Switching and Applications))
    Switching Transients
      Turn-On and Turn-Off Transients
      Storage Time and Reverse Recovery Time
      High-Frequency Rectifier Losses
      Schottky Majority-Carrier Advantage
    Power and Protection Circuits
      Diode Electronic Switch
      Diode OR-ing Power Multiplexer
      Reverse-Polarity Protection
      Freewheeling Flyback Diode
      Voltage Limiter and Surge Clamp
    Signal Detection and Sensing
      Peak Detector
      Envelope AM Detector
      Diode Temperature Sensor
```

## 8.1 Diode Switching Transient (Turn-On and Turn-Off)

In pulse, digital, and high-frequency power-switching circuits, a diode is driven abruptly between forward conduction and reverse blocking states by a step voltage source $v_{\text{in}}(t)$ through a series current-limiting resistor $R$. Because excess minority carriers must be injected into or removed from the neutral semiconductor regions, the diode cannot transition instantaneously between ON and OFF states.

![Figure 8.1](./assets/Figure-8.1.png)
> *Figure 8.1: Diode switching transient waveforms driven by a step input switching from $+V_F$ to $-V_R$ at $t = t_0$: (a) test circuit, (b) diode current $i_D(t)$ showing forward current $I_F$, reverse recovery current spike $-I_R$, storage phase $t_s$, and transition phase $t_t$, and (c) diode terminal voltage $v_D(t)$ showing forward overshoot $V_{\text{fr}}$ at turn-on and delayed reverse blocking after $t_s$.*

### 1. Turn-On Transient (OFF $\to$ ON)
Suppose the diode is initially OFF ($v_D \le 0$) and at $t = 0$ a forward step voltage $+V_F$ is applied through resistor $R$:
- Immediately at $t = 0^+$, the neutral semiconductor bulk regions have low conductivity (no excess carriers have yet diffused across the junction), and the depletion capacitance $C_j$ must be charged from reverse voltage to forward voltage.
- Consequently, the diode voltage momentarily overshoots its steady-state forward drop $V_\gamma$ to a **peak forward recovery voltage** $V_{\text{fr}}$ before decaying exponentially to $V_\gamma$ within the **forward recovery time** $t_{\text{fr}}$ (typically nanoseconds).

### 2. Turn-Off Transient (ON $\to$ OFF)
Suppose the diode has been conducting a steady forward current $I_F = \frac{V_F - V_\gamma}{R}$ long enough to establish a steady-state stored excess minority charge $Q_s = \tau_T I_F$ near the junction. At $t = t_0$, the input steps abruptly from $+V_F$ to $-V_R$:
- Because $Q_s > 0$ is still present at the junction edges, the PN junction remains **forward-biased** ($v_D \approx +V_\gamma$) even though the external source is negative!
- With $v_D$ pinned near $+V_\gamma$, KVL forces a large **reverse recovery current** $I_R$ to flow backward through the diode:
  $$I_R = \frac{V_R + V_\gamma}{R} \approx \frac{V_R}{R}$$
- Only after this reverse current sweeps out and recombines the stored minority charge does the junction become reverse-biased and begin blocking voltage.

---

## 8.2 Reverse Recovery Time and Storage Time

The turn-off transient is divided into two consecutive intervals whose sum equals the **reverse recovery time** $t_{rr}$:

$$t_{rr} = t_s + t_t$$

### 1. Storage Time ($t_s$)
- **Definition:** The time interval from $t = t_0$ (when the external bias reverses) until the excess minority-carrier concentration at the depletion-layer boundary drops to zero and the diode begins to block reverse voltage ($v_D$ crosses zero).
- **Governing Charge-Control Equation:** Starting from the fundamental charge-control differential equation for stored excess minority charge $q(t)$:
  $$\frac{dq(t)}{dt} + \frac{q(t)}{\tau_T} = i_D(t)$$
  With initial condition $q(0) = \tau_T I_F$ and constant reverse current $i_D(t) = -I_R$ for $0 < t < t_s$, the solution is:
  $$q(t) = \tau_T \left[ -I_R + (I_F + I_R) e^{-t / \tau_T} \right]$$
  Setting $q(t_s) = 0$ and solving for the **storage time** $t_s$ yields:
  $$t_s = \tau_T \ln\left( 1 + \frac{I_F}{I_R} \right)$$
  where $\tau_T$ is the effective carrier recombination lifetime (transit time).

### 2. Transition (Fall) Time ($t_t$)
- **Definition:** The time interval after $t_s$ required for the reverse current to decay from $-I_R$ back to a specified small fraction (typically $10\%$ or $25\%$) of $I_R$ while the depletion capacitance $C_j$ charges to $-V_R$:
  $$t_t \approx 2.2\,R C_j \quad (\text{or } R_{\text{eff}} C_j)$$
- **Softness Factor ($S$):** Defined as $S = \frac{t_t}{t_s}$. **Soft-recovery diodes** ($S \ge 1$) decay smoothly without abrupt $di/dt$ snaps that would otherwise excite parasitic inductive voltage ringing ($L \frac{di}{dt}$).

### 3. Reverse Recovery Charge ($Q_{rr}$)
The total charge swept out during turn-off is the area under the negative current pulse:

$$Q_{rr} \approx \frac{1}{2} I_{RM} \, t_{rr}$$

where $I_{RM}$ is the peak reverse recovery current. Standard switching diodes (e.g., 1N4148) have $t_{rr} \approx 4\text{ ns}$, fast-recovery rectifiers have $t_{rr} \approx 50\text{–}500\text{ ns}$, and standard $50/60\text{ Hz}$ power rectifiers (e.g., 1N4007) have $t_{rr} \approx 2\text{–}30\text{ }\mu\text{s}$.

---


![Figure 8.4](./assets/Figure-8.4.png)
> *Figure 8.4: Diode reverse-recovery current waveform illustrating storage time $t_s$, transition time $t_t$, total $t_{rr} = t_s + t_t$, and peak reverse current $I_{RM}$.*

## 8.3 Effect of Reverse Recovery on Rectifiers at High Frequency

When a standard PN rectifier diode with a long reverse recovery time $t_{rr}$ operates at high switching frequencies (such as in switched-mode power supplies at $50\text{ kHz}\text{–}1\text{ MHz}$, where period $T = 1\text{–}20\text{ }\mu\text{s}$), severe performance degradation occurs:

1. **Failure to Block Negative Half-Cycles:** If $t_{rr}$ becomes comparable to a significant fraction of the half-period $T/2$, the diode remains conductive well into the reverse half-cycle, allowing substantial reverse current to flow back into the source and destroying rectification efficiency.
2. **Shoot-Through Current Spikes:** In synchronous or bridge topologies, delayed turn-off causes momentarily overlapping conduction between complementary switches, creating severe current spikes and electromagnetic interference (EMI).
3. **Excessive Switching Power Dissipation:** During the transition interval $t_t$, the diode simultaneously sustains high reverse voltage (rising toward $V_R$) and large reverse current ($I_{RM}$), generating switching power loss proportional to switching frequency $f_{\text{sw}}$:
   $$P_{\text{sw}} \approx \frac{1}{2} V_R I_{RM} t_t f_{\text{sw}} \approx Q_{rr} V_R f_{\text{sw}}$$
   At high $f_{\text{sw}}$, $P_{\text{sw}}$ rapidly causes thermal overheating and device destruction.

---

## 8.4 Schottky Advantage in Switching

As established in Section 2.1, a **Schottky barrier diode** conducts via majority carriers (electrons injected from $n$-type semiconductor into metal) rather than minority-carrier injection:

- **Zero Minority-Carrier Storage ($Q_s \approx 0 \implies t_s \approx 0$):** Because no minority carriers accumulate in the neutral regions during forward conduction, there is no storage phase when bias reverses.
- **Capacitive-Only Recovery:** Turn-off speed is limited solely by the rapid charging of the small junction depletion capacitance $C_j$, yielding sub-nanosecond to few-nanosecond recovery times ($t_{rr} < 1\text{–}5\text{ ns}$) and negligible $Q_{rr}$.
- **Combined Efficiency Gain:** Eliminating $P_{\text{sw}}$ while simultaneously lowering forward conduction drop ($V_F \approx 0.2\text{–}0.4\text{ V}$ vs $0.7\text{ V}$) makes Schottky diodes mandatory in high-frequency SMPS output rectifiers and freewheeling paths.

---

## 8.5 Diode as a Switch

A diode functions as an **electronically controlled two-state switch** whose state is governed by the polarity of an external control voltage $V_{\text{ctrl}}$ relative to the signal path:

- **Closed Switch (ON State):** Applying a forward bias current $I_F > 0$ presents a low incremental impedance $r_d = \frac{\eta V_T}{I_F}$ (typically a few ohms) to small superimposed AC signals, passing the signal from input to output.
- **Open Switch (OFF State):** Applying a reverse bias voltage $V_R > 0$ opens the DC path ($I_D \approx 0$), isolating input from output up to frequencies limited by parasitic shunt capacitance $C_j$.

**Applications:** RF/IF signal routing, balanced diode ring mixers, analog sampling gates, and PIN-diode antenna switches.

---


![Figure 8.7](./assets/Figure-8.7.png)
> *Figure 8.7: Diode-resistor AND and OR logic gate circuits demonstrating diode switching states.*

## 8.6 Diode OR-ing of Power Sources

**Diode OR-ing** combines two or more independent DC power supplies (e.g., a primary AC-DC adapter $V_1$ and a backup battery $V_2$) to feed a common critical load without allowing either source to back-feed current into the other.

![Figure 8.2](./assets/Figure-8.2.png)
> *Figure 8.2: Power-supply protection and routing circuits: (a) diode OR-ing network combining main supply $V_1$ and backup battery $V_2$ into a common load, (b) series and shunt reverse-polarity protection topologies, and (c) freewheeling (flyback) diode $D_{\text{FW}}$ placed across a switched inductive load.*

### Operating Principle
Two diodes $D_1$ and $D_2$ have their anodes connected to $V_1$ and $V_2$, respectively, and their cathodes tied together at the load node $V_L$:
1. **Automatic Highest-Voltage Selection:** The source with the higher terminal voltage forward-biases its diode and supplies the load at:
   $$V_L = \max(V_1, V_2) - V_\gamma$$
2. **Reverse-Current Isolation:** If $V_1 > V_2$ (e.g., $V_1 = 12\text{ V}$ adapter, $V_2 = 9\text{ V}$ battery), $D_1$ conducts and holds $V_L \approx 11.3\text{ V}$. Diode $D_2$ is reverse-biased by $9\text{ V} - 11.3\text{ V} = -2.3\text{ V}$, preventing the adapter from overcharging or damaging the battery.
3. **Seamless Failover:** If $V_1$ fails or drops below $V_2$, $D_2$ automatically takes over load current delivery with zero interruption. *(Schottky diodes are preferred to minimize the $I_L V_\gamma$ power loss.)*

---

## 8.7 Reverse-Polarity Protection

Accidentally connecting a DC power supply or battery backward ($-V_{CC}$ instead of $+V_{CC}$) can destroy integrated circuits and polarized electrolytic capacitors. Diodes provide two simple protection topologies:

1. **Series Diode Protection:**
   - A single diode $D$ is placed in series with the positive supply line.
   - Under normal polarity, $D$ conducts ($V_{\text{load}} = V_{\text{in}} - V_\gamma$); under reversed polarity, $D$ is reverse-biased and blocks all current ($I_{\text{load}} = 0$).
   - **Trade-Off:** Continuous forward voltage drop $V_\gamma$ and steady power dissipation $P_D = I_{\text{load}} V_\gamma$.
2. **Shunt (Crowbar) Diode + Fuse Protection:**
   - A fuse $F$ is placed in series with the input line, followed by a reverse-biased shunt diode $D$ across the load rails.
   - Under normal polarity, $D$ is OFF and introduces **zero voltage drop or power loss**.
   - Under reversed polarity, $D$ becomes heavily forward-biased, clamping the reverse load voltage to $-V_\gamma$ ($\approx -0.7\text{ V}$) while drawing a large fault current that blows the fuse $F$.

---

## 8.8 Freewheeling (Flyback) Diode across Inductive Loads

When a mechanical switch or transistor interrupts current $I_0$ flowing through an inductive load (such as a relay coil, solenoid, or DC motor winding of inductance $L$), the inductor resists the sudden drop in current by generating a massive counter-EMF spike:

$$v_L = L \frac{di_L}{dt}$$

Because $\frac{di_L}{dt} \to -\infty$ when the switch opens abruptly, $v_L$ spikes to hundreds or thousands of volts with reversed polarity, causing destructive arcing across switch contacts or avalanche breakdown of the switching transistor.

### Freewheeling Diode Operation
Connecting a **freewheeling (flyback / snubber) diode** $D_{\text{FW}}$ in **anti-parallel** across the inductive load (cathode to $+V_{CC}$, anode to the switched node):
- **Switch Closed (ON):** $D_{\text{FW}}$ is reverse-biased by $V_{CC}$ ($I_D = 0$) and has no effect on normal operation.
- **Switch Opened (OFF):** As the inductor voltage reverses polarity to maintain downward current $I_0$, $D_{\text{FW}}$ immediately turns **ON**, providing a closed local loop for the inductive current to circulate and decay exponentially with time constant $\tau = \frac{L}{R_{\text{coil}}}$:
  $$i_L(t) = I_0 e^{-t / \tau}$$
- **Voltage Clamping:** The peak voltage across the switch is safely clamped to:
  $$V_{\text{switch,max}} = V_{CC} + V_\gamma$$
- **Rating Rule:** $D_{\text{FW}}$ must have a forward surge current rating $I_{\text{FSM}} \ge I_0$ and a reverse voltage rating $\text{PIV} > V_{CC}$.

---


![Figure 8.5](./assets/Figure-8.5.png)
> *Figure 8.5: Diode protection circuits: (a) series/shunt reverse-polarity protection, and (b) freewheeling (flyback) diode clamping inductive kickback across a switched relay/inductor.*

## 8.9 Diode Voltage Limiter and Surge Protection

To protect sensitive analog or digital IC input pins against overvoltage transients, electrostatic discharge (ESD), and inductive kickback, **dual rail-clamping diodes** ($D_1, D_2$) are connected between the signal line and the power supply rails ($+V_{DD}$ and $\text{GND}$), preceded by a series current-limiting resistor $R_S$:

- **Normal Signal Range ($0 \le v_{\text{in}} \le V_{DD}$):** Both $D_1$ (to $+V_{DD}$) and $D_2$ (to $\text{GND}$) are reverse-biased (OFF), presenting only tiny junction capacitance ($C_j \approx 1\text{–}4\text{ pF}$) to the signal.
- **Positive Overvoltage ($v_{\text{in}} > V_{DD} + V_\gamma$):** $D_1$ turns ON and diverts excess surge current into the $+V_{DD}$ rail, clamping the IC pin voltage to $V_{DD} + V_\gamma$.
- **Negative Undervoltage ($v_{\text{in}} < -V_\gamma$):** $D_2$ turns ON and clamps the IC pin voltage to $-V_\gamma$.

---

## 8.10 Peak Detector (Diode and Capacitor)

A **peak detector** measures and holds the maximum positive (or negative) peak voltage reached by an arbitrary time-varying input waveform $v_{\text{in}}(t)$.

![Figure 8.3](./assets/Figure-8.3.png)
> *Figure 8.3: Signal detection circuits: (a) positive peak detector circuit and stepped hold output waveform tracking successive rising peaks of $v_{\text{in}}(t)$, and (b) AM envelope detector circuit with parallel $R_L C$ discharge network recovering the low-frequency modulation envelope $m(t)$.*

### Circuit and Operation
Consists of a series diode $D$ charging a low-leakage **hold capacitor** $C_H$ (with an optional high-impedance bleed resistor $R_L \to \infty$ or reset switch across $C_H$):
1. **Tracking Mode ($v_{\text{in}}(t) > v_C(t) + V_\gamma$):** Whenever the input exceeds the previously stored peak voltage plus $V_\gamma$, diode $D$ conducts and charges $C_H$ rapidly up to the new peak:
   $$v_{\text{out}}(t) = v_{\text{in,peak}}(t) - V_\gamma$$
2. **Hold Mode ($v_{\text{in}}(t) < v_C(t) + V_\gamma$):** As soon as $v_{\text{in}}(t)$ falls below its peak, diode $D$ becomes reverse-biased (OFF). Because $C_H$ has no discharge path (when buffered by a high-input-impedance voltage follower), $v_{\text{out}}(t)$ holds the peak value indefinitely until a higher peak arrives or $C_H$ is reset.

---

## 8.11 Envelope (AM) Detector

An **envelope detector** (diode demodulator) extracts the low-frequency message signal $m(t)$ modulated onto a high-frequency Amplitude-Modulated (AM) carrier:

$$v_{\text{AM}}(t) = A_c \left[ 1 + k_a m(t) \right] \cos(\omega_c t)$$

where $f_c = \frac{\omega_c}{2\pi}$ is the high carrier frequency and $f_m$ is the highest modulating message frequency ($f_c \gg f_m$).

### Circuit Operation and RC Time-Constant Design
The circuit is identical to a half-wave rectifier with a shunt $R_L C$ filter across the output:
1. On every positive carrier peak, diode $D$ turns ON briefly and charges $C$ to the instantaneous carrier peak $A_c[1 + k_a m(t)] - V_\gamma$.
2. Between consecutive carrier peaks (separated by $T_c = 1/f_c$), $D$ turns OFF and $C$ discharges partially through $R_L$ with time constant $\tau = R_L C$.

### Dual Bounds on the Time Constant ($\tau = R_L C$)
Selecting $\tau = R_L C$ requires satisfying two opposing constraints simultaneously:
1. **Lower Bound (Carrier Ripple Suppression):** $\tau$ must be **much longer than the carrier period** $T_c = \frac{1}{f_c}$ so the output does not drop significantly between consecutive carrier cycles:
   $$R_L C \gg \frac{1}{f_c}$$
2. **Upper Bound (Avoiding Diagonal Clipping):** $\tau$ must be **much shorter than the fastest modulation period** $T_m = \frac{1}{f_m}$ so the capacitor can discharge fast enough to follow the steepest downward slope of the message envelope without missing peaks (**diagonal clipping**):
   $$R_L C \ll \frac{1}{f_m}$$
   More precisely, for modulation index $\mu \in (0, 1]$, avoiding diagonal clipping at all modulation frequencies requires:
   $$R_L C \le \frac{\sqrt{1 - \mu^2}}{\omega_m \mu}$$

Combining both bounds yields the classic AM envelope-detector design criterion:

$$\frac{1}{f_c} \ll R_L C \ll \frac{1}{f_m}$$

---


![Figure 8.6](./assets/Figure-8.6.png)
> *Figure 8.6: Diode AM envelope detector circuit ($D + R_L \\parallel C$) showing modulated RF carrier input and demodulated baseband envelope output.*

## 8.12 Diode as a Temperature Sensor

As derived in Section 1.6, when a Silicon PN junction diode (or diode-connected BJT, where collector and base are shorted together so $\eta = 1$ accurately) is driven by a **constant DC forward bias current** $I_F$ ($10\text{ }\mu\text{A}$ to $1\text{ mA}$), its forward voltage drop $V_D(T)$ decreases **linearly with absolute temperature** $T$ over a wide operating range ($-55^\circ\text{C}$ to $+150^\circ\text{C}$):

$$V_D(T) \approx V_D(T_0) + \alpha_T (T - T_0)$$

where the temperature sensitivity is approximately:

$$\alpha_T = \frac{dV_D}{dT} \approx -2.0\text{ mV}/^\circ\text{C} \quad (\text{typically } -1.8\text{ to } -2.2\text{ mV}/^\circ\text{C})$$

### Practical Measurement Principles
- **Constant-Current Excitation Requirement:** Because $V_D$ also depends logarithmically on current ($V_D = \eta V_T \ln(I_F/I_S)$), $I_F$ must be held strictly constant (e.g., using a precision current source or a large pull-up resistor $R \gg r_d$ from a regulated reference) so current fluctuations do not corrupt temperature readings.
- **Ratiometric ($\Delta V_{BE}$) PTAT Sensing in ICs:** Integrated-circuit temperature sensors (such as the LM35 or on-die CPU thermal diodes) eliminate individual device $I_S$ calibration errors by measuring the voltage difference $\Delta V_D$ between two identical diodes operating at a fixed current ratio $N = \frac{I_{F2}}{I_{F1}}$ (e.g., $N = 10$):
  $$\Delta V_D = V_{D2} - V_{D1} = \left(\frac{k \ln N}{q}\right) T$$
  which produces an exact **Proportional-To-Absolute-Temperature (PTAT)** voltage independent of $I_S$ and process variations.

---

![Figure 8.8](./assets/Figure-8.8.png)
> *Figure 8.8: Linear temperature dependence of forward diode voltage ($dV_D/dT \\approx -2\\text{ mV}/^\\circ\\text{C}$) at constant bias current for temperature sensing.*


[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[07-Zener-Diode-Circuits|← Previous]] | [[09-BJT-Device-Operation-and-Models|Next →]] | [[CHEATSHEET|Cheat Sheet]]
