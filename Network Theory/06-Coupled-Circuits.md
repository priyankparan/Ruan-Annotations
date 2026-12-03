---
subject: "Network Theory"
topic: 6
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[05-Network-Theorems-AC-Circuits|← Previous]] | [[07-Three-Phase-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 6. Coupled Circuits

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Coupled Circuits))
    Self and Mutual Inductance
      Self-Inductance L
      Mutual Inductance M
      Coefficient of Coupling k
      Dot Convention and Experimental Polarity
    Coupled Circuit Analysis
      KVL Equations with Mutual Voltage
      Series Aiding and Opposing
      Parallel Coupled Coils
      Mesh and Nodal Analysis
    Conductively Coupled Equivalents
      T-Equivalent Circuit
      Pi-Equivalent Circuit
      Common-Terminal Coupled Coils
    Ideal and Practical Transformers
      Turns Ratio and Voltage-Current Laws
      Impedance Reflection
      Air-Core Linear Transformer
      Practical Transformer Equivalent
    Tuned Coupled Circuits
      Single-Tuned Coupled Resonator
      Double-Tuned Coupled Resonator
      Critical Coupling and Bandwidth
```

---

## 6.1 Self and Mutual Inductance

When two coils are placed in close physical proximity—or wound on a shared ferromagnetic core—a time-varying magnetic flux produced by current in one coil links the turns of the other coil, inducing a voltage across it without any direct conductive wire connection (**magnetic coupling**).

### 6.1.1 Self-inductance

When a time-varying current $i_1(t)$ flows through an isolated $N_1$-turn coil, it establishes a magnetic flux $\Phi_1 = \Phi_{11} + \Phi_{12}$, where $\Phi_{11}$ is the leakage flux linking only coil 1 and $\Phi_{12}$ is the mutual flux linking coil 2. By Faraday's law, the self-induced EMF across coil 1 due to its own flux change is:

$$v_{1,\text{self}}(t) = N_1\frac{d\Phi_1}{dt} = \left(N_1\frac{d\Phi_1}{di_1}\right)\frac{di_1}{dt} = L_1\frac{di_1(t)}{dt}$$

where $L_1 = \frac{N_1 \Phi_1}{i_1} = \frac{N_1^2}{\mathcal{R}_1}$ ($\text{H}$) is the **self-inductance** of coil 1 ($\mathcal{R}_1$ is the magnetic reluctance of the flux path).

### 6.1.2 Mutual inductance

The portion $\Phi_{12}$ of coil 1's magnetic flux that links the $N_2$ turns of coil 2 induces a **mutually induced voltage** $v_{21}(t)$ across coil 2 proportional to the time rate of change of $i_1(t)$:

$$v_{21}(t) = N_2\frac{d\Phi_{12}}{dt} = \left(N_2\frac{d\Phi_{12}}{di_1}\right)\frac{di_1}{dt} = M_{21}\frac{di_1(t)}{dt}$$

Similarly, a current $i_2(t)$ in coil 2 produces flux $\Phi_{21}$ linking coil 1, inducing voltage $v_{12}(t) = M_{12}\frac{di_2(t)}{dt}$. By energy conservation in a linear bilateral magnetic medium, the two mutual inductances are identical:

$$M_{12} = M_{21} \equiv M \quad (\text{H})$$

### 6.1.3 Magnetic coupling between coils

Total instantaneous magnetic energy stored in a pair of coupled coils carrying currents $i_1$ and $i_2$ is:

$$w_m = \frac{1}{2} L_1 i_1^2 + \frac{1}{2} L_2 i_2^2 \pm M i_1 i_2$$

Because stored magnetic energy in any passive system must remain non-negative ($w_m \ge 0$) for *all* possible real values of $i_1$ and $i_2$, completing the square requires $\frac{1}{2} L_1 \left(i_1 \pm \frac{M}{L_1}i_2\right)^2 + \frac{1}{2}\left(L_2 - \frac{M^2}{L_1}\right)i_2^2 \ge 0$, which imposes a strict physical upper bound on mutual inductance $M$:

$$M \le \sqrt{L_1 L_2}$$

### 6.1.4 Coefficient of coupling

The dimensionless **coefficient of coupling** $k$ measures the fraction of total magnetic flux linking both coils:

$$k = \frac{M}{\sqrt{L_1 L_2}} \in [0, 1]$$

* $k = 0$: Zero magnetic coupling (coils magnetically isolated).
* $0 < k < 0.5$: **Loosely coupled** coils (typical air-core RF coils).
* $0.5 \le k < 1$: **Tightly coupled** coils.
* $k = 1$: **Unity / ideal coupling** ($M = \sqrt{L_1 L_2}$, zero leakage flux; approached in closed iron-core power transformers with $k \approx 0.99$).

### 6.1.5 Dot convention

Because circuit schematics do not show the physical winding chirality (clockwise vs. counter-clockwise) of coils on a core, the **dot convention** uses a solid dot (`•`) at one terminal of each coupled winding to specify mutual voltage polarity unambiguously:

* **Rule 1 (Current-to-Voltage Polarity):** If a current $i_1$ **enters** the dotted terminal of coil 1, the mutually induced voltage $M\frac{di_1}{dt}$ in coil 2 has its **positive (`+`) reference polarity at the dotted terminal** of coil 2. (Conversely, if $i_1$ *leaves* the dotted terminal of coil 1, the induced voltage in coil 2 is positive at the *undotted* terminal.)
* **Rule 2 (Flux Aiding vs. Opposing):** If both currents $i_1$ and $i_2$ simultaneously **enter** (or simultaneously **leave**) their respective dotted terminals, their magnetic fluxes **add (aid)** and the mutual term carries a **positive (`+`)** sign relative to the self-inductance term. If one current enters a dotted terminal while the other enters an undotted terminal, their fluxes **oppose** and the mutual term carries a **negative (`-`)** sign.

![Figure 6.1](./assets/Figure-6.1.png)
> *Figure 6.1: Physical winding sense on a shared magnetic core and the resulting schematic dot convention, illustrating (a) aiding fluxes (both currents entering dotted terminals, $+M$) and (b) opposing fluxes (one current entering dotted, one entering undotted, $-M$).*

### 6.1.6 Determining dot polarity experimentally

To find the dot polarity of an unmarked two-winding transformer in the lab:
1. Connect a DC battery $V_{\text{DC}}$ in series with a momentary switch across winding 1 (mark the terminal connected to the battery `+` lead with a dot).
2. Connect a DC analog voltmeter across winding 2 (`+` lead to terminal $a$, `-` lead to terminal $b$).
3. Close the switch briefly: current surges into the dotted terminal of winding 1, inducing a positive transient pulse in winding 2. If the voltmeter deflects **upscale (positive)**, terminal $a$ receives the matching dot; if it deflects **downscale (negative)**, terminal $b$ receives the dot.

---


![Figure 6.8](./assets/Figure-6.8.png)
> *Figure 6.8: Experimental dot-polarity test using a DC battery, momentary switch, and center-zero voltmeter observing kick deflection polarity upon switch closure.*

## 6.2 Analysis of Coupled Circuits

### 6.2.1 KVL equations with mutual inductance

In the steady-state AC phasor domain ($\frac{d}{dt} \leftrightarrow j\omega$), self-impedance is $j\omega L$ and mutual impedance is $j\omega M$. For two coupled coils carrying phasor currents $\mathbf{I}_1$ and $\mathbf{I}_2$:

$$\mathbf{V}_1 = j\omega L_1 \mathbf{I}_1 \pm j\omega M \mathbf{I}_2, \qquad \mathbf{V}_2 = \pm j\omega M \mathbf{I}_1 + j\omega L_2 \mathbf{I}_2$$

where the `$+$` sign applies when $\mathbf{I}_1$ and $\mathbf{I}_2$ both enter (or both leave) dotted terminals, and the `$-$` sign applies when one enters a dotted terminal and the other enters an undotted terminal.

### 6.2.2 Series connection: aiding and opposing

Connecting two coupled coils ($L_1, L_2, M$) in series so they carry the exact same current $i(t)$:
1. **Series-Aiding Connection** (current enters the dot of coil 1, exits the undotted end, and enters the dot of coil 2):
   $$v(t) = v_1 + v_2 = \left(L_1\frac{di}{dt} + M\frac{di}{dt}\right) + \left(L_2\frac{di}{dt} + M\frac{di}{dt}\right) = (L_1 + L_2 + 2M)\frac{di}{dt} \implies L_{\text{eq,aid}} = L_1 + L_2 + 2M$$
2. **Series-Opposing Connection** (current enters the dot of coil 1, exits the undotted end, and enters the *undotted* end of coil 2):
   $$v(t) = v_1 + v_2 = \left(L_1\frac{di}{dt} - M\frac{di}{dt}\right) + \left(L_2\frac{di}{dt} - M\frac{di}{dt}\right) = (L_1 + L_2 - 2M)\frac{di}{dt} \implies L_{\text{eq,opp}} = L_1 + L_2 - 2M$$

> [!tip] Tip
> Measuring $L_{\text{eq,aid}}$ and $L_{\text{eq,opp}}$ on an LCR meter immediately determines mutual inductance $M$ without opening the transformer:
> $$M = \frac{L_{\text{eq,aid}} - L_{\text{eq,opp}}}{4}$$


![Figure 6.5](./assets/Figure-6.5.png)
> *Figure 6.5: Series-aiding ($L_{eq} = L_1 + L_2 + 2M$) and series-opposing ($L_{eq} = L_1 + L_2 - 2M$) magnetically coupled coils with dot markings and flux directions.*

### 6.2.3 Parallel connection of coupled coils

**Derivation of Equivalent Inductance of Parallel Coupled Coils:**
Connect coils $L_1$ and $L_2$ in parallel across a common voltage $v(t)$ with total entering current $i = i_1 + i_2$:

$$v = L_1\frac{di_1}{dt} \pm M\frac{di_2}{dt}, \qquad v = \pm M\frac{di_1}{dt} + L_2\frac{di_2}{dt}$$

In matrix form:

$$\begin{bmatrix} L_1 & \pm M \\ \pm M & L_2 \end{bmatrix} \begin{bmatrix} di_1/dt \\ di_2/dt \end{bmatrix} = \begin{bmatrix} v \\ v \end{bmatrix}$$

Inverting the $2 \times 2$ inductance matrix (determinant $\Delta = L_1 L_2 - M^2$):

$$\begin{bmatrix} di_1/dt \\ di_2/dt \end{bmatrix} = \frac{1}{L_1 L_2 - M^2} \begin{bmatrix} L_2 & \mp M \\ \mp M & L_1 \end{bmatrix} \begin{bmatrix} v \\ v \end{bmatrix}$$

Summing $\frac{di}{dt} = \frac{di_1}{dt} + \frac{di_2}{dt} = \frac{L_1 + L_2 \mp 2M}{L_1 L_2 - M^2} v = \frac{1}{L_{\text{eq}}} v$ yields:

$$L_{\text{eq,parallel}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}$$

* **Parallel-Aiding** (both dots at the same terminal, `$-$` in denominator): $L_{\text{eq}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 - 2M}$.
* **Parallel-Opposing** (dots at opposite ends, `$+$` in denominator): $L_{\text{eq}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 + 2M}$.


![Figure 6.6](./assets/Figure-6.6.png)
> *Figure 6.6: Parallel-aiding and parallel-opposing coupled-coil connections showing dot polarity, branch currents, and equivalent inductance formulas.*

### 6.2.4 Equivalent inductance of coupled coils

| Coupling Configuration | Equivalent Inductance $L_{\text{eq}}$ | Special Case ($L_1 = L_2 = L,\ M = kL$) |
| :--- | :--- | :--- |
| **Series-Aiding** | $L_1 + L_2 + 2M$ | $2L(1 + k)$ |
| **Series-Opposing** | $L_1 + L_2 - 2M$ | $2L(1 - k)$ |
| **Parallel-Aiding** | $\dfrac{L_1 L_2 - M^2}{L_1 + L_2 - 2M}$ | $\dfrac{L(1 + k)}{2}$ |
| **Parallel-Opposing** | $\dfrac{L_1 L_2 - M^2}{L_1 + L_2 + 2M}$ | $\dfrac{L(1 - k)}{2}$ |

### 6.2.5 Mesh analysis of coupled circuits

1. Assign clockwise mesh currents $\mathbf{I}_1, \mathbf{I}_2, \dots, \mathbf{I}_M$.
2. Express each coil's branch current in terms of the mesh currents passing through it.
3. Traverse each mesh clockwise and include **both** the self-impedance drop ($j\omega L_k \mathbf{I}_{\text{coil},k}$) and the mutual-impedance drop ($\pm j\omega M \mathbf{I}_{\text{coil},j}$) determined strictly by the dot convention.


![Figure 6.10](./assets/Figure-6.10.png)
> *Figure 6.10: Mesh-analysis loop-current setup for magnetically coupled coils showing dot polarities and mutual-voltage terms $\\pm j\\omega M I_k$.*

### 6.2.6 Nodal analysis of coupled circuits

Because a coupled inductor's voltage depends on *both* branch currents, writing nodal equations directly requires first inverting the $2 \times 2$ inductance matrix (to express branch currents in terms of branch voltages using inverse inductances $\Gamma_1 = \frac{L_2}{\Delta},\ \Gamma_2 = \frac{L_1}{\Delta},\ \Gamma_M = \frac{\mp M}{\Delta}$ with $\Delta = L_1 L_2 - M^2$), or replacing the coupled coils by a conductively coupled **T- or $\Pi$-equivalent circuit**.

---

## 6.3 Conductively Coupled Equivalent Circuits

When two coupled coils share a common reference terminal (a three-terminal network), the magnetic coupling can be replaced entirely by three **uncoupled conductively connected inductors** in a **T (Star)** or **$\Pi$ (Delta)** configuration, allowing standard nodal or mesh analysis without mutual terms.

### 6.3.1 Decoupling and T-equivalent circuit

Consider two coupled coils ($L_1, L_2, M$) sharing a common bottom node (ground):
* **Case A (Dots Both at Top Terminals — Aiding):** Terminal equations are $\mathbf{V}_1 = j\omega L_1 \mathbf{I}_1 + j\omega M \mathbf{I}_2$ and $\mathbf{V}_2 = j\omega M \mathbf{I}_1 + j\omega L_2 \mathbf{I}_2$. Matching these to a T-network with series arms $L_a, L_b$ and shunt stem $L_c$ ($\mathbf{V}_1 = j\omega(L_a + L_c)\mathbf{I}_1 + j\omega L_c \mathbf{I}_2$):
  $$L_a = L_1 - M, \qquad L_b = L_2 - M, \qquad L_c = +M$$
* **Case B (One Dot at Top, One Dot at Bottom — Opposing):** Terminal equations have $-j\omega M$, giving:
  $$L_a = L_1 + M, \qquad L_b = L_2 + M, \qquad L_c = -M$$

*(Note: Although* $L_a, L_b,$ *or* $L_c$ *may be mathematically negative in the equivalent circuit—e.g., if* $M > L_1$ *or in Case B—the T-equivalent circuit remains $100\%$ exact for all terminal calculations.)*

### 6.3.2 Pi-equivalent of coupled coils

Applying a $Y \to \Delta$ transformation to the T-equivalent inductors $(L_a, L_b, L_c)$ with $\Delta = L_1 L_2 - M^2$ gives the **$\Pi$-equivalent inductances** $L_A$ (shunt at port 1), $L_B$ (shunt at port 2), and $L_C$ (series bridging branch):

$$L_A = \frac{L_1 L_2 - M^2}{L_2 \mp M}, \qquad L_B = \frac{L_1 L_2 - M^2}{L_1 \mp M}, \qquad L_C = \frac{L_1 L_2 - M^2}{\pm M}$$

*(Upper sign for dots at same end; lower sign for dots at opposite ends.)*

### 6.3.3 Coupled circuits with a common terminal

If two coupled coils do not initially share a common terminal in a planar network, they can only be decoupled into a simple 3-element T-network if one terminal of coil 1 is connected directly to one terminal of coil 2; otherwise, a 4-terminal lattice or controlled-source model is required.

![Figure 6.2](./assets/Figure-6.2.png)
> *Figure 6.2: Conductively coupled T-equivalent circuits for two coupled coils sharing a common ground terminal: (a) dots at the same end ($L_a = L_1 - M,\ L_b = L_2 - M,\ L_c = M$) and (b) dots at opposite ends ($L_a = L_1 + M,\ L_b = L_2 + M,\ L_c = -M$).*

---

## 6.4 Ideal and Practical Transformers

### 6.4.1 Ideal transformer relations

An **ideal transformer** is a lossless, unity-coupled ($k = 1$) two-port magnetic device with **infinite self-inductances** ($L_1 \to \infty,\ L_2 \to \infty$) and zero winding resistance or core loss, characterized solely by its **turns ratio** $n = N_2 / N_1$ (or $a = N_1 / N_2$):

1. **Voltage Transformation Ratio:** Because the same core flux $\Phi(t)$ links every turn ($v_1 = N_1 \frac{d\Phi}{dt},\ v_2 = N_2 \frac{d\Phi}{dt}$):
   $$\frac{\mathbf{V}_2}{\mathbf{V}_1} = \frac{N_2}{N_1} = n \qquad \Longleftrightarrow \qquad \frac{\mathbf{V}_1}{\mathbf{V}_2} = \frac{N_1}{N_2} = a$$
   *(Both* $\mathbf{V}_1$ *and* $\mathbf{V}_2$ *have the **same sign** if both positive reference terminals are dotted; opposite signs otherwise.)*
2. **Current Transformation Ratio:** Because zero net magnetomotive force ($\mathcal{F} = N_1 i_1 + N_2 i_2 = \mathcal{R}\Phi \to 0$) is needed to establish finite flux in an infinite-permeability core ($\mathcal{R} \to 0$):
   $$\frac{\mathbf{I}_2}{\mathbf{I}_1} = \frac{N_1}{N_2} = \frac{1}{n} = a \qquad \Longleftrightarrow \qquad N_1 \mathbf{I}_1 = N_2 \mathbf{I}_2$$
   *(When* $\mathbf{I}_1$ *enters the primary dot,* $\mathbf{I}_2$ *leaves the secondary dot so complex power is conserved identically:* $\mathbf{S}_1 = \mathbf{V}_1 \mathbf{I}_1^* = \mathbf{V}_2 \mathbf{I}_2^* = \mathbf{S}_2$*.)*

### 6.4.2 Impedance reflection

When a load impedance $\mathbf{Z}_L$ is connected across the secondary winding of an ideal transformer ($N_1 : N_2$, $n = N_2 / N_1$), $\mathbf{V}_2 = \mathbf{I}_2 \mathbf{Z}_L$. Substituting $\mathbf{V}_2 = n\mathbf{V}_1$ and $\mathbf{I}_2 = \mathbf{I}_1 / n$ gives the **reflected input impedance** $\mathbf{Z}_{\text{in}}$ seen looking into the primary terminals:

$$\mathbf{Z}_{\text{in}} = \frac{\mathbf{V}_1}{\mathbf{I}_1} = \frac{\mathbf{V}_2 / n}{n \mathbf{I}_2} = \frac{1}{n^2}\left(\frac{\mathbf{V}_2}{\mathbf{I}_2}\right) = \left(\frac{N_1}{N_2}\right)^2 \mathbf{Z}_L = a^2 \mathbf{Z}_L$$

### 6.4.3 Linear (air-core) transformer

In a **linear (air-core) transformer** ($k < 1$, finite $L_1, L_2$, primary resistance $R_1$, secondary resistance $R_2$) driving load $\mathbf{Z}_L$, writing the two mesh equations:

$$\mathbf{V}_1 = (R_1 + j\omega L_1)\mathbf{I}_1 - j\omega M \mathbf{I}_2, \qquad 0 = -j\omega M \mathbf{I}_1 + (R_2 + j\omega L_2 + \mathbf{Z}_L)\mathbf{I}_2$$

Eliminating $\mathbf{I}_2 = \frac{j\omega M}{\mathbf{Z}_{22}}\mathbf{I}_1$ (where $\mathbf{Z}_{22} = R_2 + j\omega L_2 + \mathbf{Z}_L$ is total secondary loop impedance) yields the primary input impedance:

$$\mathbf{Z}_{\text{in}} = \frac{\mathbf{V}_1}{\mathbf{I}_1} = \underbrace{R_1 + j\omega L_1}_{\mathbf{Z}_{11}\text{ (Primary)}} + \underbrace{\frac{\omega^2 M^2}{R_2 + j\omega L_2 + \mathbf{Z}_L}}_{\mathbf{Z}_{\text{reflected}}}$$

Notice that the reflected impedance $\mathbf{Z}_{\text{ref}} = \frac{\omega^2 M^2}{\mathbf{Z}_{22}}$ has the **opposite reactive sign** of $\mathbf{Z}_{22}$ (an inductive secondary reflects a capacitive reactance into the primary!).

### 6.4.4 Equivalent circuit of a practical transformer

A **practical iron-core transformer** is modeled by an ideal transformer ($N_1 : N_2$) preceded and followed by physical imperfections:
* **Primary & Secondary Winding Copper Resistances ($R_1, R_2$):** Series ohmic losses ($I^2 R$).
* **Primary & Secondary Leakage Inductances ($L_{\ell 1}, L_{\ell 2}$):** Flux escaping the core and linking only one winding.
* **Shunt Magnetizing Branch ($R_c \parallel j\omega L_m$):** Core-loss resistance $R_c$ (modeling hysteresis and eddy-current losses) in parallel with finite magnetizing inductance $L_m$ (carrying the no-load excitation current).


![Figure 6.7](./assets/Figure-6.7.png)
> *Figure 6.7: Practical transformer equivalent circuit including primary/secondary winding resistances ($R_1, R_2$), leakage reactances ($X_1, X_2$), core-loss resistance $R_c$, and magnetizing reactance $X_m$.*

### 6.4.5 Transformer as impedance-matching device

To deliver maximum power from a source with internal resistance $R_s$ to a mismatched load resistance $R_L$ (e.g., matching an $8\ \Omega$ loudspeaker to a $2\text{ k}\Omega$ audio amplifier output stage), an ideal transformer with turns ratio $a = N_1 / N_2$ is chosen so the reflected resistance equals $R_s$:

$$R_{\text{in}} = \left(\frac{N_1}{N_2}\right)^2 R_L = R_s \qquad \Longrightarrow \qquad \frac{N_1}{N_2} = \sqrt{\frac{R_s}{R_L}}$$

### 6.4.6 Reflected impedance

Any secondary circuit (including sources and impedances) can be referred entirely to the primary side by multiplying all impedances by $a^2 = (N_1/N_2)^2$, multiplying voltages by $a$, and dividing currents by $a$, eliminating the ideal transformer from the schematic.

![Figure 6.3](./assets/Figure-6.3.png)
> *Figure 6.3: (a) Ideal transformer ($N_1 : N_2$) showing voltage/current scaling and reflected input impedance $\mathbf{Z}_{\text{in}} = (N_1/N_2)^2 \mathbf{Z}_L$, and (b) Steinmetz exact equivalent circuit of a practical iron-core transformer including winding resistances ($R_1, R_2$), leakage reactances ($X_{\ell 1}, X_{\ell 2}$), and shunt magnetizing branch ($R_c \parallel j X_m$).*

---


![Figure 6.9](./assets/Figure-6.9.png)
> *Figure 6.9: Air-core transformer primary equivalent circuit incorporating reflected impedance $Z_r = \\omega^2 M^2 / Z_{22}$ from the secondary loop.*

## 6.5 Tuned Coupled Circuits

**Tuned coupled circuits**—widely used in Intermediate-Frequency (IF) bandpass amplifiers of superheterodyne radio/TV receivers and wireless power transfer links—couple two resonant $L\text{-}C$ tanks magnetically via mutual inductance $M = k\sqrt{L_1 L_2}$.

### 6.5.1 Single-tuned circuit with magnetic coupling

In a **single-tuned coupled amplifier**, an untuned primary coil ($R_1, L_1$) is magnetically coupled to a secondary coil ($R_2, L_2$) tuned to resonance $\omega_0 = 1/\sqrt{L_2 C_2}$ by a parallel or series capacitor $C_2$. The reflected impedance $\frac{\omega^2 M^2}{\mathbf{Z}_{22}}$ peaks sharply at $\omega_0$, transferring maximum signal energy at $\omega_0$ while isolating DC bias between stages.

### 6.5.2 Double-tuned coupled circuits

In a **double-tuned coupled circuit**, **both** the primary ($R_1, L_1, C_1$) and secondary ($R_2, L_2, C_2$) loops are tuned to the **exact same resonant frequency** $\omega_0 = \frac{1}{\sqrt{L_1 C_1}} = \frac{1}{\sqrt{L_2 C_2}}$ (synchronous tuning) with primary quality factor $Q_1 = \frac{\omega_0 L_1}{R_1}$ and secondary quality factor $Q_2 = \frac{\omega_0 L_2}{R_2}$.

At $\omega = \omega_0$, primary and secondary reactances vanish ($\mathbf{Z}_{11} = R_1,\ \mathbf{Z}_{22} = R_2$), so the secondary current magnitude is:

$$\vert{}\mathbf{I}_2(\omega_0)\vert{} = \frac{\omega_0 M V_1}{R_1 R_2 + \omega_0^2 M^2} = \frac{k \sqrt{Q_1 Q_2}}{1 + k^2 Q_1 Q_2} \frac{V_1}{\sqrt{R_1 R_2}}$$


![Figure 6.11](./assets/Figure-6.11.png)
> *Figure 6.11: Single-tuned and double-tuned magnetically coupled transformer stages showing primary/secondary resonant tanks and mutual coupling $M$.*

### 6.5.3 Critical coupling and bandwidth

Differentiating $\vert{}\mathbf{I}_2(\omega_0)\vert{}$ with respect to the coupling coefficient $k$ and setting $\frac{d\vert{}\mathbf{I}_2\vert{}}{dk} = 0$ shows that maximum secondary current at $\omega_0$ occurs when $\omega_0^2 M^2 = R_1 R_2$, defining the **critical coupling coefficient** $k_c$:

$$k_c = \frac{1}{\sqrt{Q_1 Q_2}} \qquad \left(\text{or } k_c = \frac{1}{Q} \text{ for identical tanks } Q_1 = Q_2 = Q\right)$$

1. **Undercoupled ($k < k_c$):** Secondary current exhibits a **single rounded peak** at $\omega_0$ with amplitude strictly below the maximum possible value.
2. **Critically Coupled ($k = k_c$):** Secondary current reaches its **maximum possible peak** $\vert{}\mathbf{I}_{2,\max}\vert{} = \frac{V_1}{2\sqrt{R_1 R_2}}$ right at $\omega_0$ with a **maximally flat (Butterworth-like) passband** of half-power bandwidth:
   $$BW_{\text{crit}} = \sqrt{2}\, \frac{f_0}{Q} \approx 1.414\, BW_{\text{single}}$$
3. **Overcoupled ($k > k_c$):** Reflected reactance splits the single resonance into **two distinct symmetric peaks** ($\omega_{\text{low}}$ and $\omega_{\text{high}}$) straddling a shallow central dip at $\omega_0$ (**double-humped response**):
   $$\omega_{\text{low}}, \omega_{\text{high}} \approx \omega_0 \left(1 \mp \frac{1}{2}\sqrt{k^2 - k_c^2}\right)$$
   Overcoupling ($k \approx 1.2\text{–}1.5\, k_c$) is deliberately exploited in broadband RF/IF receivers to achieve a wide, flat-topped passband with steep out-of-band skirt rejection.

![Figure 6.4](./assets/Figure-6.4.png)
> *Figure 6.4: Double-tuned synchronously coupled resonant circuit and normalized secondary current frequency response $|\mathbf{I}_2(f)|$ comparing undercoupled ($k < k_c$, single low peak), critically coupled ($k = k_c$, maximally flat peak), and overcoupled ($k > k_c$, wide double-humped passband) regimes.*

### 6.5.4 Frequency response of coupled resonators

As coupling $k$ increases from zero into the overcoupled regime, the two coincident pole pairs at $-\frac{\omega_0}{2Q} \pm j\omega_0$ separate vertically in the $s$-plane along a constant real-part line $\sigma = -\frac{\omega_0}{2Q}$, widening the passband proportionally to $\sqrt{k^2 - k_c^2}$ while keeping passband ripple bounded by the ratio $k / k_c$.

---

[[INDEX|← Syllabus]] | [[05-Network-Theorems-AC-Circuits|← Previous]] | [[07-Three-Phase-Circuits|Next →]]