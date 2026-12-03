---
subject: "Network Theory"
topic: 3
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[02-Network-Theorems-DC-Circuits|← Previous]] | [[04-Resonance|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 3. Single-Phase AC Circuits

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Single-Phase AC Circuits))
    Alternating Quantities
      Electromagnetic Sinusoid Generation
      Amplitude Frequency Period Phase
      Average and RMS Values
      Form Factor and Peak Factor
      Lead and Lag Phase Relations
    Phasor Representation
      Steinmetz Rotating Vector
      Rectangular Polar Exponential Forms
      Phasor Algebra and Diagrams
    Basic Element AC Response
      Resistor In-Phase Response
      Inductor 90 Deg Lagging Current
      Capacitor 90 Deg Leading Current
      Reactance X and Susceptance B
    Impedance and Admittance
      Complex Z and Y
      Impedance and Admittance Triangles
    Series and Parallel AC Circuits
      Series RL RC RLC
      Parallel RL RC RLC and Admittance Method
    AC Power Analysis
      Instantaneous Power
      Active P Reactive Q Apparent S Power
      Complex Power and Power Triangle
      Power Factor Correction
    Systematic AC Analysis and Loci
      Phasor Mesh and Nodal Analysis
      Impedance and Admittance Locus Diagrams
      Frequency Variation and Reactance Curves
```

---

## 3.1 Alternating Quantities

In steady-state Alternating Current (AC) systems, voltages and currents vary sinusoidally with time. Sinusoids are uniquely privileged in linear circuit theory because the derivative and integral of a sinusoid at frequency $\omega$ remain sinusoids of the **exact same frequency** $\omega$, transforming differential equations into algebraic complex-number equations.

### 3.1.1 Generation of alternating voltage

When a planar coil of $N$ turns and cross-sectional area $A$ rotates at constant angular velocity $\omega$ ($\text{rad/s}$) inside a uniform magnetic flux density $\mathbf{B}$ ($\text{T}$), the magnetic flux linking the coil at time $t$ is $\Phi(t) = B A \cos(\omega t)$. By **Faraday's law of electromagnetic induction**, the induced electromotive force (EMF) is:

$$v(t) = -N\frac{d\Phi(t)}{dt} = N B A \omega \sin(\omega t) = V_m \sin(\omega t)$$

where $V_m = N B A \omega$ is the peak induced voltage amplitude.


![Figure 3.12](./assets/Figure-3.12.png)
> *Figure 3.12: Generation of single-phase sinusoidal EMF $e(t) = E_m \\sin(\\omega t)$ by a loop rotating at angular velocity $\\omega$ inside a uniform magnetic field.*

### 3.1.2 Sinusoidal waveform: amplitude, frequency, period, phase

A general sinusoidal voltage or current waveform is written in standard cosine or sine reference form:

$$v(t) = V_m \cos(\omega t + \theta_v) \qquad \text{or} \qquad v(t) = V_m \sin(\omega t + \phi_v)$$

1. **Peak Value / Amplitude ($V_m$):** Maximum instantaneous excursion from zero (peak-to-peak value is $V_{\text{pp}} = 2 V_m$).
2. **Angular Frequency ($\omega$):** Rate of change of phase angle in **radians per second ($\text{rad/s}$)**.
3. **Cyclic Frequency ($f$) & Period ($T$):** Number of complete cycles per second in **hertz ($\text{Hz} = \text{s}^{-1}$)** and duration of one cycle in **seconds ($\text{s}$)**:
   $$\omega = 2\pi f = \frac{2\pi}{T}, \qquad T = \frac{1}{f}$$
4. **Phase Angle ($\theta_v$ or $\phi_v$):** Angular shift (in radians or degrees) specifying the waveform's value at $t = 0$.

### 3.1.3 Average and RMS value of sinusoids

* **Full-Cycle Average Value:** Over one complete period $T = 2\pi/\omega$, positive and negative half-cycles cancel identically:
  $$V_{\text{avg,full}} = \frac{1}{T}\int_0^T V_m \sin(\omega t)\, dt = 0$$
* **Half-Cycle (Rectified) Average Value ($V_{\text{avg}}$):** Averaging over one positive half-period $T/2 = \pi/\omega$:
  $$V_{\text{avg}} = \frac{1}{\pi}\int_0^{\pi} V_m \sin(\omega t)\, d(\omega t) = \frac{V_m}{\pi}\big[-\cos(\omega t)\big]_0^{\pi} = \frac{2 V_m}{\pi} \approx 0.6366\, V_m$$
* **Root-Mean-Square (RMS / Effective) Value ($V_{\text{rms}}$):** Squaring $v(t) = V_m \sin(\omega t)$ and averaging over one period using $\sin^2(\omega t) = \frac{1}{2}[1 - \cos(2\omega t)]$:
  $$V_{\text{rms}} = \sqrt{\frac{1}{2\pi}\int_0^{2\pi} V_m^2 \sin^2(\omega t)\, d(\omega t)} = \sqrt{\frac{V_m^2}{2\pi}\int_0^{2\pi} \frac{1 - \cos(2\omega t)}{2}\, d(\omega t)} = \frac{V_m}{\sqrt{2}} \approx 0.7071\, V_m$$

### 3.1.4 Form factor and peak factor of common waveforms

For a pure full-wave sinusoid:
$$FF = \frac{V_{\text{rms}}}{V_{\text{avg}}} = \frac{V_m / \sqrt{2}}{2 V_m / \pi} = \frac{\pi}{2\sqrt{2}} \approx 1.1107, \qquad PF = \frac{V_m}{V_{\text{rms}}} = \frac{V_m}{V_m / \sqrt{2}} = \sqrt{2} \approx 1.4142$$

### 3.1.5 Phase difference and lead/lag

Compare two sinusoids of identical frequency $\omega$ expressed in the **same trigonometric function** (both cosine or both sine) with **positive amplitudes**:
$$v(t) = V_m \cos(\omega t + \theta_v), \qquad i(t) = I_m \cos(\omega t + \theta_i)$$
* **Phase Difference:** $\Delta\theta = \theta_v - \theta_i$.
* If $\theta_v > \theta_i$: $v(t)$ reaches its peak earlier in time than $i(t)$ — **$v(t)$ leads $i(t)$** by $(\theta_v - \theta_i)$, or equivalently **$i(t)$ lags $v(t)$** by $(\theta_v - \theta_i)$.
* If $\theta_v = \theta_i$: $v(t)$ and $i(t)$ are **in phase**.
* If $\theta_v - \theta_i = \pm 180^\circ$: $v(t)$ and $i(t)$ are **out of phase (in phase opposition)**.

*(Trigonometric conversion identities for standardizing signs/functions:* $-\cos(\omega t) = \cos(\omega t \pm 180^\circ)$, $\sin(\omega t) = \cos(\omega t - 90^\circ)$, $\cos(\omega t) = \sin(\omega t + 90^\circ)$*.)*

---


![Figure 3.13](./assets/Figure-3.13.png)
> *Figure 3.13: Beginner guide to phase lead versus lag on sinusoidal waveforms (identifying which peak occurs earlier in time) and $0^\\circ$, $90^\\circ$, and $180^\\circ$ phase shifts.*

## 3.2 Phasor Representation

Introduced by Charles Proteus Steinmetz in 1893, the **phasor transform** maps steady-state sinusoidal time functions of a single frequency $\omega$ into stationary complex numbers in the complex plane.

### 3.2.1 Phasors and rotating vectors

By **Euler's identity** $e^{j\theta} = \cos\theta + j\sin\theta$ (where $j = \sqrt{-1}$), any cosine sinusoid $v(t) = V_m \cos(\omega t + \theta_v)$ is the real part of a counter-clockwise rotating complex exponential vector:

$$v(t) = \operatorname{Re}\left\{V_m e^{j(\omega t + \theta_v)}\right\} = \operatorname{Re}\left\{\big(V_m e^{j\theta_v}\big) e^{j\omega t}\right\}$$

Dropping the common time-rotation factor $e^{j\omega t}$ (which is identical for every branch in a single-frequency linear AC network) defines the stationary **phasor** $\mathbf{V}$:

$$\mathbf{V} = V_m \angle \theta_v = V_m e^{j\theta_v} \quad (\text{Peak Phasor}) \qquad \text{or} \qquad \mathbf{V}_{\text{rms}} = \frac{V_m}{\sqrt{2}} \angle \theta_v \quad (\text{RMS Phasor})$$

*(Note: Power engineering and three-phase circuits universally use **RMS phasors**, whereas electronics/signal analysis often uses **peak phasors**; always verify which convention is used before computing power.)*

### 3.2.2 Rectangular and polar forms

A complex phasor $\mathbf{A}$ is represented equivalently in three forms:
1. **Polar Form:** $\mathbf{A} = A \angle \theta$, where magnitude $A = \sqrt{x^2 + y^2}$ and phase angle $\theta = \operatorname{atan2}(y, x)$.
2. **Rectangular (Cartesian) Form:** $\mathbf{A} = x + j y = A\cos\theta + j A\sin\theta$.
3. **Complex Exponential Form:** $\mathbf{A} = A e^{j\theta}$.

### 3.2.3 Phasor algebra

* **Addition & Subtraction:** Must be performed in **rectangular form**:
  $$(x_1 + j y_1) \pm (x_2 + j y_2) = (x_1 \pm x_2) + j(y_1 \pm y_2)$$
* **Multiplication & Division:** Performed most cleanly in **polar / exponential form**:
  $$(A_1 \angle \theta_1)(A_2 \angle \theta_2) = (A_1 A_2) \angle (\theta_1 + \theta_2), \qquad \frac{A_1 \angle \theta_1}{A_2 \angle \theta_2} = \left(\frac{A_1}{A_2}\right) \angle (\theta_1 - \theta_2)$$
* **Time Differentiation & Integration in the Phasor Domain:**
  Because $\frac{d}{dt}\big[V_m e^{j(\omega t + \theta)}\big] = (j\omega) V_m e^{j(\omega t + \theta)}$, time differentiation and integration map directly to algebraic multiplication and division by $j\omega$:
  $$\frac{dv(t)}{dt} \quad \Longleftrightarrow \quad j\omega \mathbf{V}, \qquad \int v(t)\, dt \quad \Longleftrightarrow \quad \frac{\mathbf{V}}{j\omega} = -j\frac{\mathbf{V}}{\omega}$$

### 3.2.4 Phasor diagrams

A **phasor diagram** plots all branch voltage and current phasors as vectors from the origin in the complex plane (with real axis horizontal and imaginary axis vertical), visually displaying phase leads, lags, and KVL/KCL vector triangle closures.

### 3.2.5 Complex exponential form

Using $\mathbf{V} = V_m e^{j\theta_v}$, the time-domain signal is recovered uniquely at any frequency $\omega$ via $v(t) = \operatorname{Re}\{\mathbf{V} e^{j\omega t}\}$.

![Figure 3.1](./assets/Figure-3.1.png)
> *Figure 3.1: Sinusoidal waveform $v(t) = V_m \cos(\omega t + \theta_v)$ and $i(t) = I_m \cos(\omega t + \theta_i)$ in the time domain alongside their stationary complex-plane phasor diagram showing phase angle $\Delta\theta = \theta_v - \theta_i$.*

---

## 3.3 Response of Basic Elements

Applying a sinusoidal current $i(t) = I_m \cos(\omega t + \theta_i)$ ($\mathbf{I} = I_m \angle \theta_i$) to each ideal passive element establishes its frequency-domain Ohm's law:

### 3.3.1 AC voltage across a resistor

$$v_R(t) = R\, i(t) = R I_m \cos(\omega t + \theta_i) \quad \Longleftrightarrow \quad \mathbf{V}_R = R\, \mathbf{I}$$
* **Phase Relation:** Voltage and current are **strictly in phase** ($\theta_v - \theta_i = 0^\circ$).

### 3.3.2 AC voltage across an inductor

$$v_L(t) = L\frac{di(t)}{dt} = -\omega L I_m \sin(\omega t + \theta_i) = \omega L I_m \cos(\omega t + \theta_i + 90^\circ) \quad \Longleftrightarrow \quad \mathbf{V}_L = j\omega L\, \mathbf{I} = j X_L\, \mathbf{I}$$
* **Phase Relation:** Inductor voltage **leads** inductor current by **$90^\circ$** (equivalently, inductor current **lags** inductor voltage by **$90^\circ$** — mnemonic: **ELI**).

### 3.3.3 AC voltage across a capacitor

$$i_C(t) = C\frac{dv_C(t)}{dt} \quad \Longleftrightarrow \quad \mathbf{I}_C = j\omega C\, \mathbf{V}_C \quad \Longleftrightarrow \quad \mathbf{V}_C = \frac{1}{j\omega C}\, \mathbf{I}_C = -j\frac{1}{\omega C}\, \mathbf{I}_C = -j X_C\, \mathbf{I}_C$$
* **Phase Relation:** Capacitor current **leads** capacitor voltage by **$90^\circ$** (equivalently, capacitor voltage **lags** capacitor current by **$90^\circ$** — mnemonic: **ICE**).

### 3.3.4 Reactance and susceptance

* **Inductive Reactance ($X_L$):** $X_L = \omega L = 2\pi f L$ ($\Omega$, always positive; $X_L = 0$ at DC, $X_L \to \infty$ as $f \to \infty$).
* **Capacitive Reactance ($X_C$):** $X_C = \frac{1}{\omega C} = \frac{1}{2\pi f C}$ ($\Omega$, always positive; $X_C \to \infty$ at DC, $X_C \to 0$ as $f \to \infty$).
* **Susceptance ($B$):** Imaginary part of admittance $\mathbf{Y} = 1/\mathbf{Z}$:
  * For an inductor: $\mathbf{Y}_L = \frac{1}{j\omega L} = -j\frac{1}{\omega L} = j B_L \implies B_L = -\frac{1}{\omega L} = -\frac{1}{X_L} < 0$.
  * For a capacitor: $\mathbf{Y}_C = j\omega C = j B_C \implies B_C = +\omega C = +\frac{1}{X_C} > 0$.

![Figure 3.2](./assets/Figure-3.2.png)
> *Figure 3.2: Time-domain waveforms and phasor diagrams for sinusoidal steady-state excitation of (a) an ideal resistor ($\mathbf{V}_R$ in phase with $\mathbf{I}$), (b) an ideal inductor ($\mathbf{V}_L$ leads $\mathbf{I}$ by $90^\circ$), and (c) an ideal capacitor ($\mathbf{V}_C$ lags $\mathbf{I}$ by $90^\circ$).*

---

## 3.4 Impedance and Admittance

### 3.4.1 Complex impedance and admittance

* **Complex Impedance ($\mathbf{Z}$):** Ratio of voltage phasor to current phasor at frequency $\omega$ (measured in ohms, $\Omega$). Note that $\mathbf{Z}$ is a **complex operator**, *not* a time-varying sinusoidal phasor:
  $$\mathbf{Z}(j\omega) = \frac{\mathbf{V}}{\mathbf{I}} = R + j X = |\mathbf{Z}| \angle \theta_Z$$
  where $R = \operatorname{Re}\{\mathbf{Z}\}$ is **resistance**, $X = \operatorname{Im}\{\mathbf{Z}\}$ is **reactance**, $|\mathbf{Z}| = \sqrt{R^2 + X^2}$, and $\theta_Z = \arctan(X/R) = \theta_v - \theta_i$ is the **impedance angle**.
* **Complex Admittance ($\mathbf{Y}$):** Reciprocal of complex impedance (measured in siemens, $\text{S}$):
  $$\mathbf{Y}(j\omega) = \frac{1}{\mathbf{Z}(j\omega)} = \frac{\mathbf{I}}{\mathbf{V}} = G + j B = |\mathbf{Y}| \angle \theta_Y$$
  where **conductance** $G$ and **susceptance** $B$ relate to $R$ and $X$ via:
  $$G + j B = \frac{1}{R + j X} = \frac{R - j X}{R^2 + X^2} \quad \Longrightarrow \quad G = \frac{R}{R^2 + X^2}, \qquad B = \frac{-X}{R^2 + X^2}$$

> [!warning] Common Pitfall
> In general, $G \ne 1/R$ and $B \ne 1/X$ whenever both resistance and reactance are present in the same branch! Only when $X = 0$ does $G = 1/R$, and only when $R = 0$ does $B = -1/X$.

### 3.4.2 Impedance of R, L, C combinations

Impedances combine in series and parallel using the exact same algebraic rules as DC resistors:
* **Series Impedances:** $\mathbf{Z}_{\text{eq}} = \mathbf{Z}_1 + \mathbf{Z}_2 + \dots + \mathbf{Z}_n$.
* **Parallel Impedances / Admittances:** $\mathbf{Y}_{\text{eq}} = \mathbf{Y}_1 + \mathbf{Y}_2 + \dots + \mathbf{Y}_n \iff \frac{1}{\mathbf{Z}_{\text{eq}}} = \sum_{k=1}^n \frac{1}{\mathbf{Z}_k}$.

### 3.4.3 Impedance triangle

Plotting $R$ along the horizontal real axis and net reactance $X = X_L - X_C$ along the vertical imaginary axis forms a right triangle (**impedance triangle**) with hypotenuse $|\mathbf{Z}| = \sqrt{R^2 + X^2}$ and angle $\theta_Z = \arctan(X/R)$:
* $X > 0$ ($\theta_Z > 0$): **Inductive** impedance (current lags voltage).
* $X < 0$ ($\theta_Z < 0$): **Capacitive** impedance (current leads voltage).
* $X = 0$ ($\theta_Z = 0$): **Purely resistive** impedance (current in phase with voltage).

### 3.4.4 Admittance triangle

Plotting $G$ horizontally and net susceptance $B = B_C + B_L$ vertically forms the **admittance triangle** with hypotenuse $|\mathbf{Y}| = \sqrt{G^2 + B^2}$ and angle $\theta_Y = -\theta_Z = \arctan(B/G)$.

---


![Figure 3.7](./assets/Figure-3.7.png)
> *Figure 3.7: Impedance triangle ($R, X, Z, \\theta$) and admittance triangle ($G, B, Y, -\\theta$) for inductive and capacitive single-phase AC loads.*

## 3.5 Series AC Circuits

In a series AC circuit carrying common current phasor $\mathbf{I} = I \angle 0^\circ$:

### 3.5.1 R-L series circuit

$$\mathbf{Z} = R + j\omega L = R + j X_L = \sqrt{R^2 + X_L^2} \angle \theta, \qquad \theta = \arctan\left(\frac{\omega L}{R}\right) \in (0^\circ, 90^\circ)$$
$$\mathbf{V} = \mathbf{V}_R + \mathbf{V}_L = I R + j I X_L \implies V = \sqrt{V_R^2 + V_L^2}$$

### 3.5.2 R-C series circuit

$$\mathbf{Z} = R - j\frac{1}{\omega C} = R - j X_C = \sqrt{R^2 + X_C^2} \angle -\theta, \qquad \theta = \arctan\left(\frac{1}{\omega R C}\right) \in (0^\circ, 90^\circ)$$
$$\mathbf{V} = \mathbf{V}_R + \mathbf{V}_C = I R - j I X_C \implies V = \sqrt{V_R^2 + V_C^2}$$

### 3.5.3 R-L-C series circuit

$$\mathbf{Z} = R + j(X_L - X_C) = R + j\left(\omega L - \frac{1}{\omega C}\right), \qquad |\mathbf{Z}| = \sqrt{R^2 + (X_L - X_C)^2}, \qquad \theta_Z = \arctan\left(\frac{X_L - X_C}{R}\right)$$

### 3.5.4 Voltage drops and phasor diagrams

Because $\mathbf{V}_L = j I X_L$ and $\mathbf{V}_C = -j I X_C$ are $180^\circ$ out of phase with each other, their voltages partially or completely cancel, giving total supply voltage magnitude:

$$V = \sqrt{V_R^2 + (V_L - V_C)^2}$$

Note that in a series $R\text{-}L\text{-}C$ circuit near resonance, individual reactive drops $V_L$ and $V_C$ can substantially exceed the total applied supply voltage $V$!

![Figure 3.3](./assets/Figure-3.3.png)
> *Figure 3.3: (a) Impedance triangle and admittance triangle geometry, and (b) series $R\text{-}L\text{-}C$ circuit voltage phasor diagram showing opposing reactive drops $\mathbf{V}_L$ and $\mathbf{V}_C$ summing vectorially with $\mathbf{V}_R$ to equal supply voltage $\mathbf{V}$.*

---

## 3.6 Parallel AC Circuits

In a parallel AC circuit sharing common applied voltage phasor $\mathbf{V} = V \angle 0^\circ$:

### 3.6.1 R-L parallel circuit

$$\mathbf{Y} = \frac{1}{R} + \frac{1}{j\omega L} = G - j B_L, \qquad \mathbf{I} = \mathbf{I}_R + \mathbf{I}_L = \frac{\mathbf{V}}{R} - j\frac{\mathbf{V}}{X_L} \implies I = \sqrt{I_R^2 + I_L^2}$$

### 3.6.2 R-C parallel circuit

$$\mathbf{Y} = \frac{1}{R} + j\omega C = G + j B_C, \qquad \mathbf{I} = \mathbf{I}_R + \mathbf{I}_C = \frac{\mathbf{V}}{R} + j\frac{\mathbf{V}}{X_C} \implies I = \sqrt{I_R^2 + I_C^2}$$

### 3.6.3 R-L-C parallel circuit

$$\mathbf{Y} = G + j(B_C - B_L) = \frac{1}{R} + j\left(\omega C - \frac{1}{\omega L}\right), \qquad I = \sqrt{I_R^2 + (I_C - I_L)^2}, \qquad \theta_I = \arctan\left(\frac{I_C - I_L}{I_R}\right)$$


![Figure 3.8](./assets/Figure-3.8.png)
> *Figure 3.8: Parallel $R\\text{-}L$, $R\\text{-}C$, and $R\\text{-}L\\text{-}C$ AC circuits alongside their branch-current phasor diagrams ($\\mathbf{I}_R, \\mathbf{I}_L, \\mathbf{I}_C$) and total supply current $\\mathbf{I}$.*

### 3.6.4 Admittance method

For multiple parallel branches with admittances $\mathbf{Y}_1, \mathbf{Y}_2, \dots, \mathbf{Y}_n$, total admittance is simply $\mathbf{Y}_{\text{eq}} = \sum_{k=1}^n \mathbf{Y}_k = G_{\text{eq}} + j B_{\text{eq}}$, total current is $\mathbf{I} = \mathbf{V}\mathbf{Y}_{\text{eq}}$, and **phasor current division** into branch $k$ is:

$$\mathbf{I}_k = \left(\frac{\mathbf{Y}_k}{\mathbf{Y}_1 + \mathbf{Y}_2 + \dots + \mathbf{Y}_n}\right)\mathbf{I}$$

### 3.6.5 Series-parallel circuits

General single-frequency AC ladder and bridge networks reduce by converting every $R, L, C$ into its complex impedance $\mathbf{Z}_k(j\omega)$ and applying complex series-parallel, voltage/current division, and $\Delta\text{-}Y$ transformations directly in the phasor domain.

---


![Figure 3.10](./assets/Figure-3.10.png)
> *Figure 3.10: Combined series-parallel AC impedance network reduced step-by-step into an equivalent impedance $Z_{eq}$ with corresponding branch-current and node-voltage phasors.*

## 3.7 Power in AC Circuits

### 3.7.1 Instantaneous power

Consider a general passive AC load with terminal voltage $v(t) = V_m \cos(\omega t + \theta_v)$ and current $i(t) = I_m \cos(\omega t + \theta_i)$, where $\theta = \theta_v - \theta_i$ is the impedance phase angle. Using $\cos\alpha\cos\beta = \frac{1}{2}[\cos(\alpha - \beta) + \cos(\alpha + \beta)]$, the **instantaneous power** $p(t) = v(t)i(t)$ is:

$$p(t) = \frac{V_m I_m}{2}\cos(\theta_v - \theta_i) + \frac{V_m I_m}{2}\cos(2\omega t + \theta_v + \theta_i)$$

Setting $\theta_i = 0$ ($\theta_v = \theta$) and using RMS values $V_{\text{rms}} = V_m/\sqrt{2}$ and $I_{\text{rms}} = I_m/\sqrt{2}$ decomposes $p(t)$ into two orthogonal physical terms:

$$p(t) = \underbrace{V_{\text{rms}} I_{\text{rms}} \cos\theta (1 + \cos 2\omega t)}_{\text{Unidirectional active power } (\ge 0)} + \underbrace{V_{\text{rms}} I_{\text{rms}} \sin\theta \sin 2\omega t}_{\text{Zero-average oscillating reactive power}}$$

Notice that instantaneous power oscillates at **twice the supply frequency ($2\omega$)** and becomes negative during portions of each cycle whenever $\theta \ne 0$ (meaning reactive elements return stored energy back to the source).

### 3.7.2 Real (active), reactive, and apparent power

1. **Real (Active / Average) Power ($P$):** Time average of $p(t)$ over one period, representing actual irreversible power converted into heat or mechanical work, measured in **watts ($\text{W}$)**:
   $$P = \frac{1}{T}\int_0^T p(t)\, dt = V_{\text{rms}} I_{\text{rms}} \cos\theta = I_{\text{rms}}^2 R = \frac{V_{\text{rms}}^2}{R} \quad (\text{W})$$
2. **Reactive Power ($Q$):** Amplitude of the oscillating energy-exchange power stored and returned each half-cycle by inductors and capacitors, measured in **volt-amperes reactive ($\text{VAR}$)**:
   $$Q = V_{\text{rms}} I_{\text{rms}} \sin\theta = I_{\text{rms}}^2 X \quad (\text{VAR})$$
   * **Inductive load ($\theta > 0$, lagging PF):** $Q > 0$ (absorbs positive reactive power).
   * **Capacitive load ($\theta < 0$, leading PF):** $Q < 0$ (delivers reactive power / absorbs negative VARs).
   * **Purely resistive load ($\theta = 0$):** $Q = 0$.
3. **Apparent Power ($S$):** Product of RMS voltage and RMS current magnitudes (governing equipment kVA ratings of transformers, generators, and cables), measured in **volt-amperes ($\text{VA}$)**:
   $$S = V_{\text{rms}} I_{\text{rms}} = \sqrt{P^2 + Q^2} \quad (\text{VA})$$

### 3.7.3 Power triangle

Plotting active power $P$ horizontally and reactive power $Q$ vertically forms the right-angled **power triangle** with hypotenuse $S = \sqrt{P^2 + Q^2}$ and power-factor angle $\theta = \theta_v - \theta_i$:

$$P = S \cos\theta, \qquad Q = S \sin\theta, \qquad \tan\theta = \frac{Q}{P}$$


![Figure 3.9](./assets/Figure-3.9.png)
> *Figure 3.9: AC power triangle ($P, Q, S, \\theta$) paired with instantaneous power waveform $p(t) = v(t)i(t)$ showing average active power $P$ and double-frequency oscillation.*

### 3.7.4 Power factor and its improvement

The **Power Factor ($\text{PF}$)** is the dimensionless ratio of real power $P$ to apparent power $S$:

$$\text{PF} = \frac{P}{S} = \cos(\theta_v - \theta_i) = \cos\theta \in [0, 1]$$

* Always specify **lagging** (inductive load, current lags voltage, $Q > 0$) or **leading** (capacitive load, current leads voltage, $Q < 0$), since $\cos(+\theta) = \cos(-\theta)$.
* **Why Improve Low Power Factor?** Delivering a required real power $P$ at fixed supply voltage $V_{\text{rms}}$ demands line current $I_{\text{rms}} = \frac{P}{V_{\text{rms}} \cdot \text{PF}}$. A low power factor ($\text{PF} \ll 1$) forces much higher line current $I_{\text{rms}}$, increasing transmission $I^2 R_{\text{line}}$ copper losses (proportional to $1/\text{PF}^2$), causing larger voltage drops, and requiring oversized transformers and switchgear.

### 3.7.5 Complex power

**Complex Power ($\mathbf{S}$)** combines $P$ and $Q$ into a single complex quantity defined using the **complex conjugate of the RMS current phasor** ($\mathbf{I}_{\text{rms}}^* = I_{\text{rms}} \angle -\theta_i$):

$$\mathbf{S} = \mathbf{V}_{\text{rms}} \, \mathbf{I}_{\text{rms}}^* = (V_{\text{rms}} \angle \theta_v)(I_{\text{rms}} \angle -\theta_i) = V_{\text{rms}} I_{\text{rms}} \angle (\theta_v - \theta_i) = P + j Q$$

Using $\mathbf{V}_{\text{rms}} = \mathbf{I}_{\text{rms}} \mathbf{Z}$ or $\mathbf{I}_{\text{rms}} = \mathbf{V}_{\text{rms}} \mathbf{Y}$:

$$\mathbf{S} = |\mathbf{I}_{\text{rms}}|^2 \mathbf{Z} = \frac{|\mathbf{V}_{\text{rms}}|^2}{\mathbf{Z}^*} = |\mathbf{V}_{\text{rms}}|^2 \mathbf{Y}^*$$

By **Conservation of Complex Power** (a direct consequence of Tellegen's theorem), total complex power supplied by all sources equals the sum of complex powers absorbed by all branches ($\mathbf{S}_{\text{total}} = \sum P_k + j \sum Q_k$), even when branches are connected in arbitrary series-parallel combinations.

### 3.7.6 Power factor correction using capacitors

Most industrial loads (induction motors, transformers, arc furnaces) are **inductive** (consuming $P$ and $+Q_L$ at lagging power factor $\cos\theta_1$). Connecting a **shunt capacitor bank** in parallel across the load terminals supplies negative reactive power $-Q_C = -V_{\text{rms}}^2 \omega C$ locally, reducing net reactive power drawn from the utility line from $Q_1 = P \tan\theta_1$ down to $Q_2 = P \tan\theta_2$ without altering the real power $P$ delivered to the load:

$$Q_C = Q_1 - Q_2 = P(\tan\theta_1 - \tan\theta_2) \qquad \Longrightarrow \qquad C = \frac{Q_C}{\omega V_{\text{rms}}^2} = \frac{P(\tan\theta_1 - \tan\theta_2)}{2\pi f V_{\text{rms}}^2}$$

![Figure 3.4](./assets/Figure-3.4.png)
> *Figure 3.4: AC power triangle and shunt-capacitor power-factor correction showing reduction of reactive power from $Q_1$ to $Q_2$ (and apparent power from $S_1$ to $S_2$) at constant real power $P$.*

---

## 3.8 Mesh and Nodal Analysis of AC Circuits

### 3.8.1 Mesh analysis with phasors

Replace every resistor, inductor, and capacitor with its complex impedance ($R,\ j\omega L,\ \frac{1}{j\omega C}$), express all independent sources as phasors at frequency $\omega$, and write complex KVL equations around each independent mesh ($\mathbf{Z}_{\text{mesh}}\,\mathbf{I} = \mathbf{V}_s$). Supermesh rules apply identically whenever a phasor current source lies on a shared branch.

### 3.8.2 Nodal analysis with phasors

Replace every element with its complex admittance ($G,\ \frac{1}{j\omega L},\ j\omega C$) and apply KCL at every non-reference node ($\mathbf{Y}_{\text{node}}\,\mathbf{V} = \mathbf{I}_s$). Supernode rules apply identically whenever a phasor voltage source connects two non-reference nodes.

### 3.8.3 Circuits with dependent sources and mutual coupling

Controlled sources ($\mu\mathbf{V}_x,\ g_m\mathbf{V}_x,\ r_m\mathbf{I}_x,\ \beta\mathbf{I}_x$) and magnetically coupled inductances ($\pm j\omega M$) are included directly in the complex mesh or nodal equations alongside auxiliary constraint equations expressing controlling variables in terms of mesh currents or node voltages.

---


![Figure 3.11](./assets/Figure-3.11.png)
> *Figure 3.11: AC mesh and nodal phasor analysis of a circuit containing a dependent source and mutual coupling.*

## 3.9 Locus Diagrams

A **locus diagram** traces the path traced out in the complex plane by the tip of an impedance phasor $\mathbf{Z}$, admittance phasor $\mathbf{Y}$, or current phasor $\mathbf{I}$ as one circuit parameter ($R, L, C,$ or $\omega$) varies continuously from $0$ to $\infty$.

### 3.9.1 Locus of series R-L and R-C circuits

1. **Series $R\text{-}L$ with Variable $R$ ($0 \le R < \infty$) and Fixed $X_L$:**
   * **Impedance Locus ($\mathbf{Z} = R + j X_L$):** A horizontal straight half-line in Quadrant I at height $+X_L$ extending rightward from $(0, +X_L)$ to $(\infty, +X_L)$.
   * **Current Locus ($\mathbf{I} = \mathbf{V}/\mathbf{Z}$ at constant $\mathbf{V} = V \angle 0^\circ$):** By complex geometric inversion, a straight line not passing through the origin inverts into a **circle passing through the origin**! Specifically, since $I = \frac{V}{X_L}\sin\theta$ at angle $-\theta$, $\mathbf{I}$ traces a **lower semicircle in Quadrant IV** of diameter $I_{\max} = V / X_L$ centered at $(0, -j\frac{V}{2 X_L})$.
2. **Series $R\text{-}L$ with Fixed $R$ and Variable $X_L$ ($0 \le X_L < \infty$):**
   * **Impedance Locus ($\mathbf{Z} = R + j X_L$):** A vertical straight half-line in Quadrant I at abscissa $+R$ rising from $(R, 0)$ to $(R, +j\infty)$.
   * **Current Locus ($\mathbf{I} = \mathbf{V}/\mathbf{Z}$):** Traces a **right-half semicircle in Quadrant IV** of diameter $I_{\max} = V / R$ centered at $(\frac{V}{2R}, 0)$.
3. **Series $R\text{-}C$ Circuits:** By symmetry ($-j X_C$ instead of $+j X_L$), impedance loci lie in Quadrant IV and current loci trace semicircles in **Quadrant I**.

### 3.9.2 Locus of parallel circuits

In a parallel circuit consisting of a fixed branch $\mathbf{Y}_1 = G_1 + j B_1$ in parallel with a variable series branch $\mathbf{Z}_2(p)$, total admittance $\mathbf{Y}_{\text{total}} = \mathbf{Y}_1 + \mathbf{Y}_2(p)$ simply translates the semicircular admittance locus of branch 2 by the constant vector $\mathbf{Y}_1$ (used in induction-motor circle diagrams).

### 3.9.3 Inversion and circle diagrams

* **Geometric Inversion Theorem:** In the complex plane, inverting a straight line at perpendicular distance $d$ from the origin ($\mathbf{W} = 1/\mathbf{Z}$) maps it onto a **circle passing through the origin** with diameter $D = 1/d$ oriented along the perpendicular from the origin to the line.

![Figure 3.5](./assets/Figure-3.5.png)
> *Figure 3.5: Complex-plane locus diagrams for a series $R\text{-}L$ circuit with fixed $R$ and variable $X_L$: (a) vertical half-line impedance locus $\mathbf{Z} = R + j X_L$, and (b) semicircular current locus $\mathbf{I} = \mathbf{V}/\mathbf{Z}$ of diameter $V/R$ obtained by complex inversion.*

---

## 3.10 Frequency Response Concepts

### 3.10.1 Variation of impedance with frequency

Across angular frequency $0 \le \omega < \infty$:
* **Resistor ($R$):** Constant impedance $|\mathbf{Z}_R| = R$, phase $0^\circ$ at all frequencies.
* **Inductor ($j\omega L$):** Magnitude $|\mathbf{Z}_L| = \omega L$ increases linearly with frequency ($0$ at DC, $\infty$ as $\omega \to \infty$), phase $+90^\circ$.
* **Capacitor ($\frac{1}{j\omega C}$):** Magnitude $|\mathbf{Z}_C| = \frac{1}{\omega C}$ decreases hyperbolically with frequency ($\infty$ at DC, $0$ as $\omega \to \infty$), phase $-90^\circ$.

### 3.10.2 Reactance curves

Plotting signed reactance $X(\omega)$ versus frequency $\omega$ (Foster's reactance theorem for lossless $L\text{-}C$ networks):
* Inductive reactance $X_L(\omega) = +\omega L$ is a straight line with positive slope $+L$ passing through the origin.
* Capacitive reactance $-X_C(\omega) = -\frac{1}{\omega C}$ is a negative hyperbola rising monotonically from $-\infty$ at $\omega = 0$ toward $0$ as $\omega \to \infty$.
* Notably, **the slope $\frac{dX(\omega)}{d\omega}$ of any passive lossless $L\text{-}C$ reactance curve is strictly positive at every frequency**, intersecting the frequency axis ($X = 0$) at series resonances (zeros) and jumping through $\pm\infty$ at parallel antiresonances (poles).

![Figure 3.6](./assets/Figure-3.6.png)
> *Figure 3.6: Reactance versus frequency curves showing $X_L(\omega) = \omega L$, $-X_C(\omega) = -1/(\omega C)$, and net series $L\text{-}C$ reactance $X(\omega) = \omega L - 1/(\omega C)$ crossing zero at the resonant frequency $\omega_0 = 1/\sqrt{LC}$.*

---

[[INDEX|← Syllabus]] | [[02-Network-Theorems-DC-Circuits|← Previous]] | [[04-Resonance|Next →]]