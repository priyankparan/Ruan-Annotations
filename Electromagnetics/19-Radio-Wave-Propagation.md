---
subject: "Electromagnetics and Antenna Theory"
topic: 19
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[18-Aperture-Microstrip-and-Special-Antennas|← Previous]] | [[20-Numerical-Methods-and-Special-Topics-in-Electromagnetics|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 19. Radio Wave Propagation

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Radio Wave Propagation))
    Propagation Fundamentals
      Electromagnetic Spectrum and Bands
      Modes of Radio Wave Propagation
      Free-Space Path Loss
    Ground and Space Wave Propagation
      Surface Wave Attenuation and Range
      Line-of-Sight Two-Ray Model
      Earths Curvature Radio Horizon and Ducting
      Multipath Fading and Fresnel Zones
    Sky Wave and Ionospheric Propagation
      Ionospheric Layers and Refractive Index
      Critical Frequency MUF and Skip Distance
      Virtual Height Absorption and Fading
    Satellite Mobile and Radar Propagation
      Earth-Space Links Rain and Atmospheric Absorption
      Mobile Path Loss Shadowing and Fading Models
      Radar Range Equation Cross-Section and Doppler
```

---

## 19.1 Propagation Fundamentals

Once an electromagnetic wave leaves a transmitting antenna, its amplitude, phase, polarization, and ray trajectory are shaped by the physical environment between transmitter and receiver—including the conductive surface of the Earth, terrain obstacles, the stratified troposphere, the ionized upper atmosphere (ionosphere), and precipitation. **Radio wave propagation** analyzes how these terrestrial and atmospheric media govern wireless link performance across the electromagnetic spectrum.

### 19.1.1 Electromagnetic spectrum and bands

The **International Telecommunication Union (ITU)** partitions the radio-frequency (RF) spectrum ($3\ \text{kHz}$ to $3000\ \text{GHz}$) into decade-wide frequency bands linked by $c_0 = f\lambda \approx 3 \times 10^8\ \text{m/s}$, supplemented in microwave and radar engineering by **IEEE letter band designations**:

| ITU Band Designation | Frequency Range | Free-Space Wavelength $\lambda_0$ | Dominant Propagation Mode | Typical Engineering Applications |
| :--- | :--- | :--- | :--- | :--- |
| **ELF / SLF / ULF** | $3\ \text{Hz}\text{--}3\ \text{kHz}$ | $10^5\text{--}100\ \text{km}$ | Guided Earth-ionosphere waveguide | Deep-sea submarine communication, geophysical surveys |
| **VLF** (Very Low Freq.) | $3\text{--}30\ \text{kHz}$ | $100\text{--}10\ \text{km}$ | Ground wave & Earth-ionosphere waveguide | Naval submarine links, global time/frequency standards |
| **LF** (Low Freq.) | $30\text{--}300\ \text{kHz}$ | $10\text{--}1\ \text{km}$ | Ground (surface) wave | Long-wave AM broadcast, LORAN navigation, RFID |
| **MF** (Medium Freq.) | $300\ \text{kHz}\text{--}3\ \text{MHz}$ | $1000\text{--}100\ \text{m}$ | Ground wave (day), Sky wave (night) | Standard AM radio broadcast ($535\text{--}1705\ \text{kHz}$), maritime |
| **HF** (High Freq.) | $3\text{--}30\ \text{MHz}$ | $100\text{--}10\ \text{m}$ | **Sky wave** (ionospheric refraction) | Shortwave international broadcast, over-the-horizon radar, amateur |
| **VHF** (Very High Freq.) | $30\text{--}300\ \text{MHz}$ | $10\text{--}1\ \text{m}$ | **Space wave** (Line-of-Sight) | FM radio ($88\text{--}108\ \text{MHz}$), VHF TV, air-traffic control |
| **UHF** (Ultra High Freq.) | $300\ \text{MHz}\text{--}3\ \text{GHz}$ | $1\ \text{m}\text{--}10\ \text{cm}$ | **Space wave** (LOS + urban multipath) | Cellular mobile (4G/5G sub-6), GPS ($1.575\ \text{GHz}$), Wi-Fi ($2.4\ \text{GHz}$) |
| **SHF** (Super High Freq.) | $3\text{--}30\ \text{GHz}$ | $10\text{--}1\ \text{cm}$ | Direct **Line-of-Sight** & satellite links | Microwave relays, radar (C, X, Ku, K bands), Wi-Fi $5/6\ \text{GHz}$, GEO/LEO satcom |
| **EHF** (Extremely High Freq.) | $30\text{--}300\ \text{GHz}$ | $10\text{--}1\ \text{mm}$ | Short-range **Line-of-Sight** (atmospheric loss) | 5G mmWave ($28/39\ \text{GHz}$), automotive radar ($77\ \text{GHz}$), radio astronomy |

*(Standard IEEE Microwave/Radar Bands: **L** $1\text{--}2\ \text{GHz}$, **S** $2\text{--}4\ \text{GHz}$, **C** $4\text{--}8\ \text{GHz}$, **X** $8\text{--}12\ \text{GHz}$, **Ku** $12\text{--}18\ \text{GHz}$, **K** $18\text{--}27\ \text{GHz}$, **Ka** $27\text{--}40\ \text{GHz}$, **V** $40\text{--}75\ \text{GHz}$, **W** $75\text{--}110\ \text{GHz}$.)*

### 19.1.2 Modes of radio wave propagation

Depending on operating frequency and antenna geometry, radio waves travel from transmitter to receiver via three primary physical mechanisms:

1. **Ground-Wave (Surface-Wave) Propagation ($f \lesssim 3\ \text{MHz}$):** Vertically polarized waves hug the conductive surface of the Earth and diffract smoothly around the Earth's curvature.
2. **Space-Wave (Tropospheric / Line-of-Sight) Propagation ($f > 30\ \text{MHz}$):** Waves travel directly through the lower atmosphere (troposphere) via a **direct ray**, a **ground-reflected ray**, and **tropospherically refracted/scattered** components.
3. **Sky-Wave (Ionospheric) Propagation ($3\ \text{MHz} \lesssim f \lesssim 30\ \text{MHz}$):** Waves launched obliquely upward enter the ionized upper atmosphere ($60\text{--}400\ \text{km}$ altitude) and refract back down to Earth at distances of hundreds to thousands of kilometers.

![Figure 19.1](./assets/Figure-19.1.png)
> *Figure 19.1: Overview of the three primary terrestrial radio wave propagation modes around the curved Earth: (a) Ground (surface) wave following Earth's curvature (VLF/LF/MF), (b) Line-of-Sight (LOS) space wave with direct and ground-reflected rays (VHF/UHF/microwave), and (c) Sky wave refracted by the ionosphere back to Earth (HF).*

### 19.1.3 Free-space path loss

In an idealized unbounded, lossless, obstacle-free vacuum, power radiated by an isotropic source spreads uniformly over a sphere of surface area $4\pi d^2$ at distance $d$, producing incident power density $S_{\text{iso}} = \frac{P_t}{4\pi d^2}$. A hypothetical isotropic receiving antenna ($G_r = 1$) possesses an effective capture aperture $A_{em,\text{iso}} = \frac{\lambda^2}{4\pi}$, extracting received power:

$$P_{r,\text{iso}} = S_{\text{iso}}\,A_{em,\text{iso}} = P_t\left(\frac{\lambda}{4\pi d}\right)^2$$

The **Free-Space Path Loss ($\text{FSPL}$ or $L_{\text{FS}}$)** is defined as the dimensionless ratio of transmitted power to received power between two isotropic antennas ($G_t = G_r = 1$):

$$L_{\text{FS}} \triangleq \frac{P_t}{P_{r,\text{iso}}} = \left(\frac{4\pi d}{\lambda}\right)^2 = \left(\frac{4\pi d f}{c_0}\right)^2$$

Expressing $L_{\text{FS}}$ in decibels:

$$L_{\text{FS,dB}} = 10\log_{10}\!\left(\frac{4\pi d f}{c_0}\right)^2 = 20\log_{10}(d) + 20\log_{10}(f) - 147.55\ \text{dB} \qquad (d\text{ in m},\ f\text{ in Hz})$$

For convenient engineering units with distance $d_{\text{km}}$ in **kilometers** and frequency $f_{\text{MHz}}$ in **megahertz**:

$$L_{\text{FS,dB}} = 32.44 + 20\log_{10}(d_{\text{km}}) + 20\log_{10}(f_{\text{MHz}})\ \text{dB}$$

*(Notice that **doubling distance** $d$ or **doubling frequency** $f$ increases free-space path loss by **$+6.02\ \text{dB}$** because the effective aperture $\lambda^2/(4\pi)$ of an isotropic receiver shrinks as $1/f^2$.)*

---

## 19.2 Ground Wave Propagation

### 19.2.1 Surface wave and space wave

When both transmitting and receiving antennas are located close to the surface of the Earth (within a few wavelengths of ground), the total field near the boundary separates into two distinct components (Norton's formulation):

1. **Space Wave:** The sum of the direct line-of-sight wave and the specularly reflected wave from the ground (which cancel almost completely at grazing angles near the surface because $\Gamma \to -1$).
2. **Norton Surface Wave:** A guided electromagnetic wave bound directly to the air-Earth interface that transfers energy continuously into the finitely conducting ground, allowing the wavefront to bend (**diffract**) around the spherical curvature of the Earth well beyond the geometric horizon.

### 19.2.2 Attenuation and ground conductivity

1. **Mandatory Vertical Polarization:**
   * A **horizontally polarized** surface wave has its electric field $\mathbf{E}$ tangential to the conducting Earth; because tangential $\mathbf{E}$ must nearly vanish at the conductor boundary ($E_t \approx 0$), horizontally polarized surface waves are **short-circuited and attenuated within a few wavelengths**.
   * A **vertically polarized** surface wave induces oscillating surface charges and vertical displacement currents along the Earth, sustaining propagation over hundreds of kilometers.
2. **Forward Wave Tilt:** Because Earth has finite conductivity $\sigma$ and relative permittivity $\varepsilon_r$ (complex relative permittivity $\varepsilon_{rc} = \varepsilon_r - j\frac{\sigma}{\omega\varepsilon_0}$), energy flows slightly downward into the soil to supply Joule heating losses. By Poynting's theorem, the electric field vector tilts forward in the direction of propagation by a small **tilt angle** $\tau \approx \arctan\!\left(\frac{1}{\sqrt{|\varepsilon_{rc}|}}\right)$.
3. **Rapid Frequency Attenuation:** Surface-wave ground attenuation rises steeply with frequency ($\propto f^2$) because higher frequencies induce larger conduction/displacement losses in soil, restricting practical ground-wave links to **VLF, LF, and MF bands ($f < 3\ \text{MHz}$)**.

| Terrain / Surface Type | Conductivity $\sigma$ ($\text{S/m}$) | Relative Permittivity $\varepsilon_r$ | Surface-Wave Propagation Quality |
| :--- | :--- | :--- | :--- |
| **Seawater** | $4.0\text{--}5.0$ | $80$ | **Excellent** (lowest attenuation; VLF/LF global & naval links) |
| **Rich Agricultural / Marshy Soil** | $10^{-2}\text{--}3 \times 10^{-2}$ | $15\text{--}30$ | **Good** (extended daytime AM broadcast coverage) |
| **Pastoral / Average Land** | $3 \times 10^{-3}\text{--}10^{-2}$ | $10\text{--}15$ | **Moderate** |
| **Dry Sandy / Rocky / Urban Terrain** | $10^{-5}\text{--}10^{-3}$ | $3\text{--}7$ | **Poor** (high ground absorption; rapid range drop-off) |

### 19.2.3 Ground-wave range

For a short vertical monopole radiating power $P_t$ (kW) over a flat finitely conducting Earth at horizontal distance $d$ ($\text{km}$), the vertical RMS electric field strength $E$ ($\text{mV/m}$) is governed by the **Sommerfeld-Norton ground-wave equation**:

$$E = \frac{E_0\,A(p)}{d} \approx \frac{300\sqrt{P_{t,\text{kW}}}}{d_{\text{km}}}\,A(p) \qquad \left[\text{mV/m}\right]$$

where $A(p) \in (0, 1]$ is the **Sommerfeld ground attenuation factor**, a monotonically decreasing function of the dimensionless **numerical distance** $p$:

$$p \approx \frac{\pi d}{\lambda}\frac{1}{\sqrt{\varepsilon_r^2 + \left(\dfrac{\sigma}{\omega\varepsilon_0}\right)^2}} \approx \frac{\pi \varepsilon_0 \omega d}{\sigma \lambda} = \frac{2\pi^2 \varepsilon_0 f^2 d}{c_0 \sigma} \qquad \left(\text{for } \frac{\sigma}{\omega\varepsilon_0} \gg \varepsilon_r\right)$$

* For $p \ll 1$ (short distance or low frequency over seawater), $A(p) \approx 1$ and $E \propto 1/d$.
* For $p \gg 1$ (large numerical distance), $A(p) \approx \dfrac{1}{2p}$, causing the electric field to decay as $E \propto \dfrac{1}{d^2}$ (and received power as $1/d^4$).

---


![Figure 19.10](./assets/Figure-19.10.png)
> *Figure 19.10: Ground-wave (surface-wave) propagation curving along Earth's conductive surface with vertically polarized electric field lines tilted slightly forward.*

## 19.3 Space Wave Propagation

Above $30\ \text{MHz}$ (VHF, UHF, SHF, and EHF), ground-wave attenuation becomes severe while the ionosphere becomes transparent to radio waves. Consequently, terrestrial links rely on **space-wave propagation** within the lower atmosphere (**troposphere**, $0\text{--}15\ \text{km}$ altitude).

### 19.3.1 Line-of-sight propagation

**Two-Ray Flat-Earth Model Derivation:**
Consider a transmitting antenna of height $h_t$ and a receiving antenna of height $h_r$ separated by horizontal ground distance $d \gg h_t, h_r$ over a smooth flat Earth:

1. **Direct Path Length ($R_1$) and Reflected Path Length ($R_2$):**
   $$R_1 = \sqrt{d^2 + (h_t - h_r)^2} \approx d + \frac{(h_t - h_r)^2}{2d}, \qquad R_2 = \sqrt{d^2 + (h_t + h_r)^2} \approx d + \frac{(h_t + h_r)^2}{2d}$$
2. **Differential Path Length ($\Delta R$) and Phase Shift ($\Delta\phi$):**
   $$\Delta R = R_2 - R_1 \approx \frac{2 h_t h_r}{d} \implies \Delta\phi = \beta\,\Delta R = \frac{2\pi}{\lambda}\,\Delta R \approx \frac{4\pi h_t h_r}{\lambda d}$$
3. **Grazing Ground Reflection ($\Gamma \approx -1$):** At large distances ($d \gg h_t + h_r$), the grazing angle $\psi_g \approx \frac{h_t + h_r}{d} \to 0^\circ$, so the Fresnel reflection coefficient for **both** horizontal and vertical polarizations approaches $\Gamma \approx -1$ ($180^\circ$ phase reversal).
4. **Total Resultant Electric Field:** Superimposing the direct wave $E_d = \frac{E_0}{d}e^{-j\beta R_1}$ and reflected wave $E_r = \Gamma\frac{E_0}{d}e^{-j\beta R_2} \approx -\frac{E_0}{d}e^{-j\beta(R_1 + \Delta R)}$:
   $$|E_{\text{total}}| = \frac{E_0}{d}\big|1 - e^{-j\Delta\phi}\big| = \frac{2 E_0}{d}\left|\sin\left(\frac{\Delta\phi}{2}\right)\right| = \frac{2 E_0}{d}\left|\sin\left(\frac{2\pi h_t h_r}{\lambda d}\right)\right|$$
5. **Asymptotic Far-Distance Regime ($d \gg \frac{4\pi h_t h_r}{\lambda}$, where $\sin(\Delta\phi/2) \approx \Delta\phi/2$):**
   $$|E_{\text{total}}| \approx \frac{2 E_0}{d}\left(\frac{2\pi h_t h_r}{\lambda d}\right) = \frac{4\pi h_t h_r}{\lambda d^2}\,E_0 \propto \frac{1}{d^2}$$
   Converting to received power $P_r \propto |E_{\text{total}}|^2$ yields the **two-ray plane-Earth power law**:
   $$P_r = P_t\,G_t\,G_r\left(\frac{h_t h_r}{d^2}\right)^2 = \frac{P_t\,G_t\,G_r\,h_t^2\,h_r^2}{d^4}$$

> [!important] Key Fact
> **$1/d^4$ Terrestrial Path Loss & Crossover Distance ($d_c$):** Beyond the **crossover (breakpoint) distance** $d_c = \dfrac{4\pi h_t h_r}{\lambda}$, destructive interference with the ground-reflected ray causes received power to decay as **$1/d^4$ ($40\ \text{dB/decade}$)** instead of free-space $1/d^2$ ($20\ \text{dB/decade}$), and becomes independent of carrier frequency $\lambda$!

![Figure 19.2](./assets/Figure-19.2.png)
> *Figure 19.2: Two-ray flat-Earth space-wave propagation geometry showing transmitting antenna height $h_t$, receiving antenna height $h_r$, horizontal range $d$, direct path $R_1$, ground-reflected path $R_2$ with grazing reflection coefficient $\Gamma$, and the resulting received power interference pattern versus distance $d$ (transitioning from $1/d^2$ to $1/d^4$ beyond crossover distance $d_c$).*

### 19.3.2 Effect of the Earth's curvature

Because the Earth is a sphere of mean physical radius $R_0 \approx 6371\ \text{km}$ ($3960\ \text{miles}$), three geometric effects alter long-range space-wave links:

1. **Earth Bulge Height ($h_b$):** At intermediate distance $d_1$ from one end of a link of total length $d = d_1 + d_2$, the curved Earth bulges upward above the straight chord connecting the endpoints by:
   $$h_b = \frac{d_1 d_2}{2 R_e}$$
2. **Divergence Factor ($D < 1$):** Specular reflection off a convex spherical surface spreads reflected rays more rapidly than a flat surface, reducing the reflected wave amplitude by the geometric **divergence factor** $D \in (0, 1]$.
3. **Geometric Shadowing:** Straight rays are physically blocked by the Earth's horizon once the ray path grazes the Earth's surface.

### 19.3.3 Radio horizon and effective Earth radius

In Earth's lower atmosphere (troposphere), temperature, pressure, and water-vapor density decrease with altitude $h$, causing the refractive index $n(h)$ to decrease slightly with height ($n \approx 1.0003$ at sea level, dropping toward $1.0000$ at high altitude).

1. **Radio Refractivity ($N$):** Defined in **N-units** as $N \triangleq (n - 1) \times 10^6 \approx \frac{77.6}{T}\left(P + \frac{4810\,e}{T}\right)$, where $P$ is atmospheric pressure ($\text{hPa}$), $e$ is water-vapor partial pressure ($\text{hPa}$), and $T$ is absolute temperature ($\text{K}$).
2. **Downward Ray Bending & Effective Earth Radius ($R_e = k R_0$):** Because $dn/dh < 0$, Snell's law bends radio rays **downward toward the Earth** with ray curvature $\frac{1}{\rho_{\text{ray}}} = -\frac{dn}{dh}$. Subtracting ray curvature from Earth curvature $\frac{1}{R_0}$ allows plotting **straight-line rays** over an enlarged **effective Earth radius** $R_e = k R_0$:
   $$\frac{1}{R_e} = \frac{1}{R_0} + \frac{dn}{dh} \implies k = \frac{R_e}{R_0} = \frac{1}{1 + R_0\dfrac{dn}{dh}}$$
   In a **standard atmosphere**, $\frac{dn}{dh} \approx -39 \times 10^{-9}\ \text{m}^{-1}$ ($-39\ \text{N-units/km}$), yielding the classic **four-thirds Earth model**:
   $$k = \frac{4}{3} \approx 1.333 \implies R_e = \frac{4}{3}(6371\ \text{km}) \approx 8495\ \text{km}$$
3. **Maximum Line-of-Sight Radio Horizon ($d_{\max}$):** Applying the Pythagorean theorem $(R_e + h)^2 = R_e^2 + d_h^2 \implies d_h \approx \sqrt{2 R_e h}$ (since $h \ll R_e$) to both antennas gives the **maximum LOS radio horizon**:
   $$d_{\max} = d_{ht} + d_{hr} = \sqrt{2 k R_0 h_t} + \sqrt{2 k R_0 h_r}$$
   For standard $k = 4/3$ with antenna heights $h_t, h_r$ in **meters** and distance $d_{\max}$ in **kilometers**:
   $$d_{\max,\text{km}} \approx 3.57\Big(\sqrt{h_{t,\text{m}}} + \sqrt{h_{r,\text{m}}}\Big) \qquad \left(\text{vs. optical horizon } 3.10\big(\sqrt{h_{t,\text{m}}} + \sqrt{h_{r,\text{m}}}\big)\text{ for } k = 1\right)$$

![Figure 19.3](./assets/Figure-19.3.png)
> *Figure 19.3: Effect of Earth's curvature and atmospheric refraction on Line-of-Sight propagation: (a) curved ray trajectory in a standard atmosphere ($dn/dh < 0$) versus equivalent straight-line ray over a flattened effective Earth of radius $R_e = k R_0$ ($k = 4/3$), and (b) optical/radio horizon distances $d_{ht} = \sqrt{2 k R_0 h_t}$ and $d_{hr} = \sqrt{2 k R_0 h_r}$ defining maximum LOS range $d_{\max}$.*

### 19.3.4 Tropospheric refraction and ducting

To account for Earth's curvature directly in refractivity profiles, define the **modified refractivity** $M(h)$:

$$M(h) \triangleq N(h) + \frac{h}{R_0}\times 10^6 \approx N(h) + 0.157\,h_{\text{m}} \qquad \left[\text{M-units}\right]$$

| Tropospheric Refraction Regime | Vertical Gradient $dN/dh$ ($\text{N/km}$) | Modified Gradient $dM/dh$ ($\text{M/km}$) | Effective Factor $k$ | Physical Effect on Radio Wave Trajectory |
| :--- | :--- | :--- | :--- | :--- |
| **Sub-Refraction** | $> 0$ (or $> -39$) | $> +157$ | $0 < k < 4/3$ | Rays bend **upward** away from Earth; shortens radio horizon |
| **Standard Refraction** | $\approx -39$ | $\approx +118$ | $k = 4/3$ | Normal downward curvature extending horizon by $\sim 15\%$ |
| **Super-Refraction** | $-157 < dN/dh < -78$ | $0 < dM/dh < +79$ | $4/3 < k < \infty$ | Strong downward bending hugging the Earth's surface |
| **Tropospheric Ducting** | $dN/dh < -157$ | $dM/dh < 0$ | $k < 0$ | Ray curvature exceeds Earth's curvature; waves are **trapped inside an atmospheric duct** |

* **Tropospheric Ducting Mechanism:** Temperature inversions (warm dry air overlying cool moist air) or marine evaporation layers over warm seas create a sharp negative gradient ($dM/dh < 0$). VHF, UHF, and microwave signals launched at shallow elevation angles ($< 1^\circ$) become trapped between the upper duct boundary and the Earth's surface (or between two elevated inversion layers), propagating hundreds of kilometers over the horizon like a leaky waveguide!

![Figure 19.4](./assets/Figure-19.4.png)
> *Figure 19.4: Tropospheric refractive index profiles $M(h)$ (modified refractivity) and ray trajectories illustrating sub-refraction, standard refraction ($k = 4/3$), super-refraction, and tropospheric ducting (surface duct and elevated duct) trapping microwave signals beyond the horizon.*

### 19.3.5 Fading and multipath

When multiple copies of a transmitted wave reach the receiver via direct, ground-reflected, building-scattered, and tropospherically refracted paths with distinct propagation delays $\tau_k$ and Doppler shifts $\nu_k$, constructive and destructive vector summation produces rapid signal amplitude fluctuations (**multipath fading**):

1. **Frequency-Domain Characterization (Delay Spread $\sigma_\tau$ & Coherence Bandwidth $B_c$):**
   * **Coherence Bandwidth:** $B_c \approx \dfrac{1}{5\sigma_\tau}$ (range of frequencies over which the channel passes all spectral components with roughly equal gain and linear phase).
   * **Flat Fading ($B_{\text{signal}} \ll B_c$):** All signal frequencies fade up and down together without intersymbol distortion.
   * **Frequency-Selective Fading ($B_{\text{signal}} > B_c$):** Different spectral components experience independent notches, causing severe **Intersymbol Interference (ISI)**.
2. **Time-Domain Characterization (Doppler Spread $B_D$ & Coherence Time $T_c$):**
   * **Coherence Time:** $T_c \approx \dfrac{0.423}{f_m}$, where $f_m = v / \lambda$ is the maximum Doppler shift.
   * **Slow Fading ($T_{\text{symbol}} \ll T_c$)** vs. **Fast Fading ($T_{\text{symbol}} > T_c$)**.

### 19.3.6 Fresnel zones

Even when the straight line of sight between transmitter $T$ and receiver $R$ (separated by $d = d_1 + d_2$) clears terrain obstacles, Huygens's wavelets radiating off-axis interfere at the receiver depending on excess path length $\Delta R = (R_1 + R_2) - d$:

* **Definition of the $n$-th Fresnel Zone:** The family of prolate ellipsoids of revolution with foci at $T$ and $R$ on which the total indirect path length exceeds the direct path by $n$ half-wavelengths:
  $$(R_1 + R_2) - d = n\frac{\lambda}{2}, \qquad n = 1, 2, 3, \dots$$
* **$n$-th Fresnel Zone Radius ($r_n$) at Distances $(d_1, d_2)$ ($d_1, d_2 \gg r_n$):**
  $$r_n = \sqrt{\frac{n \lambda d_1 d_2}{d_1 + d_2}} \qquad \left(r_{1,\max} = \frac{1}{2}\sqrt{\lambda d} \text{ at midpoint } d_1 = d_2 = \frac{d}{2}\right)$$
* **Odd vs. Even Zones:** Contributions from the **1st Fresnel zone ($n = 1$)** arrive within $0^\circ\text{--}180^\circ$ phase and reinforce the direct ray; contributions from the **2nd zone ($n = 2$)** arrive $180^\circ\text{--}360^\circ$ out of phase and subtract from it.

> [!tip] Tip
> **The $60\%$ First-Fresnel-Zone Clearance Rule:** If an obstacle blocks the upper half of the 1st Fresnel zone while leaving the 2nd zone open, destructive interference actually makes the received signal *stronger* than free space, whereas blocking the entire 1st zone causes severe diffraction loss! Standard microwave link engineering mandates maintaining at least **$60\%$ clearance of the 1st Fresnel zone ($h_{\text{clearance}} \ge 0.6\,r_1$)** above all terrain and Earth bulge to guarantee free-space signal levels.

![Figure 19.5](./assets/Figure-19.5.png)
> *Figure 19.5: First and $n$-th Fresnel zone ellipsoids of revolution between transmitter $T$ and receiver $R$ ($d = d_1 + d_2$), showing the $n$-th Fresnel radius $r_n = \sqrt{\frac{n\lambda d_1 d_2}{d_1 + d_2}}$ and required $60\%$ first-Fresnel-zone clearance ($0.6 r_1$) above terrain obstacles to avoid diffraction loss.*

---

## 19.4 Sky Wave and Ionospheric Propagation

### 19.4.1 Structure of the ionosphere

The **ionosphere** is the ionized region of Earth's upper atmosphere extending from roughly $50\ \text{km}$ to over $1000\ \text{km}$ altitude, where solar ultraviolet (UV) and X-ray radiation strip electrons from neutral gas molecules ($\text{O}_2, \text{N}_2, \text{O}, \text{NO}$), creating stratified layers of free electrons with altitude-dependent electron density $N_e(h)$ ($\text{m}^{-3}$):

| Ionospheric Layer | Altitude Range | Peak Electron Density $N_e$ ($\text{m}^{-3}$) | Diurnal (Day vs. Night) Behavior & Role |
| :--- | :--- | :--- | :--- |
| **$D$ Layer** | $60\text{--}90\ \text{km}$ | $\sim 10^8\text{--}10^{10}$ (day only) | **Disappears at night** (rapid recombination); acts primarily as a heavy **RF attenuator** during daytime for MF/lower-HF waves |
| **$E$ Layer** | $90\text{--}140\ \text{km}$ | $\sim 10^{11}$ (day), $\sim 5 \times 10^9$ (night) | Reflects MF waves at night and lower HF waves by day; occasional dense **Sporadic-$E$ ($E_s$)** patches enable VHF DX links |
| **$F_1$ Layer** | $140\text{--}210\ \text{km}$ | $\sim 2\text{--}4 \times 10^{11}$ (day only) | Exists only in sunlight; **merges with $F_2$ into a single $F$ layer at night** |
| **$F_2$ Layer** | $210\text{--}400+\ \text{km}$ | $\sim 10^{12}$ (day), $\sim 2\text{--}5 \times 10^{11}$ (night) | Highest electron density and slowest recombination; **primary layer enabling long-distance HF sky-wave communication** day and night |

### 19.4.2 Refractive index of the ionosphere

From Section 10.9.5, neglecting collisions ($\nu_c \ll \omega$) and geomagnetic anisotropy, the refractive index $n(h)$ of an ionized plasma with free electron density $N_e(h)$ ($\text{m}^{-3}$) at carrier frequency $f$ ($\text{Hz}$) is given by the **Eccles-Larmor formula**:

$$n(h) = \sqrt{1 - \frac{f_p^2(h)}{f^2}} = \sqrt{1 - \frac{N_e(h) e^2}{4\pi^2 \varepsilon_0 m_e f^2}} = \sqrt{1 - \frac{80.6\,N_e(h)}{f^2}}$$

where $f_p(h) \approx 9\sqrt{N_e(h)}\ \text{Hz}$ is the local **plasma frequency**.

* **Progressive Snell's Law Refraction:** As an oblique sky wave enters the ionosphere at angle of incidence $\theta_i$ from below ($n_0 = 1$), $N_e(h)$ increases with altitude, causing $n(h)$ to decrease continuously below unity. By Snell's law ($n(h)\sin\theta(h) = 1 \cdot \sin\theta_i$), the ray bends progressively away from the vertical until it becomes horizontal ($\theta(h_{\text{turn}}) = 90^\circ$, $\sin\theta = 1$) and reflects back toward Earth at the turning altitude where:
  $$n(h_{\text{turn}}) = \sin\theta_i \implies 1 - \frac{80.6\,N_e(h_{\text{turn}})}{f^2} = \sin^2\theta_i = 1 - \cos^2\theta_i \implies f = \frac{9\sqrt{N_e(h_{\text{turn}})}}{\cos\theta_i}$$

### 19.4.3 Critical frequency and maximum usable frequency

1. **Critical Frequency ($f_c$):** The **highest frequency** that will be reflected back to Earth when launched **vertically upward ($\theta_i = 0^\circ$, $\cos\theta_i = 1$)** at a given ionospheric layer of peak electron density $N_{e,\max}$:
   $$f_c = 9\sqrt{N_{e,\max}}\ \text{Hz} \qquad (\text{with } N_{e,\max} \text{ in m}^{-3})$$
   Any vertical wave with $f > f_c$ penetrates straight through the layer into space!
2. **Maximum Usable Frequency ($\text{MUF}$ — Secant Law):** For oblique transmission at incidence angle $\theta_i > 0^\circ$ (or ground distance $D$ with virtual reflection height $h_v$), frequencies **higher than $f_c$** are reflected up to the **Maximum Usable Frequency ($\text{MUF}$)**:
   $$\text{MUF} = f_c \sec\theta_i = \frac{f_c}{\cos\theta_i} = f_c\sqrt{1 + \left(\frac{D}{2 h_v}\right)^2}$$
3. **Optimum Working Frequency ($\text{OWF}$ / $\text{FOT}$) & Lowest Usable Frequency ($\text{LUF}$):**
   * Because ionospheric electron density fluctuates by $\pm 15\%$ with solar and geomagnetic activity, operational links use the **Optimum Working Frequency** $\text{OWF} \approx 0.85\,\text{MUF}$.
   * Below the **Lowest Usable High Frequency ($\text{LUF}$)**, daytime $D$-layer collisional absorption reduces received signal strength below the receiver noise floor.

### 19.4.4 Skip distance

For a fixed operating frequency $f > f_c$, rays launched at steep angles ($\theta_i < \theta_{\text{crit}}$, where $\sec\theta_{\text{crit}} = f / f_c$) penetrate the ionosphere and escape into space. Rays launched at shallower angles ($\theta_i \ge \theta_{\text{crit}}$) reflect back to Earth:

* **Skip Distance ($D_{\text{skip}}$):** The **minimum ground distance** from the transmitter at which a sky wave of frequency $f > f_c$ returns to Earth (corresponding to the critical launch angle $\sec\theta_{\text{crit}} = f / f_c$). Assuming a flat Earth and virtual height $h_v$:
  $$D_{\text{skip}} = 2 h_v \tan\theta_{\text{crit}} = 2 h_v \sqrt{\sec^2\theta_{\text{crit}} - 1} = 2 h_v \sqrt{\left(\frac{f}{f_c}\right)^2 - 1}$$
* **Skip Zone (Silent Zone):** The annular ground region lying **between the outer edge of the ground wave** (typically $\sim 50\text{--}100\ \text{km}$ at HF) **and the skip distance $D_{\text{skip}}$**, within which **neither ground waves nor sky waves can be received**! (When $f < f_c$, $D_{\text{skip}} = 0$ and no skip zone exists.)

### 19.4.5 Virtual height

Because an ionospheric wave slows down as $n(h) < 1$ (group velocity $v_g(h) = c_0 n(h) < c_0$) and curves gradually rather than bouncing off a sharp mirror, the round-trip pulse echo delay $t_{\text{echo}}$ measured by a vertical-incidence **ionosonde** yields an apparent reflection altitude called the **virtual height ($h_v$)** that is **always greater than the true reflection height ($h_{\text{true}}$)**:

$$h_v \triangleq \frac{1}{2} c_0 t_{\text{echo}} > h_{\text{true}}$$

By **Breit and Tuve's theorem**, the actual curved path transit time in a plane-stratified ionosphere equals the transit time at speed $c_0$ along the triangular straight-line path up to the virtual height $h_v$ and back down!

![Figure 19.6](./assets/Figure-19.6.png)
> *Figure 19.6: Vertical electron density profile $N_e(h)$ and plasma frequency $f_p(h)$ of Earth's ionosphere showing the daytime $D, E, F_1, F_2$ layers merging into nighttime $E$ and $F$ layers, alongside oblique sky-wave ray refraction illustrating critical frequency $f_c$, Maximum Usable Frequency ($\text{MUF} = f_c \sec\theta_i$), skip zone, skip distance $D_{\text{skip}}$, and virtual height $h_v$.*

### 19.4.6 Ionospheric absorption and fading

1. **Collisional ($D$-Layer) Absorption:** Free electrons oscillating in the incident RF electric field collide with neutral gas molecules at collision frequency $\nu_c$, dissipating wave energy as heat with attenuation constant:
   $$\alpha_{\text{iono}} \propto \frac{N_e\,\nu_c}{f^2 + \nu_c^2}$$
   Because neutral air density (and hence $\nu_c$) is highest in the low-altitude **$D$ layer**, daytime AM broadcast signals ($535\text{--}1705\ \text{kHz}$) are heavily absorbed during the day and travel thousands of kilometers at night once the $D$ layer disappears. Sudden solar flares trigger X-ray bursts that intensify $D$-layer ionization, causing **Sudden Ionospheric Disturbances (SID / shortwave fadeouts)**.
2. **Ionospheric Fading:**
   * **Multipath Interference Fading:** Fluctuating ionospheric heights cause single-hop ($E$ vs. $F$) and multi-hop rays to drift in and out of phase.
   * **Polarization (Faraday) Fading:** Earth's geomagnetic field splits an incident linearly polarized wave into **ordinary ($O$)** and **extraordinary ($X$)** circularly polarized characteristic waves with different refractive indices, rotating the received polarization plane unpredictably.

---

## 19.5 Satellite and Mobile Propagation

### 19.5.1 Earth-space links and rain attenuation

Satellite communication links operate well above the ionospheric MUF (typically in L, S, C, X, Ku, K, Ka, and V bands, $1.5\text{--}75\ \text{GHz}$) along slant paths through the entire atmosphere to **LEO ($500\text{--}2000\ \text{km}$)**, **MEO ($8000\text{--}20,000\ \text{km}$)**, or **GEO ($35,786\ \text{km}$)** satellites:

1. **Rain Attenuation (Dominant Impairment Above $10\ \text{GHz}$):**
   * At frequencies above $10\ \text{GHz}$ ($\lambda_0 < 3\ \text{cm}$), raindrop diameters ($0.5\text{--}6\ \text{mm}$) become comparable to $\lambda_0$, causing strong **Mie scattering and dielectric water absorption**.
   * By the **ITU-R P.838 power-law model**, specific rain attenuation $\gamma_R$ ($\text{dB/km}$) is related to surface rainfall rate $R$ ($\text{mm/h}$) by:
     $$\gamma_R = k\,R^\alpha \qquad \left[\text{dB/km}\right]$$
     where $k$ and $\alpha$ are frequency- and polarization-dependent coefficients (horizontal polarization suffers slightly higher attenuation than vertical polarization because falling raindrops flatten into oblate spheroids, which also induces **cross-polarization discrimination [XPD] degradation**).
   * Total slant-path rain fade is $A_{\text{rain}} = \gamma_R\,L_E\ \text{dB}$, where $L_E = \frac{h_R - h_s}{\sin\theta_{\text{el}}}\,r_{0.01}$ is the effective slant path length through the rain height $h_R$ at antenna elevation angle $\theta_{\text{el}}$.

### 19.5.2 Atmospheric absorption

Even in clear, cloudless skies, atmospheric gases absorb microwave and millimeter-wave energy through quantum rotational resonances:

1. **Water Vapor ($\text{H}_2\text{O}$) Resonance Peaks:** Centered at **$22.235\ \text{GHz}$** (weak absorption peak $\approx 0.2\ \text{dB/km}$ at sea level, dictating the upper edge of K-band) and **$183.3\ \text{GHz}$** (very strong absorption).
2. **Paramagnetic Oxygen ($\text{O}_2$) Absorption Bands:** Intense magnetic-dipole spin-flip complex centered around **$60\ \text{GHz}$** ($57\text{--}64\ \text{GHz}$, attenuation $> 15\ \text{dB/km}$—used deliberately for short-range, interference-free WiGig / inter-satellite crosslinks!) and **$118.75\ \text{GHz}$**.
3. **Low-Loss Atmospheric Transmission Windows:** Local attenuation minima around **$35\ \text{GHz}$ (Ka-band)**, **$94\ \text{GHz}$ (W-band)**, **$140\ \text{GHz}$**, and **$220\ \text{GHz}$** serve radar, imaging, and high-capacity wireless backhaul.

![Figure 19.7](./assets/Figure-19.7.png)
> *Figure 19.7: Atmospheric gaseous absorption ($\text{dB/km}$) across $1\text{--}350\ \text{GHz}$ highlighting the $22.235\ \text{GHz}$ water-vapor ($\text{H}_2\text{O}$) resonance peak, the $60\ \text{GHz}$ and $118.75\ \text{GHz}$ oxygen ($\text{O}_2$) absorption bands, low-loss atmospheric transmission windows, and slant-path rain attenuation geometry.*

### 19.5.3 Mobile channel propagation models (overview)

In terrestrial cellular and indoor environments, reflection, diffraction over building rooftops, and scattering from street clutter cause average path loss to decay faster than free space ($d^{-2}$):

1. **Log-Distance Path Loss Model:**
   $$\overline{PL}(d)\ \text{[dB]} = PL(d_0) + 10 n \log_{10}\!\left(\frac{d}{d_0}\right)$$
   where $d_0$ is a close-in reference distance ($1\ \text{m}$ indoor, $100\ \text{m}\text{--}1\ \text{km}$ outdoor) and $n$ is the **path-loss exponent** ($n = 2$ in free space, $n = 2.7\text{--}3.5$ in urban macrocells, $n = 4\text{--}6$ in shadowed urban canyons and obstructed buildings).
2. **Okumura-Hata & COST-231 Hata Empirical Models:** Predict median urban path loss across $150\text{--}2000\ \text{MHz}$ as a function of frequency $f_c$, base-station height $h_b$, mobile height $h_m$, and link distance $d$ ($1\text{--}20\ \text{km}$), with suburban and rural open-area correction factors.

### 19.5.4 Shadowing and multipath fading (overview)

Mobile signal variation decomposes across three spatial scales:

1. **Large-Scale Path Loss:** Deterministic median power decay $\propto d^{-n}$ over kilometers.
2. **Medium-Scale Shadowing (Log-Normal Fading):** Random variations ($X_\sigma$) over tens to hundreds of meters caused by terrain hills and large buildings blocking the link; modeled in decibels as a zero-mean Gaussian random variable $X_\sigma \sim \mathcal{N}(0, \sigma_{\text{dB}}^2)$ ($\sigma_{\text{dB}} \approx 6\text{--}12\ \text{dB}$):
   $$PL(d)\ \text{[dB]} = PL(d_0) + 10 n \log_{10}\!\left(\frac{d}{d_0}\right) + X_\sigma$$
3. **Small-Scale Multipath Fading (Over $\sim \lambda/2$ Scales):**
   * **Rayleigh Fading (Non-Line-of-Sight, NLOS):** When no direct LOS ray exists and many independent diffuse multipath waves arrive with uniform random phases, the central limit theorem yields complex Gaussian in-phase/quadrature components and a **Rayleigh-distributed** signal envelope $r$:
     $$p(r) = \frac{r}{\sigma^2}\exp\!\left(-\frac{r^2}{2\sigma^2}\right), \qquad r \ge 0$$
   * **Rician Fading (Dominant Line-of-Sight, LOS):** When a strong specular LOS component of amplitude $A$ adds to diffuse scattered waves ($2\sigma^2$ power), the envelope follows a **Rician distribution** parameterized by the **Rician $K$-factor** $K = \dfrac{A^2}{2\sigma^2}$ ($K \to 0$ reduces to Rayleigh; $K \to \infty$ approaches an unfaded Gaussian channel).

![Figure 19.8](./assets/Figure-19.8.png)
> *Figure 19.8: Mobile wireless channel propagation impairments showing large-scale path loss ($d^{-n}$), medium-scale log-normal shadowing ($\sigma_{\text{dB}}$), and small-scale fast multipath fading envelopes (Rayleigh fading in NLOS vs. Rician fading with dominant LOS $K$-factor).*

---

## 19.6 Radar Fundamentals (Electromagnetic View)

### 19.6.1 Radar principle

**RADAR (Radio Detection and Ranging)** detects distant targets and measures their range, angle, and radial velocity by transmitting high-power electromagnetic pulses (or frequency-modulated continuous waves) through a directional antenna and analyzing weak backscattered target echoes:

1. **Target Range ($R$):** Measuring the two-way round-trip time-of-flight $t_R$ between pulse transmission and echo reception gives:
   $$R = \frac{c_0\,t_R}{2}$$
2. **Maximum Unambiguous Range ($R_{\text{unamb}}$):** For a periodic pulsed radar transmitting pulses at **Pulse Repetition Frequency ($\text{PRF}$)** ($T_{\text{PRI}} = 1/\text{PRF}$), an echo must return before the next pulse is transmitted to avoid range ambiguity:
   $$R_{\text{unamb}} = \frac{c_0\,T_{\text{PRI}}}{2} = \frac{c_0}{2\,\text{PRF}}$$
3. **Slant-Range Resolution ($\Delta R$):** Two closely spaced targets along the same bearing are resolved separately if their echoes do not overlap, governed by pulse duration $\tau$ (or compressed chirp bandwidth $B = 1/\tau$):
   $$\Delta R = \frac{c_0\,\tau}{2} = \frac{c_0}{2 B}$$

### 19.6.2 Radar range equation

From Section 15.4.4, for a **bistatic radar** (transmitter at distance $R_t$ with gain $G_t$, receiver at distance $R_r$ with gain $G_r$) and **monostatic radar** (shared antenna $G_t = G_r = G$, $R_t = R_r = R$) illuminating a target of Radar Cross Section $\sigma$ with system/atmospheric loss factor $L_{\text{sys}} \ge 1$:

$$P_r = \frac{P_t\,G_t\,G_r\,\lambda^2\,\sigma}{(4\pi)^3 R_t^2 R_r^2 L_{\text{sys}}} \qquad \xrightarrow{\text{monostatic}} \qquad P_r = \frac{P_t\,G^2\,\lambda^2\,\sigma}{(4\pi)^3 R^4 L_{\text{sys}}}$$

Setting $P_r$ equal to the receiver's minimum detectable signal $S_{\min} = k_B T_0 B F_n (\text{SNR})_{\min}$ (where $F_n$ is receiver noise figure and $(\text{SNR})_{\min}$ is required detection threshold) gives the **maximum radar detection range**:

$$R_{\max} = \left[\frac{P_t\,G^2\,\lambda^2\,\sigma}{(4\pi)^3\,k_B T_0 B F_n (\text{SNR})_{\min}\,L_{\text{sys}}}\right]^{1/4}$$

### 19.6.3 Radar cross-section

The **Radar Cross Section ($\text{RCS}$, $\sigma$)** \[$\text{m}^2$, or $\sigma_{\text{dBsm}} = 10\log_{10}(\sigma / 1\ \text{m}^2)$\] is the fictitious isotropic capture-and-reradiation area that would produce the observed scattered power density at the receiver:

$$\sigma \triangleq \lim_{R \to \infty} 4\pi R^2 \frac{S_{\text{scat}}}{S_{\text{inc}}} = \lim_{R \to \infty} 4\pi R^2 \frac{|\mathbf{E}_{\text{scat}}|^2}{|\mathbf{E}_{\text{inc}}|^2} \qquad \left[\text{m}^2\right]$$

**Three Electromagnetic Scattering Regimes (Conducting Sphere of Radius $a$):**

1. **Rayleigh (Low-Frequency) Region ($2\pi a \ll \lambda$):** Target is electrically tiny compared to $\lambda$; induced electric and magnetic dipoles radiate coherently with a steep fourth-power frequency dependence:
   $$\sigma \approx 9\pi a^2 \left(\frac{2\pi a}{\lambda}\right)^4 = 9\pi a^2 (k a)^4 \propto f^4 \qquad (\text{explains why weather radar detects raindrops at X/C-band})$$
2. **Mie (Resonance) Region ($2\pi a \sim \lambda$):** Circumferential creeping waves interfere constructively and destructively with specular front-face reflection, causing $\sigma$ to oscillate sharply (peaking at $\sigma \approx 3.7\,\pi a^2$ when $2\pi a \approx \lambda$).
3. **Optical (High-Frequency) Region ($2\pi a \gg \lambda$):** Scattering is dominated by local specular surface reflections, converging asymptotically to the sphere's geometric projected cross-sectional area $\sigma \to \pi a^2$ (independent of wavelength $\lambda$).

| Canonical Target Geometry | Peak Broadside RCS Formula $\sigma_{\max}$ | Physical & Stealth Design Significance |
| :--- | :--- | :--- |
| **Conducting Sphere** (radius $a \gg \lambda$) | $\sigma = \pi a^2$ | Aspect-independent calibration reference standard |
| **Flat Conducting Plate** (area $A \gg \lambda^2$, normal incidence) | $\sigma_{\max} = \dfrac{4\pi A^2}{\lambda^2}$ | Enormous specular flash ($\propto 1/\lambda^2$) at normal incidence; sharp drop-off off-normal |
| **Trihedral Corner Reflector** (triangular side $a \gg \lambda$) | $\sigma_{\max} = \dfrac{4\pi a^4}{3\lambda^2}$ | Triple orthogonal bounce retroreflects waves back toward radar over wide angles (marine buoys) |
| **Stealth Aircraft Shaping & RAM** | $\sigma \sim 10^{-4}\text{--}10^{-2}\ \text{m}^2$ | Faceted/blended edges deflect specular energy away from monostatic receiver; **Radar-Absorbing Materials (RAM)** attenuate surface currents |

### 19.6.4 Doppler effect in radar

When a target moves with radial velocity component $v_r = v\cos\theta$ toward ($+v_r$) or away from ($-v_r$) a monostatic radar operating at carrier frequency $f_0 = c_0 / \lambda$, the electromagnetic wave undergoes a **two-way Doppler frequency shift** $f_d$ (once upon striking the moving target and a second time upon reradiation):

$$f_d = f_{\text{rx}} - f_0 = \frac{2 v_r}{\lambda} = \frac{2 v_r f_0}{c_0} \qquad \left(\text{for } v_r \ll c_0\right)$$

* **Moving Target Indication (MTI) & Pulsed-Doppler Radar:** Stationary ground/sea clutter returns at $f_d = 0$, whereas moving aircraft, missiles, or weather cells produce nonzero Doppler shifts $f_d \ne 0$. Filtering out the $f_d = 0$ clutter line via Doppler FFT processing enables modern radars to detect small low-flying targets buried $60\text{--}80\ \text{dB}$ below ground clutter!

![Figure 19.9](./assets/Figure-19.9.png)
> *Figure 19.9: Electromagnetic radar principles: (a) monostatic pulsed radar timing diagram ($T_{\text{PRI}}$, pulse width $\tau$, round-trip target echo delay $t_R = 2R/c_0$, unambiguous range $R_{\text{unamb}}$), (b) canonical target Radar Cross Section ($\sigma$) regimes (Rayleigh $\propto f^4$, Mie oscillatory resonance, and optical geometric limit) for a conducting sphere of radius $a$, and (c) Doppler frequency shift $f_d = 2 v_r / \lambda$ from a moving target.*

---

[[INDEX|← Syllabus]] | [[18-Aperture-Microstrip-and-Special-Antennas|← Previous]] | [[20-Numerical-Methods-and-Special-Topics-in-Electromagnetics|Next →]]