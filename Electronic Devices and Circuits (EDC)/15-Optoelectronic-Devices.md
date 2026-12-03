---
subject: "Solid State Electronic Devices"
topic: 15
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[14-Memory-and-Nonvolatile-Devices|← Previous]] | [[16-High-Frequency-and-High-Power-Devices|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 15. Optoelectronic Devices

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Optoelectronic Devices))
    Photodiodes
      Illuminated PN Junction I-V
      Quantum Efficiency and Responsivity
      Photoconductive vs Photovoltaic Modes
      PIN and Avalanche Photodiodes APD
      Schottky and Heterojunction Detectors
      Bandwidth Noise NEP and Detectivity
    Solar Cells
      Photovoltaic Principle and I-V
      Isc Voc Fill Factor and Efficiency
      Maximum Power Point and Parasitics
      Shockley-Queisser Limit and Materials
      Anti-Reflection and Light Trapping
    Light-Emitting Diodes LEDs
      Electroluminescence and IQE
      Direct-Gap LED Materials and Spectra
      Extraction and Power Efficiency
      Double-Heterostructure Quantum-Well White OLED
    Semiconductor Lasers
      Spontaneous vs Stimulated Emission
      Einstein Coefficients and Inversion
      Optical Gain Threshold and Cavity Modes
      DH Quantum-Well DFB and VCSEL Lasers
      L-I Characteristics and Wavelengths
    Other Optoelectronic Devices
      Phototransistor and Optocoupler
      Photoconductive LDR
      Electro-Optic and Acousto-Optic Modulators
      CCD and CMOS Image Sensors and LCDs
```

---

## 15.1 Photodiodes

A **photodiode** is a $p\text{-}n$, PIN, or Schottky junction device optimized to convert incident optical radiation (photons with $h\nu \ge E_g$) into a proportional electrical current or voltage signal.

### 15.1.1 Current and voltage in an illuminated junction

When monochromatic light of incident optical power $P_{\text{opt}}$ and photon energy $h\nu = hc/\lambda \ge E_g$ illuminates a $p\text{-}n$ junction, absorbed photons generate electron-hole pairs throughout the semiconductor:

* Electron-hole pairs generated **inside the depletion region** ($W$) are separated immediately by the strong built-in/reverse-bias electric field (electrons swept to the $n$-side, holes swept to the $p$-side) before they can recombine.

* Minority carriers generated **within one diffusion length** ($L_n$ on the $p$-side, $L_p$ on the $n$-side) of the depletion boundaries diffuse to the depletion edges and are likewise swept across the junction.

Both contributions produce a steady **drift photocurrent** $I_L$ (or $I_{\text{ph}}$) flowing from the $n$-side to the $p$-side—**in the exact same direction as the reverse saturation current** $I_0$. Subtracting $I_L$ from the Shockley diode equation gives the total **illuminated** $p\text{-}n$ **junction** $I\text{-}V$ **equation**:

$$
I = I_0 \left[\exp\left(\frac{q V_A}{k_B T}\right) - 1\right] - I_L
$$

Illuminating the diode shifts the entire dark $I\text{-}V$ curve **downward into the fourth quadrant** ($I < 0,\ V_A > 0$) by $I_L$.

### 15.1.2 Photocurrent and quantum efficiency

The **external quantum efficiency (EQE)** $\eta_{\text{ext}}$ is the ratio of collected electron-hole pairs per second ($I_L / q$) to the number of incident photons per second ($P_{\text{opt}} / h\nu$):

$$
\eta_{\text{ext}} = \frac{I_L / q}{P_{\text{opt}} / (h\nu)} = (1 - R)\,\eta_{\text{int}}\,\big(1 - e^{-\alpha W_{\text{abs}}}\big)
$$

where $R$ is the surface optical reflection coefficient, $\eta_{\text{int}}$ is the internal carrier-collection efficiency (fraction of photogenerated pairs collected without recombining), and $(1 - e^{-\alpha W_{\text{abs}}})$ is the fraction of transmitted photons absorbed within active thickness $W_{\text{abs}}$.

### 15.1.3 Photoconductive and photovoltaic modes

Depending on external circuit biasing, a photodiode operates in one of two primary modes:

1. **Photoconductive Mode (Third Quadrant — Reverse Bias,** $V_A = -V_R < 0$**):** Applying a moderate-to-large reverse bias widens the depletion region $W$ (increasing absorption volume and reducing junction capacitance $C_j = \varepsilon_s A / W$) and speeds up carrier drift transit. Total reverse current is $I = -(I_0 + I_L) \approx -I_L$, which is **strictly linear with incident optical power** $P_{\text{opt}}$ over $6\text{–}8$ orders of magnitude—the standard mode for high-speed optical fiber receivers and precision photometry.

2. **Photovoltaic Mode (Fourth Quadrant — Zero Bias,** $V_A = 0$ **or Load Resistor** $R_L$**):** With no external bias supply ($V_A = 0$), dark diffusion current vanishes ($I_0(e^0 - 1) = 0$), eliminating dark shot noise and yielding maximum sensitivity for ultra-low-light instrumentation and solar energy conversion (where the illuminated junction delivers electrical power $P_{\text{out}} = |I| V_A > 0$ to an external load).

> *Figure 15.1: Illuminated* $p\text{-}n$ *junction characteristics showing (a) carrier generation and sweep-out across the depletion region and diffusion lengths* $L_n, L_p$*, and (b) dark versus illuminated* $I\text{-}V$ *curves highlighting the third-quadrant photoconductive mode and fourth-quadrant photovoltaic solar-cell quadrant.*

### 15.1.4 Responsivity and spectral response

**Responsivity** $\mathcal{R}$ ($\text{A/W}$) measures the photocurrent generated per watt of incident optical power:

$$
\mathcal{R} = \frac{I_L}{P_{\text{opt}}} = \frac{\eta_{\text{ext}} \, q}{h\nu} = \frac{\eta_{\text{ext}} \, q \lambda}{h c} \approx \frac{\eta_{\text{ext}} \, \lambda(\mu\text{m})}{1.24} \quad (\text{A/W})
$$

* **Spectral Response Cutoff:**
  * **Long-wavelength cutoff (**$\lambda_c$**):** Photons with $\lambda > \lambda_c = \frac{hc}{E_g} = \frac{1.24\ \mu\text{m}}{E_g(\text{eV})}$ lack sufficient energy to excite carriers across $E_g$ ($\lambda_c \approx 1.1\ \mu\text{m}$ for $\text{Si}$, $1.65\ \mu\text{m}$ for $\text{In}_{0.53}\text{Ga}_{0.47}\text{As}$, $1.85\ \mu\text{m}$ for $\text{Ge}$).
  * **Short-wavelength roll-off:** Very short-wavelength UV/blue photons have a huge absorption coefficient ($\alpha > 10^5\text{ cm}^{-1}$) and are absorbed within nanometers of the top surface, where high surface recombination reduces $\eta_{\text{ext}}$.

### 15.1.5 PIN photodiode

In a standard $p\text{-}n$ photodiode, carriers generated outside the narrow depletion layer must reach it by slow diffusion, limiting bandwidth, while a narrow $W$ misses deeply penetrating near-infrared photons. A **PIN photodiode** inserts a wide, lightly doped **intrinsic (**$i$**) absorption region** ($W_i \approx 10\text{–}50\ \mu\text{m}$) between thin $p^+$ and $n^+$ contact layers:

* Under reverse bias, the entire $i$-region depletes, maximizing quantum efficiency ($> 80\text{–}90\%$), slashing junction capacitance $C_j = \varepsilon_s A / W_i$, and ensuring virtually all carriers are generated inside the high-field drift zone for fast response ($> 10\text{–}50\text{ GHz}$).

### 15.1.6 Avalanche photodiode

An **Avalanche Photodiode (APD)** operates at a high reverse bias just below avalanche breakdown ($V_R \lesssim V_{\text{BR}}$) so photogenerated primary carriers undergo **impact ionization**, providing internal **current multiplication gain** $M \approx 10\text{–}200$:

$$
I_{\text{APD}} = M \, I_L = M \, \mathcal{R}_0 \, P_{\text{opt}}
$$

APDs boost receiver sensitivity in long-haul fiber optics and LiDAR by amplifying weak optical signals above the thermal noise floor of the following transimpedance amplifier, though random fluctuations in the impact-ionization cascade introduce **excess avalanche noise** characterized by the excess noise factor $F(M) \approx M^x$ ($x \approx 0.2\text{–}0.5$ in $\text{Si}$, $0.7\text{–}1.0$ in $\text{InGaAs}$).

### 15.1.7 Schottky and heterojunction photodiodes

* **Schottky Photodiode:** Uses a semi-transparent thin metal film ($\sim 10\text{ nm}$ $\text{Au}$ or $\text{PtSi}$) on a semiconductor, eliminating the dead top $p^+$ diffusion layer to achieve superior **ultraviolet (UV)** and **short-wavelength infrared (SWIR)** response plus picosecond switching speed.

* **Heterojunction Photodiode (e.g.,** $\text{InP / In}_{0.53}\text{Ga}_{0.47}\text{As / InP}$**):** Uses a wide-gap $\text{InP}$ top window layer ($E_g = 1.34\text{ eV}$, transparent to $1.3\text{–}1.55\ \mu\text{m}$ telecom light) over a narrow-gap $\text{InGaAs}$ absorption layer ($E_g = 0.75\text{ eV}$), eliminating surface absorption and surface recombination completely.

### 15.1.8 Response time and bandwidth

The $-3\text{ dB}$ electrical bandwidth $f_{3\text{dB}}$ of a photodiode is limited by three time constants:

1. **Drift Transit Time (**$\tau_{\text{tr}} = W_i / v_{\text{sat}}$**):** Time required for carriers to cross the depletion layer of width $W_i$ (making $W_i$ thicker increases quantum efficiency $\eta_{\text{ext}}$ but increases $\tau_{\text{tr}}$—the fundamental **efficiency–bandwidth trade-off**).

2. **Circuit** $RC$ **Time Constant (**$\tau_{RC} = (R_L + R_s) C_j$**):** Charging time of junction capacitance $C_j = \varepsilon_s A / W_i$ through load resistance $R_L$.

3. **Slow Diffusion Tail (**$\tau_{\text{diff}}$**):** Carriers absorbed outside the depletion region diffusing slowly to the junction edges.

$$
f_{3\text{dB}} \approx \frac{0.35}{t_r} \approx \frac{1}{2\pi \sqrt{\tau_{\text{tr}}^2 + \tau_{RC}^2}}
$$

### 15.1.9 Noise: shot, thermal, dark current

1. **Quantum Shot Noise:** Discrete arrival of photons and random impact-ionization events produce white shot-noise current variance over electrical bandwidth $B$:
   

   $$
   \overline{i_{\text{shot}}^2} = 2 q (I_L + I_{\text{dark}}) M^2 F(M) B
   $$

2. **Dark Current (**$I_{\text{dark}}$**):** Reverse leakage current flowing in complete darkness (bulk SRH generation + surface leakage), doubling roughly every $8\text{–}10^\circ\text{C}$ in $\text{Si}$.

3. **Thermal (Johnson-Nyquist) Noise:** Generated by the load and series resistances at temperature $T$:
   

   $$
   \overline{i_{\text{th}}^2} = \frac{4 k_B T B}{R_{\text{eq}}}
   $$

### 15.1.10 Detectivity and noise-equivalent power

* **Noise-Equivalent Power (NEP):** The incident optical power (in $\text{W}$ or $\text{W/\sqrt{Hz}}$) required to produce a signal-to-noise ratio $\text{SNR} = 1$ in a $1\text{ Hz}$ bandwidth:
  

  $$
  \text{NEP} = \frac{i_{n,\text{rms}} / \sqrt{B}}{\mathcal{R}} \quad \left(\text{W}/\sqrt{\text{Hz}}\right)
  $$

* **Specific Detectivity (**$D^*$**):** Normalizes sensitivity to detector active area $A$ and bandwidth $B$ so detectors of different sizes can be compared directly:
  

  $$
  D^* = \frac{\sqrt{A \, B}}{\text{NEP}} \quad \left(\text{cm}\cdot\sqrt{\text{Hz}}/\text{W, or Jones}\right)
  $$

> *Figure 15.2: High-speed PIN photodiode cross-section, internal electric-field profile across the wide intrinsic absorption layer* $W_i$*, and spectral responsivity* $\mathcal{R}(\lambda)$ *curves for* $\text{Si}$*,* $\text{Ge}$*, and* $\text{InGaAs}$*.*

---


![Figure 15.1](./assets/Figure-15.1.png)
> *Figure 15.1: p-i-n and avalanche photodiode (APD) cross-sections, energy-band diagrams under reverse bias, and illuminated $I$-$V$ fourth-quadrant response.*

## 15.2 Solar Cells

A **solar cell (photovoltaic cell)** is a large-area $p\text{-}n$ or heterojunction diode operated without external bias in the **fourth quadrant** to convert broadband solar radiation directly into DC electrical power.

### 15.2.1 Photovoltaic principle

1. Sunlight incident on the front surface penetrates into the semiconductor, generating electron-hole pairs wherever $h\nu \ge E_g$.

2. The built-in electric field of the $p\text{-}n$ junction separates photogenerated electrons to the $n$-side and holes to the $p$-side.

3. In open circuit, this charge accumulation lowers the built-in barrier and creates a forward-bias **photovoltage** $V_{\text{oc}}$ across the terminals; connecting an external load $R_L$ drives useful DC current $I$ at positive terminal voltage $V$ ($P = I V > 0$).

### 15.2.2 Solar cell I-V characteristics

By standard photovoltaic convention, the fourth-quadrant illuminated diode curve is flipped upward into the first quadrant by defining load current $I = I_L - I_0\left[\exp\left(\frac{q V}{\eta k_B T}\right) - 1\right]$:

$$
I(V) = I_L - I_0 \left[\exp\left(\frac{q V}{\eta k_B T}\right) - 1\right]
$$

### 15.2.3 Short-circuit current and open-circuit voltage

1. **Short-Circuit Current (**$I_{\text{sc}}$**):** Setting terminal voltage $V = 0$ yields the maximum current delivered by the cell:
   

   $$
   I_{\text{sc}} = I(V = 0) = I_L \propto P_{\text{in}} \quad (\text{scales linearly with solar irradiance})
   $$

2. **Open-Circuit Voltage (**$V_{\text{oc}}$**):** Setting net terminal current $I = 0$ so forward dark diffusion current exactly balances photocurrent $I_L$:
   

   $$
   0 = I_L - I_0 \left[\exp\left(\frac{q V_{\text{oc}}}{\eta k_B T}\right) - 1\right] \qquad \Longrightarrow \qquad V_{\text{oc}} = \frac{\eta k_B T}{q}\ln\left(\frac{I_L}{I_0} + 1\right) \approx \frac{\eta k_B T}{q}\ln\left(\frac{I_{\text{sc}}}{I_0}\right)
   $$

   
   Because $I_0 \propto \exp(-E_g / k_B T)$, $V_{\text{oc}}$ increases with band gap $E_g$ (typically $\sim 0.6\text{–}0.72\text{ V}$ in crystalline $\text{Si}$, $\sim 1.0\text{–}1.1\text{ V}$ in $\text{GaAs}$) and **decreases with rising temperature** ($\approx -2\text{ mV/K}$ in $\text{Si}$).

### 15.2.4 Fill factor and conversion efficiency

* **Fill Factor (FF):** Measures the "squareness" of the illuminated $I\text{-}V$ curve—defined as the ratio of the maximum deliverable electrical power $P_{\max} = I_m V_m$ to the ideal rectangle product $I_{\text{sc}} V_{\text{oc}}$ (typically $\text{FF} \approx 0.75\text{–}0.85$ in high-efficiency cells):
  

  $$
  \text{FF} = \frac{P_{\max}}{I_{\text{sc}} V_{\text{oc}}} = \frac{I_m V_m}{I_{\text{sc}} V_{\text{oc}}}
  $$

* **Power Conversion Efficiency (**$\eta_{\text{conv}}$**):** Ratio of maximum electrical output power $P_{\max}$ to total incident solar optical power $P_{\text{in}} = G_{\text{irr}} A_{\text{cell}}$ (typically tested under standard AM1.5G solar spectrum at $1000\text{ W/m}^2 = 100\text{ mW/cm}^2$, $25^\circ\text{C}$):
  

  $$
  \eta_{\text{conv}} = \frac{P_{\max}}{P_{\text{in}}} = \frac{I_m V_m}{P_{\text{in}}} = \frac{\text{FF} \cdot I_{\text{sc}} \, V_{\text{oc}}}{P_{\text{in}}}
  $$

### 15.2.5 Maximum power point

At both $(0, I_{\text{sc}})$ and $(V_{\text{oc}}, 0)$, output power $P = I V$ is zero. Output power peaks at a unique **Maximum Power Point (MPP)** $(V_m, I_m)$ satisfying $\left.\frac{d(IV)}{dV}\right|_{V_m} = 0$, tracked continuously in solar inverters using Maximum Power Point Tracking (MPPT) algorithms.

### 15.2.6 Spectral response and band-gap choice

Choosing the semiconductor band gap $E_g$ involves a fundamental solar-spectrum trade-off:

* **Small** $E_g$**:** Absorbs a large fraction of solar photons (high $I_{\text{sc}}$), but produces a low $V_{\text{oc}}$ and wastes all photon energy above $E_g$ ($h\nu - E_g$) as lattice heat (**thermalization loss**).

* **Large** $E_g$**:** Produces a high $V_{\text{oc}}$, but photons with $h\nu < E_g$ pass unabsorbed through the cell (**transmission loss**, low $I_{\text{sc}}$).

### 15.2.7 Series and shunt resistance

Including parasitic **series resistance** $R_s$ (bulk emitter/base sheet resistance, contact resistance, and front metal grid fingers) and **shunt resistance** $R_{\text{sh}}$ (junction leakage paths and edge defects) modifies the practical solar-cell $I\text{-}V$ equation to:

$$
I = I_L - I_0 \left[\exp\left(\frac{q(V + I R_s)}{\eta k_B T}\right) - 1\right] - \frac{V + I R_s}{R_{\text{sh}}}
$$

High $R_s$ flattens the vertical drop near $V_{\text{oc}}$, while low $R_{\text{sh}}$ slopes the horizontal plateau near $I_{\text{sc}}$—both severely degrading **Fill Factor** and efficiency.

### 15.2.8 Shockley-Queisser limit

In 1961, William Shockley and Hans Queisser calculated the fundamental thermodynamic upper bound on single-junction solar cell efficiency under unconcentrated sunlight (accounting solely for thermalization, sub-gap transmission, and unavoidable radiative recombination): the **Shockley-Queisser limit** peaks at **$\approx 33.7\%$** for an optimal band gap of **$E_g \approx 1.34\text{ eV}$** (closely matched by $\text{GaAs}$ at $1.42\text{ eV}$ and crystalline $\text{Si}$ at $1.12\text{ eV}$, where the limit is $\approx 32.3\%$).

> *Figure 15.3: (a) Solar cell illuminated* $I\text{-}V$ *and power* $P\text{-}V$ *curves showing* $I_{\text{sc}}$*,* $V_{\text{oc}}$*, Maximum Power Point* $(V_m, I_m)$*, and effects of* $R_s$ *and* $R_{\text{sh}}$*, and (b) Shockley-Queisser theoretical efficiency limit versus band gap* $E_g$*.*

### 15.2.9 Silicon, thin-film, and multi-junction cells

1. **Crystalline Silicon (**$\text{c-Si}$**):** Dominates $> 90\%$ of commercial photovoltaics (PERC, TOPCon, and silicon heterojunction SHJ cells reaching $24\text{–}27\%$ commercial module/cell efficiency).

2. **Thin-Film Solar Cells:** Direct-gap absorbers such as $\text{CdTe}$, $\text{Cu(In,Ga)Se}_2$ (**CIGS**), amorphous $\text{Si:H}$, and **metal-halide perovskites** absorb sunlight within $1\text{–}2\ \mu\text{m}$ on low-cost flexible or glass substrates.

3. **Multi-Junction (Tandem) Solar Cells:** Stack multiple subcells of decreasing band gap from top to bottom connected via low-resistance **tunnel junctions** (e.g., $\text{GaInP}$ [$1.9\text{ eV}$] / $\text{GaAs}$ [$1.42\text{ eV}$] / $\text{Ge}$ [$0.67\text{ eV}$], or Perovskite-on-Silicon tandems). High-energy blue photons are absorbed at high voltage in the top wide-gap cell while lower-energy red/IR photons pass through to the narrower-gap bottom cells, **surpassing the single-junction Shockley-Queisser limit** ($> 39\%$ unconcentrated, $> 47\%$ under optical concentration).

### 15.2.10 Anti-reflection coatings and light trapping

Because bare polished silicon reflects $> 30\%$ of incident sunlight due to its high refractive index ($n_{\text{Si}} \approx 3.5$), solar cells employ:

* **Quarter-Wave Anti-Reflection Coatings (ARC):** A dielectric film (e.g., $\text{SiN}_x$ or $\text{TiO}_2$) of refractive index $n_{\text{ARC}} = \sqrt{n_{\text{air}} n_{\text{Si}}} \approx 1.87$ and thickness $d = \lambda_0 / (4 n_{\text{ARC}}) \approx 75\text{–}80\text{ nm}$ produces destructive interference of reflected waves near the solar spectrum peak ($\lambda_0 \approx 600\text{ nm}$), reducing reflection below $2\%$.

* **Surface Texturing & Back Reflectors:** Anisotropic $\text{KOH}$ etching of $\text{Si}(100)$ creates microscopic $\{111\}$ pyramids that couple light obliquely into the wafer, while a dielectric/metal rear reflector bounces weakly absorbed near-IR photons back for multiple passes (**light trapping**).

---


![Figure 15.2](./assets/Figure-15.2.png)
> *Figure 15.2: Solar cell illuminated $I$-$V$ curve illustrating short-circuit current $I_{SC}$, open-circuit voltage $V_{OC}$, maximum power point ($V_m, I_m$), and fill factor.*

## 15.3 Light-Emitting Diodes

A **Light-Emitting Diode (LED)** is a forward-biased direct-band-gap $p\text{-}n$ or double-heterostructure diode that converts electrical input power directly into incoherent narrow-spectrum optical radiation via **injection electroluminescence**.

### 15.3.1 Electroluminescence in PN junctions

Under forward bias $V_F$, majority electrons from the $n$-region and majority holes from the $p$-region are injected across the lowered potential barrier into the active region, creating a high non-equilibrium product $np \gg n_i^2$. In a direct-band-gap semiconductor, conduction electrons recombine radiatively with valence holes across $E_g$, emitting photons of peak energy:

$$
h\nu_{\text{peak}} \approx E_g + \frac{1}{2}k_B T \qquad \Longrightarrow \qquad \lambda_{\text{peak}}(\mu\text{m}) \approx \frac{1.24}{E_g(\text{eV})}
$$

with a spontaneous emission spectral linewidth (FWHM) of $\Delta(h\nu) \approx 1.8\text{–}2.5\, k_B T$ ($\sim 20\text{–}40\text{ nm}$ in the visible).

### 15.3.2 Radiative recombination efficiency

As derived in Section 5.2.4, the **internal quantum efficiency (IQE)** $\eta_{\text{int}}$ is governed by competition between fast radiative recombination ($\tau_r$) and non-radiative SRH/Auger recombination ($\tau_{nr}$):

$$
\eta_{\text{int}} = \frac{1/\tau_r}{1/\tau_r + 1/\tau_{nr}} = \frac{\tau_{nr}}{\tau_r + \tau_{nr}}
$$

### 15.3.3 LED materials: GaAs, GaP, GaN, AlGaInP

* **Infrared LEDs (**$850\text{–}1550\text{ nm}$**):** $\text{GaAs}$ ($1.42\text{ eV} \to 870\text{ nm}$), $\text{AlGaAs}$, and $\text{InGaAsP/InP}$ ($1300\text{–}1550\text{ nm}$ for fiber-optic links).

* **Red, Orange, Amber, Yellow LEDs (**$590\text{–}650\text{ nm}$**):** Quaternary **$\text{AlGaInP}$** lattice-matched to $\text{GaAs}$ ($E_g = 1.9\text{–}2.1\text{ eV}$). *(Historically, indirect-gap* $\text{GaP}$ *doped with isoelectronic nitrogen or* $\text{Zn-O}$ *traps was used for low-efficiency green/red indicator LEDs.)*

* **Blue, Green, and Ultraviolet LEDs (**$365\text{–}530\text{ nm}$**):** Wurtzite **$\text{In}_x\text{Ga}_{1-x}\text{N} / \text{GaN}$** (pioneered by Akasaki, Amano, and Nakamura), spanning from UV ($\text{GaN}$, $3.4\text{ eV} \to 365\text{ nm}$) through royal blue ($450\text{ nm}$) to emerald green ($525\text{ nm}$).

### 15.3.4 Emission spectrum and color

Emission wavelength is engineered by adjusting alloy composition $x$ (such as Indium fraction in $\text{In}_x\text{Ga}_{1-x}\text{N}$ or Aluminum fraction in $(\text{Al}_x\text{Ga}_{1-x})_{0.5}\text{In}_{0.5}\text{P}$) and quantum-well thickness.

### 15.3.5 Internal, extrinsic, and power efficiency

1. **External Quantum Efficiency (EQE,** $\eta_{\text{EQE}}$**):** Ratio of photons emitted out of the packaged LED into free space per second to electrons injected per second:
   

   $$
   \eta_{\text{EQE}} = \eta_{\text{inj}} \cdot \eta_{\text{int}} \cdot \eta_{\text{extr}}
   $$

   
   where $\eta_{\text{inj}}$ is carrier injection efficiency into the active region and $\eta_{\text{extr}}$ is the **light extraction efficiency**.

2. **Wall-Plug (Power) Efficiency (**$\eta_{\text{WP}}$**):** Ratio of emitted optical output power $P_{\text{opt}}$ to electrical input power $I_F V_F$:
   

   $$
   \eta_{\text{WP}} = \frac{P_{\text{opt}}}{I_F V_F} = \eta_{\text{EQE}} \frac{h\nu}{q V_F}
   $$

### 15.3.6 Heterostructure and quantum-well LEDs

Modern high-brightness LEDs use a **Double-Heterostructure (DH)** or **Multi-Quantum-Well (MQW)** active region—sandwiching thin $\text{InGaN}$ or $\text{AlGaInP}$ quantum wells ($2\text{–}5\text{ nm}$) between wider-band-gap cladding/barrier layers:

* **Carrier Confinement:** The band offsets $\Delta E_c$ and $\Delta E_v$ trap both injected electrons and holes inside the narrow quantum wells, boosting local carrier density and radiative recombination rate ($R_{\text{rad}} = B n p$) while preventing carriers from diffusing away to surfaces.

* **Zero Self-Absorption:** Because the surrounding cladding layers have a wider band gap ($E_{g,\text{clad}} > h\nu$), emitted photons pass through the cladding and top contact layers **without being reabsorbed**.

### 15.3.7 White LEDs

Solid-state white lighting is achieved via two primary architectures:

1. **Phosphor-Converted White LED (Dominant Commercial Approach):** A high-efficiency blue $\text{InGaN}$ LED ($\lambda \approx 450\text{ nm}$) is coated with a down-converting **cerium-doped yttrium aluminum garnet ($\text{YAG:Ce}^{3+}$)** yellow phosphor (often blended with red nitride phosphors for warm color rendering); the combination of transmitted blue light and broad yellow-red phosphor luminescence produces bright white light with luminous efficacy exceeding $150\text{–}200\text{ lm/W}$.

2. **RGB Multi-Chip Mixing:** Combines discrete red ($\text{AlGaInP}$), green ($\text{InGaN}$), and blue ($\text{InGaN}$) LEDs for tunable color temperature and wide color-gamut displays.

### 15.3.8 Organic LEDs

**Organic Light-Emitting Diodes (OLEDs)** replace crystalline inorganic semiconductors with thin amorphous films of conjugated organic small molecules or polymers deposited on glass or flexible plastic substrates. Injected electrons (into the LUMO) and holes (into the HOMO) form tightly bound **Frenkel excitons** (singlet and triplet states; phosphorescent/TADF emitters harvest both to approach $100\%$ IQE), enabling self-emissive, ultra-thin, high-contrast flexible displays.

### 15.3.9 Light extraction

Because semiconductors have a very high refractive index ($n_s \approx 2.4\text{ for GaN},\ 3.5\text{ for GaAs}$) compared to air ($n_0 = 1.0$), Snell's law restricts escaping light to a narrow **critical escape cone** of half-angle $\theta_c = \arcsin(n_0 / n_s) \approx 16^\circ\text{–}24^\circ$; all light striking the planar semiconductor-air interface at angles $\theta > \theta_c$ undergoes **total internal reflection (TIR)** and is trapped inside the chip (limiting planar extraction efficiency to $\eta_{\text{extr}} \approx \frac{1}{4 n_s^2} \approx 2\text{–}4\%$). Modern LEDs boost $\eta_{\text{extr}}$ above $80\%$ using **hemispherical epoxy/silicone encapsulation domes** ($n_{\text{enc}} \approx 1.5$), **patterned sapphire substrates (PSS)**, **surface roughening**, **truncated-inverted-pyramid chip shaping**, and **thin-film flip-chip (TFFC)** mirrors.

> *Figure 15.4: (a) Double-heterostructure / Multi-Quantum-Well (MQW) LED energy-band diagram showing simultaneous carrier confinement and transparent cladding layers, and (b) total internal reflection escape cone (*$\theta_c = \arcsin(n_{\text{enc}}/n_s)$*) versus hemispherical dome encapsulation for light extraction.*

---


![Figure 15.3](./assets/Figure-15.3.png)
> *Figure 15.3: Double-heterostructure LED energy-band diagram showing carrier confinement and spontaneous photon emission $h\nu \approx E_g$.*

## 15.4 Semiconductor Lasers

A **LASER** (**L**ight **A**mplification by **S**timulated **E**mission of **R**adiation) diode is a forward-biased direct-gap $p\text{-}n$ heterostructure incorporating an **optical resonant cavity** that emits intense, coherent, monochromatic, highly directional optical beams.

### 15.4.1 Spontaneous and stimulated emission

Three fundamental radiative interaction processes occur between photons of energy $h\nu = E_2 - E_1$ and electrons in two energy levels $E_1$ (valence) and $E_2$ (conduction):

1. **Stimulated Absorption:** An incident photon $h\nu$ is absorbed, promoting an electron from $E_1$ to $E_2$ at rate $R_{12} = B_{12} f_1 (1 - f_2) \rho(\nu)$.

2. **Spontaneous Emission:** An excited electron at $E_2$ drops randomly to an empty state at $E_1$ without external stimulation, emitting a photon with random phase, direction, and polarization (the mechanism of LEDs) at rate $R_{21,\text{sp}} = A_{21} f_2 (1 - f_1)$.

3. **Stimulated Emission:** An incident photon $h\nu$ triggers an excited electron at $E_2$ to drop to $E_1$, emitting a **second clone photon** having the **exact same frequency, phase, propagation direction, and polarization** as the stimulating photon at rate $R_{21,\text{st}} = B_{21} f_2 (1 - f_1) \rho(\nu)$.

### 15.4.2 Einstein coefficients

In thermal equilibrium ($\rho(\nu)$ given by Planck's blackbody law and $f_1, f_2$ by Fermi-Dirac statistics), detailed balance $R_{12} = R_{21,\text{sp}} + R_{21,\text{st}}$ establishes the **Einstein relations** linking the transition coefficients $A_{21}$, $B_{12}$, and $B_{21}$:

$$
B_{12} = B_{21}, \qquad \frac{A_{21}}{B_{21}} = \frac{8\pi n_r^3 h \nu^3}{c^3}
$$

Because $B_{12} = B_{21}$, net **optical amplification (stimulated emission exceeding absorption)** occurs **if and only if** the stimulated emission rate exceeds the absorption rate:

$$
R_{21,\text{st}} > R_{12} \qquad \Longleftrightarrow \qquad f_2(1 - f_1) > f_1(1 - f_2) \qquad \Longleftrightarrow \qquad f_2 > f_1
$$

### 15.4.3 Population inversion in semiconductors

Substituting the non-equilibrium quasi-Fermi-Dirac functions $f_2 = [1 + e^{(E_2 - E_{Fn})/k_B T}]^{-1}$ and $f_1 = [1 + e^{(E_1 - E_{Fp})/k_B T}]^{-1}$ into the net gain condition $f_2 > f_1$ yields the **Bernard-Duraffourg population inversion condition** for semiconductors:

$$
E_{Fn} - E_{Fp} > E_2 - E_1 = h\nu \ge E_g
$$

> \[!important\] Key Fact
> Achieving **population inversion** in a semiconductor requires **degenerate carrier injection** ($n, p \gtrsim 10^{18}\text{ cm}^{-3}$) such that the quasi-Fermi level separation $E_{Fn} - E_{Fp}$ **exceeds the band-gap energy** $E_g$ (meaning $E_{Fn}$ penetrates into the conduction band and $E_{Fp}$ penetrates into the valence band inside the active layer).

### 15.4.4 Optical gain and threshold condition

When inverted, the active medium exhibits a positive **optical gain coefficient** $g(\nu)$ ($\text{cm}^{-1}$), amplifying optical intensity exponentially as $I(z) = I_0 e^{(\Gamma g - \alpha_i) z}$, where $\Gamma$ ($0 < \Gamma \le 1$) is the **optical confinement factor** (fraction of the optical mode overlapping the active layer) and $\alpha_i$ ($\text{cm}^{-1}$) represents internal free-carrier and scattering losses.

For self-sustained **lasing oscillation** inside a Fabry-Pérot cavity of length $L$ with end-facet power reflectivities $R_1$ and $R_2$, the round-trip optical gain must exactly balance total round-trip internal and mirror extraction losses:

$$
R_1 R_2 \exp\big[2(\Gamma g_{\text{th}} - \alpha_i)L\big] = 1 \qquad \Longrightarrow \qquad \Gamma g_{\text{th}} = \alpha_i + \frac{1}{2L}\ln\left(\frac{1}{R_1 R_2}\right) = \alpha_i + \alpha_m
$$

where $g_{\text{th}}$ is the **threshold optical gain** and $\alpha_m = \frac{1}{2L}\ln\left(\frac{1}{R_1 R_2}\right)$ is the **mirror loss**.

### 15.4.5 Optical cavity and modes

In an edge-emitting laser diode, cleaving the crystal along parallel crystallographic planes ($\{110\}$ in $\text{GaAs}/\text{InP}$) creates natural flat mirrors ($R = \left(\frac{n_s - 1}{n_s + 1}\right)^2 \approx 0.32$ for $n_s \approx 3.5$) forming a **Fabry-Pérot resonant cavity**. Standing-wave constructive interference restricts longitudinal lasing wavelengths $\lambda_m$ to integer multiples of half-wavelengths inside the cavity:

$$
m \left(\frac{\lambda_m}{2 n_r}\right) = L \qquad \Longrightarrow \qquad \Delta\lambda = \frac{\lambda^2}{2 n_g L}
$$

where $n_g$ is the group refractive index and $\Delta\lambda$ is the longitudinal mode spacing.

### 15.4.6 Homojunction and double-heterostructure lasers

* **Homojunction Laser:** Consists of a single degenerate $p^+\text{-}n^+$ junction. Because injected carriers diffuse freely over microns and the optical wave spreads unchecked into the lossy $p^+$ and $n^+$ regions ($\Gamma \ll 1$), homojunction lasers suffer enormous threshold current densities ($J_{\text{th}} \sim 50\text{–}100\text{ kA/cm}^2$) and operate only under pulsed cryogenic ($77\text{ K}$) conditions.

* **Double-Heterostructure (DH) Laser:** Sandwiches a thin narrow-gap active layer ($d \approx 0.1\text{–}0.2\ \mu\text{m}$, e.g., $\text{GaAs}$) between two wider-band-gap cladding layers ($\text{Al}_x\text{Ga}_{1-x}\text{As}$), providing **simultaneous confinement of both carriers and light**:

  1. **Carrier Confinement:** Potential barriers $\Delta E_c$ and $\Delta E_v$ trap injected electrons and holes inside the thin active thickness $d$, achieving population inversion at vastly lower current.

  2. **Optical Waveguide Confinement:** Because narrower-band-gap semiconductors have a **higher refractive index** ($n_{\text{GaAs}} \approx 3.59 > n_{\text{AlGaAs}} \approx 3.38$), the DH forms a dielectric slab waveguide that confines the laser light tightly to the active gain region ($\Gamma \to 1$), slashing room-temperature CW threshold current density $J_{\text{th}}$ by nearly $100\times$ (down to $\sim 0.5\text{–}1\text{ kA/cm}^2$).

### 15.4.7 Quantum-well lasers

Shrinking the active layer thickness down to $d \approx 5\text{–}10\text{ nm}$ creates a **Single- or Multi-Quantum-Well (SQW / MQW) laser** (typically embedded inside a Separate-Confinement Heterostructure, SCH, waveguide). The step-like 2D density of states concentrates carriers right at the subband edges, reducing threshold current density below $100\text{ A/cm}^2$, narrowing spectral linewidth, and boosting modulation speed.

### 15.4.8 DFB lasers and VCSELs

1. **Distributed Feedback (DFB) Laser:** Replaces cleaved end mirrors with a periodic corrugated **Bragg diffraction grating** etched along the waveguide length. The grating reflects only a single narrow Bragg wavelength ($\lambda_B = 2 n_{\text{eff}} \Lambda$), enforcing **single-longitudinal-mode operation** essential for long-distance high-speed fiber-optic communications without chromatic dispersion.

2. **Vertical-Cavity Surface-Emitting Laser (VCSEL):** Orients the optical cavity **vertically** perpendicular to the wafer surface, sandwiching a few quantum wells between top and bottom **Distributed Bragg Reflectors (DBRs)**—stacks of $20\text{–}40$ alternating quarter-wave high/low-index layers achieving reflectivity $R > 99.5\%$. VCSELs emit a circular, low-divergence beam directly from the top surface, consume sub-milliamp threshold currents, can be tested on-wafer, and power 3D facial-recognition sensors and short-reach data-center optical interconnects.

> *Figure 15.5: Semiconductor laser structures and characteristics: (a) Double-Heterostructure (DH) laser showing band-edge carrier confinement and refractive-index optical waveguiding, (b) Vertical-Cavity Surface-Emitting Laser (VCSEL) with DBR mirrors, and (c) laser Light-Current (*$L\text{-}I$*) curve showing spontaneous LED emission below threshold current* $I_{\text{th}}$ *and coherent lasing above* $I_{\text{th}}$*.*

### 15.4.9 Laser characteristics: L-I curve and efficiency

Plotting optical output power $P_{\text{opt}}$ versus forward drive current $I$ (**$L\text{-}I$ characteristic**) exhibits a sharp knee at the **threshold current** $I_{\text{th}}$:

* Below $I_{\text{th}}$: Weak, broad-spectrum incoherent spontaneous emission (LED regime).

* Above $I_{\text{th}}$: Gain clamps at $g_{\text{th}}$, and every additional injected electron-hole pair above $I_{\text{th}}$ contributes to stimulated laser output with a steep linear **external differential quantum efficiency** $\eta_d$:
  

  $$
  P_{\text{opt}}(I) = \eta_d \frac{h\nu}{q}(I - I_{\text{th}}), \qquad \eta_d = \eta_i \frac{\alpha_m}{\alpha_i + \alpha_m}
  $$

### 15.4.10 Materials and wavelengths

* **Blu-ray / Optical Storage & Sensing ($405\text{ nm}$):** $\text{InGaN/GaN}$ quantum-well lasers.

* **Visible Red Pointers & DVDs ($635\text{–}660\text{ nm}$):** $\text{AlGaInP/GaAs}$ lasers.

* **Data-Center VCSELs & Pumping ($850\text{–}980\text{ nm}$):** $\text{GaAs/AlGaAs}$ and $\text{InGaAs/GaAs}$ lasers.

* **Telecom Fiber-Optic Communications ($1310\text{ nm}$ & $1550\text{ nm}$):** $\text{InGaAsP/InP}$ and $\text{AlGaInAs/InP}$ DFB lasers.

---


![Figure 15.4](./assets/Figure-15.4.png)
> *Figure 15.4: Semiconductor laser diode Fabry-Perot optical cavity and $L$-$I$ (light output vs. drive current) curve highlighting threshold current $I_{th}$.*

## 15.5 Other Optoelectronic Devices

### 15.5.1 Phototransistor

A **phototransistor** is a bipolar junction transistor (usually $n\text{-}p\text{-}n$) with a large-area collector-base junction exposed to light and the base terminal typically left open ($I_B = 0$). Primary photocurrent $I_L$ generated across the reverse-biased CB junction flows directly into the base, forward-biasing the EB junction and undergoing **internal transistor amplification** by $\beta_F + 1$:

$$
I_C = (\beta_F + 1) I_L
$$

While providing $50\text{–}500\times$ higher current responsivity than a simple photodiode, a phototransistor has much slower switching bandwidth due to the large Miller capacitance $C_{bc}(\beta_F + 1)$ and base charge storage.

### 15.5.2 Optocoupler

An **optocoupler (opto-isolator)** integrates an infrared LED (emitter) and a silicon photodiode, phototransistor, or photo-triac (detector) inside a single light-tight package separated by an optically transparent dielectric barrier. It transfers analog or digital signals across high galvanic isolation barriers ($1\text{–}10\text{ kV}$), blocking ground loops and high-voltage transients.

### 15.5.3 Photoconductive detectors (LDR)

A **Light-Dependent Resistor (LDR / photoresistor)** is a bulk semiconductor film (commonly $\text{CdS}$ or $\text{CdSe}$ for visible light, $\text{PbS}$ or $\text{HgCdTe}$ for infrared) between two ohmic contacts without a $p\text{-}n$ junction. Illumination increases carrier concentration $\Delta n = \Delta p = G_L \tau$, lowering bulk resistance $R = \frac{L}{q(\mu_n n + \mu_p p) W d}$ with high photoconductive gain ($\tau / t_{\text{tr}} \gg 1$), but slow response times ($10\text{–}100\text{ ms}$) and non-linear response.

### 15.5.4 Electro-optic and acousto-optic modulators (overview)

* **Electro-Optic Modulator (EOM):** Modulates the phase, amplitude, or polarization of a continuous-wave laser beam at $> 40\text{–}100\text{ GHz}$ by applying an RF electric field to alter the refractive index via the **linear Pockels effect** (in non-centrosymmetric crystals like $\text{LiNbO}_3$ or $\text{InP}$ Mach-Zehnder interferometers) or via **free-carrier plasma dispersion** in silicon photonics.

* **Acousto-Optic Modulator (AOM):** Uses an RF piezoelectric transducer to launch ultrasonic acoustic waves into a crystal, creating a periodic refractive-index Bragg grating that diffracts and frequency-shifts an incident laser beam.

### 15.5.5 Image sensors (CCD and CMOS)

* **CCD Image Sensor:** Transfers analog photo-charge packets sequentially across a passive MOS shift register to a single off-array charge-to-voltage amplifier (ultra-low read noise and uniform pixel response, at the cost of higher power and slower frame readout).

* **CMOS Active Pixel Sensor (APS):** Integrates a pinned photodiode and $3\text{–}4$ readout/reset MOSFETs **inside every individual pixel**, reading rows and columns randomly over on-chip bit lines like a DRAM array with on-chip ADCs and signal processing—dominating smartphone cameras, machine vision, and high-speed imaging due to low power, high speed, and system-on-chip integration.

### 15.5.6 Liquid-crystal displays (overview)

A **Liquid-Crystal Display (LCD)** is a non-emissive light-valve display in which an active matrix of thin-film transistors (TFTs) applies pixel voltages across a thin layer of twisted nematic liquid-crystal molecules sandwiched between crossed polarizers, electrically rotating light polarization to modulate transmission from a white LED backlight.

---


![Figure 15.5](./assets/Figure-15.5.png)
> *Figure 15.5: Phototransistor equivalent circuit (photodiode + BJT current gain $\beta$) and optocoupler galvanic isolation block diagram.*

[[INDEX|← Syllabus]] | [[14-Memory-and-Nonvolatile-Devices|← Previous]] | [[16-High-Frequency-and-High-Power-Devices|Next →]]