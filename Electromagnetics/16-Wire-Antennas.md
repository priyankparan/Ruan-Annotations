---
subject: "Electromagnetics and Antenna Theory"
topic: 16
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[15-Antenna-Fundamentals|← Previous]] | [[17-Antenna-Arrays|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 16. Wire Antennas

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Wire Antennas))
    Short and Small Dipoles
      Infinitesimal Dipole Uniform Current
      Small Dipole Triangular Current
      Radiation Resistance Directivity Aperture
    Half-Wave and Finite-Length Dipoles
      Sinusoidal Current Distribution
      Far-Field Pattern and Input Impedance
      Full-Wave and Multi-Wavelength Dipoles
    Monopole Antennas
      Quarter-Wave Monopole and Image Theory
      Ground-Plane Effects and Top Loading
    Loop Antennas
      Small Loop Fields and Duality with Dipole
      Large Resonant Loop and Ferrite Loop
    Folded Dipole and Broadband Antennas
      Folded Dipole Mode Decomposition
      Sleeve and Biconical Antennas
      Long Wire V and Rhombic Antennas
      Helical Spiral and Log-Periodic Arrays
    Yagi-Uda Parasitic Array
      Driven Element Reflector and Directors
      Parasitic Coupling Pattern and Design
```

---

## 16.1 Infinitesimal (Short) Dipole

**Wire antennas** are the oldest, simplest, and most versatile family of radiating structures, formed from thin metallic conductors excited by a localized RF feed source. Depending on physical length $l$ relative to wavelength $\lambda$, linear center-fed dipoles are classified into three distinct regimes:
1. **Infinitesimal (Hertzian) Dipole:** $l \le \dfrac{\lambda}{50}$ (uniform current approximation).
2. **Electrically Small Dipole:** $\dfrac{\lambda}{50} < l \le \dfrac{\lambda}{10}$ (linear triangular current approximation).
3. **Finite-Length Dipole (including Half-Wave Dipole):** $l > \dfrac{\lambda}{10}$ (sinusoidal standing-wave current distribution).

### 16.1.1 Current distribution and fields

An **infinitesimal (short) dipole** consists of a thin straight wire of total length $l \le \lambda/50$ aligned symmetrically along the $z$-axis ($-l/2 \le z' \le +l/2$) and center-fed at the origin by a time-harmonic current source of amplitude $I_0$. Because $l \ll \lambda$, spatial phase variation along the wire is negligible, and small end-capacitance plates maintain a **spatially uniform phasor current** along the entire wire length:

$$\mathbf{I}_s(z') = I_0\,\mathbf{a}_z, \qquad -\frac{l}{2} \le z' \le +\frac{l}{2}$$

Evaluating the far-field electric radiation vector $\mathbf{N}(\theta, \phi) = \int_{-l/2}^{+l/2} I_0\,\mathbf{a}_z\,e^{+j\beta z'\cos\theta}\,dz' \approx I_0 l\,\mathbf{a}_z$ (since $\beta l \ll 1$) and applying the universal 4-step far-field recipe from Chapter 15 ($\mathbf{a}_z \cdot \mathbf{a}_\theta = -\sin\theta$) yields the **far-field electric and magnetic field phasors** ($\beta r \gg 1$):

$$E_{\theta s}(r, \theta) = j\frac{\eta_0 \beta I_0 l}{4\pi r}\sin\theta\,e^{-j\beta r}, \qquad H_{\phi s}(r, \theta) = \frac{E_{\theta s}}{\eta_0} = j\frac{\beta I_0 l}{4\pi r}\sin\theta\,e^{-j\beta r}$$

with $E_{rs} \approx 0$, $E_{\phi s} = 0$, $H_{rs} = 0$, and $H_{\theta s} = 0$.

### 16.1.2 Radiation pattern

1. **Normalized Field Pattern:**
   $$F(\theta, \phi) = \frac{|E_{\theta s}(r, \theta)|}{|E_{\theta s}|_{\max}} = \sin\theta$$
2. **Normalized Power Pattern:**
   $$P_n(\theta, \phi) = |F(\theta, \phi)|^2 = \sin^2\theta$$
3. **Pattern Shape & Beamwidth:**
   * Completely independent of azimuth $\phi$ (**omnidirectional** in the horizontal $xy$-plane $\theta = \pi/2$).
   * Zero radiation (**nulls**) along the wire axis ($\theta = 0^\circ$ and $\theta = 180^\circ$).
   * Setting $\sin^2\theta = 0.5 \implies \sin\theta = \pm\frac{1}{\sqrt{2}} \implies \theta_1 = 45^\circ,\ \theta_2 = 135^\circ$, yielding a **Half-Power Beamwidth ($\text{HPBW}$)** of:
     $$\text{HPBW} = 135^\circ - 45^\circ = 90^\circ$$

### 16.1.3 Power, radiation resistance, directivity

1. **Radiation Intensity ($U(\theta, \phi)$):**
   $$U(\theta, \phi) = r^2 S_{\text{avg}}(r, \theta) = \frac{r^2 |E_{\theta s}|^2}{2\eta_0} = \frac{\eta_0}{2}\left(\frac{\beta I_0 l}{4\pi}\right)^2 \sin^2\theta = U_{\max}\sin^2\theta$$
   where $U_{\max} = \dfrac{\eta_0 \pi}{2}\left(\dfrac{l}{\lambda}\right)^2 |I_0|^2$.
2. **Total Radiated Power ($P_{\text{rad}}$):** Integrating $U(\theta, \phi)$ over $4\pi\ \text{sr}$ ($\int_0^\pi \sin^3\theta\,d\theta = 4/3$):
   $$P_{\text{rad}} = \int_0^{2\pi}\int_0^\pi U_{\max}\sin^3\theta\,d\theta\,d\phi = \frac{8\pi}{3}U_{\max} = \frac{\eta_0 \pi}{3}\left(\frac{l}{\lambda}\right)^2 |I_0|^2 \approx 40\pi^2 \left(\frac{l}{\lambda}\right)^2 |I_0|^2 \qquad \left[\text{W}\right]$$
3. **Radiation Resistance ($R_r$):** Equating $P_{\text{rad}} = \frac{1}{2}|I_0|^2 R_r$ in free space ($\eta_0 \approx 120\pi\ \Omega$):
   $$R_r = \frac{2 P_{\text{rad}}}{|I_0|^2} = \frac{2\pi\eta_0}{3}\left(\frac{l}{\lambda}\right)^2 \approx 80\pi^2 \left(\frac{l}{\lambda}\right)^2 \approx 789.6\left(\frac{l}{\lambda}\right)^2 \qquad \left[\Omega\right]$$
4. **Beam Solid Angle ($\Omega_A$) and Maximum Directivity ($D_0$):**
   $$\Omega_A = \frac{P_{\text{rad}}}{U_{\max}} = \frac{8\pi}{3}\ \text{sr} \implies D_0 = \frac{4\pi}{\Omega_A} = \frac{4\pi}{8\pi/3} = 1.5 = 1.76\ \text{dBi}$$

### 16.1.4 Effective length and aperture

1. **Vector Effective Length ($\mathbf{h}_e$):** For a $z$-directed short dipole illuminated by an electric field polarized along $\mathbf{a}_\theta$, the induced open-circuit terminal voltage is $V_{\text{oc}} = E_\theta\,l\sin\theta$, giving:
   $$\mathbf{h}_e(\theta, \phi) = -l\sin\theta\,\mathbf{a}_\theta, \qquad h_{e,\max} = l$$
2. **Maximum Effective Aperture ($A_{em}$):**
   $$A_{em} = \frac{\lambda^2}{4\pi} D_0 = \frac{\lambda^2}{4\pi}(1.5) = \frac{3\lambda^2}{8\pi} \approx 0.1194\,\lambda^2 \qquad \left[\text{m}^2\right]$$

---


![Figure 16.10](./assets/Figure-16.10.png)
> *Figure 16.10: Infinitesimal Hertzian dipole ($dl \ll \lambda$) geometry in spherical $(r, \theta, \phi)$ coordinates and its omnidirectional $\sin^2\theta$ donut radiation pattern.*

## 16.2 Small Dipole

### 16.2.1 Triangular current distribution

In a practical **electrically small center-fed dipole** of total length $\lambda/50 < l \le \lambda/10$ without end-loading capacitive hats, current must vanish identically at the two open wire tips ($z' = \pm l/2$) and peak at the central feed gap ($z' = 0$). Over such a short length, the sinusoidal standing wave is accurately approximated by a **linear triangular current distribution**:

$$\mathbf{I}_s(z') = \begin{cases} I_0\left(1 - \dfrac{2}{l}z'\right)\mathbf{a}_z, & 0 \le z' \le +\dfrac{l}{2} \\[8pt] I_0\left(1 + \dfrac{2}{l}z'\right)\mathbf{a}_z, & -\dfrac{l}{2} \le z' \le 0 \end{cases}$$

Integrating the current moment over the wire length gives:

$$\int_{-l/2}^{+l/2} I_s(z')\,dz' = 2 \int_0^{l/2} I_0\left(1 - \frac{2z'}{l}\right)dz' = \frac{1}{2} I_0 l$$

which is **exactly one-half** the current moment $I_0 l$ of an infinitesimal dipole of the same physical length $l$! Consequently, the far-field components $E_{\theta s}$ and $H_{\phi s}$ have the **exact same $\sin\theta$ angular pattern** and directivity $D_0 = 1.5$ ($1.76\ \text{dBi}$), but **one-half the field amplitude** of a uniform-current dipole of length $l$.

### 16.2.2 Radiation resistance

Because far-field electric and magnetic field amplitudes are halved, radiated power density $S_{\text{avg}} \propto |E_{\theta s}|^2$ and total radiated power $P_{\text{rad}}$ are reduced by a factor of $(1/2)^2 = 1/4$:

$$R_r = \frac{1}{4}\left[80\pi^2\left(\frac{l}{\lambda}\right)^2\right] = 20\pi^2\left(\frac{l}{\lambda}\right)^2 \approx 197.4\left(\frac{l}{\lambda}\right)^2 \qquad \left[\Omega\right] \qquad \left(\frac{\lambda}{50} < l \le \frac{\lambda}{10}\right)$$

> [!warning] Common Pitfall
> **Low $R_r$ and High Capacitive Reactance of Small Dipoles:** A small dipole of length $l = \lambda/10$ has $R_r \approx 20\pi^2(0.1)^2 \approx 1.97\ \Omega$ alongside a very large capacitive input reactance ($X_A \sim -j1000\ \Omega$). Matching such a small antenna to a $50\ \Omega$ line requires a high-$Q$ inductive loading network, resulting in narrow bandwidth and low radiation efficiency $e_{cd} = R_r / (R_r + R_L)$.

![Figure 16.1](./assets/Figure-16.1.png)
> *Figure 16.1: Comparison of current distributions along linear center-fed wire dipoles: (a) uniform current $I(z') = I_0$ on an infinitesimal Hertzian dipole ($l \le \lambda/50$), (b) linear triangular current $I(z') = I_0(1 - 2|z'|/l)$ on an electrically small dipole ($\lambda/50 < l \le \lambda/10$), and (c) sinusoidal standing-wave current $I(z') = I_0\sin[\beta(l/2 - |z'|)]$ on a half-wave dipole ($l = \lambda/2$).*

---

## 16.3 Half-Wave Dipole

The **half-wave dipole** ($l = \lambda/2$) is the fundamental benchmark antenna in RF and antenna engineering: it is the shortest wire dipole that achieves natural **self-resonance** ($X_A \approx 0$) and presents an input resistance ($\approx 73\ \Omega$) closely matched to standard $50\ \Omega$ and $75\ \Omega$ coaxial transmission lines.

### 16.3.1 Sinusoidal current distribution

When a two-wire transmission line is flared open at its end into two collinear arms of length $l/2 = \lambda/4$ each, the open-circuit boundary condition forces the current to vanish at both tips ($z' = \pm l/2$), establishing a **sinusoidal standing-wave current distribution** along $-l/2 \le z' \le +l/2$:

$$\mathbf{I}_s(z') = I_0 \sin\!\left[\beta\left(\frac{l}{2} - |z'|\right)\right]\mathbf{a}_z$$

Setting $l = \lambda/2$ ($\beta l / 2 = \frac{2\pi}{\lambda}\frac{\lambda}{4} = \frac{\pi}{2}$) and using $\sin(\pi/2 - \beta|z'|) = \cos(\beta z')$ simplifies the current profile along a **half-wave dipole** to:

$$\mathbf{I}_s(z') = I_0 \cos(\beta z')\,\mathbf{a}_z, \qquad -\frac{\lambda}{4} \le z' \le +\frac{\lambda}{4}$$

which peaks at $I_0$ at the center feed terminals ($z' = 0$) and drops smoothly to zero at the tips ($z' = \pm\lambda/4$).

### 16.3.2 Field components

**Complete Derivation via the Far-Field Radiation Integral:**
1. Compute the $z$-directed radiation vector $N_z(\theta)$ for $l = \lambda/2$ ($\beta = 2\pi/\lambda$):
   $$N_z(\theta) = \int_{-\lambda/4}^{+\lambda/4} I_0 \cos(\beta z')\,e^{+j\beta z'\cos\theta}\,dz' = 2 I_0 \int_0^{\lambda/4} \cos(\beta z')\cos(\beta z'\cos\theta)\,dz'$$
2. Using the trigonometric product identity $2\cos A\cos B = \cos(A + B) + \cos(A - B)$ and integrating over $z' \in [0, \lambda/4]$:
   $$N_z(\theta) = I_0 \left[\frac{\sin\big(\frac{\pi}{2}(1 + \cos\theta)\big)}{\beta(1 + \cos\theta)} + \frac{\sin\big(\frac{\pi}{2}(1 - \cos\theta)\big)}{\beta(1 - \cos\theta)}\right]$$
3. Since $\sin\left(\frac{\pi}{2} \pm \frac{\pi}{2}\cos\theta\right) = \cos\left(\frac{\pi}{2}\cos\theta\right)$ and $(1 + \cos\theta)(1 - \cos\theta) = 1 - \cos^2\theta = \sin^2\theta$:
   $$N_z(\theta) = \frac{I_0}{\beta}\cos\left(\frac{\pi}{2}\cos\theta\right)\left[\frac{(1 - \cos\theta) + (1 + \cos\theta)}{\sin^2\theta}\right] = \frac{2 I_0}{\beta}\frac{\cos\left(\dfrac{\pi}{2}\cos\theta\right)}{\sin^2\theta}$$
4. Projecting $N_\theta = \mathbf{N} \cdot \mathbf{a}_\theta = -N_z\sin\theta$ and substituting into $E_{\theta s} = -\frac{j\beta\eta_0 e^{-j\beta r}}{4\pi r}N_\theta$ yields the **exact far-field components of a half-wave dipole**:

$$E_{\theta s}(r, \theta) = j\frac{\eta_0 I_0}{2\pi r}\left[\frac{\cos\left(\dfrac{\pi}{2}\cos\theta\right)}{\sin\theta}\right]e^{-j\beta r}, \qquad H_{\phi s}(r, \theta) = \frac{E_{\theta s}}{\eta_0} = j\frac{I_0}{2\pi r}\left[\frac{\cos\left(\dfrac{\pi}{2}\cos\theta\right)}{\sin\theta}\right]e^{-j\beta r}$$

### 16.3.3 Radiation pattern

1. **Normalized Field Pattern:**
   $$F(\theta) = \frac{\cos\left(\dfrac{\pi}{2}\cos\theta\right)}{\sin\theta}$$
2. **Normalized Power Pattern:**
   $$P_n(\theta) = \left[\frac{\cos\left(\dfrac{\pi}{2}\cos\theta\right)}{\sin\theta}\right]^2$$
3. **Pattern Comparison with Hertzian Dipole:**
   * Omnidirectional in azimuth $\phi$, peaking broadside at $\theta = \pi/2$ ($F(\pi/2) = 1$) with nulls along the wire axis $\theta = 0, \pi$ (by L'Hôpital's rule, $\lim_{\theta \to 0} F(\theta) = 0$).
   * Slightly **more directional** (narrower elevation main lobe) than the $\sin^2\theta$ Hertzian dipole pattern, achieving a **Half-Power Beamwidth** of:
     $$\text{HPBW} \approx 78^\circ \qquad (\text{vs. } 90^\circ \text{ for a short dipole})$$

![Figure 16.2](./assets/Figure-16.2.png)
> *Figure 16.2: Center-fed half-wave dipole ($l = \lambda/2$) geometry showing sinusoidal current distribution peaking at the feed terminals, far-field spherical components $(E_\theta, H_\phi)$, and its normalized elevation power pattern $\left[\cos(\frac{\pi}{2}\cos\theta)/\sin\theta\right]^2$ compared against the broader $\sin^2\theta$ Hertzian dipole pattern ($\text{HPBW} = 78^\circ$ vs. $90^\circ$).*

### 16.3.4 Radiated power and radiation resistance

1. **Time-Average Poynting Vector & Radiation Intensity:**
   $$S_{\text{avg}}(r, \theta) = \frac{|E_{\theta s}|^2}{2\eta_0} = \frac{\eta_0 |I_0|^2}{8\pi^2 r^2}\left[\frac{\cos\left(\dfrac{\pi}{2}\cos\theta\right)}{\sin\theta}\right]^2, \qquad U(\theta) = \frac{\eta_0 |I_0|^2}{8\pi^2}\left[\frac{\cos\left(\dfrac{\pi}{2}\cos\theta\right)}{\sin\theta}\right]^2$$
2. **Total Radiated Power ($P_{\text{rad}}$):** Integrating $U(\theta)$ over $4\pi\ \text{sr}$ using the substitution $u = \cos\theta$ and the **cosine integral** $\operatorname{Cin}(2\pi) = \int_0^{2\pi} \frac{1 - \cos t}{t}\,dt \approx 2.43765$:
   $$P_{\text{rad}} = \frac{\eta_0 |I_0|^2}{4\pi} \int_0^\pi \frac{\cos^2\left(\frac{\pi}{2}\cos\theta\right)}{\sin\theta}\,d\theta = \frac{\eta_0 |I_0|^2}{8\pi}\,\operatorname{Cin}(2\pi) \approx 36.56\,|I_0|^2 \qquad \left[\text{W}\right]$$
3. **Radiation Resistance ($R_r$):** Equating $P_{\text{rad}} = \frac{1}{2}|I_0|^2 R_r$ in free space ($\eta_0 = 376.73\ \Omega$):
   $$R_r = \frac{2 P_{\text{rad}}}{|I_0|^2} = \frac{\eta_0}{4\pi}\operatorname{Cin}(2\pi) \approx 30 \times 2.43765 \approx 73.13\ \Omega$$

### 16.3.5 Directivity and gain

1. **Maximum Directivity ($D_0$):** At broadside ($\theta = \pi/2$), $U_{\max} = \dfrac{\eta_0 |I_0|^2}{8\pi^2}$, giving:
   $$D_0 = \frac{4\pi U_{\max}}{P_{\text{rad}}} = \frac{4\pi \left(\dfrac{\eta_0 |I_0|^2}{8\pi^2}\right)}{\dfrac{\eta_0 |I_0|^2}{8\pi}\operatorname{Cin}(2\pi)} = \frac{4}{\operatorname{Cin}(2\pi)} \approx \frac{4}{2.43765} \approx 1.641 = 2.15\ \text{dBi}$$
2. **Gain ($G_0$):** For a high-conductivity copper half-wave dipole ($R_L \ll R_r$), radiation efficiency $e_{cd} \approx 0.98\text{--}0.99$, so $G_0 \approx 1.64 = 2.15\ \text{dBi} = 0\ \text{dBd}$.

### 16.3.6 Effective area and length

1. **Maximum Effective Aperture ($A_{em}$):**
   $$A_{em} = \frac{\lambda^2}{4\pi} D_0 = \frac{\lambda^2}{4\pi}(1.641) \approx 0.1306\,\lambda^2 \qquad \left[\text{m}^2\right]$$
2. **Maximum Effective Length ($h_{e,\max}$):** Equating $A_{em} = \dfrac{\eta_0 h_{e,\max}^2}{4 R_r}$ (or integrating $\int_{-\lambda/4}^{+\lambda/4} \cos(\beta z')\,dz'$):
   $$h_{e,\max} = \frac{2}{\beta} = \frac{\lambda}{\pi} \approx 0.3183\,\lambda \qquad \left[\text{m}\right]$$

### 16.3.7 Input impedance

For an infinitely thin half-wave dipole of exact length $l = 0.500\lambda$, induced EMF integration yields a small inductive reactance:

$$Z_{\text{in}}\big|_{l = 0.500\lambda} = 73.13 + j42.54\ \Omega$$

To achieve **exact resonance** ($X_A = 0$, purely real input impedance), the physical dipole length is trimmed slightly by $2\%\text{--}5\%$ (depending on wire thickness radius $a / \lambda$) to $l \approx 0.47\lambda\text{--}0.485\lambda$, where $Z_{\text{in}} \approx 67\text{--}70 + j0\ \Omega$.

| Dipole Type | Physical Length $l$ | Current Distribution | Normalized Field Pattern $F(\theta)$ | $\text{HPBW}$ | Radiation Resistance $R_r$ | Maximum Directivity $D_0$ | Effective Area $A_{em}$ | 
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | 
| **Infinitesimal (Hertzian)** | $l \le \lambda/50$ | Uniform $I_0$ | $\sin\theta$ | $90^\circ$ | $80\pi^2(l/\lambda)^2$ | $1.50$ ($1.76\ \text{dBi}$) | $0.119\,\lambda^2$ | 
| **Electrically Small** | $\lambda/50 < l \le \lambda/10$ | Triangular $I_0(1 - 2|z'|/l)$ | $\sin\theta$ | $90^\circ$ | $20\pi^2(l/\lambda)^2$ | $1.50$ ($1.76\ \text{dBi}$) | $0.119\,\lambda^2$ | 
| **Half-Wave Dipole** | $l = \lambda/2$ | Sinusoidal $I_0\cos(\beta z')$ | $\dfrac{\cos(\frac{\pi}{2}\cos\theta)}{\sin\theta}$ | $78^\circ$ | $73.13\ \Omega$ | $1.64$ ($2.15\ \text{dBi}$) | $0.131\,\lambda^2$ | 

---

## 16.4 Finite-Length Dipoles

### 16.4.1 General dipole radiation

For a thin center-fed dipole of **arbitrary physical length** $l$ carrying sinusoidal standing-wave current $I_s(z') = I_0 \sin\!\left[\beta\left(\frac{l}{2} - |z'|\right)\right]$, integrating $N_z(\theta) = \int_{-l/2}^{+l/2} I_s(z')e^{+j\beta z'\cos\theta}\,dz'$ yields the **general far-field electric field** of a finite-length dipole:

$$E_{\theta s}(r, \theta) = j\frac{\eta_0 I_0}{2\pi r}\left[\frac{\cos\!\left(\dfrac{\beta l}{2}\cos\theta\right) - \cos\!\left(\dfrac{\beta l}{2}\right)}{\sin\theta}\right]e^{-j\beta r}$$

> [!important] Key Fact
> **Feed-Point Current vs. Loop Maximum Current $I_0$:** In the general dipole expression above, $I_0$ is the **peak antinode current** along the wire, whereas the current entering the central feed terminals ($z' = 0$) is $I_{\text{in}} = I_0 \sin(\beta l / 2)$. Consequently, input radiation resistance $R_{\text{in}}$ relates to radiation resistance referred to current maximum $R_r$ by:
> $$R_{\text{in}} = \frac{R_r}{\sin^2(\beta l / 2)}$$
> When $l = \lambda, 2\lambda, 3\lambda, \dots$ ($\beta l / 2 = n\pi$), $\sin(\beta l / 2) = 0$ creates a current node at the center feed, driving ideal zero-thickness $R_{\text{in}} \to \infty$ (practically $500\text{--}2000\ \Omega$ for finite wire thickness)!

### 16.4.2 Full-wave and longer dipoles

1. **Full-Wave Dipole ($l = \lambda$, $\beta l / 2 = \pi$):**
   * Current on the upper half ($0 < z' < \lambda/2$) and lower half ($-\lambda/2 < z' < 0$) oscillates **in phase**, producing a single narrow broadside lobe ($\text{HPBW} \approx 47^\circ$) with higher directivity $D_0 \approx 2.41$ ($3.82\ \text{dBi}$) and $R_r \approx 199.1\ \Omega$ (referred to current maximum).
2. **Optimal Broadside Length ($l = 1.25\lambda$):**
   * Broadside directivity peaks at $D_0 \approx 3.28$ ($5.16\ \text{dBi}$) with small side lobes beginning to emerge.
3. **Three-Half-Wave Dipole ($l = 1.5\lambda$, $\beta l / 2 = 3\pi/2$):**
   * The central $\lambda/2$ segment oscillates **$180^\circ$ out of phase** with the two outer $\lambda/2$ segments! At broadside ($\theta = \pi/2$), destructive interference creates a **deep broadside null**, splitting the radiation pattern into four oblique major lobes around $\theta \approx 42^\circ$ and $138^\circ$ plus two broadside minor lobes.

### 16.4.3 Patterns of dipoles of various lengths

![Figure 16.3](./assets/Figure-16.3.png)
> *Figure 16.3: Elevation radiation patterns and current distributions of center-fed finite-length dipoles for $l = \lambda/2$ (single broadside lobe, $D_0 = 1.64$), $l = \lambda$ (narrower broadside lobe, $D_0 = 2.41$), $l = 1.25\lambda$ (maximum broadside directivity with emerging minor lobes), and $l = 1.5\lambda$ (out-of-phase current sections splitting the beam into a broadside null and major oblique lobes).*

---

## 16.5 Monopole Antenna

A **monopole antenna** consists of a single vertical conductor of height $h$ mounted vertically above a horizontal conducting **ground plane** ($z = 0$) and fed at its base against the ground plane (the standard configuration for AM broadcast towers, vehicular whip antennas, and handheld radios).

### 16.5.1 Quarter-wave monopole above ground

The most common monopole is the **quarter-wave monopole** ($h = \lambda/4$) mounted over a flat conducting ground plane at $z = 0$, carrying sinusoidal current $I_s(z') = I_0 \cos(\beta z')$ for $0 \le z' \le \lambda/4$.

### 16.5.2 Image theory

By **electromagnetic image theory** (Section 6.3), an infinite, flat **Perfect Electric Conductor (PEC)** ground plane at $z = 0$ enforces tangential electric field $E_t = 0$ across the entire plane. Replacing the ground plane with an identical vertical **image current element** extending from $z' = 0$ to $z' = -h$ carrying current in the **same upward direction** ($+\mathbf{a}_z$) satisfies $E_t(z = 0) = 0$ identically!
* Therefore, for all points in the **upper hemisphere ($0 \le \theta \le \pi/2$, $z \ge 0$)**, the electromagnetic fields $(\mathbf{E}, \mathbf{H})$ of a monopole of height $h$ over an infinite PEC ground plane are **mathematically identical** to those of a center-fed dipole of total length $l = 2h$ in free space!
* In the **lower hemisphere ($\pi/2 < \theta \le \pi$, $z < 0$)**, the fields are **identically zero** ($\mathbf{E} = \mathbf{0}, \mathbf{H} = \mathbf{0}$).

### 16.5.3 Radiation resistance and directivity

Because a monopole of height $h$ over an infinite PEC ground plane radiates the **exact same power density** $S_{\text{avg}}(r, \theta)$ into the upper hemisphere ($2\pi\ \text{sr}$) as a dipole of length $l = 2h$ radiates into each hemisphere, while radiating **zero power** into the lower hemisphere ($2\pi\ \text{sr}$):

1. **Total Radiated Power ($P_{\text{rad,mono}}$):** Exactly **one-half** that of the equivalent dipole of length $2h$ for the same base current $I_0$:
   $$P_{\text{rad,mono}} = \frac{1}{2} P_{\text{rad,dipole}}(2h)$$
2. **Radiation Resistance ($R_{r,\text{mono}}$):** Exactly **one-half** that of the equivalent dipole:
   $$R_{r,\text{mono}}(h) = \frac{1}{2} R_{r,\text{dipole}}(2h)$$
   * **Quarter-Wave Monopole ($h = \lambda/4$, equivalent to $\lambda/2$ dipole):**
     $$R_{r,\lambda/4} = \frac{73.13\ \Omega}{2} \approx 36.56\ \Omega, \qquad Z_{\text{in},\lambda/4} = 36.56 + j21.27\ \Omega$$
   * **Short Monopole ($h \le \lambda/25$, equivalent to small dipole $l = 2h$):**
     $$R_{r,\text{short mono}} = \frac{1}{2}\left[20\pi^2\left(\frac{2h}{\lambda}\right)^2\right] = 40\pi^2\left(\frac{h}{\lambda}\right)^2 \approx 394.8\left(\frac{h}{\lambda}\right)^2\ \Omega$$
3. **Maximum Directivity ($D_{0,\text{mono}}$):** Because peak radiation intensity $U_{\max}$ is unchanged while total radiated power $P_{\text{rad}}$ is halved, maximum directivity **doubles ($+3.01\ \text{dB}$)**:
   $$D_{0,\text{mono}}(h) = \frac{4\pi U_{\max}}{\frac{1}{2}P_{\text{rad,dipole}}} = 2\,D_{0,\text{dipole}}(2h)$$
   * **Quarter-Wave Monopole ($h = \lambda/4$):** $D_0 = 2 \times 1.641 = 3.282 = 5.16\ \text{dBi}$.
   * **Short Monopole:** $D_0 = 2 \times 1.50 = 3.00 = 4.77\ \text{dBi}$.

### 16.5.4 Ground-plane effects

Real ground planes have **finite size** and **finite conductivity** ($\sigma < \infty$), producing three important practical deviations from the ideal infinite PEC model:
1. **Pattern Uptilt (Horizon Null):** Over lossy soil ($\sigma \sim 10^{-3}\text{--}10^{-2}\ \text{S/m}$), the Fresnel reflection coefficient at grazing incidence ($\theta \to 90^\circ$) approaches $\Gamma_\parallel \to -1$, canceling the direct wave along the horizon ($\theta = 90^\circ$) and tilting the elevation beam peak upward by $10^\circ\text{--}25^\circ$.
2. **Ground Loss Resistance ($R_g$):** Return currents flowing through lossy soil introduce substantial ground-loss resistance $R_g$ in series with $R_r$, degrading radiation efficiency $e_{cd} = \frac{R_r}{R_r + R_L + R_g}$. AM broadcast stations mitigate this by burying $120$ radial copper wires ($\lambda/4$ to $\lambda/2$ long) beneath the tower.
3. **Finite Ground-Plane Edge Diffraction:** On vehicles or portable devices where the metal ground plane has radius $a \sim \lambda/4\text{--}\lambda$, edge diffraction tilts the main lobe upward above the horizontal plane and causes small ripples in $Z_{\text{in}}$.

### 16.5.5 Top-loaded and loaded monopoles

When carrier frequencies are low (LF/MF/HF, $\lambda \sim 100\text{--}1000\ \text{m}$), building a full $\lambda/4$ tower is structurally impractical. Two loading techniques restore resonance and increase radiation resistance on electrically short monopoles ($h \ll \lambda$):
1. **Top Loading (Capacitive Hat / Inverted-L / T-Antenna):** Attaching horizontal radial wires or a metallic disk (**capacitive hat**) to the top tip of a short vertical mast provides a capacitive path to ground, raising the tip current from zero to a large value. This flattens the vertical current profile from triangular toward uniform, **increasing $R_r$ by up to $4\times$** and reducing capacitive input reactance!
2. **Series Inductive Loading (Base or Center Loading Coil):** Inserting a lumped inductor $L_{\text{load}}$ at the base or midpoint of a short whip cancels its large capacitive reactance ($j\omega L_{\text{load}} + jX_A = 0$) to achieve resonance; **center loading** yields a fuller current distribution and higher $R_r$ than base loading.

![Figure 16.4](./assets/Figure-16.4.png)
> *Figure 16.4: Quarter-wave monopole ($h = \lambda/4$) mounted over an infinite Perfect Electric Conductor (PEC) ground plane ($z = 0$), illustrating image theory equivalence to a $\lambda/2$ center-fed dipole, upper-hemisphere radiation confinement ($D_0 = 3.28 = 5.16\ \text{dBi}$, $R_r = 36.5\ \Omega$), and practical top-loaded (capacitive hat) and center-loaded monopole structures.*

---

## 16.6 Loop Antennas

A **loop antenna** is a closed conducting coil (circular, square, rectangular, or triangular) carrying a circulating RF current, classified by total perimeter circumference $C$ into **electrically small loops** ($C < \lambda/10$) and **electrically large (resonant) loops** ($C \sim \lambda$).

### 16.6.1 Small loop: fields and radiation

Consider a circular loop of radius $a$ (area $S = \pi a^2$, circumference $C = 2\pi a < \lambda/10$) lying in the $xy$-plane centered at the origin and carrying a **uniform time-harmonic current** $I_0$:
1. **Magnetic Dipole Equivalence:** As derived in Chapter 8, a small current loop is an oscillating **magnetic dipole** with magnetic dipole moment $\mathbf{m} = I_0 S\,\mathbf{a}_z = I_0(\pi a^2)\mathbf{a}_z$.
2. **Far-Field Components ($\beta r \gg 1$):** Evaluating the magnetic vector potential $\mathbf{A}_s(r, \theta) = \frac{j\mu_0 \beta I_0 S}{4\pi r}\sin\theta\,e^{-j\beta r}\,\mathbf{a}_\phi$ gives the far-field radiated components:
   $$E_{\phi s}(r, \theta) = \frac{\eta_0 \beta^2 I_0 S}{4\pi r}\sin\theta\,e^{-j\beta r}, \qquad H_{\theta s}(r, \theta) = -\frac{E_{\phi s}}{\eta_0} = -\frac{\beta^2 I_0 S}{4\pi r}\sin\theta\,e^{-j\beta r}$$
   with $E_{rs} = E_{\theta s} = H_{rs} = H_{\phi s} = 0$.
3. **Radiation Pattern:** Identical $\sin^2\theta$ doughnut pattern to a short vertical electric dipole—zero radiation along the loop axis ($\theta = 0, \pi$) and maximum omnidirectional radiation in the **plane of the loop** ($\theta = \pi/2$), with **horizontal polarization** ($E_{\phi s}$) in the equatorial plane!

### 16.6.2 Radiation resistance and directivity

1. **Radiation Resistance of an $N$-Turn Small Loop:** For $N$ tightly wound turns each of area $S$:
   $$P_{\text{rad}} = \frac{\eta_0 \beta^4 N^2 S^2 |I_0|^2}{12\pi} \implies R_r = \frac{2 P_{\text{rad}}}{|I_0|^2} = \frac{\eta_0 \pi}{6}\beta^4 N^2 S^2 = 20\pi^2 \left(\frac{C}{\lambda}\right)^4 N^2 \approx 31,171\left(\frac{N S}{\lambda^2}\right)^2 \qquad \left[\Omega\right]$$
   *(Notice the steep $(C/\lambda)^4 \propto (a/\lambda)^4$ scaling—making single-turn air-core small loops notoriously inefficient transmitters unless $N$ is large or a ferrite core is inserted, though widely used as low-noise magnetic direction-finding receiving loops!)*
2. **Maximum Directivity:** Identical to the short dipole:
   $$D_0 = 1.5 = 1.76\ \text{dBi}, \qquad A_{em} = \frac{3\lambda^2}{8\pi} \approx 0.1194\,\lambda^2$$

### 16.6.3 Duality with the short dipole

Comparing the far-field expressions of a $z$-oriented **short electric dipole** ($I_e\,l$) and a $z$-axis **small magnetic loop** ($I_m\,S$) demonstrates **exact electromagnetic duality** (Section 9.8):

| Parameter | Short Electric Dipole ($z$-axis, length $l$) | Small Magnetic Loop ($xy$-plane, area $S$) | 
| :--- | :--- | :--- | 
| **Equivalent Dipole Moment** | Electric dipole $\mathbf{p} = \dfrac{I_0 l}{j\omega}\mathbf{a}_z$ | Magnetic dipole $\mathbf{m} = I_0 S\,\mathbf{a}_z$ | 
| **Far-Field Electric Field** | $E_{\theta s} = j\dfrac{\eta_0 \beta I_0 l}{4\pi r}\sin\theta\,e^{-j\beta r}$ | $E_{\phi s} = \dfrac{\eta_0 \beta^2 I_0 S}{4\pi r}\sin\theta\,e^{-j\beta r}$ | 
| **Far-Field Magnetic Field** | $H_{\phi s} = j\dfrac{\beta I_0 l}{4\pi r}\sin\theta\,e^{-j\beta r}$ | $H_{\theta s} = -\dfrac{\beta^2 I_0 S}{4\pi r}\sin\theta\,e^{-j\beta r}$ | 
| **Polarization in $xy$-plane** | Vertical ($\mathbf{a}_\theta = -\mathbf{a}_z$) | Horizontal ($\mathbf{a}_\phi$) | 
| **Near-Field Stored Energy** | Predominantly **electric** ($E_r \propto 1/r^3$) | Predominantly **magnetic** ($H_r \propto 1/r^3$) | 
| **Radiation Resistance $R_r$** | $80\pi^2 (l/\lambda)^2\ \Omega$ | $20\pi^2 (C/\lambda)^4 N^2\ \Omega$ | 

### 16.6.4 Large loop antenna

When the loop perimeter increases to **one full wavelength** ($C = 2\pi a \approx \lambda$), the current distribution is no longer uniform—instead, it varies cosinusoidally around the perimeter ($I(\phi') = I_0\cos\phi'$):
* **Pattern Reversal (Broadside Maximum):** Opposite sides of a $1\lambda$ loop carry currents that add constructively along the **loop axis ($\theta = 0^\circ, 180^\circ$)** and cancel in the plane of the loop ($\theta = 90^\circ$)!
* **Performance:** A resonant $1\lambda$ circular or square (**quad**) loop achieves $D_0 \approx 3.1\text{--}3.5\ \text{dBi}$ and input resistance $R_{\text{in}} \approx 100\text{--}120\ \Omega$, making it a popular directional building block for quad arrays.

### 16.6.5 Ferrite loop antenna

Winding an $N$-turn coil around a high-permeability **ferrite rod** ($\mu_r \sim 100\text{--}1000$) concentrates external magnetic flux lines through the coil by an **effective permeability factor** $\mu_{\text{eff}}$ (governed by rod length-to-diameter demagnetization factor, typically $\mu_{\text{eff}} \approx 50\text{--}200$). This boosts induced open-circuit voltage $V_{\text{oc}} = j\omega\mu_0 \mu_{\text{eff}} N S H_{\text{inc}}$ by $\mu_{\text{eff}}$ and increases radiation resistance by $\mu_{\text{eff}}^2$:

$$R_{r,\text{ferrite}} = \mu_{\text{eff}}^2\,R_{r,\text{air}} \approx 31,171\left(\frac{\mu_{\text{eff}} N S}{\lambda^2}\right)^2 \qquad \left[\Omega\right]$$

enabling compact AM broadcast receivers ($535\text{--}1705\ \text{kHz}$, $\lambda \sim 300\ \text{m}$) to fit inside pocket radios.

![Figure 16.5](./assets/Figure-16.5.png)
> *Figure 16.5: Loop antennas and electromagnetic duality: (a) electrically small circular loop ($C < \lambda/10$) carrying uniform current $I_0$ showing its dual fields $(E_\phi, H_\theta)$ compared with a short vertical electric dipole, (b) large resonant circular loop ($C \approx \lambda$) radiating broadside along its axis ($\theta = 0, \pi$), and (c) high-permeability ferrite-rod loopstick receiving antenna concentrating magnetic flux lines.*

---

## 16.7 Folded Dipole and Variants

### 16.7.1 Folded dipole characteristics

A **folded dipole** is constructed by joining two closely spaced parallel half-wave conductors ($l \approx \lambda/2$, center-to-center spacing $s \ll \lambda$, typically $s < 0.05\lambda$) together at both outer ends and feeding one conductor at its center. It retains the exact $\lambda/2$ dipole radiation pattern ($D_0 = 1.64 = 2.15\ \text{dBi}$) while providing wider impedance bandwidth, mechanical rigidity (a continuous grounded loop), and a **stepped-up input impedance** ideal for $300\ \Omega$ balanced twin-lead lines and Yagi-Uda driven elements.

### 16.7.2 Input impedance

**Two-Mode Decomposition Derivation:**
Exciting the folded dipole with terminal voltage $V$ decomposes linearly into two orthogonal excitation modes:
1. **Transmission-Line (Differential / Odd) Mode:** Two anti-parallel currents $I_t = \frac{V/2}{Z_t}$ flow along the two closely spaced wires acting as two shorted $\lambda/4$ stubs in series ($Z_t = j Z_0 \tan(\beta l / 2)$). At exact resonance $l = \lambda/2$, $\tan(\pi/2) \to \infty \implies Z_t \to \infty$ and **$I_t = 0$**!
2. **Antenna (Common / Even) Mode:** Equal in-phase currents $I_a$ flow upward on **both** conductors simultaneously ($I_{\text{total}} = 2 I_a$), radiating as a single thicker $\lambda/2$ dipole of impedance $Z_d \approx 73\ \Omega$ driven by voltage $V/2 = (2 I_a) Z_d \implies I_a = \frac{V}{4 Z_d}$.
3. **Total Input Impedance:** Combining $I_{\text{in}} = I_t + I_a$ yields:
   $$Z_{\text{in}} = \frac{V}{I_t + I_a} = \frac{4 Z_d Z_t}{Z_t + 2 Z_d} \xrightarrow{l = \lambda/2\ (Z_t \to \infty)} 4 Z_d \approx 4(73.13 + j42.54) \approx 292.5 + j170\ \Omega$$
   At resonance ($l \approx 0.475\lambda$), $Z_{\text{in}} \approx 4 \times 70 \approx 280\text{--}300\ \Omega$ (**$4 : 1$ impedance transformation**!). Using conductors of unequal radii $r_1, r_2$ generalizes the step-up ratio to $(1 + a)^2$, where $a = \frac{\ln(s/r_1)}{\ln(s/r_2)}$.

### 16.7.3 Sleeve and biconical antennas

1. **Sleeve Dipole / Sleeve Monopole:** Surrounds the lower half of a vertical monopole or center-fed dipole with a concentric metallic cylindrical **sleeve** of length $\lambda/4$ shorted at its bottom to the coaxial outer shield. The sleeve acts simultaneously as an integrated **quarter-wave balun choke** (blocking stray currents on the outer coax braid) and broadens impedance bandwidth to $\sim 20\%\text{--}40\%$.
2. **Biconical Antenna:** Replaces thin cylindrical dipole arms with two opposing solid or wire-cage cones of half-angle $\theta_h$ and slant length $l$. Because an infinite biconical structure is defined purely by angles ($\theta = \theta_h$ and $\theta = \pi - \theta_h$), it supports a pure spherical TEM wave with a **frequency-independent characteristic impedance**:
   $$Z_0 = 120\ln\!\left[\cot\left(\frac{\theta_h}{2}\right)\right] \qquad \left[\Omega\right]$$
   Truncating the cones at finite radius $l$ yields a rugged **broadband dipole** ($3 : 1$ bandwidth) widely used in EMC radiated-emission testing.

![Figure 16.6](./assets/Figure-16.6.png)
> *Figure 16.6: Folded dipole and broadband wire variants: (a) two-wire folded half-wave dipole ($l = \lambda/2$, spacing $s \ll \lambda$) decomposed into transmission-line (odd) and antenna (even) current modes yielding $4\times$ impedance step-up ($Z_{\text{in}} \approx 292\ \Omega$), (b) coaxial sleeve dipole, and (c) broadband biconical antenna of cone half-angle $\theta_h$.*

---

## 16.8 Traveling-Wave and Broadband Antennas

Whereas resonant dipoles carry **standing waves** formed by reflections from open wire ends, **traveling-wave antennas** terminate the far end in a matched resistive load $R_L \approx Z_0$ so current propagates as a **unidirectional traveling wave** $I(z') = I_0 e^{-\gamma z'}$ over multi-wavelength lengths ($l \gg \lambda$).

### 16.8.1 Long wire and V antennas

1. **Matched Single Long-Wire Antenna (Beverage / Traveling-Wave Wire):**
   * A straight wire of length $l \ge \lambda$ carrying a lossless traveling wave $I(z') = I_0 e^{-j\beta z'}$ radiates a far-field pattern governed by:
     $$E_{\theta s}(r, \theta) = j\frac{\eta_0 I_0}{4\pi r}\left(\frac{\sin\theta}{1 - \cos\theta}\right)\sin\!\left[\frac{\beta l}{2}(1 - \cos\theta)\right]e^{-j\beta r}e^{-j\frac{\beta l}{2}(1 - \cos\theta)}$$
   * **Beam Tilting Toward Load:** Instead of radiating broadside ($\theta = 90^\circ$), the main radiation cone tilts **forward toward the terminated load end** at angle $\theta_{\max} \approx \arccos\!\left(1 - \frac{0.371\lambda}{l}\right)$, with numerous minor lobes and $R_{\text{in}} \approx 200\text{--}400\ \Omega$ across a wide frequency band.
2. **V-Antenna:**
   * Places two long-wire traveling-wave legs of length $l$ in a horizontal "V" separated by included **apex angle** $2\alpha = 2\theta_{\max}$ and fed $180^\circ$ out of phase at the apex. The inner main lobes of the two legs align constructively along the V-bisector, doubling gain ($+3\ \text{dB}$) and suppressing side lobes.

### 16.8.2 Rhombic antenna

A **rhombic antenna** joins two V-antennas end-to-end into a four-sided diamond of side length $l$, side tilt angle $\Phi$, and included acute angles $2\alpha$, fed at one acute apex and terminated at the opposite apex in a non-inductive matching resistor $R_L \approx 600\text{--}800\ \Omega$:
* **Unidirectional High Gain:** All four legs contribute in phase along the major diagonal pointing toward the terminating resistor while canceling backward radiation, achieving $12\text{--}18\ \text{dBi}$ gain over a $2 : 1$ to $4 : 1$ HF frequency band ($3\text{--}30\ \text{MHz}$) for point-to-point ionospheric links.

![Figure 16.7](./assets/Figure-16.7.png)
> *Figure 16.7: Traveling-wave wire antennas: (a) matched single long-wire antenna ($l \gg \lambda$) showing conical main-lobe tilt angle $\theta_{\max}$ toward the load end, (b) symmetric V-antenna combining two tilted long wires of apex angle $2\alpha$, and (c) terminated rhombic antenna achieving unidirectional high-gain radiation.*

### 16.8.3 Helical antenna: normal and axial modes

A **helical antenna** consists of a conducting wire wound into a cylindrical helix of $N$ turns, diameter $D$, circumference $C = \pi D$, turn-to-turn spacing (pitch) $S$, and pitch angle $\alpha = \arctan(S / C)$ mounted above a conducting ground plane:

| Operating Mode | Geometric Condition | Radiation Pattern & Polarization | Key Performance Formulas | Primary Applications | 
| :--- | :--- | :--- | :--- | :--- | 
| **Normal (Broadside) Mode** | $C \ll \lambda$ and $S \ll \lambda$ ($N L \ll \lambda$) | **Omnidirectional doughnut** perpendicular to helix axis ($\theta = 90^\circ$); circularly polarized when $C = \sqrt{2 S \lambda}$ | Electrically equivalent to $N$ small loops + $N$ short dipoles in series; low $R_r$, narrow bandwidth | Compact handheld VHF/UHF "rubber ducky" helical whips | 
| **Axial (End-Fire) Mode** | $\dfrac{3}{4}\lambda < C < \dfrac{4}{3}\lambda$ ($C \approx \lambda$), $S \approx \dfrac{\lambda}{4}$ ($\alpha \approx 12^\circ\text{--}14^\circ$), $N \ge 3$ | **Unidirectional pencil beam** along the helix axis ($\theta = 0^\circ$) with **pure Circular Polarization** (RHCP/LHCP set by winding sense) | $R_{\text{in}} \approx 140\dfrac{C}{\lambda}\ \Omega$, $\text{HPBW} \approx \dfrac{52^\circ}{\frac{C}{\lambda}\sqrt{N\frac{S}{\lambda}}}$, $D_0 \approx 12 N \dfrac{C^2 S}{\lambda^3}$ | Satellite telemetry/TT&C, GPS ground stations, space communications | 

### 16.8.4 Spiral antenna

A **planar spiral antenna** (two-arm **equiangular / logarithmic spiral** defined by $r = r_0 e^{a\phi}$ or **Archimedean spiral** defined by $r = r_0 + a\phi$) is a self-complementary broadband radiator ($Z_{\text{in}} = \eta_0 / 2 \approx 188.5\ \Omega$ by Babinet's principle, practically $\approx 120\text{--}150\ \Omega$ over a substrate):
* **Active Region Principle:** Balanced anti-phase currents travel outward from the center feed until reaching the circumference ring where $C = 2\pi r \approx \lambda$. At this **active ring**, currents along adjacent arms align in phase and radiate a broad **bidirectional circularly polarized beam** normal to the spiral plane, attenuating rapidly beyond $r > \lambda/(2\pi)$ so bandwidth spans $10 : 1$ or more!

### 16.8.5 Log-periodic dipole array

A **Log-Periodic Dipole Array (LPDA)** consists of a coplanar sequence of $N$ parallel dipoles whose lengths $l_n$, spacings $d_n$, and wire radii $a_n$ scale geometrically by a constant **scale factor** $\tau < 1$ (typically $\tau \in [0.80, 0.95]$) and **spacing factor** $\sigma = \frac{d_n}{2 l_n}$:

$$\tau = \frac{l_{n+1}}{l_n} = \frac{d_{n+1}}{d_n} = \frac{a_{n+1}}{a_n} < 1$$

* **Transposed Feed & Backfire Radiation:** A central two-wire transmission line feeds the array from the **shortest (high-frequency) element** toward the longest element, with wires **criss-crossed (transposed, $180^\circ$ phase reversal)** between every adjacent pair of dipoles. At any operating frequency $f$, only the $3\text{--}5$ elements near $l_n \approx \lambda/2$ form an **active resonant region**, launching an end-fire beam **backward toward the apex (shortest element)** while longer elements behind act as reflectors!

### 16.8.6 Frequency-independent antennas

By **Rumsey's Principle (1957)**, if the physical shape of an antenna (in wavelengths) is unchanged when scaled by an arbitrary factor $K$, its input impedance and radiation pattern are **independent of frequency**:
1. **Continuous Angle-Defined Structures:** Infinite biconical, equiangular spiral, and conical log-spiral antennas are specified entirely by angles ($\theta, \phi$) with no characteristic length scale, achieving continuous $10 : 1$ to $40 : 1$ bandwidths limited only by feed-point precision (upper $f_H$) and outer truncation diameter (lower $f_L$).
2. **Discrete Log-Periodic Structures:** An LPDA repeats its electrical behavior periodically at every logarithmically spaced frequency $f_n = f_0 / \tau^n$ ($\ln f_{n+1} - \ln f_n = \ln(1/\tau)$), achieving nearly constant gain ($7\text{--}12\ \text{dBi}$) and $\text{VSWR} < 2$ across multi-octave VHF/UHF bands (e.g., wideband TV and EMC antennas).

![Figure 16.8](./assets/Figure-16.8.png)
> *Figure 16.8: Broadband circularly polarized and frequency-independent antennas: (a) cylindrical helical antenna of circumference $C$ and pitch $S$ operating in normal mode ($C \ll \lambda$) versus axial end-fire mode ($C \approx \lambda$), (b) planar equiangular spiral antenna showing its $C \approx \lambda$ active radiating ring, and (c) self-similar Log-Periodic Dipole Array (LPDA) with geometric scaling factor $\tau$ and transposed feed line.*

---

## 16.9 Yagi-Uda Antenna

Invented by Shintaro Uda and Hidetsugu Yagi (1926), the **Yagi-Uda antenna** is a high-gain, unidirectional **end-fire parasitic dipole array** widely used in VHF/UHF television reception, amateur radio, radar, and point-to-point wireless links.

### 16.9.1 Driven element, reflector, and directors

A standard Yagi-Uda array consists of $N$ collinear parallel linear dipoles arranged along a supporting boom:
1. **Driven Element (1 element):** The **only** element connected directly to the transmission line feed—typically a **folded half-wave dipole** ($l_{\text{driven}} \approx 0.47\lambda\text{--}0.49\lambda$) used to step up the lowered array input resistance ($15\text{--}30\ \Omega$) to match a $50\ \Omega$ or $75\ \Omega$ feed line.
2. **Reflector (1 element behind driven element):** A single unexcited parasitic rod placed at spacing $s_{\text{ref}} \approx 0.15\lambda\text{--}0.25\lambda$ behind the driven element, made **slightly longer than resonance** ($l_{\text{ref}} \approx 0.49\lambda\text{--}0.52\lambda$) so its self-impedance is **inductive** ($Z_{22} = R_{22} + j X_{22}$ with $X_{22} > 0$).
3. **Directors ($N - 2$ elements in front of driven element):** One or more unexcited parasitic rods placed in front of the driven element at spacings $s_{\text{dir}} \approx 0.15\lambda\text{--}0.35\lambda$, made **slightly shorter than resonance** ($l_{\text{dir}} \approx 0.44\lambda\text{--}0.48\lambda$) so their self-impedances are **capacitive** ($X_{kk} < 0$).

### 16.9.2 Parasitic excitation

**Mutual-Impedance Circuit Mechanism:**
The driven element radiates a near field that induces currents $I_k$ in every shorted parasitic element ($V_k = 0$) through mutual impedances $Z_{k1}$:

$$0 = V_k = Z_{k1} I_1 + Z_{kk} I_k + \sum_{m \ne 1, k} Z_{km} I_m \implies I_k \approx -\frac{Z_{k1}}{Z_{kk}} I_1$$

* **Inductive Reflector ($X_{\text{ref}} > 0$):** Induced current $I_{\text{ref}}$ **lags** the driven current $I_1$ in phase such that, combined with spatial spacing $s_{\text{ref}} \approx 0.2\lambda$, waves add **constructively in the forward direction** (toward the directors) and **destructively in the backward direction** (behind the reflector).
* **Capacitive Directors ($X_{\text{dir}} < 0$):** Induced currents $I_{\text{dir}}$ **lead** $I_1$ in phase, progressively guiding and focusing the electromagnetic wave forward along the boom as a slow surface wave.

### 16.9.3 Pattern, gain, and bandwidth

* **Radiation Pattern:** Unidirectional **end-fire** main lobe pointing along the boom from the reflector through the driven element toward the directors, with low side lobes and a high **Front-to-Back Ratio ($\text{FBR} \approx 15\text{--}25\ \text{dB}$)**.
* **Gain Scaling:** A 3-element Yagi (1 reflector, 1 driven, 1 director) achieves $G_0 \approx 7\text{--}8\ \text{dBi}$; increasing to $6\text{--}15$ elements yields $G_0 \approx 10\text{--}16\ \text{dBi}$ (with diminishing returns beyond $\sim 15\text{--}20$ directors).
* **Bandwidth:** Because parasitic phase tuning relies on sharp resonance detuning of the reflector and directors, a standard Yagi-Uda is a **narrowband** antenna with typical fractional impedance/gain bandwidth of **$2\%\text{--}5\%$** (using thicker tubular elements or dual driven elements extends bandwidth to $\sim 10\%\text{--}15\%$).

### 16.9.4 Design considerations

1. **Reflector Sizing:** Adding a *second* reflector behind the first yields almost no additional gain, so practical Yagis always use **exactly one reflector** and add extra elements exclusively as **directors**.
2. **Boom Material Correction:** Mounting elements directly through a conductive metallic boom short-circuits their centers slightly, requiring each element length to be increased by a small **boom-diameter correction factor** ($\Delta l \approx 0.5\text{--}0.8\ d_{\text{boom}}$).
3. **Impedance Matching:** Close proximity of the reflector and first director drops the driven element's input resistance from $73\ \Omega$ down to $12\text{--}25\ \Omega$, requiring either a **folded dipole** ($4\times$ step-up to $50\text{--}100\ \Omega$) or a **gamma match / T-match** network.

![Figure 16.9](./assets/Figure-16.9.png)
> *Figure 16.9: Yagi-Uda parasitic array consisting of a single driven $\lambda/2$ folded dipole, a slightly longer inductive reflector behind it ($l_{\text{ref}} \approx 0.49\lambda\text{--}0.52\lambda$), and multiple shorter capacitive directors in front ($l_{\text{dir}} \approx 0.44\lambda\text{--}0.48\lambda$), illustrating end-fire forward beam formation and high front-to-back ratio.*

---

[[INDEX|← Syllabus]] | [[15-Antenna-Fundamentals|← Previous]] | [[17-Antenna-Arrays|Next →]]