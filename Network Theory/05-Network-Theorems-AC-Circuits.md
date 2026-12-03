---
subject: "Network Theory"
topic: 5
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[04-Resonance|← Previous]] | [[06-Coupled-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 5. Network Theorems (AC Circuits)

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Network Theorems AC Circuits))
    AC Superposition
      Single-Frequency Phasor Superposition
      Multi-Frequency Orthogonal Decomposition
    AC Thevenin and Norton
      Complex Zth Vth and YN IN
      Dependent Sources and Test Phasor
    AC Maximum Power Transfer
      Complex Conjugate Matching ZL eq Zth*
      Variable Resistance Only
      Variable Reactance Only
      Fixed Power Factor Load
      Variable Magnitude Fixed Angle
      50 Percent Efficiency Limit
    Reciprocity Substitution Millman AC
      Bilateral Phasor Reciprocity
      Complex Branch Substitution
      Millmans Parallel AC Sources
    Compensation Tellegen Miller AC
      Impedance Perturbation delta-Z
      Complex Power Conservation
      Feedback Impedance Splitting
    AC Bridges
      Maxwell and Hay Inductance Bridges
      Schering Capacitance Bridge
      Wien Frequency Bridge
```

---

## 5.1 Superposition Theorem for AC Circuits

Because complex impedances $\mathbf{Z}(j\omega)$ and complex admittances $\mathbf{Y}(j\omega)$ obey linear algebraic Kirchhoff and Ohm's laws at every fixed frequency $\omega$, all DC network theorems generalize directly to steady-state sinusoidal AC networks in the phasor domain—with crucial extensions when sources operate at different frequencies or when reactive power matching is required.

### 5.1.1 Statement and use with phasors

* **Statement:** In any linear AC network driven by multiple independent sinusoidal sources operating at the **same angular frequency $\omega$**, the steady-state response phasor ($\mathbf{V}$ or $\mathbf{I}$) in any branch equals the **complex phasor sum** of the individual response phasors caused by each independent source acting alone, with all other independent voltage sources replaced by short circuits ($\mathbf{V}_s = 0$) and all other independent current sources replaced by open circuits ($\mathbf{I}_s = 0$). Dependent sources remain active in every sub-network:
  $$\mathbf{V} = \sum_{k=1}^{n} \mathbf{V}_k, \qquad \mathbf{I} = \sum_{k=1}^{n} \mathbf{I}_k$$
* **Precaution:** Because phasors are complex numbers encoding both magnitude and phase angle, individual contributions **must be added vectorially in rectangular form**, never by adding RMS or peak magnitudes algebraically ($|\mathbf{V}_1 + \mathbf{V}_2| \ne |\mathbf{V}_1| + |\mathbf{V}_2|$ unless $\angle\mathbf{V}_1 = \angle\mathbf{V}_2$).

### 5.1.2 Sources at different frequencies

> [!warning] Common Pitfall
> **Never add phasors belonging to different frequencies!** A phasor $\mathbf{V}(\omega_1)$ represents a vector rotating at angular speed $\omega_1$, while $\mathbf{V}(\omega_2)$ rotates at speed $\omega_2 \ne \omega_1$. Their relative phase angle changes continuously in time, so adding $\mathbf{V}(\omega_1) + \mathbf{V}(\omega_2)$ directly as complex numbers is physically meaningless.

When a linear circuit contains independent sources at **distinct frequencies** $\omega_1, \omega_2, \dots, \omega_m$ (for instance, a DC bias source at $\omega_0 = 0$ plus AC signals at $\omega_1$ and $\omega_2$):
1. **Decompose by Frequency:** Activate all sources at frequency $\omega_k$ simultaneously (deactivating sources at all other frequencies), compute impedances $\mathbf{Z}(j\omega_k)$ specifically for frequency $\omega_k$ ($X_L = \omega_k L,\ X_C = 1/(\omega_k C)$), and solve for the response phasor $\mathbf{I}_k(\omega_k)$ or $\mathbf{V}_k(\omega_k)$.
2. **Transform Back to Time Domain & Sum:** Convert each frequency's phasor solution back to its time-domain sinusoid and add in the time domain:
   $$i(t) = I_0 + I_{m1}\cos(\omega_1 t + \theta_{i1}) + I_{m2}\cos(\omega_2 t + \theta_{i2}) + \dots$$
3. **RMS Value & Average Power Across Distinct Frequencies:** Because sinusoids of different frequencies are mutually orthogonal over a common period ($\frac{1}{T}\int_0^T \cos(\omega_1 t)\cos(\omega_2 t)\, dt = 0$ for $\omega_1 \ne \omega_2$), cross-frequency power terms vanish! Consequently, **total RMS current/voltage adds in quadrature** and **average real power DOES superpose across different frequencies**:
   $$I_{\text{rms}} = \sqrt{I_0^2 + I_{1,\text{rms}}^2 + I_{2,\text{rms}}^2 + \dots}, \qquad P_{\text{avg}} = I_{\text{rms}}^2 R = P_0 + P_1 + P_2 + \dots$$

---


![Figure 5.3](./assets/Figure-5.3.png)
> *Figure 5.3: AC superposition with sources at different frequencies ($\\omega_1, \\omega_2$): separate phasor-domain circuits solved at each frequency before summing time-domain responses.*

## 5.2 Thevenin's Theorem for AC Circuits

### 5.2.1 Thevenin impedance and voltage

* **Statement:** At a single operating frequency $\omega$, any linear two-terminal AC network $\mathcal{N}_A$ (containing independent phasor sources, linearly controlled dependent sources, resistors, inductors, capacitors, and coupled coils) connected at terminals $a\text{-}b$ can be replaced by an equivalent series combination of an ideal phasor voltage source $\mathbf{V}_{\text{Th}}$ and a complex **Thévenin impedance** $\mathbf{Z}_{\text{Th}} = R_{\text{Th}} + j X_{\text{Th}}$:
  1. $\mathbf{V}_{\text{Th}} = \mathbf{V}_{ab,\text{oc}}$ is the complex open-circuit phasor voltage across terminals $a\text{-}b$ with the load disconnected.
  2. $\mathbf{Z}_{\text{Th}}$ is the complex driving-point impedance looking into terminals $a\text{-}b$ with all independent sources deactivated ($\mathbf{V}_s = 0$ shorted, $\mathbf{I}_s = 0$ opened).

### 5.2.2 Procedure with dependent sources

When dependent sources are present inside $\mathcal{N}_A$ (evaluated at fixed frequency $\omega$):
* **Method A (Open-Circuit / Short-Circuit Ratio):** Compute open-circuit phasor voltage $\mathbf{V}_{\text{Th}} = \mathbf{V}_{ab,\text{oc}}$ and short-circuit phasor current $\mathbf{I}_{\text{sc}} = \mathbf{I}_{ab,\text{sc}}$:
  $$\mathbf{Z}_{\text{Th}} = \frac{\mathbf{V}_{\text{Th}}}{\mathbf{I}_{\text{sc}}}$$
* **Method B (Test Phasor Excitation):** Deactivate all independent sources, apply a test phasor source $\mathbf{V}_{\text{test}} = 1 \angle 0^\circ\text{ V}$ (or $\mathbf{I}_{\text{test}} = 1 \angle 0^\circ\text{ A}$) at terminals $a\text{-}b$, and solve for the resulting phasor response:
  $$\mathbf{Z}_{\text{Th}} = \frac{\mathbf{V}_{\text{test}}}{\mathbf{I}_{\text{test}}}$$

---

## 5.3 Norton's Theorem for AC Circuits

### 5.3.1 Norton current and admittance

* **Statement:** Any linear two-terminal AC network $\mathcal{N}_A$ at frequency $\omega$ can be replaced at terminals $a\text{-}b$ by an ideal phasor current source $\mathbf{I}_N$ in **parallel** with a complex **Norton impedance** $\mathbf{Z}_N$ (or **Norton admittance** $\mathbf{Y}_N = G_N + j B_N = 1/\mathbf{Z}_N$), where $\mathbf{I}_N = \mathbf{I}_{ab,\text{sc}}$ is the short-circuit phasor current from $a$ to $b$ and $\mathbf{Z}_N = \mathbf{Z}_{\text{Th}}$.

### 5.3.2 Equivalence of the two

Thévenin and Norton AC equivalents transform into one another via complex phasor source transformation:

$$\mathbf{V}_{\text{Th}} = \mathbf{I}_N \mathbf{Z}_N = \frac{\mathbf{I}_N}{\mathbf{Y}_N}, \qquad \mathbf{I}_N = \frac{\mathbf{V}_{\text{Th}}}{\mathbf{Z}_{\text{Th}}} = \mathbf{V}_{\text{Th}}\mathbf{Y}_{\text{Th}}, \qquad \mathbf{Z}_N = \mathbf{Z}_{\text{Th}} = \frac{1}{\mathbf{Y}_N}$$

![Figure 5.1](./assets/Figure-5.1.png)
> *Figure 5.1: AC Thévenin equivalent ($\mathbf{V}_{\text{Th}}, \mathbf{Z}_{\text{Th}} = R_{\text{Th}} + j X_{\text{Th}}$) and AC Norton equivalent ($\mathbf{I}_N, \mathbf{Y}_N = G_N + j B_N$) connected to an arbitrary complex load impedance $\mathbf{Z}_L = R_L + j X_L$.*

---

## 5.4 Maximum Power Transfer Theorem for AC Circuits

Consider a linear AC source network represented by its RMS Thévenin equivalent ($\mathbf{V}_{\text{Th}}, \mathbf{Z}_{\text{Th}} = R_{\text{Th}} + j X_{\text{Th}}$ with $R_{\text{Th}} > 0$) driving a load impedance $\mathbf{Z}_L = R_L + j X_L$. The RMS load current magnitude is:

$$I_L = \frac{|\mathbf{V}_{\text{Th}}|}{|\mathbf{Z}_{\text{Th}} + \mathbf{Z}_L|} = \frac{V_{\text{Th}}}{\sqrt{(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2}}$$

and the average active power $P_L$ absorbed by the load is:

$$P_L = I_L^2 R_L = \frac{V_{\text{Th}}^2 R_L}{(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2}$$

Depending on which parameters of $\mathbf{Z}_L$ are free to vary, five distinct maximum-power-transfer conditions arise:

### 5.4.1 Complex conjugate matching

* **Case 1 (Both $R_L$ and $X_L$ Independently Variable):**
  1. First, for any $R_L > 0$, the denominator $(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2$ is minimized by setting the reactive term to zero:
     $$X_L = -X_{\text{Th}}$$
     (which places the entire loop in **series resonance**, cancelling all net reactance!).
  2. With $X_L = -X_{\text{Th}}$, the power expression reduces to $P_L = \frac{V_{\text{Th}}^2 R_L}{(R_{\text{Th}} + R_L)^2}$, which is maximized by setting:
     $$R_L = R_{\text{Th}}$$
  Combining both conditions requires the load impedance to equal the **complex conjugate of the Thévenin source impedance**:
  $$\mathbf{Z}_L = \mathbf{Z}_{\text{Th}}^* = R_{\text{Th}} - j X_{\text{Th}} \qquad \Longleftrightarrow \qquad \mathbf{Y}_L = \mathbf{Y}_{\text{Th}}^* = G_{\text{Th}} - j B_{\text{Th}}$$
  yielding the **maximum available active power**:
  $$P_{\max} = \frac{V_{\text{Th,rms}}^2}{4 R_{\text{Th}}} = \frac{V_{\text{Th,peak}}^2}{8 R_{\text{Th}}}$$


![Figure 5.4](./assets/Figure-5.4.png)
> *Figure 5.4: AC maximum power transfer circuit ($V_{th}, Z_{th} = R_{th} + jX_{th}$) comparing complex-conjugate load matching ($Z_L = Z_{th}^*$) and pure resistive load matching ($R_L = |Z_{th}|$).*

### 5.4.2 Load with variable resistance only

* **Case 2 ($R_L$ Variable, $X_L$ Fixed):**
  Differentiating $P_L = \frac{V_{\text{Th}}^2 R_L}{(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2}$ with respect to $R_L$ and setting $\frac{dP_L}{dR_L} = 0$:
  $$\big[(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2\big] - 2 R_L (R_{\text{Th}} + R_L) = 0 \implies R_L^2 = R_{\text{Th}}^2 + (X_{\text{Th}} + X_L)^2$$
  Thus, optimal load resistance equals the **magnitude of the remaining circuit impedance**:
  $$R_L = \sqrt{R_{\text{Th}}^2 + (X_{\text{Th}} + X_L)^2} = |\mathbf{Z}_{\text{Th}} + j X_L|$$
  *(In particular, for a **purely resistive variable load** $X_L = 0$, maximum power occurs at $R_L = \sqrt{R_{\text{Th}}^2 + X_{\text{Th}}^2} = |\mathbf{Z}_{\text{Th}}|$.)*

### 5.4.3 Load with variable reactance only

* **Case 3 ($X_L$ Variable, $R_L > 0$ Fixed):**
  Since the numerator $V_{\text{Th}}^2 R_L$ is constant, $P_L$ is maximized by minimizing the denominator $(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2$ with respect to $X_L$:
  $$X_L = -X_{\text{Th}}$$
  giving $P_{\max} = \frac{V_{\text{Th}}^2 R_L}{(R_{\text{Th}} + R_L)^2}$.

### 5.4.4 Load with fixed power factor

* **Case 4 (Load Magnitude $|\mathbf{Z}_L|$ Variable, Load Power Factor $\cos\theta_L$ Fixed):**
  Write $\mathbf{Z}_L = |\mathbf{Z}_L|\cos\theta_L + j |\mathbf{Z}_L|\sin\theta_L$ with fixed $\theta_L$. Substituting into $P_L$ and differentiating with respect to $|\mathbf{Z}_L|$ shows that maximum power transfer occurs when the **load impedance magnitude equals the source impedance magnitude**:
  $$|\mathbf{Z}_L| = |\mathbf{Z}_{\text{Th}}| = \sqrt{R_{\text{Th}}^2 + X_{\text{Th}}^2}$$

### 5.4.5 Load with variable magnitude and fixed angle

This is identical to Case 4 above: fixing the impedance angle $\theta_L$ fixes the power factor $\cos\theta_L$, so varying $|\mathbf{Z}_L|$ achieves maximum active power delivery at $|\mathbf{Z}_L| = |\mathbf{Z}_{\text{Th}}|$.


![Figure 5.8](./assets/Figure-5.8.png)
> *Figure 5.8: AC maximum power transfer when load impedance magnitude $|Z_L|$ varies at a fixed load phase angle $\\theta_L$, peaking at $|Z_L| = |Z_{th}|$.*

### 5.4.6 Efficiency at maximum power transfer

Under **complex conjugate matching** ($\mathbf{Z}_L = \mathbf{Z}_{\text{Th}}^*$), reactive powers cancel ($Q_{\text{total}} = Q_{\text{Th}} + Q_L = 0$) and active power splits equally between $R_{\text{Th}}$ and $R_L$:

$$\eta = \frac{P_L}{P_{\text{Th}} + P_L} = \frac{I_L^2 R_L}{I_L^2 (R_{\text{Th}} + R_L)} = \frac{R_{\text{Th}}}{2 R_{\text{Th}}} = 0.50 \quad (50\%)$$

*(For all other constrained cases where $R_L \ne R_{\text{Th}}$, efficiency is $\eta = \frac{R_L}{R_{\text{Th}} + R_L} \ne 50\%$.)*

| Load Constraint | Condition for Maximum Active Power $P_L$ | Resulting Maximum Power $P_{\max}$ |
| :--- | :--- | :--- |
| **$R_L$ and $X_L$ both variable** | $\mathbf{Z}_L = \mathbf{Z}_{\text{Th}}^* \iff R_L = R_{\text{Th}},\ X_L = -X_{\text{Th}}$ | $\dfrac{V_{\text{Th,rms}}^2}{4 R_{\text{Th}}}$ |
| **$R_L$ variable, $X_L$ fixed** | $R_L = \sqrt{R_{\text{Th}}^2 + (X_{\text{Th}} + X_L)^2}$ | $\dfrac{V_{\text{Th,rms}}^2}{2(R_{\text{Th}} + R_L)}$ |
| **Purely resistive variable load ($X_L = 0$)** | $R_L = |\mathbf{Z}_{\text{Th}}| = \sqrt{R_{\text{Th}}^2 + X_{\text{Th}}^2}$ | $\dfrac{V_{\text{Th,rms}}^2}{2(R_{\text{Th}} + |\mathbf{Z}_{\text{Th}}|)}$ |
| **$X_L$ variable, $R_L$ fixed** | $X_L = -X_{\text{Th}}$ | $\dfrac{V_{\text{Th,rms}}^2 R_L}{(R_{\text{Th}} + R_L)^2}$ |
| **$|\mathbf{Z}_L|$ variable, angle $\theta_L$ (PF) fixed** | $|\mathbf{Z}_L| = |\mathbf{Z}_{\text{Th}}| = \sqrt{R_{\text{Th}}^2 + X_{\text{Th}}^2}$ | $\dfrac{V_{\text{Th,rms}}^2 \cos\theta_L}{2(|\mathbf{Z}_{\text{Th}}| + R_{\text{Th}}\cos\theta_L + X_{\text{Th}}\sin\theta_L)}$ |

---


![Figure 5.7](./assets/Figure-5.7.png)
> *Figure 5.7: AC maximum power transfer curves plotting load power $P_L$ and efficiency $\\eta$ versus load resistance $R_L$ and load reactance $X_L$.*

## 5.5 Reciprocity, Substitution, and Millman's Theorems for AC

### 5.5.1 Reciprocity theorem

In any **linear, passive, bilateral, single-frequency** AC network (including mutually coupled coils without dependent sources), the transfer impedance or transfer admittance between any two branches $j$ and $k$ is symmetric:

$$\left.\frac{\mathbf{I}_k}{\mathbf{V}_{sj}}\right|_{\mathbf{V}_{sk}=0} = \left.\frac{\mathbf{I}_j}{\mathbf{V}_{sk}}\right|_{\mathbf{V}_{sj}=0} \qquad \text{and} \qquad \left.\frac{\mathbf{V}_k}{\mathbf{I}_{sj}}\right|_{\mathbf{I}_{sk}=0} = \left.\frac{\mathbf{V}_j}{\mathbf{I}_{sk}}\right|_{\mathbf{I}_{sj}=0}$$

### 5.5.2 Substitution theorem

Any branch $k$ in a steady-state AC network with known phasor voltage $\mathbf{V}_k$ and phasor current $\mathbf{I}_k$ can be replaced by an ideal phasor voltage source $\mathbf{V}_k$, an ideal phasor current source $\mathbf{I}_k$, or an impedance $\mathbf{Z}_k = \mathbf{V}_k / \mathbf{I}_k$ without disturbing any phasor voltage or current elsewhere in the network.

### 5.5.3 Millman's theorem

$n$ parallel practical AC voltage sources $(\mathbf{V}_1, \mathbf{Z}_1), \dots, (\mathbf{V}_n, \mathbf{Z}_n)$ with complex admittances $\mathbf{Y}_k = 1/\mathbf{Z}_k$ reduce to a single equivalent practical AC voltage source $(\mathbf{V}_M, \mathbf{Z}_M)$:

$$\mathbf{V}_M = \frac{\sum_{k=1}^{n} \mathbf{Y}_k \mathbf{V}_k}{\sum_{k=1}^{n} \mathbf{Y}_k}, \qquad \mathbf{Z}_M = \frac{1}{\mathbf{Y}_M} = \frac{1}{\sum_{k=1}^{n} \mathbf{Y}_k}$$

---

## 5.6 Compensation, Tellegen, and Miller Theorems for AC

### 5.6.1 Compensation theorem

If a branch impedance $\mathbf{Z}_k$ carrying phasor current $\mathbf{I}_k$ changes to $\mathbf{Z}_k + \Delta\mathbf{Z}$, the resulting phasor increments $(\Delta\mathbf{V}, \Delta\mathbf{I})$ throughout the network are produced by inserting a compensation phasor voltage source $\mathbf{V}_c = \mathbf{I}_k'\,\Delta\mathbf{Z} = \frac{\mathbf{I}_k\,\Delta\mathbf{Z}}{1 + \Delta\mathbf{Z}/\mathbf{Z}_{\text{Th},k}}$ opposing $\mathbf{I}_k$ in the modified branch with all original independent sources deactivated.

### 5.6.2 Tellegen's theorem and complex power

For any lumped network obeying KCL and KVL at frequency $\omega$, $\sum_{k=1}^b \mathbf{V}_k \mathbf{I}_k = 0$. Because the conjugated phasor currents $\{\mathbf{I}_k^*\}$ also satisfy KCL ($\mathbf{A}\mathbf{I}^* = (\mathbf{A}\mathbf{I})^* = \mathbf{0}$), Tellegen's theorem immediately proves **Conservation of Complex Power**:

$$\sum_{k=1}^{b} \mathbf{S}_k = \sum_{k=1}^{b} \mathbf{V}_k \mathbf{I}_k^* = 0 \qquad \Longrightarrow \qquad \sum P_{\text{absorbed}} = \sum P_{\text{supplied}}, \quad \sum Q_{\text{absorbed}} = \sum Q_{\text{supplied}}$$

### 5.6.3 Miller's theorem

A floating feedback impedance $\mathbf{Z}$ connected between two nodes with complex voltage ratio $\mathbf{K} = \mathbf{V}_2 / \mathbf{V}_1$ ($\mathbf{K} \ne 1$) splits into two grounded shunt impedances:

$$\mathbf{Z}_1 = \frac{\mathbf{Z}}{1 - \mathbf{K}}, \qquad \mathbf{Z}_2 = \frac{\mathbf{K}\mathbf{Z}}{\mathbf{K} - 1}$$

---


![Figure 5.6](./assets/Figure-5.6.png)
> *Figure 5.6: AC Miller's theorem splitting a bridging impedance $Z$ across a voltage-gain block ($K = \\mathbf{V}_2/\\mathbf{V}_1$) into decoupled shunt impedances $Z/(1-K)$ and $Z/(1-1/K)$.*

## 5.7 AC Bridges

An **AC bridge** generalizes the DC Wheatstone bridge to four complex impedances $\mathbf{Z}_1, \mathbf{Z}_2, \mathbf{Z}_3, \mathbf{Z}_4$ excited by an AC source $\mathbf{V}_s$ at frequency $\omega$ with an AC null detector (headphones, lock-in amplifier, or oscilloscope) across the central diagonal.

**General AC Bridge Balance Condition:**
Zero current flows through the null detector ($\mathbf{V}_{ab} = 0$) when products of opposite arm impedances are equal:

$$\mathbf{Z}_1 \mathbf{Z}_4 = \mathbf{Z}_2 \mathbf{Z}_3 \qquad \Longleftrightarrow \qquad \begin{cases} |\mathbf{Z}_1||\mathbf{Z}_4| = |\mathbf{Z}_2||\mathbf{Z}_3| & (\text{Magnitude balance}) \\ \theta_1 + \theta_4 = \theta_2 + \theta_3 & (\text{Phase-angle balance}) \end{cases}$$

Equating real and imaginary parts yields **two independent balance equations**, allowing simultaneous measurement of **two unknown parameters** (such as unknown inductance $L_x$ and coil resistance $R_x$, or capacitance $C_x$ and dissipation factor $D$).

### 5.7.1 Maxwell, Hay, Schering, and Wien bridges

1. **Maxwell Inductance-Capacitance Bridge:** Measures a **medium-$Q$ inductor** ($1 < Q < 10$, unknown $L_x, R_x$ in arm 1) by comparing it against a known standard capacitor $C_4$ in parallel with $R_4$ in the opposite arm (arm 4), with pure resistors $R_2, R_3$ in arms 2 and 3.
2. **Hay Bridge:** Measures a **high-$Q$ inductor** ($Q > 10$, unknown $L_x, R_x$ in arm 1) by placing standard capacitor $C_4$ in **series** with $R_4$ in arm 4 (requiring much smaller $R_4$ values than Maxwell's bridge for high-$Q$ coils).
3. **Schering Bridge:** Precision high-voltage bridge for measuring **unknown capacitance $C_x$ and dielectric loss / dissipation factor $D = \tan\delta = \omega R_x C_x$** (arm 1 = series $R_x\text{-}C_x$, arm 2 = standard lossless capacitor $C_2$, arm 3 = pure resistor $R_3$, arm 4 = parallel $R_4 \parallel C_4$).
4. **Wien Bridge:** Frequency-selective bridge with series $R_1\text{-}C_1$ in arm 1, parallel $R_2 \parallel C_2$ in arm 2, and pure resistors $R_3, R_4$ in arms 3 and 4—used both as a **precision audio frequency meter** and as the frequency-determining feedback network in **Wien-bridge sinusoidal oscillators**.


![Figure 5.5](./assets/Figure-5.5.png)
> *Figure 5.5: Four classic AC bridge topologies: Maxwell inductance bridge, Hay high-$Q$ inductance bridge, Schering capacitance bridge, and Wien frequency bridge.*

### 5.7.2 Balance conditions

| AC Bridge | Unknown Arm ($\mathbf{Z}_1$) | Opposite / Reference Arm ($\mathbf{Z}_4$ or $\mathbf{Z}_2$) | Exact Balance Equations ($\mathbf{Z}_1 \mathbf{Z}_4 = \mathbf{Z}_2 \mathbf{Z}_3$) | Frequency Dependent? |
| :--- | :--- | :--- | :--- | :--- |
| **Maxwell Bridge** ($1 < Q < 10$) | Series $R_x + j\omega L_x$ | Parallel $R_4 \parallel C_4$ ($\mathbf{Y}_4 = \frac{1}{R_4} + j\omega C_4$); $\mathbf{Z}_2=R_2,\ \mathbf{Z}_3=R_3$ | $R_x = \dfrac{R_2 R_3}{R_4}, \qquad L_x = R_2 R_3 C_4$ | **No** (independent of $\omega$) |
| **Hay Bridge** ($Q > 10$) | Series $R_x + j\omega L_x$ | Series $R_4 - j\frac{1}{\omega C_4}$; $\mathbf{Z}_2=R_2,\ \mathbf{Z}_3=R_3$ | $R_x = \dfrac{\omega^2 R_2 R_3 R_4 C_4^2}{1 + \omega^2 R_4^2 C_4^2}, \quad L_x = \dfrac{R_2 R_3 C_4}{1 + \omega^2 R_4^2 C_4^2}$ | **Yes** (depends on $\omega$) |
| **Schering Bridge** ($C_x, \tan\delta$) | Series $R_x - j\frac{1}{\omega C_x}$ | Parallel $R_4 \parallel C_4$; $\mathbf{Z}_2 = -j\frac{1}{\omega C_2},\ \mathbf{Z}_3 = R_3$ | $C_x = C_2 \dfrac{R_4}{R_3}, \quad R_x = R_3 \dfrac{C_4}{C_2}, \quad D = \omega R_4 C_4$ | **No** (for $R_x, C_x$) |
| **Wien Bridge** (Frequency $f_0$) | Series $R_1 - j\frac{1}{\omega C_1}$ | Arm 2: $R_2 \parallel C_2$; $\mathbf{Z}_3 = R_3,\ \mathbf{Z}_4 = R_4$ | $\dfrac{R_3}{R_4} = \dfrac{R_1}{R_2} + \dfrac{C_2}{C_1}, \qquad \omega_0 = \dfrac{1}{\sqrt{R_1 R_2 C_1 C_2}}$ | **Yes** (measures $\omega_0$) |

> [!tip] Tip
> **Why Maxwell Bridge Balance is Frequency-Independent:** Because $\mathbf{Z}_1 = R_x + j\omega L_x$ and $\mathbf{Y}_4 = 1/R_4 + j\omega C_4$ have the exact same frequency dependence in $\mathbf{Z}_1 = R_2 R_3 \mathbf{Y}_4$, $\omega$ cancels out completely—allowing Maxwell's bridge to balance even with a distorted, harmonic-rich excitation waveform!

![Figure 5.2](./assets/Figure-5.2.png)
> *Figure 5.2: Standard four-arm AC bridge topologies: (a) Maxwell inductance-capacitance bridge, (b) Hay high-$Q$ inductance bridge, (c) Schering capacitance/dissipation-factor bridge, and (d) Wien frequency bridge.*

### 5.7.3 Applications

* **Maxwell & Hay Bridges:** Precision measurement of inductor self-inductance $L$, coil quality factor $Q = \omega L_x / R_x$, and incremental permeability of magnetic cores.
* **Schering Bridge:** High-voltage insulation testing of power cables, bushings, and capacitors (measuring dielectric loss angle $\tan\delta$).
* **Wien Bridge:** Frequency measurement, harmonic distortion analyzers (notch filter), and amplitude-stabilized low-distortion sine-wave oscillators (where $R_1 = R_2 = R,\ C_1 = C_2 = C \implies f_0 = \frac{1}{2\pi RC}$ and $R_3 / R_4 = 2$).

---

[[INDEX|← Syllabus]] | [[04-Resonance|← Previous]] | [[06-Coupled-Circuits|Next →]]