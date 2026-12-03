---
subject: "Network Theory"
topic: 12
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[11-Network-Functions|← Previous]] | [[13-Fourier-Analysis|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 12. Two-Port Networks

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Two-Port Networks))
    Fundamentals
      Ports and Sign Conventions
      Reciprocity and Symmetry
      Passive vs Active Two-Ports
    Six Parameter Families
      Z Open-Circuit Impedance
      Y Short-Circuit Admittance
      ABCD and Inverse Transmission
      h Hybrid and g Inverse Hybrid
    Conversions and Equivalents
      Parameter Conversion Table
      T and Pi Equivalent Circuits
      Controlled-Source Equivalents
    Interconnections and Terminations
      Series Parallel Cascade
      Brune Validity Test
      Terminated Zin Zout Av Ai Gp
    Image Iterative and Special Two-Ports
      Image and Iterative Impedance
      Propagation Constant and Insertion Loss
      Ladder Lattice Bridged-T Twin-T
      Ideal Transformer Gyrator NIC
```

---

## 12.1 Two-Port Network Fundamentals

In communication systems, amplifiers, filters, transmission lines, and power distribution blocks, engineers focus on how signals and power transfer from an **input terminal pair (Port 1)** to an **output terminal pair (Port 2)** rather than solving for every internal node voltage. A **two-port network** encapsulates any linear, time-invariant, initially relaxed internal network into a black-box relationship among four external terminal variables: $V_1, I_1$ at Port 1 and $V_2, I_2$ at Port 2.

### 12.1.1 Ports, one-port and two-port networks

* **Port:** A pair of terminals $(1, 1')$ or $(2, 2')$ satisfying the **port condition**: the instantaneous current entering the upper terminal must equal the instantaneous current leaving the lower terminal at every instant ($i_1(t)$ entering terminal $1$ equals $i_1(t)$ leaving terminal $1'$; $i_2(t)$ entering terminal $2$ equals $i_2(t)$ leaving terminal $2'$).
* **One-Port Network:** Has a single accessible terminal pair $(1, 1')$, completely described by one driving-point immittance $Z_{11}(s) = V_1(s)/I_1(s)$ or $Y_{11}(s) = 1/Z_{11}(s)$.
* **Two-Port Network:** Has two accessible ports—Port 1 (input) and Port 2 (output)—characterized by two linear algebraic equations relating the four port variables $(V_1, I_1, V_2, I_2)$.

### 12.1.2 Port variables and sign conventions

By universal standard (for $Z, Y, h,$ and $g$ parameters):
* Both port currents $\mathbf{I}_1$ and $\mathbf{I}_2$ are defined as **entering** the positive (`+`) upper terminals of Port 1 and Port 2 respectively, and leaving the negative (`-`) lower reference terminals.
* **Transmission ($ABCD$) Exception:** Because $ABCD$ parameters cascade output of one stage directly into input of the next stage, output current in $ABCD$ definitions is defined as **leaving** Port 2 ($\mathbf{I}_{2,\text{out}} = -\mathbf{I}_2$).

![Figure 12.1](./assets/Figure-12.1.png)
> *Figure 12.1: Standard two-port network reference polarities showing port voltages ($V_1, V_2$) and inward-directed port currents ($I_1, I_2$) for $Z, Y, h, g$ formulations versus outward output current ($-I_2$) for $ABCD$ transmission formulations.*

### 12.1.3 Reciprocal and symmetrical networks

1. **Reciprocal Two-Port Network:** A linear two-port composed exclusively of passive bilateral elements ($R, L, C$, and ideal/coupled transformers—**no dependent sources** or gyrators) obeys the **Reciprocity Theorem**: interchanging an ideal excitation at Port 1 with an ideal response detector at Port 2 leaves the transfer ratio unchanged.
2. **Symmetrical Two-Port Network:** A reciprocal two-port whose input and output ports can be physically swapped without altering any external terminal behavior (i.e., identical driving-point impedances looking into Port 1 and Port 2 under identical terminations). Every symmetrical two-port is necessarily reciprocal, whereas a reciprocal two-port need not be symmetrical.

### 12.1.4 Passive and active two-ports

* **Passive Two-Port:** Contains no internal energy-generating elements ($\operatorname{Re}\{V_1 I_1^* + V_2 I_2^*\} \ge 0$ for all sinusoidal excitations).
* **Active Two-Port:** Contains dependent sources or biased transistors/op-amps capable of providing net power gain ($G_p > 1$).

---

## 12.2 Two-Port Parameters

Selecting two of the four port variables $(V_1, I_1, V_2, I_2)$ as **independent variables** and expressing the remaining two as **dependent variables** yields $\binom{4}{2} = 6$ distinct two-port parameter representations (written in the complex $s$-domain or $j\omega$ phasor domain).

### 12.2.1 Z-parameters (open-circuit impedance)

Expressing port voltages $(V_1, V_2)$ in terms of port currents $(I_1, I_2)$:

$$\begin{bmatrix} V_1 \\ V_2 \end{bmatrix} = \begin{bmatrix} Z_{11} & Z_{12} \\ Z_{21} & Z_{22} \end{bmatrix} \begin{bmatrix} I_1 \\ I_2 \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{cases} V_1 = Z_{11} I_1 + Z_{12} I_2 \\ V_2 = Z_{21} I_1 + Z_{22} I_2 \end{cases}$$

Individual parameters (in $\Omega$) are measured by **open-circuiting** one port at a time ($I_1 = 0$ or $I_2 = 0$):
* $Z_{11} = \left.\dfrac{V_1}{I_1}\right|_{I_2 = 0}$: Open-circuit input driving-point impedance.
* $Z_{12} = \left.\dfrac{V_1}{I_2}\right|_{I_1 = 0}$: Open-circuit reverse transfer impedance.
* $Z_{21} = \left.\dfrac{V_2}{I_1}\right|_{I_2 = 0}$: Open-circuit forward transfer impedance.
* $Z_{22} = \left.\dfrac{V_2}{I_2}\right|_{I_1 = 0}$: Open-circuit output driving-point impedance.

### 12.2.2 Y-parameters (short-circuit admittance)

Expressing port currents $(I_1, I_2)$ in terms of port voltages $(V_1, V_2)$ ($\mathbf{Y} = \mathbf{Z}^{-1}$):

$$\begin{bmatrix} I_1 \\ I_2 \end{bmatrix} = \begin{bmatrix} Y_{11} & Y_{12} \\ Y_{21} & Y_{22} \end{bmatrix} \begin{bmatrix} V_1 \\ V_2 \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{cases} I_1 = Y_{11} V_1 + Y_{12} V_2 \\ I_2 = Y_{21} V_1 + Y_{22} V_2 \end{cases}$$

Individual parameters (in $\text{S}$) are measured by **short-circuiting** one port at a time ($V_1 = 0$ or $V_2 = 0$):
* $Y_{11} = \left.\dfrac{I_1}{V_1}\right|_{V_2 = 0}$: Short-circuit input admittance.
* $Y_{12} = \left.\dfrac{I_1}{V_2}\right|_{V_1 = 0}$: Short-circuit reverse transfer admittance.
* $Y_{21} = \left.\dfrac{I_2}{V_1}\right|_{V_2 = 0}$: Short-circuit forward transfer admittance.
* $Y_{22} = \left.\dfrac{I_2}{V_2}\right|_{V_1 = 0}$: Short-circuit output admittance.

### 12.2.3 ABCD (transmission) parameters

Expressing **input variables** $(V_1, I_1)$ at Port 1 in terms of **output variables** $(V_2, -I_2)$ at Port 2 (standard for power transmission lines and cascaded two-port chains):

$$\begin{bmatrix} V_1 \\ I_1 \end{bmatrix} = \begin{bmatrix} A & B \\ C & D \end{bmatrix} \begin{bmatrix} V_2 \\ -I_2 \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{cases} V_1 = A V_2 - B I_2 \\ I_1 = C V_2 - D I_2 \end{cases}$$

Individual parameters are measured with Port 2 open-circuited ($I_2 = 0$) or short-circuited ($V_2 = 0$):
* $A = \left.\dfrac{V_1}{V_2}\right|_{I_2 = 0}$: Open-circuit reverse voltage ratio (dimensionless).
* $B = \left.\dfrac{V_1}{-I_2}\right|_{V_2 = 0}$: Short-circuit negative transfer impedance ($\Omega$).
* $C = \left.\dfrac{I_1}{V_2}\right|_{I_2 = 0}$: Open-circuit transfer admittance ($\text{S}$).
* $D = \left.\dfrac{I_1}{-I_2}\right|_{V_2 = 0}$: Short-circuit negative current ratio (dimensionless).

### 12.2.4 Inverse transmission parameters

Expressing output variables $(V_2, I_2)$ in terms of input variables $(V_1, -I_1)$:

$$\begin{bmatrix} V_2 \\ I_2 \end{bmatrix} = \begin{bmatrix} A' & B' \\ C' & D' \end{bmatrix} \begin{bmatrix} V_1 \\ -I_1 \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{cases} V_2 = A' V_1 - B' I_1 \\ I_2 = C' V_1 - D' I_1 \end{cases}$$

For a reciprocal network ($\Delta_T = AD - BC = 1$), $A' = D,\ B' = B,\ C' = C,\ D' = A$.

### 12.2.5 h-parameters (hybrid)

Expressing $(V_1, I_2)$ in terms of $(I_1, V_2)$—the classic small-signal model for **Bipolar Junction Transistors (BJTs)** because $h_{ie}$ (input impedance) and $h_{fe}$ (forward current gain) are easily measured directly:

$$\begin{bmatrix} V_1 \\ I_2 \end{bmatrix} = \begin{bmatrix} h_{11} & h_{12} \\ h_{21} & h_{22} \end{bmatrix} \begin{bmatrix} I_1 \\ V_2 \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{cases} V_1 = h_{11} I_1 + h_{12} V_2 \\ I_2 = h_{21} I_1 + h_{22} V_2 \end{cases}$$

* $h_{11} = h_i = \left.\dfrac{V_1}{I_1}\right|_{V_2 = 0}$: Short-circuit input impedance ($\Omega$).
* $h_{12} = h_r = \left.\dfrac{V_1}{V_2}\right|_{I_1 = 0}$: Open-circuit reverse voltage gain (dimensionless).
* $h_{21} = h_f = \left.\dfrac{I_2}{I_1}\right|_{V_2 = 0}$: Short-circuit forward current gain (dimensionless).
* $h_{22} = h_o = \left.\dfrac{I_2}{V_2}\right|_{I_1 = 0}$: Open-circuit output admittance ($\text{S}$).

### 12.2.6 g-parameters (inverse hybrid)

Expressing $(I_1, V_2)$ in terms of $(V_1, I_2)$ ($\mathbf{g} = \mathbf{h}^{-1}$, ideal for modeling voltage-controlled amplifiers and FETs):

$$\begin{bmatrix} I_1 \\ V_2 \end{bmatrix} = \begin{bmatrix} g_{11} & g_{12} \\ g_{21} & g_{22} \end{bmatrix} \begin{bmatrix} V_1 \\ I_2 \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{cases} I_1 = g_{11} V_1 + g_{12} I_2 \\ V_2 = g_{21} V_1 + g_{22} I_2 \end{cases}$$

* $g_{11} = \left.\dfrac{I_1}{V_1}\right|_{I_2 = 0}$ ($\text{S}$), $\quad g_{12} = \left.\dfrac{I_1}{I_2}\right|_{V_1 = 0}$ (dimensionless), $\quad g_{21} = \left.\dfrac{V_2}{V_1}\right|_{I_2 = 0}$ (dimensionless), $\quad g_{22} = \left.\dfrac{V_2}{I_2}\right|_{V_1 = 0}$ ($\Omega$).

### 12.2.7 Conditions for reciprocity and symmetry

| Parameter Family | Condition for **Reciprocity** | Condition for **Symmetry** (given Reciprocity) |
| :--- | :--- | :--- |
| **Z-Parameters** | $Z_{12} = Z_{21}$ | $Z_{11} = Z_{22}$ |
| **Y-Parameters** | $Y_{12} = Y_{21}$ | $Y_{11} = Y_{22}$ |
| **ABCD Parameters** | $\Delta_T = A D - B C = 1$ | $A = D$ |
| **Inverse ABCD ($T'$)** | $\Delta_{T'} = A' D' - B' C' = 1$ | $A' = D'$ |
| **h-Parameters** | $h_{12} = -h_{21}$ | $\Delta_h = h_{11} h_{22} - h_{12} h_{21} = 1$ |
| **g-Parameters** | $g_{12} = -g_{21}$ | $\Delta_g = g_{11} g_{22} - g_{12} g_{21} = 1$ |

### 12.2.8 Existence of parameter sets

Not every two-port possesses all six parameter representations:
* **Series-only single impedance $Z$** ($V_1 = V_2,\ I_1 = -I_2$): Open-circuiting Port 2 forces $I_1 = 0$, so **$Z$-parameters do NOT exist** (whereas $Y, ABCD, h, g$ do exist).
* **Shunt-only single admittance $Y$** ($V_1 = V_2,\ I_1 + I_2 = Y V_1$): Short-circuiting Port 2 forces $V_1 = 0$, so **$Y$-parameters do NOT exist** (whereas $Z, ABCD, h, g$ do exist).
* **Ideal Transformer ($N_1 : N_2 = 1 : n$):** Neither $Z$-parameters nor $Y$-parameters exist (since open-circuiting one port forces current in the other port to zero), whereas **$ABCD$, $h$, and $g$ parameters DO exist** ($A = 1/n,\ B = 0,\ C = 0,\ D = n$).

---


![Figure 12.11](./assets/Figure-12.11.png)
> *Figure 12.11: Open-circuit ($I_2 = 0, I_1 = 0$) and short-circuit ($V_2 = 0, V_1 = 0$) port test configurations used to measure $Z$-parameters and $Y$-parameters.*

## 12.3 Conversion Between Parameters

Because all six parameter sets describe the exact same two-port terminal equations, any existing parameter matrix converts algebraically into any other via matrix inversion and linear rearrangement.

### 12.3.1 Z to Y, ABCD, h conversions

1. **$Z \leftrightarrow Y$:** Since $\mathbf{Y} = \mathbf{Z}^{-1}$ (with $\Delta_Z = Z_{11}Z_{22} - Z_{12}Z_{21}$ and $\Delta_Y = Y_{11}Y_{22} - Y_{12}Y_{21}$):
   $$Y_{11} = \frac{Z_{22}}{\Delta_Z}, \quad Y_{12} = \frac{-Z_{12}}{\Delta_Z}, \quad Y_{21} = \frac{-Z_{21}}{\Delta_Z}, \quad Y_{22} = \frac{Z_{11}}{\Delta_Z}$$
2. **$Z \to ABCD$:** Rearranging $V_2 = Z_{21}I_1 + Z_{22}I_2 \implies I_1 = \frac{1}{Z_{21}} V_2 - \frac{Z_{22}}{Z_{21}} I_2$ and substituting into $V_1$:
   $$A = \frac{Z_{11}}{Z_{21}}, \quad B = \frac{\Delta_Z}{Z_{21}}, \quad C = \frac{1}{Z_{21}}, \quad D = \frac{Z_{22}}{Z_{21}}$$
3. **$Z \to h$:** Rearranging $V_2 = Z_{21}I_1 + Z_{22}I_2 \implies I_2 = -\frac{Z_{21}}{Z_{22}} I_1 + \frac{1}{Z_{22}} V_2$ and substituting into $V_1$:
   $$h_{11} = \frac{\Delta_Z}{Z_{22}}, \quad h_{12} = \frac{Z_{12}}{Z_{22}}, \quad h_{21} = \frac{-Z_{21}}{Z_{22}}, \quad h_{22} = \frac{1}{Z_{22}}$$

### 12.3.2 Conversion table

Let $\Delta_Z = Z_{11}Z_{22} - Z_{12}Z_{21}$, $\Delta_Y = Y_{11}Y_{22} - Y_{12}Y_{21}$, $\Delta_T = AD - BC$, $\Delta_h = h_{11}h_{22} - h_{12}h_{21}$, and $\Delta_g = g_{11}g_{22} - g_{12}g_{21}$:

| Target $\downarrow$ \ Source $\rightarrow$ | **Z-Parameters** | **Y-Parameters** | **ABCD Parameters** | **h-Parameters** | **g-Parameters** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **$\begin{bmatrix} Z_{11} & Z_{12} \\ Z_{21} & Z_{22} \end{bmatrix}$** | $\begin{bmatrix} Z_{11} & Z_{12} \\ Z_{21} & Z_{22} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{Y_{22}}{\Delta_Y} & \dfrac{-Y_{12}}{\Delta_Y} \\[6pt] \dfrac{-Y_{21}}{\Delta_Y} & \dfrac{Y_{11}}{\Delta_Y} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{A}{C} & \dfrac{\Delta_T}{C} \\[6pt] \dfrac{1}{C} & \dfrac{D}{C} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{\Delta_h}{h_{22}} & \dfrac{h_{12}}{h_{22}} \\[6pt] \dfrac{-h_{21}}{h_{22}} & \dfrac{1}{h_{22}} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{1}{g_{11}} & \dfrac{-g_{12}}{g_{11}} \\[6pt] \dfrac{g_{21}}{g_{11}} & \dfrac{\Delta_g}{g_{11}} \end{bmatrix}$ |
| **$\begin{bmatrix} Y_{11} & Y_{12} \\ Y_{21} & Y_{22} \end{bmatrix}$** | $\begin{bmatrix} \dfrac{Z_{22}}{\Delta_Z} & \dfrac{-Z_{12}}{\Delta_Z} \\[6pt] \dfrac{-Z_{21}}{\Delta_Z} & \dfrac{Z_{11}}{\Delta_Z} \end{bmatrix}$ | $\begin{bmatrix} Y_{11} & Y_{12} \\ Y_{21} & Y_{22} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{D}{B} & \dfrac{-\Delta_T}{B} \\[6pt] \dfrac{-1}{B} & \dfrac{A}{B} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{1}{h_{11}} & \dfrac{-h_{12}}{h_{11}} \\[6pt] \dfrac{h_{21}}{h_{11}} & \dfrac{\Delta_h}{h_{11}} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{\Delta_g}{g_{22}} & \dfrac{g_{12}}{g_{22}} \\[6pt] \dfrac{-g_{21}}{g_{22}} & \dfrac{1}{g_{22}} \end{bmatrix}$ |
| **$\begin{bmatrix} A & B \\ C & D \end{bmatrix}$** | $\begin{bmatrix} \dfrac{Z_{11}}{Z_{21}} & \dfrac{\Delta_Z}{Z_{21}} \\[6pt] \dfrac{1}{Z_{21}} & \dfrac{Z_{22}}{Z_{21}} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{-Y_{22}}{Y_{21}} & \dfrac{-1}{Y_{21}} \\[6pt] \dfrac{-\Delta_Y}{Y_{21}} & \dfrac{-Y_{11}}{Y_{21}} \end{bmatrix}$ | $\begin{bmatrix} A & B \\ C & D \end{bmatrix}$ | $\begin{bmatrix} \dfrac{-\Delta_h}{h_{21}} & \dfrac{-h_{11}}{h_{21}} \\[6pt] \dfrac{-h_{22}}{h_{21}} & \dfrac{-1}{h_{21}} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{1}{g_{21}} & \dfrac{g_{22}}{g_{21}} \\[6pt] \dfrac{g_{11}}{g_{21}} & \dfrac{\Delta_g}{g_{21}} \end{bmatrix}$ |
| **$\begin{bmatrix} h_{11} & h_{12} \\ h_{21} & h_{22} \end{bmatrix}$** | $\begin{bmatrix} \dfrac{\Delta_Z}{Z_{22}} & \dfrac{Z_{12}}{Z_{22}} \\[6pt] \dfrac{-Z_{21}}{Z_{22}} & \dfrac{1}{Z_{22}} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{1}{Y_{11}} & \dfrac{-Y_{12}}{Y_{11}} \\[6pt] \dfrac{Y_{21}}{Y_{11}} & \dfrac{\Delta_Y}{Y_{11}} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{B}{D} & \dfrac{\Delta_T}{D} \\[6pt] \dfrac{-1}{D} & \dfrac{C}{D} \end{bmatrix}$ | $\begin{bmatrix} h_{11} & h_{12} \\ h_{21} & h_{22} \end{bmatrix}$ | $\begin{bmatrix} \dfrac{g_{22}}{\Delta_g} & \dfrac{-g_{12}}{\Delta_g} \\[6pt] \dfrac{-g_{21}}{\Delta_g} & \dfrac{g_{11}}{\Delta_g} \end{bmatrix}$ |

### 12.3.3 Determinant relations

$$\Delta_Z = \frac{1}{\Delta_Y} = \frac{B}{C} = \frac{h_{11}}{h_{22}} = \frac{g_{22}}{g_{11}}, \qquad \Delta_h = \frac{1}{\Delta_g} = \frac{Z_{11}}{Z_{22}} = \frac{Y_{22}}{Y_{11}} = \frac{A}{D}$$

---

## 12.4 Equivalent Circuits

### 12.4.1 T-equivalent network

Any **reciprocal** two-port ($Z_{12} = Z_{21}$) can be synthesized as a passive three-element **T (Star) network** with series input impedance $Z_a$, series output impedance $Z_b$, and shunt center impedance $Z_c$:

$$Z_a = Z_{11} - Z_{12}, \qquad Z_b = Z_{22} - Z_{12}, \qquad Z_c = Z_{12}$$

### 12.4.2 Pi-equivalent network

Any **reciprocal** two-port ($Y_{12} = Y_{21}$) can be synthesized as a passive three-element **$\Pi$ (Delta) network** with shunt input admittance $Y_a$, shunt output admittance $Y_b$, and series bridging admittance $Y_c$:

$$Y_a = Y_{11} + Y_{12}, \qquad Y_b = Y_{22} + Y_{12}, \qquad Y_c = -Y_{12}$$


![Figure 12.5](./assets/Figure-12.5.png)
> *Figure 12.5: Reciprocal two-port T-equivalent ($Z_1, Z_2, Z_3$) and $\\Pi$-equivalent ($Y_A, Y_B, Y_C$) networks with parameter conversion formulas.*

### 12.4.3 Equivalent circuit from Z, Y, and h parameters

When a two-port is **non-reciprocal** ($Z_{12} \ne Z_{21}$), its equivalent circuit requires controlled sources:
* **$Z$-Parameter Two-Generator Model:** Input loop has $Z_{11}$ in series with CCVS $Z_{12} I_2$; output loop has $Z_{22}$ in series with CCVS $Z_{21} I_1$.
* **$Y$-Parameter Two-Generator Model:** Input port has $Y_{11}$ in parallel with VCCS $Y_{12} V_2$; output port has $Y_{22}$ in parallel with VCCS $Y_{21} V_1$.
* **$h$-Parameter Hybrid Model:** Input loop has impedance $h_{11}$ in series with VCVS $h_{12} V_2$; output port has admittance $h_{22}$ in parallel with CCCS $h_{21} I_1$.

![Figure 12.2](./assets/Figure-12.2.png)
> *Figure 12.2: Two-port equivalent circuits: (a) reciprocal T-equivalent from $Z$-parameters, (b) reciprocal $\Pi$-equivalent from $Y$-parameters, and (c) general non-reciprocal hybrid ($h$-parameter) controlled-source equivalent circuit.*

### 12.4.4 Conversion between T and Pi networks

The T-equivalent $(Z_a, Z_b, Z_c)$ and $\Pi$-equivalent $(Z_A = 1/Y_a,\ Z_B = 1/Y_b,\ Z_C = 1/Y_c)$ are related directly by the standard Star–Delta ($Y\text{-}\Delta$) impedance transformation:

$$Z_a = \frac{Z_A Z_C}{Z_A + Z_B + Z_C}, \quad Z_b = \frac{Z_B Z_C}{Z_A + Z_B + Z_C}, \quad Z_c = \frac{Z_A Z_B}{Z_A + Z_B + Z_C}$$

---

## 12.5 Interconnection of Two-Ports

Complex multi-stage systems (feedback amplifiers, filter banks, transmission cascades) are analyzed by interconnecting simpler two-port subnetworks $\mathcal{N}_a$ and $\mathcal{N}_b$:

### 12.5.1 Series connection

* **Topology:** Input ports connected in **series** ($I_1 = I_{1a} = I_{1b},\ V_1 = V_{1a} + V_{1b}$) AND output ports connected in **series** ($I_2 = I_{2a} = I_{2b},\ V_2 = V_{2a} + V_{2b}$).
* **Parameter Rule:** **$Z$-parameter matrices add directly**:
  $$\mathbf{Z}_{\text{total}} = \mathbf{Z}_a + \mathbf{Z}_b$$

### 12.5.2 Parallel connection

* **Topology:** Input ports connected in **parallel** ($V_1 = V_{1a} = V_{1b},\ I_1 = I_{1a} + I_{1b}$) AND output ports connected in **parallel** ($V_2 = V_{2a} = V_{2b},\ I_2 = I_{2a} + I_{2b}$).
* **Parameter Rule:** **$Y$-parameter matrices add directly**:
  $$\mathbf{Y}_{\text{total}} = \mathbf{Y}_a + \mathbf{Y}_b$$

### 12.5.3 Cascade connection

* **Topology:** Output port of $\mathcal{N}_a$ feeds directly into the input port of $\mathcal{N}_b$ ($V_{2a} = V_{1b},\ -I_{2a} = I_{1b}$).
* **Parameter Rule:** **$ABCD$ transmission matrices multiply in order**:
  $$\mathbf{T}_{\text{total}} = \mathbf{T}_a \, \mathbf{T}_b \qquad \Longleftrightarrow \qquad \begin{bmatrix} A & B \\ C & D \end{bmatrix} = \begin{bmatrix} A_a & B_a \\ C_a & D_a \end{bmatrix} \begin{bmatrix} A_b & B_b \\ C_b & D_b \end{bmatrix}$$

### 12.5.4 Series-parallel and parallel-series connections

* **Series-Parallel Connection** (input ports in series, output ports in parallel — voltage-series feedback): **$h$-parameter matrices add directly**: $\mathbf{h}_{\text{total}} = \mathbf{h}_a + \mathbf{h}_b$.
* **Parallel-Series Connection** (input ports in parallel, output ports in series — current-shunt feedback): **$g$-parameter matrices add directly**: $\mathbf{g}_{\text{total}} = \mathbf{g}_a + \mathbf{g}_b$.

![Figure 12.3](./assets/Figure-12.3.png)
> *Figure 12.3: Five canonical two-port interconnections and their corresponding matrix algebra rules: (a) Series ($\mathbf{Z}_a + \mathbf{Z}_b$), (b) Parallel ($\mathbf{Y}_a + \mathbf{Y}_b$), (c) Cascade ($\mathbf{T}_a \mathbf{T}_b$), (d) Series-Parallel ($\mathbf{h}_a + \mathbf{h}_b$), and (e) Parallel-Series ($\mathbf{g}_a + \mathbf{g}_b$).*

### 12.5.5 Validity test (Brune test)

> [!warning] Common Pitfall
> **Violating the Port Condition During Interconnection:** Connecting two two-ports in series or parallel can create circulating currents between the upper and lower subnetworks that **short-circuit internal branches** and violate the port condition ($I_1 \ne I_1'$ or $I_2 \ne I_2'$), invalidating simple matrix addition ($\mathbf{Z}_a + \mathbf{Z}_b$ or $\mathbf{Y}_a + \mathbf{Y}_b$)!

**Brune's Validity Test (1932):**
* **For Series Connection:** Short-circuit both input ports together ($V_{1a} = V_{1b} = 0$) and both output ports together ($V_{2a} = V_{2b} = 0$), and measure the potential difference $V_{\text{diff}}$ between the lower terminals of $\mathcal{N}_a$ and $\mathcal{N}_b$ before connecting them in series. The series connection is valid **if and only if $V_{\text{diff}} = 0$** (for both input-shorted and output-shorted tests).
* **For Parallel Connection:** Open-circuit the ports and check that zero circulating current flows when the lower terminals are tied together (automatically satisfied if both subnetworks share a **common ground wire** from input to output).
* **Cascade Connection:** Always valid without restriction!

---


![Figure 12.8](./assets/Figure-12.8.png)
> *Figure 12.8: Brune validity test for series and parallel two-port interconnections showing valid loop-current balance versus internal port-shorting failure.*

## 12.6 Terminated Two-Port Networks

Consider a general two-port network driven at Port 1 by a practical source $(V_s, Z_s)$ ($V_1 = V_s - I_1 Z_s$) and terminated at Port 2 by a load impedance $Z_L$ ($V_2 = -I_2 Z_L \iff I_2 = -Y_L V_2$).

### 12.6.1 Input impedance and output impedance

1. **Input Impedance ($Z_{\text{in}} = V_1 / I_1$ with Load $Z_L$ Connected):**
   * In $Z$-parameters: $Z_{\text{in}} = Z_{11} - \dfrac{Z_{12} Z_{21}}{Z_{22} + Z_L}$
   * In $Y$-parameters: $Y_{\text{in}} = Y_{11} - \dfrac{Y_{12} Y_{21}}{Y_{22} + Y_L}$
   * In $ABCD$ parameters: $Z_{\text{in}} = \dfrac{A Z_L + B}{C Z_L + D}$
   * In $h$-parameters: $Z_{\text{in}} = h_{11} - \dfrac{h_{12} h_{21}}{h_{22} + Y_L}$

2. **Output Impedance ($Z_{\text{out}} = V_2 / I_2$ with $V_s = 0$ and Source Impedance $Z_s$ Connected):**
   * In $Z$-parameters: $Z_{\text{out}} = Z_{22} - \dfrac{Z_{12} Z_{21}}{Z_{11} + Z_s}$
   * In $Y$-parameters: $Y_{\text{out}} = Y_{22} - \dfrac{Y_{12} Y_{21}}{Y_{11} + Y_s}$
   * In $ABCD$ parameters: $Z_{\text{out}} = \dfrac{D Z_s + B}{C Z_s + A}$
   * In $h$-parameters: $Y_{\text{out}} = h_{22} - \dfrac{h_{12} h_{21}}{h_{11} + Z_s}$


![Figure 12.6](./assets/Figure-12.6.png)
> *Figure 12.6: Terminated two-port network driven by source $(V_s, Z_s)$ at port 1 and loaded by $Z_L$ at port 2, illustrating $Z_{in}$ and $Z_{out}$.*

### 12.6.2 Voltage gain and current gain

* **Port-to-Port Voltage Gain ($A_v = V_2 / V_1$):**
  $$A_v = \frac{V_2}{V_1} = \frac{Z_{21} Z_L}{\Delta_Z + Z_{11} Z_L} = \frac{-Y_{21}}{Y_{22} + Y_L} = \frac{Z_L}{A Z_L + B} = \frac{-h_{21} Z_L}{h_{11} + \Delta_h Z_L}$$
* **Current Gain ($A_i = -I_2 / I_1$ into Load $Z_L$):**
  $$A_i = \frac{-I_2}{I_1} = \frac{Z_{21}}{Z_{22} + Z_L} = \frac{-Y_{21} Y_L}{\Delta_Y + Y_{11} Y_L} = \frac{1}{C Z_L + D} = \frac{-h_{21}}{1 + h_{22} Z_L}$$

### 12.6.3 Source and load effects

Including the source impedance $Z_s$ via voltage division $V_1 = \left(\frac{Z_{\text{in}}}{Z_{\text{in}} + Z_s}\right) V_s$ gives the **overall source-to-load voltage gain**:

$$A_{vs} = \frac{V_2}{V_s} = \left(\frac{Z_{\text{in}}}{Z_{\text{in}} + Z_s}\right) A_v = \frac{Z_L}{A Z_L + B + C Z_s Z_L + D Z_s}$$

### 12.6.4 Power gain

* **Operating Power Gain ($G_p$):** Ratio of average power delivered to load $P_L$ to average power entering Port 1 ($P_{\text{in}}$):
  $$G_p = \frac{P_L}{P_{\text{in}}} = \frac{\operatorname{Re}\{V_2 (-I_2)^*\}}{\operatorname{Re}\{V_1 I_1^*\}} = \vert{}A_v\vert{}^2 \frac{\operatorname{Re}\{Y_L\}}{\operatorname{Re}\{Y_{\text{in}}\}} = \vert{}A_i\vert{}^2 \frac{\operatorname{Re}\{Z_L\}}{\operatorname{Re}\{Z_{\text{in}}\}}$$
* **Transducer Power Gain ($G_T$):** Ratio of actual load power $P_L$ to the maximum available power from the source ($P_{\text{avs}} = \frac{\vert{}V_s\vert{}^2}{8 \operatorname{Re}\{Z_s\}}$ for peak phasors).

### 12.6.5 Thevenin equivalent seen at the ports

Looking back into Port 2 with source $(V_s, Z_s)$ connected at Port 1, the output port reduces to a Thévenin equivalent with output impedance $Z_{\text{out}}$ (Section 12.6.1) and open-circuit output voltage $V_{\text{Th},2} = \left.V_2\right|_{Z_L \to \infty} = \frac{Z_{21}}{Z_{11} + Z_s} V_s = \frac{1}{A + C Z_s} V_s$.

---


![Figure 12.9](./assets/Figure-12.9.png)
> *Figure 12.9: Thévenin equivalent circuit ($V_{th2}, Z_{out}$) seen looking back into output port 2 of a two-port network driven by source $(V_s, Z_s)$ at port 1.*

## 12.7 Image and Iterative Parameters

Classical filter and transmission-line design characterizes symmetrical and asymmetrical two-ports using **image** and **iterative** impedances, which represent natural matching terminations.

### 12.7.1 Image impedance

Two impedances $Z_{I1}$ and $Z_{I2}$ are the **image impedances** of a two-port if terminating Port 2 with $Z_{I2}$ produces an input impedance at Port 1 equal to $Z_{I1}$, **and simultaneously** terminating Port 1 with $Z_{I1}$ produces an output impedance at Port 2 equal to $Z_{I2}$:

$$Z_{I1} = \sqrt{\frac{A B}{C D}} = \sqrt{Z_{1,\text{oc}}\, Z_{1,\text{sc}}}, \qquad Z_{I2} = \sqrt{\frac{D B}{C A}} = \sqrt{Z_{2,\text{oc}}\, Z_{2,\text{sc}}}$$

where $Z_{1,\text{oc}} = A/C$ and $Z_{1,\text{sc}} = B/D$ are the open-circuit and short-circuit impedances measured at Port 1.

### 12.7.2 Iterative impedance

The **iterative impedance** $Z_{t1}$ is the termination impedance $Z_L = Z_{t1}$ at Port 2 that produces the **exact same impedance** looking into Port 1 ($Z_{\text{in}} = Z_{t1}$)—allowing an infinite chain of identical asymmetrical two-ports to be cascaded with identical impedance at every junction:

$$Z_{t1} = \frac{A Z_{t1} + B}{C Z_{t1} + D} \quad \Longrightarrow \quad C Z_{t1}^2 + (D - A) Z_{t1} - B = 0 \quad \Longrightarrow \quad Z_{t1} = \frac{(A - D) + \sqrt{(A - D)^2 + 4BC}}{2C}$$

### 12.7.3 Characteristic impedance

When a two-port is **symmetrical** ($A = D$), image impedances and iterative impedances become identical and collapse to the single **characteristic impedance** $Z_0$:

$$Z_0 = \sqrt{\frac{B}{C}} = \sqrt{Z_{\text{oc}}\, Z_{\text{sc}}}$$

### 12.7.4 Propagation constant, attenuation, and phase constant

When a symmetrical two-port ($A = D$) is terminated in its characteristic impedance $Z_0$, the ratio of input voltage/current to output voltage/current defines the complex **propagation constant** $\gamma = \alpha + j\beta$:

$$e^{\gamma} = \frac{V_1}{V_2} = \frac{I_1}{-I_2} = A + \sqrt{B C} = A + \sqrt{A^2 - 1} \qquad \Longleftrightarrow \qquad \cosh\gamma = A, \quad \sinh\gamma = \sqrt{B C}$$

* **Attenuation Constant ($\alpha$):** Real part of $\gamma$ in **nepers ($\text{Np}$)** ($1\text{ Np} = 8.686\text{ dB}$), governing exponential signal attenuation ($e^{-\alpha}$).
* **Phase Constant ($\beta$):** Imaginary part of $\gamma$ in **radians ($\text{rad}$)**, governing phase shift across the two-port.

### 12.7.5 Insertion loss and transducer gain

**Insertion Loss ($\text{IL}$, in $\text{dB}$)** measures the reduction in power delivered to load $Z_L$ when the two-port is inserted between source $(V_s, Z_s)$ and load $Z_L$, compared to connecting $Z_L$ directly to $(V_s, Z_s)$:

$$\text{IL}_{\text{dB}} = 10\log_{10}\left(\frac{P_{L,\text{direct}}}{P_{L,\text{inserted}}}\right) = 20\log_{10}\left\vert{}\frac{V_{L,\text{direct}}}{V_{L,\text{inserted}}}\right\vert{}$$

### 12.7.6 Image transfer constant

For a general asymmetrical two-port terminated in its image impedances $(Z_{I1}, Z_{I2})$, the **image transfer constant** $\theta = \alpha + j\beta$ satisfies $\cosh\theta = \sqrt{A D}$ and $\sinh\theta = \sqrt{B C}$ (reducing to $\gamma$ when $A = D$).

---

## 12.8 Special Two-Ports

### 12.8.1 Ladder network

Consists of alternating series branches ($Z_1, Z_3, \dots$) and shunt branches ($Y_2, Y_4, \dots$). Its overall $ABCD$ matrix is the direct product of elementary series and shunt matrices:

$$\mathbf{T}_{\text{series}}(Z) = \begin{bmatrix} 1 & Z \\ 0 & 1 \end{bmatrix}, \qquad \mathbf{T}_{\text{shunt}}(Y) = \begin{bmatrix} 1 & 0 \\ Y & 1 \end{bmatrix}$$

*(Notice that both elementary matrices have determinant* $\Delta_T = 1$*, proving that any cascade of series and shunt branches is automatically reciprocal!)*

### 12.8.2 Lattice network

A symmetrical four-arm Wheatstone-bridge two-port with two identical series arms $Z_a$ and two identical cross-over diagonal arms $Z_b$:

$$Z_{11} = Z_{22} = \frac{Z_a + Z_b}{2}, \qquad Z_{12} = Z_{21} = \frac{Z_b - Z_a}{2}, \qquad Z_0 = \sqrt{Z_a Z_b}$$

Because $Z_{12}$ can be negative or have arbitrary zeros, symmetric lattice networks can realize non-minimum-phase all-pass delay sections and arbitrary passive transfer functions.

### 12.8.3 Bridged-T network

Formed by bridging a fourth impedance $Z_4$ directly across the top terminals of a standard T-network $(Z_1, Z_2, Z_3)$—widely used in constant-resistance attenuators and phase equalizers.

### 12.8.4 Twin-T network

Connects two T-networks **in parallel**—typically a low-pass $R\text{-}R\text{-}(2C)$ T-network in parallel with a high-pass $C\text{-}C\text{-}(R/2)$ T-network—producing an infinite-attenuation **transmission zero (notch)** at $\omega_0 = \frac{1}{RC}$ without using any bulky inductors!

![Figure 12.4](./assets/Figure-12.4.png)
> *Figure 12.4: Special two-port topologies: (a) symmetrical lattice network ($Z_0 = \sqrt{Z_a Z_b}$), (b) bridged-T network, and (c) inductorless twin-T RC notch network producing a transmission zero at $\omega_0 = 1/(RC)$.*

### 12.8.5 Ideal transformer, gyrator, and negative impedance converter

1. **Ideal Transformer ($1 : n$):** Reciprocal, lossless scaling two-port with $\mathbf{T} = \begin{bmatrix} 1/n & 0 \\ 0 & n \end{bmatrix}$ and $Z_{\text{in}} = Z_L / n^2$.
2. **Ideal Gyrator (Tellegen, 1948):** A lossless, **non-reciprocal** two-port characterized by gyration resistance $r$ (or conductance $g = 1/r$) whose terminal equations are $V_1 = -r I_2$ and $V_2 = +r I_1$ ($\mathbf{Z} = \begin{bmatrix} 0 & -r \\ r & 0 \end{bmatrix}$, $\mathbf{T} = \begin{bmatrix} 0 & r \\ 1/r & 0 \end{bmatrix}$). Terminating Port 2 with load impedance $Z_L$ **inverts the impedance** at Port 1:
   $$Z_{\text{in}} = \frac{r^2}{Z_L}$$
   > [!important] Key Fact
   > Terminating an ideal gyrator with a **capacitor** $Z_L = \frac{1}{sC}$ produces an inductive input impedance $Z_{\text{in}}(s) = s(r^2 C) = s L_{\text{eq}}$—allowing active op-amp **synthetic inductors** to replace bulky physical coils in integrated circuits!
3. **Negative Impedance Converter (NIC):** An active two-port with $\mathbf{T} = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$ (current-inversion NIC) or $\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$ (voltage-inversion NIC) that negates any terminating impedance:
   $$Z_{\text{in}} = -Z_L$$


![Figure 12.7](./assets/Figure-12.7.png)
> *Figure 12.7: Circuit symbols and terminal equations for an ideal transformer, gyrator ($v_1 = -g i_2, v_2 = g i_1$), and negative impedance converter (NIC).*

### 12.8.6 Active two-port models

Transistors (BJT, MOSFET, JFET) and operational amplifiers are modeled as linear active two-ports at a DC operating point using small-signal $h$-parameters (low-frequency BJT), $Y$-parameters (high-frequency RF), or $S$-parameters (microwave).

---


![Figure 12.10](./assets/Figure-12.10.png)
> *Figure 12.10: Active two-port small-signal hybrid-$h$ dependent-source model representing a transistor or amplifier stage with input impedance $h_{11}$, reverse feedback $h_{12}v_2$, forward gain $h_{21}i_1$, and output admittance $h_{22}$.*

[[INDEX|← Syllabus]] | [[11-Network-Functions|← Previous]] | [[13-Fourier-Analysis|Next →]]