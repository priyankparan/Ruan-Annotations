---
subject: "Analog Electronics"
topic: 2
status: complete
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[01-Diode-Fundamentals-for-Circuit-Analysis|← Previous]] | [[03-Rectifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 2. Special-Purpose Diodes

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Special-Purpose Diodes))
    High-Speed and Switching
      Schottky Barrier Diode
      PIN Diode
    Optoelectronic Devices
      Light-Emitting Diode LED
      Photodiode
      Solar Cell
    Microwave and Tuning
      Varactor Diode
      Tunnel Diode
    Engineering Selection
      Comparison Table
      Application Selection Flow
```

## 2.1 Schottky Diode (Metal-Semiconductor Junction): Low Forward Drop, Fast Switching

A **Schottky diode** (or **Schottky barrier diode**) replaces the traditional $p\text{-}n$ semiconductor junction with a **metal-semiconductor junction**—typically formed by depositing a barrier metal such as platinum ($\text{Pt}$), chromium ($\text{Cr}$), tungsten ($\text{W}$), or molybdenum ($\text{Mo}$) onto an $n$-type Silicon or Gallium Arsenide epitaxial layer.

![Figure 2.1](./assets/Figure-2.1.png)
> *Figure 2.1: (a) Schottky barrier diode circuit symbol with S-shaped cathode bar, (b) physical metal-to-$n$-type semiconductor structure, and (c) forward $I\text{-}V$ comparison showing the lower cut-in voltage ($0.15\text{–}0.45\text{ V}$) of a Schottky diode versus a standard Silicon PN diode ($0.7\text{ V}$).*

### Operating Mechanism and Current Equation
1. **Unipolar Majority-Carrier Conduction:** In an $n$-type Schottky junction, electrons in the semiconductor have higher potential energy than electrons in the metal, creating a potential barrier $\phi_B$ (the **Schottky barrier height**). Under forward bias, majority-carrier electrons are injected over $\phi_B$ from the $n$-semiconductor into the metal via **thermionic emission**.
2. **Negligible Minority-Carrier Storage:** Because the metal lacks holes, there is virtually no minority-carrier injection into the semiconductor neutral region. Consequently, the diffusion capacitance $C_d$ and reverse-recovery storage time $t_s$ are nearly zero.
3. **Terminal $I\text{-}V$ Relation:** The current follows the same exponential law as a PN junction:
   $$I_D = I_S \left( e^{\frac{V_D}{\eta V_T}} - 1 \right)$$
   with $\eta \approx 1.0\text{–}1.1$, but with a much larger reverse saturation current $I_S \propto A T^2 e^{-q\phi_B/(kT)}$ (typically $10^{-9}\text{ A}$ to $10^{-6}\text{ A}$—several orders of magnitude higher than a Si PN junction).

### Key Characteristics and Trade-Offs
- **Low Forward Voltage Drop:** Because $I_S$ is large, the forward cut-in voltage is only $V_\gamma \approx 0.15\text{ V}\text{ to }0.45\text{ V}$ (typically $0.2\text{–}0.3\text{ V}$ for small-signal Schottky diodes and $0.35\text{–}0.45\text{ V}$ for power Schottky rectifiers), reducing conduction losses $P = V_D I_D$.
- **Ultra-Fast Switching:** Reverse recovery times are in the sub-nanosecond to few-nanosecond range ($t_{rr} < 1\text{–}10\text{ ns}$), limited only by the depletion capacitance $C_j$.
- **Trade-Offs:** Higher reverse leakage current $I_R$ (which increases rapidly with temperature) and lower maximum reverse breakdown voltage ($V_{BR}$ typically limited to $20\text{ V}\text{–}200\text{ V}$ for Silicon Schottky devices, though Silicon Carbide $\text{SiC}$ Schottky diodes reach $>1200\text{ V}$).

---

## 2.2 LED: Operation, Forward Voltage, Current-Limiting Resistor

A **Light-Emitting Diode (LED)** is a forward-biased PN junction fabricated from **direct-bandgap** compound semiconductors (such as $\text{GaAs}$, $\text{GaAsP}$, $\text{GaP}$, $\text{AlGaInP}$, or $\text{InGaN}$) that converts electrical energy directly into optical radiation via **electroluminescence**.

![Figure 2.2](./assets/Figure-2.2.png)
> *Figure 2.2: (a) LED circuit symbol with outward arrows, (b) radiative electron-hole recombination across a direct bandgap emitting a photon of energy $h\nu \approx E_g$, and (c) standard DC current-limiting resistor drive circuit.*

### Physical Operation and Emission Wavelength
1. **Radiative Recombination:** Under forward bias, electrons from the $n$-side and holes from the $p$-side are injected across the depletion region. In direct-bandgap semiconductors, conduction-band electrons recombine directly with valence-band holes without requiring crystal lattice vibrations (phonons), releasing energy in the form of a photon of energy $E_{\text{ph}}$:
   $$E_{\text{ph}} = h\nu = \frac{hc}{\lambda} \approx E_g$$
   where $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$ is Planck's constant, $c = 3 \times 10^8\text{ m/s}$ is the speed of light, and $E_g$ is the semiconductor bandgap energy.
2. **Wavelength-Bandgap Formula:** Expressing $E_g$ in electron-volts ($\text{eV}$) gives the peak emission wavelength $\lambda$ in nanometers ($\text{nm}$):
   $$\lambda\,(\text{nm}) \approx \frac{1240}{E_g\,(\text{eV})}$$
   *(Indirect-bandgap semiconductors like $\text{Si}$ and $\text{Ge}$ release recombination energy primarily as heat via lattice phonons, making them unsuitable for LEDs.)*
3. **Luminous Output:** Radiant flux and luminous intensity are approximately proportional to the forward current $I_F$ over the normal operating range ($5\text{ mA}$ to $30\text{ mA}$ for standard indicator LEDs).

### Forward Voltage ($V_F$) by Color
Because larger bandgap energy $E_g$ produces shorter wavelengths (moving from infrared $\rightarrow$ red $\rightarrow$ green $\rightarrow$ blue $\rightarrow$ UV), the required forward voltage drop $V_F$ increases with photon energy:

| LED Color | Semiconductor Material | Peak Wavelength $\lambda$ | Typical Forward Drop $V_F$ |
| :--- | :--- | :---: | :---: |
| **Infrared (IR)** | $\text{GaAs}$, $\text{AlGaAs}$ | $850\text{–}940\text{ nm}$ | $1.2\text{–}1.5\text{ V}$ |
| **Red** | $\text{GaAsP}$, $\text{AlGaInP}$ | $620\text{–}660\text{ nm}$ | $1.8\text{–}2.0\text{ V}$ |
| **Amber / Yellow** | $\text{AlGaInP}$, $\text{GaAsP}$ | $585\text{–}610\text{ nm}$ | $2.0\text{–}2.2\text{ V}$ |
| **Green** | $\text{InGaN}$, $\text{GaP}$ | $520\text{–}565\text{ nm}$ | $2.1\text{–}3.2\text{ V}$ |
| **Blue / White** | $\text{InGaN}$ (+ phosphor for white) | $450\text{–}475\text{ nm}$ | $3.0\text{–}3.6\text{ V}$ |

### Current-Limiting Resistor Design and Reverse Protection
Because an LED's exponential $I\text{-}V$ curve rises steeply past $V_F$, driving it directly from a voltage source $V_{CC} > V_F$ without series resistance would cause destructive overcurrent. A series **current-limiting resistor** $R_S$ sets the desired forward current $I_F$:

$$R_S = \frac{V_{CC} - V_F}{I_F}$$

The minimum required power rating of the resistor is:

$$P_{R_S} = I_F^2 R_S = (V_{CC} - V_F) I_F$$

> [!important] Key Fact
> LEDs have very low reverse breakdown voltages—typically $V_{BR} \approx 3\text{ V}\text{ to }5\text{ V}$—due to heavy doping. When driven by an AC or bipolar source, an anti-parallel protection diode (such as a 1N4148) must be placed across the LED to clamp the reverse voltage to $-0.7\text{ V}$.

---

## 2.3 Photodiode: Photoconductive and Photovoltaic Modes

A **photodiode** is a PN or PIN junction optimized with a transparent optical window to absorb incident photons and convert optical power into an electrical current via the **internal photoelectric effect**.

![Figure 2.3](./assets/Figure-2.3.png)
> *Figure 2.3: (a) Photodiode circuit symbol with inward arrows, (b) family of $I\text{-}V$ curves for increasing optical illumination levels ($P_{\text{opt}} = 0, P_1, P_2, P_3$) showing Quadrant III (photoconductive mode) and Quadrant IV (photovoltaic mode), and (c) reverse-biased photoconductive transimpedance readout configuration.*

### Photocurrent Equation
When photons with energy $h\nu \ge E_g$ strike the depletion region (or within one diffusion length of it), they generate electron-hole pairs. The built-in electric field sweeps electrons to the $n$-side and holes to the $p$-side, producing a reverse-directed **photocurrent** $I_{\text{ph}}$ strictly proportional to incident optical power $P_{\text{opt}}$:

$$I_{\text{ph}} = \mathcal{R} P_{\text{opt}} = \left( \frac{\eta_q q \lambda}{h c} \right) P_{\text{opt}}$$

where $\mathcal{R}$ is the **responsivity** ($\text{A/W}$) and $\eta_q$ is the **quantum efficiency** ($0 < \eta_q \le 1$). Subtracting $I_{\text{ph}}$ from the dark Shockley diode equation gives the illuminated $I\text{-}V$ equation:

$$I_D = I_S \left( e^{\frac{V_D}{\eta V_T}} - 1 \right) - I_{\text{ph}}$$

### Operating Modes
1. **Photoconductive Mode (Third Quadrant: $V_D < 0$, $I_D < 0$):**
   - The photodiode is externally **reverse-biased** ($V_D = -V_R$).
   - The total reverse current is $I_R = -I_D = I_S + I_{\text{ph}} \approx I_{\text{ph}}$, which varies linearly with optical power over many decades.
   - **Advantages:** Reverse bias widens the depletion region $W$, increasing photon capture volume and reducing junction capacitance $C_j = \varepsilon_s A / W$. This yields **high switching speed** and **wide bandwidth**, making photoconductive mode standard for fiber-optic receivers and high-speed optical sensors.
   - **Trade-Off:** Presence of dark current $I_{\text{dark}} \approx I_S$ introduces noise at ultra-low light levels.

2. **Photovoltaic Mode (Fourth Quadrant: $0 < V_D < V_{OC}$, $I_D < 0$):**
   - Zero external bias is applied ($V_{\text{bias}} = 0$). Illuminated carrier separation creates an open-circuit forward photovoltage $V_{OC}$ (obtained by setting $I_D = 0$):
     $$V_{OC} = \eta V_T \ln\left( \frac{I_{\text{ph}}}{I_S} + 1 \right)$$
   - **Advantages:** Zero dark current ($V_D = 0 \implies I_{\text{dark}} = 0$), minimizing thermal noise and maximizing precision for low-light instrumentation (e.g., lux meters, medical pulse oximeters).
   - **Trade-Off:** Higher $C_j$ and slower response speed; logarithmic voltage output under open-circuit load unless buffered by a zero-bias transimpedance amplifier.

---

## 2.4 Solar Cell

A **solar cell (photovoltaic cell)** is a large-area PN junction diode engineered specifically to operate in the **fourth quadrant (photovoltaic mode)** to deliver electrical power to an external load without external electrical bias.

![Figure 2.4](./assets/Figure-2.4.png)
> *Figure 2.4: Solar cell fourth-quadrant power-delivery curve plotted as load current $I_L = -I_D$ versus terminal voltage $V$, highlighting short-circuit current $I_{SC}$, open-circuit voltage $V_{OC}$, maximum power point $(V_{mp}, I_{mp})$, and the fill-factor area ratio.*

### Key Solar Cell Parameters
Reversing the current reference direction so that current leaving the anode into the load is positive ($I_L = -I_D$):

$$I_L = I_{\text{ph}} - I_S \left( e^{\frac{V}{\eta V_T}} - 1 \right)$$

1. **Short-Circuit Current ($I_{SC}$):** Obtained at $V = 0$:
   $$I_{SC} = I_{\text{ph}} \propto \text{Solar Irradiance } G\,(\text{W/m}^2)$$
2. **Open-Circuit Voltage ($V_{OC}$):** Obtained at $I_L = 0$:
   $$V_{OC} = \eta V_T \ln\left( \frac{I_{SC}}{I_S} + 1 \right)$$
   For a single crystalline Silicon cell at $25^\circ\text{C}$ under $1000\text{ W/m}^2$ illumination, $V_{OC} \approx 0.55\text{ V}\text{–}0.65\text{ V}$.
3. **Maximum Power Point (MPP):** Electrical power delivered to the load is $P = V \cdot I_L$. Power is zero at both $(0, I_{SC})$ and $(V_{OC}, 0)$, reaching a unique maximum $P_{\max} = V_{mp} I_{mp}$ where $\frac{d(V I_L)}{dV} = 0$.
4. **Fill Factor ($\text{FF}$):** Measures the "squareness" of the $I_L\text{-}V$ curve (typically $0.70\text{–}0.85$ for good Si cells):
   $$\text{FF} = \frac{P_{\max}}{V_{OC} I_{SC}} = \frac{V_{mp} I_{mp}}{V_{OC} I_{SC}}$$
5. **Power Conversion Efficiency ($\eta_{\text{PCE}}$):** Ratio of maximum electrical output power to incident optical power $P_{\text{in}} = G \cdot A_{\text{cell}}$:
   $$\eta_{\text{PCE}} = \frac{P_{\max}}{P_{\text{in}}} = \frac{\text{FF} \cdot V_{OC} \cdot I_{SC}}{G \cdot A_{\text{cell}}}$$

---

## 2.5 Varactor Diode (Voltage-Variable Capacitance)

A **varactor diode** (also called a **varicap**, **tuning diode**, or **epicap**) is a PN junction operated strictly in **reverse bias** so that its depletion region acts as a voltage-controlled variable capacitor.

![Figure 2.5](./assets/Figure-2.5.png)
> *Figure 2.5: (a) Varactor diode circuit symbol, (b) nonlinear decrease of junction capacitance $C_j(V_R)$ with reverse bias voltage $V_R$ for abrupt ($m = 1/2$) and hyperabrupt ($m > 1$) doping profiles, and (c) simplified LC tank tuning circuit using a varactor.*

### Capacitance-Voltage Law
Under reverse bias $V_R = -V_D > 0$, the depletion width $W$ expands with $V_R$, decreasing the junction capacitance $C_j$:

$$C_j(V_R) = \frac{C_{j0}}{\left( 1 + \frac{V_R}{V_0} \right)^m}$$

where:
- $C_{j0}$ is the zero-bias capacitance ($V_R = 0$).
- $V_0$ is the built-in barrier potential ($\approx 0.7\text{ V}$ for Si).
- $m$ is the **doping profile grading coefficient**:
  - $m = \frac{1}{3}$ for a linearly graded junction.
  - $m = \frac{1}{2}$ for an abrupt (step) junction.
  - $m \approx 1 \text{ to } 2$ for a **hyperabrupt junction** (specially engineered retrograde doping profile that yields a wide capacitance tuning ratio $C_{\max}/C_{\min}$ and linear frequency-versus-voltage tuning).

### Resonant Tuning Application
When connected in parallel with an inductor $L$ (isolated from DC bias via a large DC-blocking capacitor $C_B \gg C_j$), the resonant frequency $f_0$ is electronically tuned by the reverse DC control voltage $V_R$:

$$f_0(V_R) = \frac{1}{2\pi \sqrt{L \, C_j(V_R)}}$$

**Applications:** Voltage-controlled oscillators (VCOs), FM modulators, RF phase-locked loops (PLLs), and electronically tuned TV/radio receivers.

---

## 2.6 Tunnel Diode (Negative Resistance)

A **tunnel diode** (or **Esaki diode**) is a PN junction with **extremely heavy doping** on both $p$ and $n$ sides ($N_A, N_D \sim 10^{19}\text{–}10^{20}\text{ cm}^{-3}$, roughly $1000\times$ higher than conventional diodes). This degenerate doping narrows the depletion region to an ultra-thin width $W \lesssim 10\text{ nm}$ ($100\text{ \AA}$), enabling **quantum mechanical tunneling** of electrons directly through the potential barrier even at very small forward voltages.

![Figure 2.6](./assets/Figure-2.6.png)
> *Figure 2.6: (a) Tunnel diode circuit symbol, (b) $N$-shaped $I\text{-}V$ characteristic showing peak point $(V_P, I_P)$, valley point $(V_V, I_V)$, the negative differential resistance region ($V_P < V_D < V_V$), and (c) small-signal high-frequency equivalent circuit with negative resistance $-R_n$.*

### Regions of the Tunnel Diode $I\text{-}V$ Curve
1. **Reverse Bias ($V_D < 0$):** Electrons tunnel directly from the $p$-side valence band into empty $n$-side conduction band states; the diode conducts heavily with virtually zero breakdown threshold.
2. **Low Forward Bias ($0 < V_D < V_P$):** Overlapping filled conduction-band states on the $n$-side align with empty valence-band states on the $p$-side. Tunneling current rises sharply to a **peak current** $I_P$ at the **peak voltage** $V_P$ ($\approx 50\text{–}100\text{ mV}$).
3. **Negative Differential Resistance Region ($V_P < V_D < V_V$):** As $V_D$ increases past $V_P$, band overlap decreases and tunneling probability drops. Consequently, **current decreases as voltage increases**, creating a **negative differential resistance**:
   $$r_d = \frac{dV_D}{dI_D} = -R_n < 0 \qquad (V_P < V_D < V_V)$$
   The curve reaches a minimum **valley current** $I_V$ at the **valley voltage** $V_V$ ($\approx 350\text{–}500\text{ mV}$).
4. **Conventional Diffusion Region ($V_D > V_V$):** Normal thermal injection over the barrier dominates, and current rises exponentially just like a standard diode.

**Applications:** Because quantum tunneling occurs at the speed of electron wave propagation (picosecond scale), tunnel diodes exhibit **no transit-time delay** and operate into the millimeter-wave/microwave spectrum ($\text{GHz}$) as high-frequency oscillators (canceling positive tank losses with $-R_n$), microwave amplifiers, and picosecond pulse triggers.

---

## 2.7 PIN Diode

A **PIN diode** consists of a wide, lightly doped **intrinsic ($I$)** semiconductor layer sandwiched between heavily doped $p^+$ and $n^+$ regions ($P\text{-}I\text{-}N$ structure).

![Figure 2.7](./assets/Figure-2.7.png)
> *Figure 2.7: (a) PIN diode $P\text{-}I\text{-}N$ cross-section showing the wide intrinsic $I$-layer, and (b) RF resistance $R_s$ versus DC forward bias current $I_F$ illustrating its operation as a current-controlled variable RF resistor.*

### Operating Principle
1. **Reverse Bias (OFF State — Low Capacitance):** Even at zero or modest reverse bias, the entire intrinsic layer of thickness $W_I$ is depleted of free carriers. Because the effective plate separation $W_I$ is very large ($10\text{–}200\text{ }\mu\text{m}$), the junction capacitance $C_j = \varepsilon_s A / W_I$ is **extremely small and virtually independent of reverse voltage**, providing superior high-frequency isolation and a high reverse breakdown voltage ($V_{BR}$ up to several $\text{kV}$).
2. **Forward Bias (ON State — Current-Controlled RF Resistor):** Under DC forward bias $I_F$, holes from $p^+$ and electrons from $n^+$ are injected into the intrinsic region, forming a conductive electron-hole plasma with stored charge $Q_I = \tau I_F$ (where $\tau$ is the long carrier recombination lifetime in the intrinsic layer, typically $0.1\text{–}10\text{ }\mu\text{s}$).
   - For high-frequency RF signals ($f \gg \frac{1}{2\pi\tau}$), the RF period is much shorter than the carrier lifetime $\tau$. Therefore, the RF signal cannot rectify or modulate the stored charge; instead, the PIN diode behaves as a **pure, linear, current-controlled resistor** $R_s$:
     $$R_s \approx \frac{W_I^2}{(\mu_n + \mu_p)\,\tau\,I_F}$$
   - Varying the DC bias current $I_F$ smoothly changes $R_s$ from $\sim 10\text{ k}\Omega$ (at $I_F = 0$) down to $< 1\text{ }\Omega$ (at $I_F = 100\text{ mA}$).

**Applications:** RF/microwave switches (antenna T/R switches), variable RF attenuators, phase shifters, high-voltage power rectifiers, and high-speed PIN photodetectors (where the wide $I$-region maximizes photon absorption efficiency).

---

## 2.8 Comparison of Diode Types and Typical Forward Drops

| Diode Type | Junction Structure | Normal Bias | Typical Forward Drop $V_F$ | Key Distinguishing Property |
| :--- | :--- | :--- | :---: | :--- |
| **Standard Si PN** | $p\text{-}n$ (Silicon) | Forward / Reverse | $0.6\text{–}0.75\text{ V}$ | General-purpose rectification and switching |
| **Germanium PN** | $p\text{-}n$ (Germanium) | Forward / Reverse | $0.25\text{–}0.35\text{ V}$ | Low cut-in voltage; high thermal leakage |
| **Schottky Diode** | Metal–$n$-semiconductor | Forward | $0.15\text{–}0.45\text{ V}$ | Ultra-fast switching ($t_{rr} \approx 0$); low conduction loss |
| **Zener Diode** | Heavily doped $p^+\text{-}n^+$ | Reverse breakdown | $0.7\text{ V}$ (fwd); $V_Z$ (rev) | Sharp, stable breakdown voltage $V_Z$ for regulation |
| **LED** | Direct-bandgap $p\text{-}n$ | Forward | $1.2\text{–}3.6\text{ V}$ (color-dependent) | Emits narrowband optical radiation ($h\nu \approx E_g$) |
| **Photodiode** | $p\text{-}n$ or $p\text{-}i\text{-}n$ | Reverse / Zero bias | N/A (generates $I_{\text{ph}}$) | Converts optical power $P_{\text{opt}}$ linearly into current |
| **Solar Cell** | Large-area $p\text{-}n$ | Zero external bias (Q-IV) | $V_{OC} \approx 0.55\text{–}0.65\text{ V}$ | Delivers DC electrical power from sunlight |
| **Varactor Diode** | Graded/hyperabrupt $p\text{-}n$ | Reverse | N/A (never forward-biased) | Voltage-controlled depletion capacitance $C_j(V_R)$ |
| **Tunnel Diode** | Degenerate $p^{++}\text{-}n^{++}$ | Low forward ($V_P < V < V_V$) | $V_P \approx 0.05\text{–}0.1\text{ V}$ | Negative differential resistance $-R_n$ at GHz frequencies |
| **PIN Diode** | $p^+\text{-}i\text{-}n^+$ | Forward (DC) + RF | $0.7\text{–}1.0\text{ V}$ | Current-controlled linear RF resistor; high $V_{BR}$ |

---


![Figure 2.8](./assets/Figure-2.8.png)
> *Figure 2.8: Comparison of forward $I$-$V$ turn-on curves for Germanium ($0.3\\text{ V}$), Schottky ($0.25\\text{ V}$), Silicon ($0.7\\text{ V}$), and LED ($1.8\\text{–}3.3\\text{ V}$) diodes.*

## 2.9 Selection of a Diode by Application

Selecting the appropriate diode for an electronic design follows a structured decision process driven by voltage, current, frequency, and functional constraints:

```mermaid
flowchart TD
    A["Identify Primary Circuit Function"] --> B{"Optical Input or Output?"}
    B -- "Light Emission" --> C["LED (Select Material by Wavelength)"]
    B -- "Light Detection / Power" --> D{"High Speed or Power Harvest?"}
    D -- "High-Speed Optical Link" --> E["PIN Photodiode (Photoconductive)"]
    D -- "Energy Harvesting" --> F["Solar Cell (Photovoltaic Mode)"]
    B -- "Purely Electronic" --> G{"RF Tuning or Microwave Oscillation?"}
    G -- "Voltage-Tuned Capacitance" --> H["Varactor Diode"]
    G -- "RF Switch / Attenuator" --> I["PIN Diode"]
    G -- "GHz Negative-R Oscillator" --> J["Tunnel Diode"]
    G -- "Power, Clamping, or Logic" --> K{"Voltage Reference or Clamping?"}
    K -- "Stable Voltage Regulation" --> L["Zener Diode"]
    K -- "Low $$V_F$$ or High-Freq Switching" --> M["Schottky Diode ($$V_R < 200\text{ V}$$)"]
    K -- "High-Voltage Mains Rectifier" --> N["Standard / Fast-Recovery Si PN Diode"]
```

### Key Engineering Selection Guidelines
1. **Low-Voltage, High-Frequency Switching Power Supplies (SMPS):** Choose a **Schottky diode** to minimize $I_F V_F$ conduction losses and eliminate reverse-recovery switching losses—provided the peak reverse voltage stays within the Schottky rating ($< 100\text{–}200\text{ V}$ for Si, or up to $1200\text{ V}$ for SiC).
2. **Line-Frequency ($50/60\text{ Hz}$) High-Voltage Rectification:** Choose a **standard Silicon PN rectifier** (e.g., 1N400x series) where $V_{BR}$ ratings of $400\text{ V}\text{–}1000\text{ V}$ and low reverse leakage are paramount, while $0.7\text{ V}$ drop and microsecond recovery time are acceptable.
3. **High-Speed Digital Signal Clamping and Small-Signal Logic:** Choose a **high-speed small-signal Silicon switching diode** (e.g., 1N4148, $t_{rr} \approx 4\text{ ns}$, $C_{j0} \approx 4\text{ pF}$) or a **small-signal Schottky diode** (e.g., BAT54) when clamping closer to rail potentials is required.
4. **Voltage Reference and Overvoltage Shunt Regulation:** Choose a **Zener diode** matched to the required breakdown voltage $V_Z$ and maximum worst-case power dissipation $P_{Z,\max} = V_Z I_{Z,\max}$.
5. **Electronic Frequency Tuning (VCO / PLL):** Choose a **varactor diode** whose capacitance range $(C_{\min}, C_{\max})$ and quality factor ($Q$) match the target resonant frequency band and available tuning voltage span.
6. **RF / Microwave Switching and Attenuation:** Choose a **PIN diode** for low distortion, minimal off-state capacitance, and linear current-controlled attenuation across MHz-to-GHz bands.

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[01-Diode-Fundamentals-for-Circuit-Analysis|← Previous]] | [[03-Rectifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]
