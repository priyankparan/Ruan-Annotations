---
subject: "Communications"
topic: 20
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[19-Optical-Fiber-Communications|← Previous]] | End → | [[CHEATSHEET|Cheat Sheet]]

# 20. Satellite Communications

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

Fiber optics connects continents with terabits per second, and cellular towers blankets cities—yet oceans, deserts, polar regions, aircraft, ships, and remote rural villages lie completely outside terrestrial reach. A **communications satellite** acts as an elevated microwave repeater parked hundreds to tens of thousands of kilometers above Earth, enjoying an unobstructed Line-of-Sight (LOS) footprint spanning up to a third of the planet from a single spacecraft.

Satellite engineering unites nearly every concept in this entire curriculum: **Keplerian orbital mechanics** determine delay, Doppler, and coverage; **microwave RF propagation and rain fading** constrain carrier frequencies; **link budgets** must overcome a staggering **$>200\text{ dB}$ free-space path loss** using ultra-sensitive $G/T$ ground stations and nonlinear Traveling-Wave Tube Amplifiers (TWTAs); and **multiple-access schemes** (FDMA, TDMA, CDMA, and multi-beam HTS) allocate scarce transponder power and bandwidth among thousands of Earth stations.

```mermaid
mindmap
  root((20. Satellite Communications))
    20.1 Orbital Mechanics
      Newton & Kepler's 3 Laws
      Orbital Elements, v & Period T
      GEO 35,786 km vs MEO & LEO
      Look Angles, Eclipse & Sun Outage
    20.2 Subsystems & Bands
      AOCS, Power, Thermal, TT&C
      Bent-Pipe vs Regenerative
      L, S, C, X, Ku, Ka Trade-Offs
    20.3 Satellite Link Budget
      Uplink & Downlink EIRP, FSPL, G/T
      C/N_0, Flux Density & TWTA IBO
      Combined Uplink + Downlink C/N_0
      Worked GEO Ku-Band Design
    20.4 Multiple Access
      FDMA SCPC/MCPC & Intermod Back-Off
      TDMA Frame Structure & Efficiency
      CDMA & Multi-Beam HTS
```

---

## 20.1 Orbital Mechanics and Satellite Constellations

### 20.1.1 Newton's gravitation and Kepler's three laws of planetary motion ($T^2 = \frac{4\pi^2}{\mu}a^3$)

A satellite of mass $m$ orbits Earth (mass $M_E \gg m$, equatorial radius $R_E = 6{,}378.14\text{ km}$) under the balance between Earth's inward gravitational pull and outward centrifugal inertia. By **Newton's Law of Universal Gravitation**:
$$\mathbf{F} = -\frac{G M_E m}{r^2}\,\hat{\mathbf{r}} = -\frac{\mu m}{r^2}\,\hat{\mathbf{r}}$$
where $\mu \triangleq G M_E = 3.986004 \times 10^{14}\text{ m}^3/\text{s}^2 = 3.986004 \times 10^5\text{ km}^3/\text{s}^2$ is **Earth's geocentric gravitational constant (Kepler's constant)**.

Solving Newton's two-body equation of motion $\ddot{\mathbf{r}} = -\frac{\mu}{r^3}\mathbf{r}$ produces **Kepler's Three Laws of Planetary Motion**:
1. **First Law (Law of Ellipses):** Every bound satellite orbit is an **ellipse** with Earth's center of mass situated at one of the two foci.
2. **Second Law (Law of Equal Areas):** The radius vector joining Earth's center to the satellite sweeps out **equal areas in equal intervals of time** (direct consequence of conservation of angular momentum $r^2\dot{\theta} = \text{const}$). Thus a satellite moves **fastest at perigee** (closest approach) and **slowest at apogee** (farthest point).
3. **Third Law (Harmonic Law):** The square of the orbital period $T$ is directly proportional to the cube of the **semi-major axis $a$**:

> [!important] Key Formula — Kepler's Third Law
> $$T^2 = \frac{4\pi^2}{\mu} a^3 \iff T = 2\pi\sqrt{\frac{a^3}{\mu}}$$
> Equivalently, the **mean angular motion** is $n = \frac{2\pi}{T} = \sqrt{\frac{\mu}{a^3}}\text{ [rad/s]}$.

**Quick derivation for a circular orbit of radius $r = a$:** Equating centripetal acceleration $v^2/r$ to gravitational acceleration $\mu/r^2$ gives circular orbital velocity $v = \sqrt{\mu/r}$. Since period $T = 2\pi r / v = 2\pi r \sqrt{r/\mu} = 2\pi\sqrt{r^3/\mu}$, squaring yields $T^2 = \frac{4\pi^2}{\mu}r^3$!

### 20.1.2 Orbital elements (apogee, perigee, eccentricity, inclination) and velocity/period derivations

An elliptical orbit in 3D space is fully specified by the **six classical Keplerian orbital elements**, the most essential of which for link engineering are:
- **Semi-major axis ($a$):** Half the longest diameter of the ellipse; uniquely determines orbital period $T$ and total specific orbital energy $\mathcal{E} = -\frac{\mu}{2a}$.
- **Eccentricity ($e \in [0, 1)$):** Measures deviation from a circle: $e = \frac{\sqrt{a^2 - b^2}}{a}$, where $b$ is the semi-minor axis ($e = 0$ is a circular orbit).
- **Apogee ($r_a$) & Perigee ($r_p$):** Maximum and minimum geocentric distances from Earth's center:
  $$r_a = a(1 + e), \qquad r_p = a(1 - e) \implies a = \frac{r_a + r_p}{2}, \qquad e = \frac{r_a - r_p}{r_a + r_p}$$
  *(Careful! Apogee/perigee **altitudes** above Earth's surface are $h_a = r_a - R_E$ and $h_p = r_p - R_E$—never forget to add $R_E = 6{,}378\text{ km}$ when computing $a$!)*
- **Inclination ($i \in [0^\circ, 180^\circ]$):** Angle between the orbital plane and Earth's equatorial plane ($i = 0^\circ$: equatorial orbit; $i = 90^\circ$: polar orbit; $0^\circ < i < 90^\circ$: prograde; $90^\circ < i < 180^\circ$: retrograde).
- *(The remaining three elements—Right Ascension of Ascending Node $\Omega$, Argument of Perigee $\omega$, and True/Mean Anomaly $\nu$—orient the ellipse in inertial space and locate the spacecraft along it.)*

#### Vis-Viva Equation (Orbital Velocity at Any Radius $r$)
By conservation of mechanical energy $\frac{1}{2}v^2 - \frac{\mu}{r} = -\frac{\mu}{2a}$, the instantaneous speed of a satellite at geocentric radius $r$ is:
$$v(r) = \sqrt{\mu\left(\frac{2}{r} - \frac{1}{a}\right)}$$
- For a **circular orbit** ($r = a$): $v = \sqrt{\frac{\mu}{r}}$ (higher orbits move **slower**!).
- At **perigee** ($r_p = a(1-e)$): $v_p = \sqrt{\frac{\mu}{a}\frac{1+e}{1-e}}$ (maximum speed).
- At **apogee** ($r_a = a(1+e)$): $v_a = \sqrt{\frac{\mu}{a}\frac{1-e}{1+e}}$ (minimum speed).

### 20.1.3 Geostationary Earth Orbit (GEO: altitude $35{,}786\text{ km}$, round-trip delay $\approx 240\text{–}280\text{ ms}$) vs. MEO and LEO constellations

A **Geostationary Earth Orbit (GEO)** is a special **circular ($e = 0$), equatorial ($i = 0^\circ$), prograde** orbit whose orbital period matches Earth's **sidereal rotation period** (rotation relative to distant stars—NOT the 24-hour solar day!):
$$T_{\text{sid}} = 23\text{ h } 56\text{ m } 4.09\text{ s} = 86{,}164.09\text{ s}$$
Let us compute the exact GEO orbital radius $r_{\text{GEO}}$ and altitude $h_{\text{GEO}}$ directly from Kepler's Third Law:
$$r_{\text{GEO}} = \left(\frac{\mu\, T_{\text{sid}}^2}{4\pi^2}\right)^{1/3} = \left(\frac{3.986004\times 10^5 \times (86{,}164.09)^2}{39.47842}\right)^{1/3} = \mathbf{42{,}164.2\text{ km}}$$
$$h_{\text{GEO}} = r_{\text{GEO}} - R_E = 42{,}164.2 - 6{,}378.1 = \mathbf{35{,}786\text{ km}}$$
Circular velocity in GEO: $v_{\text{GEO}} = \sqrt{\mu / r_{\text{GEO}}} = \mathbf{3.075\text{ km/s}}$.

**Why GEO is magical—and its fatal latency cost:**
- Because the satellite orbits eastward at the exact angular velocity of Earth's surface, it appears **motionless in the sky**! Ground dishes can be bolted rigidly in one direction (no expensive motor tracking), Doppler shift is nearly zero, and just **3 GEO satellites spaced $120^\circ$ apart** cover almost the entire inhabited globe (between $\pm 75^\circ$ latitude, excluding the extreme poles).
- **Round-Trip Propagation Delay:** One-way slant range $d$ varies from $35{,}786\text{ km}$ (directly overhead, sub-satellite point) to $41{,}679\text{ km}$ (at $0^\circ$ horizon). Thus one-way earth-to-satellite-to-earth hop time is $2d/c \approx \mathbf{239\text{–}278\text{ ms}}$ (so a full two-way conversational TCP/voice round-trip across two hops takes **$\sim 500\text{–}560\text{ ms}$**!), causing noticeable voice echo and hurting latency-sensitive gaming/real-time control.

| Orbit Class | Altitude $h$ | Orbital Period $T$ | One-Way Hop Delay | Satellites for Global Coverage | Primary Strengths & Applications |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **LEO** (Low Earth) | $300\text{–}2{,}000\text{ km}$ | $90\text{–}125\text{ min}$ | **$5\text{–}25\text{ ms}$** | $40\text{–}4{,}000+$ (mega-constellations) | Low latency, low FSPL, handheld/broadband (Starlink, OneWeb, Iridium); high Doppler & frequent handoffs |
| **MEO** (Medium Earth) | $2{,}000\text{–}20{,}000\text{ km}$ | $2\text{–}12\text{ hr}$ | $50\text{–}130\text{ ms}$ | $12\text{–}32$ | Balance of latency & coverage; GNSS (GPS at $20{,}200\text{ km}$), O3b broadband ($8{,}062\text{ km}$) |
| **GEO** (Geostationary) | **$35{,}786\text{ km}$** | $23\text{ h } 56\text{ m}$ | **$240\text{–}280\text{ ms}$** | **$3$** (non-polar) | Fixed ground dishes, massive broadcast footprint; DTH TV, weather, maritime/backhaul |
| **HEO** (Molniya/Tundra) | $500\text{–}40{,}000\text{ km}$ ($e \approx 0.74, i = 63.4^\circ$) | $12\text{ hr}$ | Variable | $3$ (per hemisphere) | High-elevation coverage over extreme northern/polar latitudes (long dwell at apogee) |

![Figure 20.1](./assets/Figure-20.1.png)
> *Figure 20.1: (a) Elliptical Keplerian orbit illustrating Earth at one focus, semi-major axis $a$, perigee $r_p$, apogee $r_a$, and orbital inclination $i$; (b) Scale comparison of LEO, MEO, and GEO altitudes and footprint coverage.*

### 20.1.4 Earth-station look angles (elevation and azimuth), eclipse periods, and sun transit outages

To aim a directional parabolic dish from an Earth station at latitude $\phi_e$ and longitude $\lambda_e$ toward a GEO satellite parked at equatorial longitude $\lambda_s$ (with longitude difference $\Delta\lambda = \lambda_e - \lambda_s$), we compute two spherical-geometry **look angles**:

1. **Central Angle ($\gamma$):** Geocentric angle between the Earth station and the sub-satellite point on the equator:
   $$\cos\gamma = \cos\phi_e \cos(\Delta\lambda)$$
2. **Slant Range ($d$):** Distance from Earth station to satellite via Law of Cosines:
   $$d = \sqrt{R_E^2 + r_{\text{GEO}}^2 - 2 R_E r_{\text{GEO}}\cos\gamma} = r_{\text{GEO}}\sqrt{1 + \left(\frac{R_E}{r_{\text{GEO}}}\right)^2 - 2\left(\frac{R_E}{r_{\text{GEO}}}\right)\cos\gamma}$$
   (Note $R_E / r_{\text{GEO}} \approx 0.15127$.)
3. **Elevation Angle ($E$):** Angle above the local horizontal plane ($E$ must exceed a minimum mask of $5^\circ\text{–}10^\circ$ to avoid severe ground-clutter noise and huge slant atmospheric attenuation):
   $$E = \arctan\left(\frac{\cos\gamma - R_E/r_{\text{GEO}}}{\sin\gamma}\right)$$
   *(Visibility limit $E = 0^\circ$ occurs at $\gamma_{\max} = \arccos(0.15127) = 81.3^\circ$—confirming GEO cannot reach latitudes beyond $\pm 81.3^\circ$!)*
4. **Azimuth Angle ($A$):** Compass heading measured clockwise from true North ($0^\circ$ to $360^\circ$), computed via the intermediate angle $\alpha = \arctan\left(\frac{\tan|\Delta\lambda|}{\sin|\phi_e|}\right)$ and adjusted by hemisphere quadrant (e.g., Northern Hemisphere with satellite to the West: $A = 180^\circ + \alpha$; satellite to the East: $A = 180^\circ - \alpha$).

#### Two Periodic Astronomical Hazards for GEO Satellites
- **Solar Eclipse (Equinox Periods):** Because Earth's rotational axis tilts $23.4^\circ$ relative to the ecliptic plane, for most of the year a GEO satellite passes well above or below Earth's shadow. However, for $\sim 21$ days before and after the **vernal (March 21) and autumnal (September 23) equinoxes** ($\sim 42$ days each, twice a year), the satellite passes directly through Earth's shadow around local satellite midnight for up to **$\approx 70\text{ minutes/day}$**! During eclipse, solar arrays produce zero power, so onboard lithium-ion batteries must run the entire payload.
- **Sun Transit (Solar) Outage:** Near the exact same spring and autumn equinoxes (around local solar noon), the **Sun moves directly behind the GEO satellite** inside the Earth-station dish's main beam! Because the Sun is a blazing broadband microwave blackbody ($T_{\text{sun}} \approx 10{,}000\text{–}20{,}000\text{ K}$ at C/Ku-band), sky noise temperature spikes by $10\text{–}20\text{ dB}$, blinding the downlink receiver for **$5\text{–}15\text{ minutes/day}$** over $\sim 5\text{–}7$ consecutive days.

![Figure 20.2](./assets/Figure-20.2.png)
> *Figure 20.2: Earth-station look-angle geometry depicting geocentric angle $\gamma$, slant range $d$, elevation angle $E$, and azimuth angle $A$, together with the equinox alignment causing GEO solar eclipses and sun transit outages.*

---

## 20.2 Satellite Subsystems and Frequency Allocations

### 20.2.1 Space segment: attitude/orbit control (station keeping), solar power, thermal control, TT&C, and bent-pipe vs. regenerative transponders

A communications satellite consists of two functional halves: the **spacecraft bus** (keeping the satellite alive and pointed) and the **communications payload** (transponders + antennas).

#### Spacecraft Bus Subsystems
1. **Attitude & Orbit Control Subsystem (AOCS) / Station Keeping:**
   - **Attitude control** keeps the high-gain antennas pointed at Earth within $\pm 0.05^\circ$ using Earth/Sun/star sensors plus reaction wheels and thrusters (three-axis stabilized or spin-stabilized).
   - **Station keeping** fires periodic thrusters (chemical or electric ion/Hall-effect propulsion) to hold a GEO spacecraft inside its assigned orbital box ($\pm 0.05^\circ$ to $\pm 0.1^\circ$): **East–West station keeping** counters Earth's triaxial equatorial ellipticity; **North–South station keeping** (which consumes $\sim 90\%$ of lifetime propellant!) counters lunar and solar gravitational pull that drifts inclination $i$ by $\sim 0.85^\circ/\text{year}$. Propellant depletion normally sets a GEO satellite's **15-year operational lifetime**!
2. **Electrical Power Subsystem (EPS):** Silicon or high-efficiency multi-junction GaAs solar wings generate $5\text{–}20\text{ kW}$, paired with rechargeable Li-ion batteries for equinox eclipses.
3. **Thermal Control Subsystem:** Space alternates between blazing $+150^\circ\text{C}$ direct sunlight and $-150^\circ\text{C}$ shadow while TWTAs dissipate kilowatts of heat. Multi-layer insulation (MLI), heat pipes, louvers, and optical solar reflectors stabilize electronics around $0^\circ\text{–}40^\circ\text{C}$.
4. **Telemetry, Tracking, and Command (TT&C):** Dedicated omnidirectional command/health link monitoring bus temperatures, battery voltages, and thruster status, performing range tracking, and accepting encrypted orbit/reconfiguration commands from ground control.

#### Communications Payload: Bent-Pipe vs. Regenerative Transponders
A satellite payload divides its wide allocated spectrum (e.g., $500\text{ MHz}$) into separate **$36\text{ MHz}$ or $72\text{ MHz}$ transponder channels**:
- **Bent-Pipe (Transparent) Transponder:** Receives the weak uplink RF signal (e.g., $6\text{ GHz}$), amplifies it with a Low-Noise Amplifier (LNA), **frequency-translates** it to a distinct downlink band (e.g., $4\text{ GHz}$, using a $2.225\text{ GHz}$ LO—mandatory so the $100\text{ W}$ transmit output does not deafen the $-100\text{ dBm}$ receiver input!), splits channels via an Input Multiplexer (IMUX), boosts each channel in a **TWTA** or Solid-State Power Amplifier (SSPA), recombines via an Output Multiplexer (OMUX), and retransmits. *Pro:* Simple, reliable, completely modulation-agnostic (upgrade ground modems anytime!). *Con:* Amplifies and forwards uplink noise + interference straight into the downlink!
- **Regenerative (On-Board Processing, OBP) Transponder:** Demodulates and FEC-decodes the uplink all the way down to baseband bits on the satellite, performs on-board packet switching/beam routing, then re-encodes and re-modulates a clean noise-free downlink! *Pro:* **Decouples uplink noise from downlink noise** (saving $\sim 3\text{ dB}$ in link budget) and enables inter-satellite links (ISLs). *Con:* Higher mass, power, radiation-hardening cost, and locked-in modulation standards.

```mermaid
flowchart LR
    UP["Uplink RF<br/>(e.g. 14 GHz)"] --> LNA["Wideband<br/>LNA"]
    LNA --> MIX["Frequency<br/>Translator<br/>(Downconvert)"]
    MIX --> IMUX["IMUX<br/>(Channel Filter)"]
    IMUX --> TWTA["TWTA / SSPA<br/>(High-Power Amp)"]
    TWTA --> OMUX["OMUX<br/>(Combiner)"]
    OMUX --> DN["Downlink RF<br/>(e.g. 12 GHz)"]
```

### 20.2.2 Microwave frequency bands (L, S, C, X, Ku, Ka) and trade-offs between antenna size and rain attenuation

Why does every satellite band pair a **higher uplink frequency** with a **lower downlink frequency** (e.g., $6/4\text{ GHz}$ C-band, $14/12\text{ GHz}$ Ku-band, $30/20\text{ GHz}$ Ka-band)? Two physical reasons:
1. **Free-Space Path Loss & Rain Attenuation increase with frequency** ($\text{FSPL} \propto f^2$, rain loss rises steeply above $10\text{ GHz}$). Ground stations have unlimited grid power and giant dishes to overcome heavier uplink loss, whereas power-starved satellites desperately need the lower-loss frequency on the downlink!
2. **Antenna Gain scales as $G = \eta_a\left(\frac{\pi D}{\lambda}\right)^2 \propto f^2$:** For fixed spacecraft dish diameter $D$, higher frequency produces narrower spot beams—and higher uplink frequency gives tighter rejection of adjacent-satellite uplink interference.

| Band | Typical Uplink / Downlink | Bandwidth Available | Rain Fade Severity | Antenna Size & Primary Applications |
| :---: | :---: | :---: | :---: | :--- |
| **L-band** | $1.6 / 1.5\text{ GHz}$ | Narrow | Negligible | Small omni/handheld; GPS/GNSS, Iridium/Inmarsat mobile voice & maritime |
| **S-band** | $2.2 / 2.0\text{ GHz}$ | Narrow | Negligible | Small; NASA TDRSS, satellite radio (SiriusXM), mobile/IoT |
| **C-band** | **$6 / 4\text{ GHz}$** | $500\text{ MHz}$ | Very low ($<1\text{ dB}$) | Large ground dish ($2.4\text{–}4.5\text{ m}$); tropical monsoon regions, broadcast backhaul (shares spectrum with terrestrial microwave) |
| **X-band** | $8 / 7\text{ GHz}$ | $500\text{ MHz}$ | Low | Medium; military & government secure communications, deep-space telemetry |
| **Ku-band** | **$14 / 12\text{ GHz}$** | $500\text{–}1000\text{ MHz}$ | Moderate ($3\text{–}10\text{ dB}$) | Compact rooftop dish ($0.45\text{–}1.2\text{ m}$); DTH satellite TV, VSAT, Starlink user links |
| **Ka-band** | **$30 / 20\text{ GHz}$** | Wide ($2\text{–}3.5\text{ GHz}$) | Severe ($10\text{–}25\text{ dB}$) | Very small spot beams ($0.6\text{ m}$); High-Throughput Satellites (HTS), broadband gateways (needs adaptive coding/power control) |

---

## 20.3 Satellite Link Budget Analysis

### 20.3.1 Uplink and downlink equations: EIRP, Free-Space Path Loss, atmospheric/rain attenuation, and Earth-station Figure of Merit ($G/T$)

Building directly on Chapter 12's RF link budget, a satellite link must quantify signal power against thermal noise over a $38{,}000\text{ km}$ path. Recall the fundamental terms:
- **Effective Isotropic Radiated Power ($\text{EIRP}$):** $\text{EIRP} = P_t G_t$, or in dBW: $\text{EIRP}_{\text{dBW}} = P_{t,\text{dBW}} + G_{t,\text{dBi}} - L_{\text{tx,dB}}$.
- **Free-Space Path Loss ($\text{FSPL}$):**
  $$\text{FSPL}_{\text{dB}} = 20\log_{10}\left(\frac{4\pi d}{\lambda}\right) = 92.45 + 20\log_{10}(d_{\text{km}}) + 20\log_{10}(f_{\text{GHz}})$$
  Check the staggering scale at GEO ($d = 38{,}500\text{ km}$, Ku-band $f = 12\text{ GHz}$):
  $$\text{FSPL} = 92.45 + 20\log_{10}(38{,}500) + 20\log_{10}(12) = 92.45 + 91.71 + 21.58 = \mathbf{205.74\text{ dB}}$$
- **Additional Propagation & Implementation Losses ($L_{\text{misc}}$):** Atmospheric gaseous absorption ($\text{O}_2, \text{H}_2\text{O}$), **rain attenuation ($L_{\text{rain}}$)**, antenna depointing loss, polarization mismatch, and waveguide feeder loss.
- **Receiver Figure of Merit ($G/T$):** Because a satellite receiving system combines a high-gain dish ($G_r$) with an ultra-low-noise LNA (system noise temperature $T_{\text{sys}} = T_{\text{ant}} + T_e$), engineers bundle both into one single quality metric expressed in **$\text{dB/K}$**:
  $$\left(\frac{G}{T}\right)_{\text{dB/K}} = G_{r,\text{dBi}} - 10\log_{10}(T_{\text{sys, K}})$$
  *(Watch out for **rain noise degradation**: rain does not merely attenuate the carrier by $L_{\text{rain}}$ dB—because rain is a warm absorber at physical temperature $T_m \approx 275\text{ K}$, it also radiates thermal noise into the dish, raising $T_{\text{ant}}$ by $T_m(1 - 1/L_{\text{rain,lin}})$ and causing a **double hit** to downlink $C/N_0$!)*

### 20.3.2 Carrier-to-Noise-Density ratio $(C/N_0)$ in dB-Hz and flux density / input back-off (IBO) of TWTA transponders

Dividing received carrier power $C = \frac{\text{EIRP}\cdot G_r}{\text{FSPL}\cdot L_{\text{misc}}}$ by single-sided thermal noise PSD $N_0 = k_B T_{\text{sys}}$ (where Boltzmann's constant $k_B = 1.38065 \times 10^{-23}\text{ J/K}$, so $10\log_{10} k_B = \mathbf{-228.6\text{ dBW/(K}\cdot\text{Hz)}}$) yields the **Master Satellite Link Equation** (valid for both uplink and downlink):

> [!important] Master Satellite Link Equation — $(C/N_0)$ in dB-Hz
> $$\left(\frac{C}{N_0}\right)_{\text{dB-Hz}} = \text{EIRP}_{\text{dBW}} - \text{FSPL}_{\text{dB}} - L_{\text{misc,dB}} + \left(\frac{G}{T}\right)_{\text{dB/K}} + 228.6$$
> Converting to Carrier-to-Noise Ratio ($C/N$, in dB) over noise bandwidth $B$ and bit-energy-to-noise-density ($E_b/N_0$, in dB) at information bit rate $R_b$:
> $$\left(\frac{C}{N}\right)_{\text{dB}} = \left(\frac{C}{N_0}\right)_{\text{dB-Hz}} - 10\log_{10}(B_{\text{Hz}}), \qquad \left(\frac{E_b}{N_0}\right)_{\text{dB}} = \left(\frac{C}{N_0}\right)_{\text{dB-Hz}} - 10\log_{10}(R_{b,\text{bps}})$$

#### Saturation Flux Density ($\Psi_{\text{sat}}$) and TWTA Input/Output Back-Off (IBO / OBO)
A satellite **Traveling-Wave Tube Amplifier (TWTA)** achieves highest DC-to-RF power efficiency right at its **saturation point**, driven by a specified uplink power flux density $\Psi_{\text{sat}}$ ($\text{dBW/m}^2$) at the satellite antenna:
$$\Psi\text{ [dBW/m}^2\text{]} = \text{EIRP}_{U,\text{dBW}} - 10\log_{10}(4\pi d^2) - L_{\text{misc,dB}}$$
However, a TWTA is strongly **nonlinear** near saturation (exhibiting AM-to-AM amplitude compression and AM-to-PM phase distortion). When **multiple FDMA carriers** share one TWTA simultaneously, driving it near saturation generates severe **third-order intermodulation products ($2f_1 - f_2$, $f_1 + f_2 - f_3$)** that spill straight into neighboring channels!

To keep intermodulation noise tolerable, operators intentionally reduce uplink drive below saturation by the **Input Back-Off ($\text{IBO} > 0\text{ dB}$)**, which reduces satellite downlink transmit power below saturated EIRP by a smaller **Output Back-Off ($\text{OBO} > 0\text{ dB}$, typically $\text{OBO} \approx \text{IBO} - 4\text{ to }5\text{ dB}$)**:
$$\text{EIRP}_{D,\text{op}} = \text{EIRP}_{D,\text{sat}} - \text{OBO}$$
$$\left(\frac{C}{N_0}\right)_U = \Psi_{\text{sat}} - \text{IBO} + \left(\frac{G}{T}\right)_{\text{sat}} - 10\log_{10}\left(\frac{4\pi}{\lambda_U^2}\right) + 228.6$$
*(where $A_{\text{iso}} = \frac{\lambda_U^2}{4\pi}$ is the effective aperture of a $0\text{ dBi}$ isotropic antenna!)*

![Figure 20.3](./assets/Figure-20.3.png)
> *Figure 20.3: Bent-pipe satellite transponder block diagram and nonlinear TWTA input-output power transfer characteristic illustrating the saturation point, Input Back-Off (IBO), Output Back-Off (OBO), and intermodulation distortion growth near saturation.*

### 20.3.3 Combined overall uplink + downlink performance: $\left(\frac{C}{N_0}\right)_{\text{total}}^{-1} = \left(\frac{C}{N_0}\right)_U^{-1} + \left(\frac{C}{N_0}\right)_D^{-1} + \left(\frac{C}{I_0}\right)^{-1}$

In a **bent-pipe transponder**, the satellite amplifies both the desired uplink carrier $C_U$ AND the uplink receiver thermal noise $N_{0,U}$ by the exact same gain $G_{\text{sat}}$, plus adds intermodulation noise $I_0$ from the TWTA, before the downlink path adds Earth-station receiver noise $N_{0,D}$.

Let us **derive** the exact total Carrier-to-Noise-Density ratio! At the Earth-station demodulator:
- Received signal power: $C_{\text{tot}} = \alpha_D C_U$ (where $\alpha_D$ is the net gain/loss from satellite input to Earth-station demodulator).
- Total received noise PSD: $N_{0,\text{tot}} = \alpha_D N_{0,U} + N_{0,D} + \alpha_D I_{0,\text{IM}}$.

Taking the reciprocal $(N_0 / C)_{\text{total}}$ separates cleanly into a sum of linear reciprocals:
$$\frac{N_{0,\text{tot}}}{C_{\text{tot}}} = \frac{\alpha_D N_{0,U} + N_{0,D} + \alpha_D I_{0,\text{IM}}}{\alpha_D C_U} = \frac{N_{0,U}}{C_U} + \frac{N_{0,D}}{C_D} + \frac{I_{0,\text{IM}}}{C_U}$$

> [!important] Key Result — Combined End-to-End Bent-Pipe $(C/N_0)_{\text{total}}$
> $$\left(\frac{C}{N_0}\right)_{\text{total}}^{-1} = \left(\frac{C}{N_0}\right)_U^{-1} + \left(\frac{C}{N_0}\right)_D^{-1} + \left(\frac{C}{I_0}\right)^{-1}$$
> *(All quantities inside this reciprocal formula MUST be in **linear ratios**, NEVER in dB!)*

**Critical engineering takeaway:** Just like resistors in parallel, the overall $(C/N_0)_{\text{total}}$ is **always strictly worse than the weakest link**! Typically, GEO links are **downlink-limited** because spacecraft transmit power and dish size are far smaller than Earth stations: if $(C/N_0)_U$ is $10\text{ dB}$ stronger than $(C/N_0)_D$, the uplink degrades overall $(C/N_0)_{\text{total}}$ by only $0.41\text{ dB}$ ($10\log_{10}(1 + 0.1)$).

![Figure 20.4](./assets/Figure-20.4.png)
> *Figure 20.4: End-to-end GEO satellite uplink and downlink power/noise budget cascade showing EIRP, $>205\text{ dB}$ FSPL, rain fade, $G/T$, and reciprocal combination of $(C/N_0)_U$, $(C/N_0)_D$, and $(C/I_0)$ into $(C/N_0)_{\text{total}}$.*

### 20.3.4 Worked end-to-end GEO Ku-band satellite link budget numerical design

#### Worked Example 20.1 (Complete GEO Ku-Band Digital Video/Data Link Budget)
Design and verify a single-carrier Ku-band GEO digital satellite link (QPSK with rate-$3/4$ LDPC coding carrying net information bit rate $R_b = 20\text{ Mbps}$, requiring minimum $(E_b/N_0)_{\text{req}} = 5.5\text{ dB}$ for quasi-error-free BER $= 10^{-8}$) over slant range $d = 38{,}500\text{ km}$:

- **Uplink ($f_U = 14.25\text{ GHz}$):** Earth-station $\text{EIRP}_U = 74.0\text{ dBW}$; uplink atmospheric + rain + pointing loss $L_U = 3.5\text{ dB}$; satellite $(G/T)_{\text{sat}} = +2.0\text{ dB/K}$.
- **Downlink ($f_D = 12.0\text{ GHz}$):** Satellite operating $\text{EIRP}_D = 51.0\text{ dBW}$ (already includes OBO); downlink atmospheric + rain + pointing loss $L_D = 3.0\text{ dB}$; receiving VSAT Earth-station $(G/T)_{\text{ES}} = +19.5\text{ dB/K}$.
- **Intermodulation:** Single-carrier TDMA/SCPC near saturation, negligible $(C/I_0 \to \infty)$.

Compute: (1) $\text{FSPL}_U$ and $(C/N_0)_U$; (2) $\text{FSPL}_D$ and $(C/N_0)_D$; (3) combined $(C/N_0)_{\text{total}}$; and (4) achieved $(E_b/N_0)$ and link margin!

**Solution:**
1. **Uplink Budget ($14.25\text{ GHz}$):**
   $$\text{FSPL}_U = 92.45 + 20\log_{10}(38{,}500) + 20\log_{10}(14.25) = 92.45 + 91.71 + 23.08 = \mathbf{207.24\text{ dB}}$$
   $$\left(\frac{C}{N_0}\right)_U = 74.0 - 207.24 - 3.5 + 2.0 + 228.6 = \mathbf{93.86\text{ dB-Hz}}$$
   Linear value: $(C/N_0)_{U,\text{lin}} = 10^{9.386} = 2.432 \times 10^9\text{ Hz}$.

2. **Downlink Budget ($12.0\text{ GHz}$):**
   $$\text{FSPL}_D = 92.45 + 20\log_{10}(38{,}500) + 20\log_{10}(12.0) = 92.45 + 91.71 + 21.58 = \mathbf{205.74\text{ dB}}$$
   $$\left(\frac{C}{N_0}\right)_D = 51.0 - 205.74 - 3.0 + 19.5 + 228.6 = \mathbf{90.36\text{ dB-Hz}}$$
   Linear value: $(C/N_0)_{D,\text{lin}} = 10^{9.036} = 1.086 \times 10^9\text{ Hz}$.

3. **Combined Overall $(C/N_0)_{\text{total}}$ (convert to linear reciprocals!):**
   $$\left(\frac{C}{N_0}\right)_{\text{total}}^{-1} = \frac{1}{2.432\times 10^9} + \frac{1}{1.086\times 10^9} = (0.4112 + 0.9208)\times 10^{-9} = 1.332\times 10^{-9}\text{ Hz}^{-1}$$
   $$\left(\frac{C}{N_0}\right)_{\text{total,lin}} = 7.508 \times 10^8\text{ Hz} \implies \left(\frac{C}{N_0}\right)_{\text{total}} = 10\log_{10}(7.508\times 10^8) = \mathbf{88.76\text{ dB-Hz}}$$
   *(Sanity check: $88.76\text{ dB-Hz}$ is $1.60\text{ dB}$ below the weaker downlink $90.36\text{ dB-Hz}$—exactly matching $10\log_{10}(1 + 10^{-3.5/10}) = 1.60\text{ dB}$!)*

4. **Achieved $E_b/N_0$ and Link Margin ($R_b = 20\text{ Mbps} \implies 10\log_{10}(2\times 10^7) = 73.01\text{ dB-Hz}$):**
   $$\left(\frac{E_b}{N_0}\right)_{\text{achieved}} = 88.76 - 73.01 = \mathbf{15.75\text{ dB}}$$
   $$\text{Link Margin} = 15.75 - 5.50 = \mathbf{+10.25\text{ dB}}$$
   **Verdict:** The link closes comfortably with **$10.25\text{ dB}$ of additional margin** above the $3\text{ dB}$ baseline rain allowance!

---

## 20.4 Satellite Multiple Access Schemes

A single $36\text{ MHz}$ or $72\text{ MHz}$ GEO transponder covers an entire continent and must be shared cleanly among dozens or thousands of geographically dispersed Earth stations.

### 20.4.1 FDMA (SCPC/MCPC) and transponder intermodulation back-off penalty

In **Frequency-Division Multiple Access (FDMA)**, the transponder bandwidth is carved into non-overlapping frequency slices separated by **guard bands** (accounting for oscillator drift and filter roll-off), with each Earth station transmitting continuously on its assigned carrier(s):
- **SCPC (Single Channel Per Carrier):** Each voice/data channel gets its own narrowband carrier (flexible for thin-route rural/maritime links).
- **MCPC (Multiple Channels Per Carrier):** A hub multiplexes many TDM channels onto one wideband carrier (used in DTH broadcast TV).

**Critical FDMA Drawback — The TWTA Back-Off Penalty:** Because multiple carriers pass simultaneously through the nonlinear satellite TWTA, operators must apply heavy **IBO ($6\text{–}10\text{ dB}$) and OBO ($3\text{–}5\text{ dB}$)** to suppress third-order intermodulation products! Cutting downlink power by $4\text{–}5\text{ dB}$ throws away **$60\%\text{–}70\%$ of the satellite's precious RF output power**, slashing multi-carrier transponder throughput relative to single-carrier operation.

### 20.4.2 TDMA frame structure (reference burst, guard time, preamble), frame efficiency, and single-carrier full-power operation

**Time-Division Multiple Access (TDMA)** solves the TWTA back-off problem completely: **only ONE Earth station transmits at a time**, occupying the **entire transponder bandwidth** in short high-speed digital bursts repeating every **TDMA frame duration $T_F$** (typically $2\text{–}20\text{ ms}$).

#### Key Advantage: Zero Intermodulation Back-Off!
Because only a **single modulated carrier** enters the satellite TWTA at any instant, **intermodulation products vanish**, allowing the TWTA to run **at or near full saturation ($\text{OBO} \approx 0\text{–}1\text{ dB}$)**—reclaiming $3\text{–}5\text{ dB}$ of extra downlink power!

#### TDMA Frame Structure and Efficiency ($\eta_F$)
Each periodic frame of duration $T_F$ (or total frame bits $N_F = R_T T_F$ at burst rate $R_T$) contains:
1. **Reference Burst(s) ($N_R$ bursts, each $b_R$ bits):** Transmitted by a master reference station to establish network timing synchronization (start-of-frame marker) and burst-time-plan coordination.
2. **Traffic Bursts ($N_T$ bursts):** One or more bursts per active Earth station. Because every burst arrives from a different distant transmitter with an independent carrier phase and clock, **every burst must start with a Preamble ($b_P$ bits)** containing:
   - **Carrier & Bit Timing Recovery (CBR/BTR):** Unmodulated/alternating pattern to lock receiver PLL and symbol clock.
   - **Unique Word (UW):** High-autocorrelation sync pattern marking exact byte/frame start.
   - **Station ID / Control / Orderwire** bits.
3. **Guard Time ($T_G$, equivalent to $b_G = R_T T_G$ bits between every pair of bursts):** Short silent gap preventing adjacent bursts from colliding due to slight timing/range-tracking errors.

The **TDMA Frame Efficiency ($\eta_F$)** is the fraction of frame time carrying useful payload traffic:

> [!important] Key Formula — TDMA Frame Efficiency
> $$\eta_F = 1 - \frac{t_{\text{overhead}}}{T_F} = 1 - \frac{N_R(b_R + b_G) + N_T(b_P + b_G)}{R_T\, T_F}$$
> Typical commercial satellite TDMA systems achieve **$\eta_F \approx 90\%\text{–}96\%$** by making $T_F$ long enough relative to preamble/guard durations (trading slightly higher buffering latency for higher efficiency).
> *Drawback:* Every Earth station must transmit at huge peak burst power ($N_T\times$ its average rate!) and maintain microsecond-level satellite range-delay synchronization.

#### Worked Example 20.2 (TDMA Frame Efficiency & Capacity)
A GEO satellite TDMA transponder operates at burst rate $R_T = 60\text{ Mbps}$ with frame duration $T_F = 2\text{ ms}$. Each frame contains $2$ reference bursts (each $300\text{ bits}$) and $14$ traffic bursts, each carrying a preamble of $280\text{ bits}$. Every burst (both reference and traffic) is followed by a guard time of $1.5\ \mu\text{s}$. Calculate: (1) total overhead bits per frame; (2) TDMA frame efficiency $\eta_F$; and (3) number of $64\text{ kbps}$ PCM voice channels the transponder supports.

**Solution:**
1. **Bits per frame and guard bits:**
   - Total bits per frame: $N_F = R_T T_F = (60 \times 10^6)(2 \times 10^{-3}) = \mathbf{120{,}000\text{ bits}}$.
   - Guard bits per burst: $b_G = R_T T_G = (60 \times 10^6)(1.5 \times 10^{-6}) = \mathbf{90\text{ bits}}$.
   - Total bursts per frame: $N_R + N_T = 2 + 14 = 16$ bursts $\implies$ total guard bits $= 16 \times 90 = 1{,}440\text{ bits}$.
   - Reference burst overhead: $2 \times 300 = 600\text{ bits}$.
   - Traffic preamble overhead: $14 \times 280 = 3{,}920\text{ bits}$.
   - Total overhead bits: $b_{\text{OH}} = 1{,}440 + 600 + 3{,}920 = \mathbf{5{,}960\text{ bits}}$.
2. **TDMA Frame Efficiency:**
   $$\eta_F = 1 - \frac{5{,}960}{120{,}000} = 1 - 0.04967 = \mathbf{95.03\%}$$
3. **Number of $64\text{ kbps}$ voice channels:**
   Effective payload rate: $R_{\text{eff}} = \eta_F R_T = 0.95033 \times 60\text{ Mbps} = 57.02\text{ Mbps}$.
   $$N_{\text{voice}} = \left\lfloor \frac{57.02 \times 10^6}{64 \times 10^3} \right\rfloor = \mathbf{890\text{ voice channels}}$$

### 20.4.3 CDMA and modern High-Throughput Satellites (HTS) with multi-beam frequency reuse

#### Satellite CDMA (Spread Spectrum Multiple Access)
As analyzed in Chapter 16, **DS-CDMA** allows all Earth stations to transmit simultaneously across the entire transponder bandwidth using distinct pseudorandom spreading codes.
- **Strengths for satellite links:** No strict network-wide burst synchronization needed (unlike TDMA), inherent **anti-jamming and low probability of intercept (LPI)** for military links, graceful degradation under overload, and **low power spectral density (PSD)**—vital for tiny VSAT dishes whose wide beamwidths would otherwise violate ITU adjacent-satellite interference limits!
- **Drawbacks:** Lower aggregate spectral efficiency than optimized TDMA/MF-TDMA unless tight power control is enforced.

#### Modern High-Throughput Satellites (HTS) & Multi-Beam Frequency Reuse
Traditional "wide-beam" GEO satellites illuminated an entire continent with one $500\text{ MHz}$ beam—capping total spacecraft throughput around $1\text{–}2\text{ Gbps}$. Modern **High-Throughput Satellites (HTS)** (e.g., ViaSat-3, Jupiter-3, and LEO phased-array constellations like Starlink) apply **the exact cellular frequency reuse principle from Chapter 18 directly from space!**
- Instead of 1 continent-wide beam, an HTS projects **$100\text{ to }1{,}000+$ razor-sharp Ka-band spot beams** across the ground.
- Adjacent spot beams use a **4-color reuse pattern** (2 frequency sub-bands $\times$ 2 orthogonal circular polarizations: LHCP and RHCP), reusing the exact same spectrum **$25\text{ to }250+$ times** across one satellite!
- Because each tiny spot beam concentrates power onto a much smaller footprint, both satellite EIRP and satellite $G/T$ jump by **$10\text{–}15\text{ dB}$**, enabling high-order **DVB-S2X** adaptive coding & modulation (ACM: QPSK up to 256-APSK with LDPC) and pushing single-satellite capacity past **$500\text{ Gbps–}1\text{ Tbps}$**!

![Figure 20.5](./assets/Figure-20.5.png)
> *Figure 20.5: Comparison of satellite multiple-access schemes: (a) FDMA multi-carrier allocation with guard bands; (b) TDMA frame timing showing reference burst, traffic bursts, preambles, and guard times; (c) High-Throughput Satellite (HTS) 4-color spot-beam frequency/polarization reuse map.*

---

## Chapter 20 Summary & Key Formulas

| Concept | Key Mathematical Expression | Physical Meaning / Exam Note |
| :--- | :--- | :--- |
| **Kepler's Third Law** | $T = 2\pi\sqrt{\dfrac{a^3}{\mu}},\quad \mu = 3.986\times 10^5\text{ km}^3/\text{s}^2$ | $a = (r_a + r_p)/2$; always add $R_E = 6{,}378\text{ km}$ to altitude! |
| **Orbital Velocity (Vis-Viva)** | $v(r) = \sqrt{\mu\left(\dfrac{2}{r} - \dfrac{1}{a}\right)}$ | Circular: $v = \sqrt{\mu/r}$ ($v_{\text{GEO}} = 3.075\text{ km/s}$) |
| **GEO Orbit Parameters** | $h_{\text{GEO}} = 35{,}786\text{ km},\ r_{\text{GEO}} = 42{,}164\text{ km}$ | $T_{\text{sid}} = 86{,}164\text{ s}$; one-way hop delay $240\text{–}280\text{ ms}$ |
| **GEO Look Angles** | $\cos\gamma = \cos\phi_e\cos\Delta\lambda,\ E = \arctan\left(\dfrac{\cos\gamma - R_E/r_{\text{GEO}}}{\sin\gamma}\right)$ | Visibility limit $\gamma_{\max} = 81.3^\circ$ |
| **Free-Space Path Loss** | $\text{FSPL}_{\text{dB}} = 92.45 + 20\log_{10}(d_{\text{km}}) + 20\log_{10}(f_{\text{GHz}})$ | $\approx 196\text{ dB}$ (C-band), $\approx 206\text{ dB}$ (Ku-band) at GEO |
| **Master Link Equation** | $\left(\dfrac{C}{N_0}\right)_{\text{dB-Hz}} = \text{EIRP} - \text{FSPL} - L_{\text{misc}} + \left(\dfrac{G}{T}\right) + 228.6$ | $10\log_{10} k_B = -228.6\text{ dBW/(K}\cdot\text{Hz)}$ |
| **Relation to $E_b/N_0$ & $C/N$** | $\dfrac{E_b}{N_0} = \dfrac{C}{N_0} - 10\log_{10} R_b,\quad \dfrac{C}{N} = \dfrac{C}{N_0} - 10\log_{10} B$ | All terms in dB / dB-Hz |
| **Bent-Pipe Combined Link** | $\left(\dfrac{C}{N_0}\right)_{\text{total}}^{-1} = \left(\dfrac{C}{N_0}\right)_U^{-1} + \left(\dfrac{C}{N_0}\right)_D^{-1} + \left(\dfrac{C}{I_0}\right)^{-1}$ | **Linear ratios only!** Dominated by weakest link (usually DL) |
| **TDMA Frame Efficiency** | $\eta_F = 1 - \dfrac{N_R(b_R + b_G) + N_T(b_P + b_G)}{R_T T_F}$ | Single carrier at full TWTA saturation (zero IM back-off!) |
| **HTS Multi-Beam Reuse** | 4-color reuse ($2\text{ freq} \times 2\text{ pol}$) across $100+$ spot beams | Multiplies throughput to $>500\text{ Gbps}$ per spacecraft |

---

[[INDEX|← Syllabus]] | [[19-Optical-Fiber-Communications|← Previous]] | End → | [[CHEATSHEET|Cheat Sheet]]
