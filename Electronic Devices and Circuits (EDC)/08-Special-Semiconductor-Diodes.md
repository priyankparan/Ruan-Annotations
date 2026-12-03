---
subject: "Solid State Electronic Devices"
topic: 8
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[07-Metal-Semiconductor-Junctions-and-Heterojunctions|← Previous]] | [[09-Bipolar-Junction-Transistors|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 8. Special Semiconductor Diodes

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Special Semiconductor Diodes))
    Zener and Avalanche Diodes
      Zener Tunneling Physics
      Avalanche Multiplication Physics
      Temperature Coefficient of Breakdown
      Zero-TC Reference Diodes
    Varactor Diode
      Voltage-Dependent Depletion Capacitance
      Abrupt and Hyperabrupt Profiles
      Series Resistance and Quality Factor
    Tunnel Diode
      Degenerate PN Junctions
      Interband Quantum Tunneling
      Negative Differential Resistance
      Backward and Resonant Tunneling Diodes
    PIN Diode
      P-Intrinsic-N Structure
      Conductivity Modulation
      RF Variable Attenuator and Switch
      High-Voltage Power PIN
    Step Recovery Diodes
      Charge Storage and Snap-Off
      Comb and Harmonic Generation
    Transit-Time and Transferred-Electron Diodes
      IMPATT TRAPATT BARITT
      Gunn Effect and Two-Valley Model
      Space-Charge Domains and Modes
    Sensing and Power Diodes
      Temperature-Sensing Diodes
      Photodiodes Cross-Reference
      Power Rectifier Diodes
```

---

## 8.1 Zener and Avalanche Diodes

While standard rectifier diodes are designed to operate below their reverse breakdown voltage, **voltage-regulator (breakdown) diodes** are specifically engineered to operate continuously and nondestructively in the reverse-breakdown regime, maintaining a nearly constant terminal voltage $V_Z$ across wide variations in reverse current $I_Z$.

### 8.1.1 Zener diode device physics

True **Zener breakdown** dominates in heavily doped $p^+ n^+$ junctions ($N_a, N_d \gtrsim 10^{18}\text{ cm}^{-3}$) whose breakdown voltage is below approximately $5\text{ V}$ in silicon:

* Because the depletion width $W \propto \sqrt{(V_{\text{bi}} + V_R)/N_B}$ is ultra-narrow ($W < 10\text{ nm}$), a modest reverse bias produces an intense junction electric field ($|\mathcal{E}_{\max}| \gtrsim 10^6\text{ V/cm}$).
* Under this steep band bending, the bottom of the conduction band on the $n$-side drops below the top of the valence band on the $p$-side, separating filled valence states from empty conduction states by a thin triangular forbidden-gap barrier of width $d = E_g / (q |\mathcal{E}|)$.
* Electrons tunnel quantum-mechanically directly from the $p$-side valence band into the $n$-side conduction band (**band-to-band Zener tunneling**) without requiring kinetic energy acceleration from the electric field.

### 8.1.2 Avalanche diode

**Avalanche breakdown** dominates in lightly to moderately doped junctions where $V_{\text{BR}} \gtrsim 6\text{ V}$ in silicon:

* The depletion region is too wide for direct interband tunneling. Instead, thermally generated minority carriers entering the depletion layer accelerate between phonon collisions until their kinetic energy exceeds the impact-ionization threshold ($\approx 1.5 E_g$), colliding with lattice atoms to generate new electron-hole pairs.
* These secondary carriers accelerate in turn, creating a self-sustaining **avalanche multiplication cascade** ($\int_0^W \alpha\, dx \to 1$) that clamps the reverse voltage at $V_{\text{BR}}$ with a very sharp knee and low dynamic impedance $r_z = \Delta V_Z / \Delta I_Z$.

### 8.1.3 Temperature coefficient of breakdown

The **temperature coefficient of breakdown voltage** $\text{TC}_V$ (in $\text{mV/K}$ or $\%/^\circ\text{C}$) is defined as:

$$\text{TC}_V = \frac{1}{V_Z}\frac{dV_Z}{dT} \times 100\%$$

1. **Zener Regime ($V_Z < 5\text{ V}$):** Rising temperature shrinks the band gap $E_g(T)$, lowering the tunneling barrier height and increasing tunneling probability at a lower applied voltage. Hence, **Zener breakdown has a negative temperature coefficient** ($\frac{dV_Z}{dT} < 0$).
2. **Avalanche Regime ($V_Z > 6\text{ V}$):** Rising temperature intensifies lattice phonon scattering, shortening carrier mean free paths and requiring a higher electric field (and higher voltage) to reach impact-ionization energy. Hence, **avalanche breakdown has a positive temperature coefficient** ($\frac{dV_Z}{dT} > 0$).
3. **Crossover Regime ($5\text{ V} \lesssim V_Z \lesssim 6\text{ V}$):** Both mechanisms act simultaneously, and around $V_Z \approx 5.1\text{–}5.6\text{ V}$ in silicon their opposite temperature drifts cancel out ($\frac{dV_Z}{dT} \approx 0$).

![Figure 8.1](./assets/Figure-8.1.png)
> *Figure 8.1: (a) Reverse $I\text{-}V$ breakdown characteristics comparing sharp avalanche breakdown ($V_Z > 6\text{ V}$) and softer Zener tunneling breakdown ($V_Z < 5\text{ V}$), and (b) temperature coefficient $\text{TC}_V$ versus breakdown voltage $V_Z$ in silicon showing the zero-TC crossover near $5.5\text{ V}$.*

### 8.1.4 Reference diodes

Precision **voltage reference diodes** (such as buried-Zener references) achieve near-zero temperature drift ($\text{TC}_V < 1\text{ ppm/K}$) either by biasing a $\sim 5.5\text{ V}$ Zener/avalanche junction at its zero-TC current, or by connecting a $\sim 6.2\text{ V}$ avalanche diode ($\text{TC} \approx +2\text{ mV/K}$) in series with a forward-biased silicon $p\text{-}n$ diode ($\frac{dV_F}{dT} \approx -2\text{ mV/K}$) inside a single thermally coupled package, yielding a stable $\sim 6.9\text{ V}$ reference. Subsurface ("buried") avalanche structures eliminate surface charge noise and long-term drift.

---

## 8.2 Varactor Diode

A **varactor (varicap) diode** is a reverse-biased $p\text{-}n$ junction optimized to function as a voltage-controlled solid-state capacitor in RF tuners, voltage-controlled oscillators (VCOs), parametric amplifiers, and phase-locked loops (PLLs).

### 8.2.1 Capacitance-voltage relation

Under reverse bias $V_R = -V_A > 0$, diffusion capacitance is negligible ($C_d \approx 0$) and the small-signal junction depletion capacitance $C_j(V_R)$ varies smoothly with applied voltage:

$$C_j(V_R) = \frac{C_{j0}}{\left(1 + \dfrac{V_R}{V_{\text{bi}}}\right)^m}$$

where $C_{j0} = \varepsilon_s A / W_0$ is the zero-bias capacitance, $V_{\text{bi}}$ is the built-in contact potential, and $m$ is the **capacitance-voltage grading exponent** (sensitivity factor).

### 8.2.2 Abrupt and hyperabrupt junctions

The grading exponent $m$ is engineered by shaping the doping profile $N(x) \propto x^n$ on the lightly doped side of a $p^+ n$ junction, where $m = \frac{1}{n + 2}$:

1. **Linearly Graded Junction ($n = 1$):** $m = \frac{1}{3}$, giving modest capacitance variation over a wide voltage swing.
2. **Uniformly Doped Abrupt Junction ($n = 0$):** $m = \frac{1}{2}$, giving $C_j(V_R) \propto (V_{\text{bi}} + V_R)^{-1/2}$.
3. **Hyperabrupt Junction ($n < 0$, retrograde doping):** Doping concentration $N_d(x)$ is highest right at the metallurgical junction and *decreases* sharply with depth $x$ into the $n$-region (typically $-1.5 \le n \le -1$). As reverse bias $V_R$ widens the depletion edge into progressively lighter doping, $W(V_R)$ expands much faster than $\sqrt{V_R}$, yielding **$m \approx 1\text{ to }2$**. Specifically, when $m = 2$, $C_j(V_R) \propto V_R^{-2}$, so the resonant frequency of an $LC$ tank circuit scales **linearly** with tuning voltage:

$$f_0(V_R) = \frac{1}{2\pi\sqrt{L C_j(V_R)}} \propto V_R$$

![Figure 8.2](./assets/Figure-8.2.png)
> *Figure 8.2: (a) Doping profiles $N_d(x)$ and (b) normalized depletion capacitance $C_j / C_{j0}$ versus reverse bias voltage $V_R$ for linearly graded ($m = 1/3$), abrupt ($m = 1/2$), and hyperabrupt ($m \approx 1.5$) varactor diodes.*

### 8.2.3 Quality factor

In equivalent circuit form, a varactor diode consists of its voltage-variable junction capacitance $C_j(V_R)$ in series with bulk substrate/contact resistance $R_s$ (neglecting high parallel leakage resistance $R_p$). Its **quality factor $Q$** at angular frequency $\omega = 2\pi f$ is the ratio of capacitive reactance to series loss resistance:

$$Q(f, V_R) = \frac{1}{\omega R_s C_j(V_R)} = \frac{f_c}{f}, \qquad f_c = \frac{1}{2\pi R_s C_j(V_R)}$$

where $f_c$ is the varactor **cutoff frequency** (where $Q = 1$). High-$Q$ varactors use thin epitaxial layers on heavily doped $n^+$ substrates (and high-mobility $\text{GaAs}$) to minimize $R_s$.

---

## 8.3 Tunnel Diode

Invented by Leo Esaki in 1957, the **tunnel (Esaki) diode** is a heavily doped $p^+ n^+$ junction exhibiting quantum-mechanical **negative differential resistance (NDR)** across a portion of its forward-bias characteristic.

### 8.3.1 Degenerate PN junction

In a tunnel diode, both the $p$-side and $n$-side are **degenerately doped** ($N_a, N_d \sim 10^{19}\text{–}10^{20}\text{ cm}^{-3}$, well above $N_v$ and $N_c$):

* On the $p^+$ side, the Fermi level $E_{Fp}$ lies **inside the valence band** ($E_{Fp} < E_v$), leaving a band of empty states between $E_{Fp}$ and $E_v$.
* On the $n^+$ side, the Fermi level $E_{Fn}$ lies **inside the conduction band** ($E_{Fn} > E_c$), creating a degenerate sea of filled electron states between $E_c$ and $E_{Fn}$.
* The depletion width $W$ is ultra-thin ($\sim 5\text{–}10\text{ nm}$), allowing direct **elastic (horizontal) quantum tunneling** between filled states on one side and empty states at the **same energy** on the opposite side.

### 8.3.2 Interband tunneling

Tracing the energy-band alignment as applied bias $V_A$ varies explains the distinctive $N$-shaped $I\text{-}V$ curve of the tunnel diode:

1. **Reverse Bias ($V_A < 0$):** Filled valence states on the $p^+$ side sit directly opposite empty conduction states on the $n^+$ side; electrons tunnel freely from $p^+$ to $n^+$, producing a large, linearly increasing reverse current with **zero reverse breakdown threshold**.
2. **Thermal Equilibrium ($V_A = 0$):** $E_{Fp} = E_{Fn}$; opposing tunneling fluxes balance identically, so $I = 0$.
3. **Small Forward Bias ($0 < V_A < V_P$):** $E_{Fn}$ shifts upward relative to $E_{Fp}$, placing filled conduction electrons on the $n^+$ side directly opposite empty valence states ($E_{Fp} < E < E_v$) on the $p^+$ side. Electrons tunnel from $n^+$ to $p^+$, reaching a maximum **peak current $I_P$** at **peak voltage $V_P$** ($\approx 50\text{–}100\text{ mV}$) when the overlap between filled $n^+$ states and empty $p^+$ states is maximized.
4. **Negative Resistance Region ($V_P < V_A < V_V$):** Increasing $V_A$ further pushes the $n^+$ conduction band edge $E_{cn}$ *above* the $p^+$ valence band edge $E_{vp}$. Because states in the $n^+$ conduction band now face the **forbidden band gap** on the $p^+$ side (where zero states exist), interband tunneling drops rapidly toward zero, reaching a minimum **valley current $I_V$** at **valley voltage $V_V$** ($\approx 350\text{–}500\text{ mV}$ in $\text{Ge}/\text{GaAs}$).
5. **Normal Thermal Diffusion Region ($V_A > V_V$):** The potential barrier is lowered enough that normal minority-carrier thermionic injection over the barrier dominates, and current rises exponentially following the standard diode curve.

### 8.3.3 Negative resistance region

Between $V_P$ and $V_V$, an increase in voltage produces a *decrease* in current ($\frac{dI}{dV} = -G_d < 0$), providing an AC **negative differential resistance** $-R_d$. When biased in this region and coupled to a resonant tank circuit, $-R_d$ cancels positive circuit losses, enabling high-speed microwave oscillators, amplifiers, and picosecond bistable switches (limited only by the ultra-fast quantum tunneling transit time $\sim 10^{-13}\text{ s}$ and junction capacitance $C_j$). A key figure of merit is the **peak-to-valley current ratio (PVCR)** $I_P / I_V$ (typically $5\text{–}15$ in $\text{Ge}$ and $\text{GaAs}$).

![Figure 8.3](./assets/Figure-8.3.png)
> *Figure 8.3: Tunnel diode operation showing (a) the total $I\text{-}V$ curve decomposed into interband tunneling current, excess defect-assisted current, and thermal diffusion current with peak $(V_P, I_P)$ and valley $(V_V, I_V)$ points, and (b) energy-band alignments at $V_A < 0$, $V_A = 0$, $V_A = V_P$, $V_A = V_V$, and $V_A > V_V$.*

### 8.3.4 Backward diode

A **backward diode** is a tunnel diode engineered with slightly lower doping so that $E_{Fn}$ and $E_{Fp}$ lie virtually right at the band edges ($E_{Fn} \approx E_c$, $E_{Fp} \approx E_v$). Consequently, forward tunneling ($I_P$) is nearly suppressed ($I_P \approx 0$ for $0 < V_A < 0.5\text{ V}$), whereas **reverse bias** ($V_A < 0$) still produces immediate, large tunneling current with zero turn-on voltage. Because it conducts better in the "backward" (reverse) direction than in the forward direction at small voltages, it serves as an ultra-sensitive zero-bias microwave rectifier/detector with low $1/f$ noise.

### 8.3.5 Resonant tunneling diode

A **Resonant Tunneling Diode (RTD)** replaces the single $p^+ n^+$ depletion barrier with a **double-barrier quantum well** heterostructure (such as $\text{AlAs / GaAs / AlAs}$ or $\text{AlSb / InAs / AlSb}$). When applied bias aligns the emitter conduction band with a quantized discrete subband $E_1$ inside the central quantum well, constructive wave interference yields a sharp transmission resonance ($I_P$); further bias pulls $E_1$ below the emitter conduction band edge, cutting off current ($I_V$) and creating strong negative differential resistance capable of oscillating above $1\text{ THz}$.

---

## 8.4 PIN Diode

A **PIN diode** inserts a wide, undoped (or very lightly doped) **intrinsic ($I$) region** of thickness $W_i$ ($10\text{–}200\ \mu\text{m}$) between heavily doped $p^+$ and $n^+$ end regions.

### 8.4.1 Structure and intrinsic region

* **Reverse Bias:** Even at small reverse voltages, the lightly doped $I$-region depletes completely, locking the depletion width to a constant value $W \approx W_i$. This yields two major benefits:
  1. A **very small, constant junction capacitance** $C_j = \frac{\varepsilon_s A}{W_i}$ independent of reverse voltage, minimizing RF signal leakage in the OFF state.
  2. A **uniform rectangular electric field profile** across $W_i$ (rather than a triangular peak), maximizing reverse breakdown voltage $V_{\text{BR}} \approx \mathcal{E}_{\text{crit}} W_i$ for a given drift thickness.

### 8.4.2 Conductivity modulation

Under **forward DC bias** ($I_F > 0$), the $p^+$ region injects holes and the $n^+$ region injects electrons simultaneously into the central $I$-region. Because the $I$-region is lightly doped and long-lifetime ($\tau \sim 0.1\text{–}10\ \mu\text{s}$), injected electrons and holes accumulate to high equal densities ($\Delta n \approx \Delta p \gg n_i$, **high-level injection**), flooded throughout the $I$-region. This massive injection of excess carriers dramatically lowers the electrical resistivity of the otherwise insulating $I$-region—a phenomenon called **conductivity modulation**.

### 8.4.3 PIN diode as variable resistance

In steady state, the total stored excess carrier charge in the $I$-region is $Q_i = \tau I_F$, giving average electron and hole concentrations $\bar{n} = \bar{p} = \frac{Q_i}{q A W_i} = \frac{\tau I_F}{q A W_i}$. The resulting high-frequency **RF series resistance** $R_i$ of the $I$-region is:

$$R_i = \frac{W_i}{\sigma_i A} = \frac{W_i}{q(\mu_n + \mu_p)\bar{n} A} = \frac{W_i^2}{(\mu_n + \mu_p)\tau I_F} \propto \frac{1}{I_F}$$

> [!important] Key Fact
> Because the recombination lifetime $\tau$ ($\sim \mu\text{s}$) is much longer than the period of an RF/microwave signal ($T_{\text{RF}} = 1/f \sim \text{ns}$ or $\text{ps}$), the stored charge $Q_i = \tau I_F$ cannot follow rapid RF cycles. Consequently, to an RF signal, a forward-biased PIN diode behaves as a **pure, linear, distortion-free resistor** $R_i \propto 1/I_F$ controlled solely by the DC bias current $I_F$—making it ideal for **RF/microwave switches, phase shifters, and linear variable attenuators**.

![Figure 8.4](./assets/Figure-8.4.png)
> *Figure 8.4: PIN diode structure and operation showing (a) the $p^+\text{–}i\text{–}n^+$ cross-section, (b) flat electric field profile across $W_i$ under reverse bias ($C_j = \varepsilon_s A / W_i$), and (c) flooded electron-hole plasma ($\Delta n \approx \Delta p$) during forward-bias conductivity modulation.*

### 8.4.4 Power PIN diode

At low frequencies ($f \ll 1/\tau$), conductivity modulation allows **power PIN rectifiers** with wide $I$-regions to block multi-kilovolt reverse voltages while maintaining a low forward voltage drop ($\sim 1\text{–}2\text{ V}$) at high current densities, at the expense of slower reverse recovery due to the large stored plasma charge $Q_i$.

---

## 8.5 Step Recovery and Snap-Off Diodes

### 8.5.1 Charge storage and abrupt turn-off

A **Step Recovery Diode (SRD)**—also known as a **snap-off diode** or **charge-storage diode**—is a specialized $p^+ i n^+$ or graded-junction diode engineered with a long minority-carrier lifetime ($\tau \sim 10\text{–}100\text{ ns}$) and a steep doping gradient near the junction boundaries that creates a strong built-in retarding electric field:

1. **Forward Conduction:** Stored minority charge $Q_F = \tau I_F$ accumulates tightly near the junction interfaces.
2. **Reverse Storage Phase:** When switched from forward to reverse bias, the diode conducts reverse current with very low impedance while stored charge is extracted back across the junction.
3. **Abrupt Snap-Off:** Because the built-in doping-gradient field keeps all stored carriers bunched close to the junction rather than diffusing deep into the bulk, the stored charge drops to zero **all at once** rather than tailing off exponentially. Within **$30\text{–}100\text{ ps}$**, the diode impedance snaps abruptly from a short circuit to an open circuit, generating an ultra-sharp voltage/current step edge.

### 8.5.2 Harmonic generation

Driving an SRD with a sinusoidal RF input produces a periodic train of picosecond impulses once per RF cycle. In the frequency domain, this sharp impulse train forms a **comb spectrum** rich in high-order harmonics ($n f_0$), making SRDs ideal for **microwave frequency multipliers (comb generators)** and **picosecond pulse-shaping circuits**.

---


![Figure 8.6](./assets/Figure-8.6.png)
> *Figure 8.6: Step recovery diode (SRD) snap-off reverse-recovery current transient generating sharp picosecond/nanosecond harmonic impulses.*

## 8.6 Transit-Time and Transferred-Electron Diodes

At microwave and millimeter-wave frequencies ($1\text{–}300\text{ GHz}$), conventional three-terminal transistors suffer from transit-time and parasitic-capacitance roll-off. Two-terminal **active microwave diodes** generate RF power directly from a DC bias by creating **AC negative resistance** ($R_{\text{AC}} < 0$) through either transit-time phase delay or bulk intervalley electron transfer.

### 8.6.1 IMPATT diode

**IMPATT** stands for **IMP**act ionization **A**valanche **T**ransit-**T**ime (proposed by W. T. Read in 1958). A typical Read-type $p^+ n i n^+$ IMPATT diode operates in reverse avalanche breakdown:

1. **Avalanche Phase Delay ($\sim 90^\circ$):** When an RF AC voltage $v_{\text{RF}}(t) = V_1 \sin(\omega t)$ is superimposed on a DC breakdown bias, impact ionization builds up exponentially throughout the positive half-cycle ($0 < \omega t < \pi$), causing the generated avalanche electron packet to peak at $\omega t = \pi / 2$—already **delayed by $90^\circ$** behind the RF voltage peak.
2. **Transit-Time Phase Delay ($\sim 90^\circ$):** The injected electron packet then drifts at saturated velocity $v_{\text{sat}}$ across the intrinsic drift region of length $W_d$. Choosing drift transit time $\tau_d = \frac{W_d}{v_{\text{sat}}} = \frac{T_{\text{RF}}}{2} = \frac{\pi}{\omega}$ adds another **$90^\circ$ to $135^\circ$ phase lag**.
3. **Negative Resistance:** The induced external terminal current peaks during the **negative half-cycle** of the RF voltage ($\sim 180^\circ$ out of phase with $v_{\text{RF}}$), delivering net RF power ($\frac{1}{T}\int v_{\text{RF}} i_{\text{RF}}\, dt < 0$) at frequencies from $10\text{ GHz}$ to $> 300\text{ GHz}$.

### 8.6.2 TRAPATT and BARITT diodes

* **TRAPATT (TRApped Plasma Avalanche Triggered Transit):** Driven at higher RF current densities, a rapidly propagating avalanche shock front sweeps across the diode, leaving behind a dense, low-field electron-hole **trapped plasma** that extracts slowly, enabling high-efficiency pulsed microwave power generation below $10\text{ GHz}$.
* **BARITT (BARrier Injection Transit-Time):** Replaces the noisy avalanche region of an IMPATT with a forward-biased punch-through $p\text{-}n$ or Schottky barrier that injects majority carriers thermionically into the drift zone. Because it avoids random impact ionization, a BARITT diode exhibits **much lower noise** than an IMPATT, though at lower output power and efficiency.

### 8.6.3 Gunn effect and Gunn diode

In 1963, J. B. Gunn discovered that applying a steady DC electric field above a threshold ($\mathcal{E}_{\text{th}} \approx 3.2\text{ kV/cm}$) across a uniformly doped $n$-type $\text{GaAs}$ (or $\text{InP}$) bar produces coherent microwave current oscillations—even though the device is a **bulk semiconductor resistor with no $p\text{-}n$ junction**.

### 8.6.4 Two-valley model

The **Gunn (transferred-electron) effect** arises from the **two-valley conduction band structure** of $\text{GaAs}$ and $\text{InP}$ (Section 4.1.9):

* Electrons excited from the high-mobility central $\Gamma$-valley ($m_\Gamma^* = 0.067 m_0$, $\mu_\Gamma \approx 8500\text{ cm}^2/\text{V}\cdot\text{s}$) into the lower-mobility satellite $L$-valleys ($\Delta E_{\Gamma L} = 0.29\text{ eV}$, $m_L^* \approx 1.2 m_0$, $\mu_L \approx 150\text{ cm}^2/\text{V}\cdot\text{s}$) slow down as electric field increases, producing a bulk **negative differential mobility** ($\mu_{\text{diff}} = \frac{dv_d}{d\mathcal{E}} < 0$) between $\mathcal{E}_{\text{th}} \approx 3.2\text{ kV/cm}$ and $\sim 20\text{ kV/cm}$.

### 8.6.5 Domain formation and modes of operation

A homogeneous semiconductor biased inside a negative differential resistance region is electrostatically unstable against small space-charge fluctuations:

1. If a localized dipole perturbation creates a slightly higher electric field, electrons inside that high-field region slow down ($\frac{dv_d}{d\mathcal{E}} < 0$). Upstream electrons (in lower field) move faster and pile up at the trailing edge (accumulation layer), while downstream electrons pull ahead faster, leaving behind uncompensated positive donor ions at the leading edge (depletion layer).
2. This self-amplifying feedback forms a localized, high-field **Gunn space-charge dipole domain** that drifts across the active layer of length $L$ at the valley drift velocity $v_{\text{dom}} \approx 10^7\text{ cm/s}$ until it extinguishes at the anode, triggering nucleation of a new domain at the cathode.
3. **Operating Modes:**
   * **Transit-Time Mode:** Oscillation frequency is fixed by the domain transit time $f_0 = \frac{v_{\text{dom}}}{L}$.
   * **Delayed-Domain & Quenched-Domain Modes:** Coupling the Gunn diode to a high-$Q$ microwave cavity tunes the oscillation frequency over a broad range around $f_0$ by delaying domain nucleation or extinguishing domains mid-transit during the negative RF voltage swing.
   * **LSA (Limited Space-Charge Accumulation) Mode:** At very high frequencies ($f \gg 1/\tau_{\text{dielectric}}$), the RF field swings through the NDR region so fast that full dipole domains never have time to form, allowing the entire bulk volume to oscillate coherently at higher power and frequency ($> 100\text{ GHz}$).

![Figure 8.5](./assets/Figure-8.5.png)
> *Figure 8.5: Active microwave diode mechanisms: (a) IMPATT $90^\circ$ avalanche phase delay plus $90^\circ$ drift transit delay yielding $180^\circ$ RF current-voltage opposition, and (b) nucleation and transit of a high-field dipole space-charge domain in an $n\text{-GaAs}$ Gunn diode.*

| Microwave Diode | Physical Mechanism | Junction Required? | Typical Frequency Range | Key Operational Characteristic |
| :--- | :--- | :--- | :--- | :--- |
| **Tunnel / RTD** | Interband or resonant quantum tunneling | Yes ($p^+ n^+$ or double barrier) | $1\text{ GHz–}1\text{ THz}$ | Ultra-fast, low power, low voltage ($< 0.5\text{ V}$) |
| **IMPATT** | Avalanche impact ionization + drift transit delay | Yes ($p^+ n i n^+$) | $10\text{–}300\text{ GHz}$ | Highest CW microwave power among solid-state diodes; higher noise |
| **BARITT** | Thermionic punch-through injection + drift delay | Yes ($pnp$ or MSM) | $4\text{–}30\text{ GHz}$ | Much lower noise than IMPATT; lower power/efficiency |
| **Gunn (TED)** | Bulk $\Gamma \to L$ intervalley electron transfer | **No** (bulk $n\text{-GaAs}$ / $\text{InP}$) | $5\text{–}150\text{ GHz}$ | Clean, low-noise local oscillator; cavity-tunable |

---

## 8.7 Diodes for Sensing and Power Applications

### 8.7.1 Temperature-sensing diodes

When a silicon $p\text{-}n$ junction (or diode-connected BJT with $V_{CB} = 0$) is driven by a constant forward current $I_F$ in its ideal diffusion region ($\eta = 1$), its forward voltage decreases linearly with absolute temperature $T$ at approximately $-2\text{ mV/K}$:

$$V_F(T) = \frac{E_{g0}}{q} - \frac{k_B T}{q}\ln\left(\frac{A' T^3}{I_F}\right)$$

To eliminate process-dependent saturation current variations, modern IC on-chip thermal sensors measure the difference $\Delta V_F = V_{F2} - V_{F1}$ between two identical diodes biased at a fixed current ratio $r = I_{F2} / I_{F1}$ (or one diode pulsed between two currents):

$$\Delta V_F = \frac{k_B T}{q} \ln(r)$$

which is **strictly proportional to absolute temperature (PTAT)** and independent of material/process parameters.

### 8.7.2 Photodiodes (cross-reference to optoelectronics)

A reverse-biased $p\text{-}n$ or PIN junction illuminated with above-band-gap light ($h\nu \ge E_g$) sweeps photogenerated electron-hole pairs across its depletion region, converting incident optical power into a linear reverse photocurrent $I_{\text{ph}} = \mathcal{R} P_{\text{opt}}$ (analyzed in detail in **Section 15.1: Photodiodes**).

### 8.7.3 Power rectifier diodes

High-power rectifier diodes convert AC mains to DC in power electronics and are engineered around the fundamental trade-off between **reverse blocking voltage $V_{\text{BR}}$** and **forward conduction drop $V_F$**:

* High blocking voltage requires a thick, lightly doped $n^-$ drift region ($W_d \propto V_{\text{BR}}$, $N_d \propto V_{\text{BR}}^{-4/3}$).
* Under forward bias, high-level conductivity modulation in a **PIN power rectifier** floods the wide $n^-$ drift layer with an electron-hole plasma to keep forward resistance low, whereas wide-band-gap **$\text{SiC}$ Schottky barrier rectifiers** exploit $\text{SiC}$'s $10\times$ higher critical breakdown field ($\sim 2.8\text{ MV/cm}$) to achieve $600\text{–}1700\text{ V}$ blocking with zero reverse-recovery charge storage.

---

![Figure 8.7](./assets/Figure-8.7.png)
> *Figure 8.7: Comparison of sensing and power diode $I$-$V$ characteristics: high-voltage power rectifier ($P$-$i$-$N$), current-regulator diode (CRD), and temperature-sensing diode.*


[[INDEX|← Syllabus]] | [[07-Metal-Semiconductor-Junctions-and-Heterojunctions|← Previous]] | [[09-Bipolar-Junction-Transistors|Next →]]