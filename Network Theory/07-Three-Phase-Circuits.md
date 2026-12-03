---
subject: "Network Theory"
topic: 7
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[06-Coupled-Circuits|← Previous]] | [[08-Network-Topology|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 7. Three-Phase Circuits

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Three-Phase Circuits))
    Three-Phase Systems
      Three-Phase AC Generation
      Positive ABC vs Negative ACB Sequence
      Balanced vs Unbalanced Systems
      Phasor Diagrams and Operator a
    Star and Delta Connections
      Star Wye Line and Phase Relations
      Delta Mesh Line and Phase Relations
      Four-Wire and Three-Wire Systems
    Balanced Three-Phase Loads
      Balanced Star and Delta Loads
      Single-Phase Per-Phase Equivalent
      Star-Delta Load Equivalence
    Three-Phase Power
      Active P Reactive Q Apparent S Power
      Power Factor and Constant Instantaneous Power
    Unbalanced Three-Phase Loads
      Unbalanced Star With and Without Neutral
      Neutral Shift Voltage Millmans Formula
      Unbalanced Delta Load
      Symmetrical Components Overview
    Three-Phase Power Measurement
      Three-Wattmeter Method
      Two-Wattmeter Method and Power Factor
      Reactive Power Measurement
    Applications and Sequence Detection
      Phase-Sequence Indicators
      Three-Phase Power Factor Correction
```

---

## 7.1 Three-Phase Systems

Polyphase—specifically **three-phase**—alternating current systems form the universal backbone of electric power generation, transmission, and industrial distribution worldwide. Compared to single-phase systems delivering the same power at the same voltage, a balanced three-phase system requires **$25\%$ less conductor copper**, delivers **constant (ripple-free) instantaneous power** (eliminating mechanical vibration in motors and generators), and naturally produces a **rotating magnetic field** for self-starting AC induction and synchronous machines.

### 7.1.1 Generation of three-phase voltages

In a three-phase synchronous alternator, three identical armature coils ($a\text{-}a'$, $b\text{-}b'$, and $c\text{-}c'$) are symmetrically displaced by **$120^\circ$ mechanically** around the stator perimeter. As a magnetic rotor spins at constant angular speed $\omega$, Faraday's law induces three sinusoidal voltages of equal peak amplitude $V_m$ and equal frequency $\omega$, displaced in time by **one-third of a period ($120^\circ$ electrical)**:

$$v_{an}(t) = V_m \cos(\omega t), \qquad v_{bn}(t) = V_m \cos(\omega t - 120^\circ), \qquad v_{cn}(t) = V_m \cos(\omega t - 240^\circ) = V_m \cos(\omega t + 120^\circ)$$

### 7.1.2 Phase sequence

**Phase sequence (phase rotation)** is the chronological order in which the three phase voltages reach their positive peak values:

1. **Positive ($ABC$ / $RYB$) Sequence:** Phase $A$ peaks first, followed $120^\circ$ later by Phase $B$, and another $120^\circ$ later by Phase $C$:
   $$\mathbf{V}_{an} = V_p \angle 0^\circ, \qquad \mathbf{V}_{bn} = V_p \angle -120^\circ, \qquad \mathbf{V}_{cn} = V_p \angle +120^\circ \quad (\text{or } \angle -240^\circ)$$
2. **Negative ($ACB$ / $RBY$) Sequence:** Reversing the rotation direction of the alternator (or swapping any two line conductors) reverses the sequence so Phase $C$ peaks $120^\circ$ after Phase $A$, followed by Phase $B$:
   $$\mathbf{V}_{an} = V_p \angle 0^\circ, \qquad \mathbf{V}_{bn} = V_p \angle +120^\circ, \qquad \mathbf{V}_{cn} = V_p \angle -120^\circ$$

*(Note: Reversing phase sequence reverses the direction of rotation of three-phase induction and synchronous motors.)*

### 7.1.3 Balanced and unbalanced systems

* **Balanced Three-Phase System:** Requires **both** (1) a **balanced source** (three phase voltages of equal RMS magnitude separated by exact $120^\circ$ phase angles) **and** (2) a **balanced load** (three identical complex phase impedances $\mathbf{Z}_A = \mathbf{Z}_B = \mathbf{Z}_C = \mathbf{Z}_Y$ or $\mathbf{Z}_\Delta$).
* **Unbalanced Three-Phase System:** Occurs whenever either the source voltages are unequal/asymmetrical or the three phase load impedances differ ($\mathbf{Z}_A \ne \mathbf{Z}_B \ne \mathbf{Z}_C$).

### 7.1.4 Phasor representation of three-phase quantities

Using the complex $120^\circ$ phase-shift operator $\mathbf{a} = 1 \angle 120^\circ = e^{j 2\pi/3} = -\frac{1}{2} + j\frac{\sqrt{3}}{2}$ (which satisfies $\mathbf{a}^2 = 1 \angle 240^\circ = 1 \angle -120^\circ$, $\mathbf{a}^3 = 1$, and $1 + \mathbf{a} + \mathbf{a}^2 = 0$), the balanced positive-sequence phase voltages sum identically to **zero** at every instant:

$$\mathbf{V}_{an} + \mathbf{V}_{bn} + \mathbf{V}_{cn} = V_p (1 + \mathbf{a}^2 + \mathbf{a}) = 0 \qquad \Longleftrightarrow \qquad v_{an}(t) + v_{bn}(t) + v_{cn}(t) = 0$$

![Figure 7.1](./assets/Figure-7.1.png)
> *Figure 7.1: Balanced three-phase sinusoidal waveforms $v_{an}(t), v_{bn}(t), v_{cn}(t)$ separated by $120^\circ$ alongside their complex-plane phasor diagrams for (a) positive ($ABC$) phase sequence and (b) negative ($ACB$) phase sequence.*

---

## 7.2 Star and Delta Connections

Three-phase generators, transformers, and loads are interconnected in two standard topological configurations: **Star ($Y$ / Wye)** and **Delta ($\Delta$ / Mesh)**.

### 7.2.1 Star (wye) connection

In a **Star ($Y$) connection**, one terminal of each of the three phase windings/impedances ($a', b', c'$) is joined together at a common **Neutral ($N$ / $n$) point**, while the remaining three terminals ($a, b, c$) connect to the three outgoing transmission lines ($A, B, C$).

### 7.2.2 Delta (mesh) connection

In a **Delta ($\Delta$) connection**, the three phase windings/impedances are connected end-to-end in a closed triangle ($a$ to $b$, $b$ to $c$, $c$ to $a$), with the three line conductors ($A, B, C$) emerging from the three vertices. Because the closed loop has zero net induced voltage ($\mathbf{V}_{ab} + \mathbf{V}_{bc} + \mathbf{V}_{ca} = 0$) in a balanced system, no circulating current flows around the closed delta loop under balanced operation, and **no neutral terminal exists**.

### 7.2.3 Line and phase voltages and currents

* **Phase Voltage ($V_p$ or $V_\phi$):** Voltage across a single phase winding or single phase load element ($V_{an}, V_{bn}, V_{cn}$ in Star; $V_{ab}, V_{bc}, V_{ca}$ in Delta).
* **Line-to-Line (Line) Voltage ($V_L$):** Voltage measured between any two external line conductors ($V_{AB}, V_{BC}, V_{CA}$).
* **Phase Current ($I_p$ or $I_\phi$):** Current flowing through an individual phase winding or load branch ($I_{an}, I_{bn}, I_{cn}$ in Star; $I_{AB}, I_{BC}, I_{CA}$ in Delta).
* **Line Current ($I_L$):** Current flowing in each of the three external transmission line conductors ($I_A, I_B, I_C$).

### 7.2.4 Relation between line and phase quantities

1. **Balanced Star ($Y$) Connection:**
   * **Currents:** Each line conductor is in series with its respective phase branch, so **line current equals phase current**:
     $$\mathbf{I}_A = \mathbf{I}_{an}, \quad \mathbf{I}_B = \mathbf{I}_{bn}, \quad \mathbf{I}_C = \mathbf{I}_{cn} \qquad \Longrightarrow \qquad I_L = I_p$$
   * **Voltages:** Applying KVL between lines $A$ and $B$ for positive ($ABC$) sequence ($\mathbf{V}_{an} = V_p \angle 0^\circ,\ \mathbf{V}_{bn} = V_p \angle -120^\circ$):
     $$\mathbf{V}_{AB} = \mathbf{V}_{an} - \mathbf{V}_{bn} = V_p \angle 0^\circ - V_p \angle -120^\circ = V_p\left[1 - \left(-\frac{1}{2} - j\frac{\sqrt{3}}{2}\right)\right] = V_p\left(\frac{3}{2} + j\frac{\sqrt{3}}{2}\right) = \sqrt{3}\, V_p \angle +30^\circ$$
     Thus, in a balanced Star connection, **line voltage magnitude is $\sqrt{3}$ times phase voltage magnitude**, and **leads** the corresponding phase voltage by $30^\circ$ (in $ABC$ sequence):
     $$V_L = \sqrt{3}\, V_p, \qquad \mathbf{V}_{AB} = \sqrt{3}\,\mathbf{V}_{an}\angle +30^\circ, \quad \mathbf{V}_{BC} = \sqrt{3}\,\mathbf{V}_{bn}\angle +30^\circ, \quad \mathbf{V}_{CA} = \sqrt{3}\,\mathbf{V}_{cn}\angle +30^\circ$$

2. **Balanced Delta ($\Delta$) Connection:**
   * **Voltages:** Each phase branch connects directly across two lines, so **line voltage equals phase voltage**:
     $$\mathbf{V}_{AB} = \mathbf{V}_{ab}, \quad \mathbf{V}_{BC} = \mathbf{V}_{bc}, \quad \mathbf{V}_{CA} = \mathbf{V}_{ca} \qquad \Longrightarrow \qquad V_L = V_p$$
   * **Currents:** Applying KCL at vertex $A$ for positive ($ABC$) sequence ($\mathbf{I}_{AB} = I_p \angle 0^\circ,\ \mathbf{I}_{CA} = I_p \angle +120^\circ$):
     $$\mathbf{I}_A = \mathbf{I}_{AB} - \mathbf{I}_{CA} = I_p \angle 0^\circ - I_p \angle +120^\circ = I_p\left[1 - \left(-\frac{1}{2} + j\frac{\sqrt{3}}{2}\right)\right] = I_p\left(\frac{3}{2} - j\frac{\sqrt{3}}{2}\right) = \sqrt{3}\, I_p \angle -30^\circ$$
     Thus, in a balanced Delta connection, **line current magnitude is $\sqrt{3}$ times phase current magnitude**, and **lags** the corresponding phase current by $30^\circ$ (in $ABC$ sequence):
     $$I_L = \sqrt{3}\, I_p, \qquad \mathbf{I}_A = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ, \quad \mathbf{I}_B = \sqrt{3}\,\mathbf{I}_{BC}\angle -30^\circ, \quad \mathbf{I}_C = \sqrt{3}\,\mathbf{I}_{CA}\angle -30^\circ$$

| Connection Type | Line vs. Phase Voltage | Line vs. Phase Current | Phase Angle Shift ($ABC$ Sequence) | Neutral Wire? |
| :--- | :--- | :--- | :--- | :--- |
| **Star ($Y$)** | $V_L = \sqrt{3}\, V_p$ | $I_L = I_p$ | $\mathbf{V}_{AB}$ leads $\mathbf{V}_{an}$ by $+30^\circ$ | Optional (3-wire or 4-wire) |
| **Delta ($\Delta$)** | $V_L = V_p$ | $I_L = \sqrt{3}\, I_p$ | $\mathbf{I}_A$ lags $\mathbf{I}_{AB}$ by $-30^\circ$ | None (strictly 3-wire) |

![Figure 7.2](./assets/Figure-7.2.png)
> *Figure 7.2: Circuit schematics and phasor constructions for (a) balanced Star ($Y$) connection illustrating $\mathbf{V}_{AB} = \mathbf{V}_{an} - \mathbf{V}_{bn} = \sqrt{3}\,\mathbf{V}_{an}\angle +30^\circ$, and (b) balanced Delta ($\Delta$) connection illustrating $\mathbf{I}_A = \mathbf{I}_{AB} - \mathbf{I}_{CA} = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ$.*

### 7.2.5 Four-wire and three-wire systems

* **Three-Phase Four-Wire ($3\phi, 4\text{-W}$) System:** Uses three phase lines ($A, B, C$) plus a fourth neutral conductor ($N$) connecting source neutral to load neutral—standard in low-voltage building distribution (e.g., $400\text{ V}$ line-to-line / $230\text{ V}$ line-to-neutral in India/Europe, or $208\text{ V} / 120\text{ V}$ in North America) so single-phase loads can connect between any phase and neutral while three-phase motors connect across all three lines.
* **Three-Phase Three-Wire ($3\phi, 3\text{-W}$) System:** Uses only three line conductors ($A, B, C$)—standard for high-voltage transmission lines, balanced motor loads, and Delta-connected loads.

---

## 7.3 Balanced Three-Phase Loads

### 7.3.1 Balanced star-connected load

With three identical star impedances $\mathbf{Z}_Y = Z_Y \angle \theta$ driven by balanced phase voltages $\mathbf{V}_{an}, \mathbf{V}_{bn}, \mathbf{V}_{cn}$:

$$\mathbf{I}_A = \mathbf{I}_{an} = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y}, \qquad \mathbf{I}_B = \mathbf{I}_{bn} = \frac{\mathbf{V}_{bn}}{\mathbf{Z}_Y} = \mathbf{I}_A \angle -120^\circ, \qquad \mathbf{I}_C = \mathbf{I}_{cn} = \frac{\mathbf{V}_{cn}}{\mathbf{Z}_Y} = \mathbf{I}_A \angle +120^\circ$$

The neutral wire current is $\mathbf{I}_N = \mathbf{I}_A + \mathbf{I}_B + \mathbf{I}_C = 0$, so **no current flows in the neutral wire** of a balanced Star system, and the neutral conductor can be opened or shorted without affecting the circuit.

### 7.3.2 Balanced delta-connected load

With three identical delta impedances $\mathbf{Z}_\Delta = Z_\Delta \angle \theta$ driven by balanced line voltages $\mathbf{V}_{AB}, \mathbf{V}_{BC}, \mathbf{V}_{CA}$:

$$\mathbf{I}_{AB} = \frac{\mathbf{V}_{AB}}{\mathbf{Z}_\Delta}, \qquad \mathbf{I}_{BC} = \frac{\mathbf{V}_{BC}}{\mathbf{Z}_\Delta}, \qquad \mathbf{I}_{CA} = \frac{\mathbf{V}_{CA}}{\mathbf{Z}_\Delta}$$

and line current magnitude is $I_L = \sqrt{3}\, I_p = \frac{\sqrt{3}\, V_L}{\vert{}\mathbf{Z}_\Delta\vert{}}$.


![Figure 7.4](./assets/Figure-7.4.png)
> *Figure 7.4: Balanced three-phase $Y\\text{-}Y$ and $Y\\text{-}\\Delta$ circuits alongside the single-phase per-phase equivalent circuit.*

### 7.3.3 Per-phase analysis

Because all three phases of a balanced system carry identical magnitudes shifted solely by $\pm 120^\circ$ and neutral nodes sit at identical zero potential ($\mathbf{V}_{Nn} = 0$), **any balanced three-phase network reduces to a single-phase equivalent circuit** (Phase $A$ to Neutral):

1. Convert any Delta source or Delta load into its equivalent Star representation ($\mathbf{V}_{an} = \frac{V_L}{\sqrt{3}}\angle -30^\circ$, $\mathbf{Z}_Y = \mathbf{Z}_\Delta / 3$).
2. Connect source neutral $N$ to load neutral $n$ via an ideal zero-impedance wire, and solve the single Phase-$A$ loop (including any line impedance $\mathbf{Z}_{\text{line}}$) to obtain $\mathbf{I}_A = \frac{\mathbf{V}_{an}}{\mathbf{Z}_{\text{line}} + \mathbf{Z}_Y}$.
3. Obtain Phase $B$ and Phase $C$ currents immediately by shifting $\mathbf{I}_A$ by $-120^\circ$ and $+120^\circ$ (for $ABC$ sequence), and convert back to Delta phase currents if needed.

### 7.3.4 Star-delta equivalence

For a balanced load, $\mathbf{Z}_\Delta = 3\,\mathbf{Z}_Y \iff \mathbf{Z}_Y = \frac{1}{3}\mathbf{Z}_\Delta$. Consequently, when connected across the **same** three-phase supply lines ($V_L$):

$$I_{L,\Delta} = \frac{\sqrt{3}\, V_L}{\vert{}\mathbf{Z}_\Delta\vert{}} = 3 \left(\frac{V_L / \sqrt{3}}{\vert{}\mathbf{Z}_\Delta / 3\vert{}}\right) = 3\, I_{L,Y}, \qquad P_\Delta = 3\, P_Y$$

> [!important] Key Fact
> Three identical impedances connected in **Delta** draw **$3\times$ the line current** and consume **$3\times$ the active and reactive power** as the exact same three impedances connected in **Star** across the same supply—the fundamental principle behind **Star-Delta ($Y\text{-}\Delta$) motor starters**, which start an induction motor in Star to limit starting inrush current to $1/3$ before switching to Delta for full running torque!

---

## 7.4 Power in Three-Phase Circuits

### 7.4.1 Active, reactive, and apparent power

In a balanced three-phase load with phase impedance angle $\theta = \theta_{Vp} - \theta_{Ip}$ (note carefully that $\theta$ is the angle between **phase voltage and phase current**, *not* the $30^\circ$-shifted angle between line voltage and line current!), total three-phase power is simply **$3\times$ the single-phase power**:

$$P_{3\phi} = 3\, V_p I_p \cos\theta = \sqrt{3}\, V_L I_L \cos\theta \quad (\text{W})$$

$$Q_{3\phi} = 3\, V_p I_p \sin\theta = \sqrt{3}\, V_L I_L \sin\theta \quad (\text{VAR})$$

$$S_{3\phi} = 3\, V_p I_p = \sqrt{3}\, V_L I_L = \sqrt{P_{3\phi}^2 + Q_{3\phi}^2} \quad (\text{VA})$$

$$\mathbf{S}_{3\phi} = P_{3\phi} + j Q_{3\phi} = 3\,\mathbf{V}_p \mathbf{I}_p^*$$

*(Observe that the formulas* $P_{3\phi} = \sqrt{3}\, V_L I_L \cos\theta$*,* $Q_{3\phi} = \sqrt{3}\, V_L I_L \sin\theta$*, and* $S_{3\phi} = \sqrt{3}\, V_L I_L$ *are **identical for both Star and Delta balanced loads**!)*

### 7.4.2 Power factor of three-phase loads

$$\text{PF}_{3\phi} = \frac{P_{3\phi}}{S_{3\phi}} = \cos\theta$$

where $\theta$ is the power-factor angle of each individual phase impedance $\mathbf{Z}_p = \vert{}\mathbf{Z}_p\vert{}\angle\theta$.

### 7.4.3 Instantaneous power in balanced systems

**Derivation of Constant Instantaneous Three-Phase Power:**
For a balanced load with phase voltages $v_a(t) = V_{pm}\cos(\omega t)$, $v_b(t) = V_{pm}\cos(\omega t - 120^\circ)$, $v_c(t) = V_{pm}\cos(\omega t + 120^\circ)$ and currents $i_a(t) = I_{pm}\cos(\omega t - \theta)$, $i_b(t) = I_{pm}\cos(\omega t - 120^\circ - \theta)$, $i_c(t) = I_{pm}\cos(\omega t + 120^\circ - \theta)$, total instantaneous power is:

$$p_{3\phi}(t) = v_a i_a + v_b i_b + v_c i_c = \frac{V_{pm} I_{pm}}{2}\Big[3\cos\theta + \cos(2\omega t - \theta) + \cos(2\omega t - 240^\circ - \theta) + \cos(2\omega t + 240^\circ - \theta)\Big]$$

Because the three double-frequency cosines are spaced by $240^\circ$ ($120^\circ$), their sum vanishes identically at **every instant $t$**! Hence:

$$p_{3\phi}(t) = \frac{3}{2} V_{pm} I_{pm} \cos\theta = 3 V_p I_p \cos\theta = \sqrt{3}\, V_L I_L \cos\theta = P_{3\phi} = \text{constant!}$$

Even though each individual phase pulsates at $2\omega$, the **total instantaneous three-phase power is completely constant in time**, delivering smooth, vibration-free mechanical shaft torque in motors and generators.

---


![Figure 7.9](./assets/Figure-7.9.png)
> *Figure 7.9: Instantaneous power waveforms $p_a(t), p_b(t), p_c(t)$ in a balanced three-phase load summing to constant total power $p(t) = 3V_p I_p \\cos\\phi$.*

## 7.5 Unbalanced Three-Phase Loads

When $\mathbf{Z}_A \ne \mathbf{Z}_B \ne \mathbf{Z}_C$, symmetry is lost, per-phase analysis cannot be used directly, and each phase must be solved individually.

### 7.5.1 Unbalanced star load with neutral

In a **4-wire Star system** with a solid zero-impedance neutral wire connecting source neutral $N$ to load neutral $n$, the neutral voltage is clamped at $\mathbf{V}_{nN} = 0$, so each phase voltage remains fixed at $\mathbf{V}_{an}, \mathbf{V}_{bn}, \mathbf{V}_{cn}$:

$$\mathbf{I}_A = \frac{\mathbf{V}_{an}}{\mathbf{Z}_A}, \qquad \mathbf{I}_B = \frac{\mathbf{V}_{bn}}{\mathbf{Z}_B}, \qquad \mathbf{I}_C = \frac{\mathbf{V}_{cn}}{\mathbf{Z}_C}$$

Because the three line currents are unequal, a nonzero **neutral return current** flows back through the neutral conductor:

$$\mathbf{I}_N = \mathbf{I}_A + \mathbf{I}_B + \mathbf{I}_C \ne 0$$

### 7.5.2 Unbalanced star load without neutral

In a **3-wire Star system** with an **isolated (floating) load neutral $n$** (no neutral wire connecting $n$ to $N$, or a neutral wire with finite impedance $\mathbf{Z}_N$), KCL at the floating load neutral requires $\mathbf{I}_A + \mathbf{I}_B + \mathbf{I}_C = 0$. Consequently, the load neutral potential shifts away from the source neutral potential ($\mathbf{V}_{nN} \ne 0$), causing phase voltages across the unbalanced load arms to become **unequal** (an open neutral in a residential 4-wire system can cause severe overvoltage on lightly loaded phases and undervoltage on heavily loaded phases!).

### 7.5.3 Neutral shift voltage

Applying **Millman's Theorem** at the floating load neutral node $n$ relative to the source neutral $N$ with phase admittances $\mathbf{Y}_A = 1/\mathbf{Z}_A,\ \mathbf{Y}_B = 1/\mathbf{Z}_B,\ \mathbf{Y}_C = 1/\mathbf{Z}_C$ (and neutral admittance $\mathbf{Y}_N = 1/\mathbf{Z}_N$, where $\mathbf{Y}_N = 0$ for an isolated 3-wire star):

$$\mathbf{V}_{nN} = \frac{\mathbf{Y}_A \mathbf{V}_{aN} + \mathbf{Y}_B \mathbf{V}_{bN} + \mathbf{Y}_C \mathbf{V}_{cN}}{\mathbf{Y}_A + \mathbf{Y}_B + \mathbf{Y}_C + \mathbf{Y}_N}$$

Once $\mathbf{V}_{nN}$ is found, the actual load phase voltages and line currents are:

$$\mathbf{V}_{an} = \mathbf{V}_{aN} - \mathbf{V}_{nN}, \quad \mathbf{V}_{bn} = \mathbf{V}_{bN} - \mathbf{V}_{nN}, \quad \mathbf{V}_{cn} = \mathbf{V}_{cN} - \mathbf{V}_{nN}, \qquad \mathbf{I}_k = \mathbf{Y}_k \mathbf{V}_{kn}$$


![Figure 7.5](./assets/Figure-7.5.png)
> *Figure 7.5: Unbalanced three-phase three-wire star-connected load without neutral showing floating star point $N'$ and neutral-shift voltage phasor $\\mathbf{V}_{N'N}$.*

### 7.5.4 Unbalanced delta load

In an **unbalanced Delta load** ($\mathbf{Z}_{AB}, \mathbf{Z}_{BC}, \mathbf{Z}_{CA}$) connected across a stiff balanced three-phase line supply ($\mathbf{V}_{AB}, \mathbf{V}_{BC}, \mathbf{V}_{CA}$), the phase voltages remain fixed at the line voltages, so each phase current is computed directly by Ohm's law and line currents follow by KCL at each vertex:

$$\mathbf{I}_{AB} = \frac{\mathbf{V}_{AB}}{\mathbf{Z}_{AB}}, \quad \mathbf{I}_{BC} = \frac{\mathbf{V}_{BC}}{\mathbf{Z}_{BC}}, \quad \mathbf{I}_{CA} = \frac{\mathbf{V}_{CA}}{\mathbf{Z}_{CA}}, \qquad \mathbf{I}_A = \mathbf{I}_{AB} - \mathbf{I}_{CA},\quad \mathbf{I}_B = \mathbf{I}_{BC} - \mathbf{I}_{AB},\quad \mathbf{I}_C = \mathbf{I}_{CA} - \mathbf{I}_{BC}$$

*(Notice that in an unbalanced Delta load, the sum of the three line currents still equals zero:* $\mathbf{I}_A + \mathbf{I}_B + \mathbf{I}_C = 0$*.)*

### 7.5.5 Symmetrical components (overview)

Proposed by Charles LeGeyt Fortescue in 1918, **Fortescue's Theorem** decomposes any arbitrary set of three unbalanced phasors ($\mathbf{V}_a, \mathbf{V}_b, \mathbf{V}_c$) into **three balanced symmetrical sets**:

1. **Positive-Sequence Set ($\mathbf{V}_{a1}, \mathbf{V}_{b1}, \mathbf{V}_{c1}$):** Balanced phasors with original $ABC$ sequence ($\mathbf{V}_{b1} = \mathbf{a}^2\mathbf{V}_{a1},\ \mathbf{V}_{c1} = \mathbf{a}\mathbf{V}_{a1}$).
2. **Negative-Sequence Set ($\mathbf{V}_{a2}, \mathbf{V}_{b2}, \mathbf{V}_{c2}$):** Balanced phasors with reversed $ACB$ sequence ($\mathbf{V}_{b2} = \mathbf{a}\mathbf{V}_{a2},\ \mathbf{V}_{c2} = \mathbf{a}^2\mathbf{V}_{a2}$).
3. **Zero-Sequence Set ($\mathbf{V}_{a0}, \mathbf{V}_{b0}, \mathbf{V}_{c0}$):** Three equal-magnitude, **co-phasal (in-phase)** phasors ($\mathbf{V}_{a0} = \mathbf{V}_{b0} = \mathbf{V}_{c0}$).

$$\begin{bmatrix} \mathbf{V}_{a0} \\ \mathbf{V}_{a1} \\ \mathbf{V}_{a2} \end{bmatrix} = \frac{1}{3} \begin{bmatrix} 1 & 1 & 1 \\ 1 & \mathbf{a} & \mathbf{a}^2 \\ 1 & \mathbf{a}^2 & \mathbf{a} \end{bmatrix} \begin{bmatrix} \mathbf{V}_a \\ \mathbf{V}_b \\ \mathbf{V}_c \end{bmatrix}$$

Symmetrical components decouple unbalanced fault analysis (single-line-to-ground, line-to-line faults) in power systems into three independent single-phase sequence networks.

---


![Figure 7.10](./assets/Figure-7.10.png)
> *Figure 7.10: Symmetrical components phasor decomposition of an unbalanced three-phase set into positive-sequence ($ABC$), negative-sequence ($ACB$), and zero-sequence ($0$) triplets.*

## 7.6 Measurement of Three-Phase Power

An electrodynamometer **wattmeter** has a low-impedance **Current Coil (CC)** connected in series with a line and a high-impedance **Potential / Voltage Coil (PC)** connected across two terminals, reading average real power $W = \operatorname{Re}\{\mathbf{V}_{\text{PC}}\,\mathbf{I}_{\text{CC}}^*\} = V_{\text{PC}} I_{\text{CC}} \cos(\angle\mathbf{V}_{\text{PC}} - \angle\mathbf{I}_{\text{CC}})$.

### 7.6.1 Three-wattmeter method

In a **3-phase 4-wire system** (balanced or unbalanced), three wattmeters have their current coils in lines $A, B, C$ and their potential coils connected between each respective line and the **neutral wire $N$**. Total real power is the algebraic sum of all three readings:

$$P_{\text{total}} = W_1 + W_2 + W_3$$


![Figure 7.6](./assets/Figure-7.6.png)
> *Figure 7.6: Three-wattmeter power measurement circuit for a three-phase four-wire (balanced or unbalanced) load with neutral return.*

### 7.6.2 Two-wattmeter method

By **Blondel's Theorem**, in any **3-phase 3-wire system** (no neutral wire—valid for **both balanced and unbalanced** Star or Delta loads!), total real power requires only **$3 - 1 = 2$ wattmeters**:

* Connect current coils in lines $A$ and $B$, and connect both potential coils to the third common line $C$ ($W_1$ senses $\mathbf{V}_{AC}, \mathbf{I}_A$; $W_2$ senses $\mathbf{V}_{BC}, \mathbf{I}_B$).
* **Proof for Arbitrary Unbalanced 3-Wire Load:** Since $\mathbf{I}_A + \mathbf{I}_B + \mathbf{I}_C = 0 \implies \mathbf{I}_C = -(\mathbf{I}_A + \mathbf{I}_B)$, instantaneous power is:
  $$p(t) = v_{an} i_A + v_{bn} i_B + v_{cn} i_C = v_{an} i_A + v_{bn} i_B - v_{cn}(i_A + i_B) = (v_{an} - v_{cn}) i_A + (v_{bn} - v_{cn}) i_B = v_{AC} i_A + v_{BC} i_B$$
  Averaging over one period proves that **total real power always equals the algebraic sum of the two wattmeter readings**:
  $$P_{\text{total}} = W_1 + W_2$$

**Derivation for a Balanced Load ($ABC$ Sequence, Phase Angle $\theta$):**
Taking $\mathbf{V}_{an} = V_p \angle 0^\circ$ with lagging load angle $\theta$:
* $\mathbf{V}_{AC} = \mathbf{V}_{an} - \mathbf{V}_{cn} = \sqrt{3}\, V_p \angle -30^\circ = V_L \angle -30^\circ$, and $\mathbf{I}_A = I_L \angle -\theta$. Angle between $\mathbf{V}_{AC}$ and $\mathbf{I}_A$ is $\theta - 30^\circ$.
* $\mathbf{V}_{BC} = \mathbf{V}_{bn} - \mathbf{V}_{cn} = \sqrt{3}\, V_p \angle -90^\circ = V_L \angle -90^\circ$, and $\mathbf{I}_B = I_L \angle (-120^\circ - \theta)$. Angle between $\mathbf{V}_{BC}$ and $\mathbf{I}_B$ is $\theta + 30^\circ$.

Therefore, the individual wattmeter readings are:

$$W_1 = V_L I_L \cos(\theta - 30^\circ), \qquad W_2 = V_L I_L \cos(\theta + 30^\circ)$$

*(For a leading power factor, replace $\theta \to -\theta$, swapping the formulas for $W_1$ and $W_2$.)*

![Figure 7.3](./assets/Figure-7.3.png)
> *Figure 7.3: Two-wattmeter power measurement in a three-phase three-wire circuit: (a) connection diagram with common potential reference on line $C$, and (b) phasor diagram showing the $30^\circ \mp \theta$ angles between line voltages $\mathbf{V}_{AC}, \mathbf{V}_{BC}$ and line currents $\mathbf{I}_A, \mathbf{I}_B$.*

### 7.6.3 Power factor from wattmeter readings

Adding and subtracting $W_1 = V_L I_L \cos(\theta - 30^\circ)$ and $W_2 = V_L I_L \cos(\theta + 30^\circ)$:

$$W_1 + W_2 = V_L I_L \big[\cos(\theta - 30^\circ) + \cos(\theta + 30^\circ)\big] = 2 V_L I_L \cos\theta \cos 30^\circ = \sqrt{3}\, V_L I_L \cos\theta = P_{3\phi}$$

$$W_1 - W_2 = V_L I_L \big[\cos(\theta - 30^\circ) - \cos(\theta + 30^\circ)\big] = 2 V_L I_L \sin\theta \sin 30^\circ = V_L I_L \sin\theta = \frac{Q_{3\phi}}{\sqrt{3}}$$

Dividing $(W_1 - W_2)$ by $(W_1 + W_2)$ yields the **load power-factor angle $\theta$ and power factor $\cos\theta$ directly from the two wattmeter readings** (for a balanced load):

$$\tan\theta = \sqrt{3}\left(\frac{W_1 - W_2}{W_1 + W_2}\right) \qquad \Longrightarrow \qquad \text{PF} = \cos\theta = \cos\left[\arctan\left(\sqrt{3}\,\frac{W_1 - W_2}{W_1 + W_2}\right)\right]$$

| Load Power Factor ($\cos\theta$) | Phase Angle $\theta$ (Lagging) | $W_1$ and $W_2$ Relationship | Physical Interpretation |
| :--- | :--- | :--- | :--- |
| $\text{PF} = 1.0$ (Unity) | $\theta = 0^\circ$ | $W_1 = W_2 = \frac{1}{2} P_{3\phi}$ | Both wattmeters read identically and positively |
| $0.5 < \text{PF} < 1.0$ | $0^\circ < \theta < 60^\circ$ | $W_1 > W_2 > 0$ | Both wattmeters read positively, $W_1 > W_2$ |
| $\text{PF} = 0.5$ | $\theta = 60^\circ$ | $W_1 = P_{3\phi},\quad W_2 = 0$ | One wattmeter reads **zero**; other reads total power |
| $0 < \text{PF} < 0.5$ | $60^\circ < \theta < 90^\circ$ | $W_1 > 0,\quad W_2 < 0$ | $W_2$ reads **negative** (reverse PC or CC leads to read upscale, then subtract) |
| $\text{PF} = 0$ (Purely Reactive) | $\theta = \pm 90^\circ$ | $W_1 = -W_2 \ne 0$ | Equal and opposite readings ($P_{3\phi} = W_1 + W_2 = 0$) |

### 7.6.4 Reactive power measurement

From the difference of the two wattmeter readings in a balanced three-phase circuit:

$$Q_{3\phi} = \sqrt{3}\,(W_1 - W_2) \quad (\text{VAR})$$

Alternatively, a single wattmeter with its current coil in line $A$ and its potential coil connected across the opposite two lines $B$ and $C$ ($\mathbf{V}_{BC}$) reads $W_{\text{var}} = V_{BC} I_A \cos(90^\circ - \theta) = V_L I_L \sin\theta$, so $Q_{3\phi} = \sqrt{3}\, W_{\text{var}}$.

---


![Figure 7.7](./assets/Figure-7.7.png)
> *Figure 7.7: Single-wattmeter reactive power measurement connection in a balanced three-phase three-wire circuit ($Q = \\sqrt{3}\\,W$).*

## 7.7 Phase-Sequence Indicators and Applications

### 7.7.1 Phase-sequence detection

Because reversing phase sequence ($ABC \leftrightarrow ACB$) causes three-phase motors to spin backward (potentially damaging pumps, compressors, and elevators), **phase-sequence indicators** verify line rotation before connecting equipment:

* **Static $R\text{-}L\text{-}C$ Lamp / Voltmeter Indicator:** Connects two identical incandescent lamps ($R$) in Phases $A$ and $B$ and a capacitor $C$ (or inductor $L$) in Phase $C$ in an unbalanced Star configuration. Due to neutral shift $\mathbf{V}_{nN}$, one lamp glows **bright** and the other glows **dim**; swapping two leads reverses which lamp glows bright, unambiguously identifying $ABC$ versus $ACB$ sequence.


![Figure 7.8](./assets/Figure-7.8.png)
> *Figure 7.8: Varley's two-lamp and inductor/capacitor phase-sequence indicator circuit showing unequal lamp brightness for $ABC$ versus $ACB$ sequence.*

### 7.7.2 Power factor improvement in three-phase systems

To improve a balanced three-phase inductive load consuming total active power $P_{3\phi}$ from initial lagging power factor $\cos\theta_1$ to target $\cos\theta_2$, total required three-phase compensating reactive power is:

$$Q_{C,3\phi} = P_{3\phi}(\tan\theta_1 - \tan\theta_2)$$

Three identical shunt capacitors can be connected across the supply lines in either **Delta ($C_\Delta$)** or **Star ($C_Y$)**. Because each Delta capacitor sees full line voltage $V_L$ ($Q_{C,3\phi} = 3\,\omega C_\Delta V_L^2$) whereas each Star capacitor sees phase voltage $V_L/\sqrt{3}$ ($Q_{C,3\phi} = 3\,\omega C_Y (V_L/\sqrt{3})^2 = \omega C_Y V_L^2$):

$$C_\Delta = \frac{Q_{C,3\phi}}{3\,\omega V_L^2}, \qquad C_Y = \frac{Q_{C,3\phi}}{\omega V_L^2} = 3\, C_\Delta$$

> [!tip] Tip
> Industrial three-phase power-factor correction capacitor banks are almost universally connected in **Delta** because each capacitor requires **$3\times$ smaller capacitance ($C_\Delta = C_Y / 3$)** for the same kVAR compensation, reducing physical capacitor volume and cost!

---

[[INDEX|← Syllabus]] | [[06-Coupled-Circuits|← Previous]] | [[08-Network-Topology|Next →]]