---
subject: "Electromagnetics and Antenna Theory"
topic: 17
status: complete
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[16-Wire-Antennas|← Previous]] | [[18-Aperture-Microstrip-and-Special-Antennas|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 17. Antenna Arrays

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Antenna Arrays))
    Array Fundamentals
      Need for Antenna Arrays
      Two-Element Array
      Pattern Multiplication Principle
      Array Factor Concept
    Linear Arrays of Isotropic Sources
      N-Element Uniform Linear Array
      Array Factor Derivation
      Nulls Maxima and Side-Lobe Level
      Beamwidth and Directivity
    Types of Linear Arrays
      Broadside Array
      End-Fire Array
      Phased Scanning Array
      Grating Lobes and Element Spacing
      Hansen-Woodyard End-Fire Array
    Non-Uniform Arrays
      Binomial Array
      Dolph-Chebyshev Array
      Taylor Distribution
      Side-Lobe vs Beamwidth Trade-Off
    Planar Conformal and Smart Arrays
      Planar Circular and Conformal Arrays
      Mutual Coupling and Scan Blindness
      Adaptive Beamforming PESA AESA and MIMO
      Corporate and Series Feed Networks
```

---

## 17.1 Array Fundamentals

### 17.1.1 Need for arrays

Single-element wire and patch antennas (such as half-wave dipoles, monopoles, and small loops) typically exhibit broad radiation patterns with low directivity ($D_0 \approx 1.5\text{--}5\ \text{dBi}$), fixed main-beam pointing angles, and limited power-handling capacity. High-gain, long-range radar, satellite, and wireless communication systems require narrow pencil beams, high directivity, suppressed side lobes, and rapid electronic beam steering—all achieved without mechanically rotating heavy structures by combining multiple radiating elements into an **antenna array**:

1. **High Directivity & Narrow Beamwidth:** Increasing the overall electrical aperture size of an array concentrates radiated energy into a sharp main lobe ($D_0 \propto N$).
2. **Electronic Beam Steering (Inertia-Free Scanning):** Adjusting the relative electrical phase shifts $\alpha_n$ between array elements steers the main beam across space in microseconds rather than seconds.
3. **Side-Lobe Control & Interference Nulling:** Tapering element current amplitudes $I_n$ suppresses side lobes, while adaptive digital weights place deep pattern nulls toward jamming or co-channel interference sources.
4. **Distributed Power Handling & Graceful Degradation:** Active arrays distribute RF amplification across hundreds or thousands of solid-state Transmit/Receive (T/R) modules so failure of individual elements causes minimal performance loss.

### 17.1.2 Two-element array

Consider two identical, identically oriented infinitesimal (or general) elements aligned along the $z$-axis at positions $z_1 = -d/2$ and $z_2 = +d/2$ (separated by physical spacing $d$), fed with equal current amplitudes $I_0$ and relative progressive phase shift $\alpha$ (Element 1 phase $-\alpha/2$, Element 2 phase $+\alpha/2$):

1. **Far-Field Path Difference:** At a distant observation point $P(r, \theta, \phi)$ ($r \gg d$), rays from the two elements are parallel, so their radial distances from $P$ are $r_1 \approx r + \frac{d}{2}\cos\theta$ and $r_2 \approx r - \frac{d}{2}\cos\theta$.
2. **Total Phase Difference (**$\psi$**):** Combining the spatial propagation path difference $\beta(r_1 - r_2) = \beta d\cos\theta$ with the excitation phase difference $\alpha$ gives:
   $$\psi \triangleq \beta d\cos\theta + \alpha$$
3. **Superposition of Far Fields:** Factoring out the common single-element far-field pattern $\mathbf{E}_{\text{elem}}(r, \theta, \phi)$ (using $1/r_1 \approx 1/r_2 \approx 1/r$ in amplitude):
   $$\mathbf{E}_{\text{total}}(r, \theta, \phi) = \mathbf{E}_{\text{elem}}(r, \theta, \phi)\Big(e^{-j\psi/2} + e^{+j\psi/2}\Big) = \mathbf{E}_{\text{elem}}(r, \theta, \phi) \cdot \underbrace{2\cos\!\left[\frac{1}{2}\big(\beta d\cos\theta + \alpha\big)\right]}_{\text{Array Factor } \text{AF}(\theta)}$$

### 17.1.3 Pattern multiplication principle

The factorization derived above generalizes to **any array of $N$ identical, identically oriented elements** located at arbitrary positions $\mathbf{r}_1, \mathbf{r}_2, \dots, \mathbf{r}_N$ with complex current excitations $w_n = I_n e^{j\alpha_n}$:

$$\mathbf{E}_{\text{total}}(r, \theta, \phi) = \Big[\mathbf{E}_{\text{single element}}(r, \theta, \phi)\Big] \times \Big[\text{AF}(\theta, \phi)\Big]$$

In normalized pattern form:

$$F_{\text{total}}(\theta, \phi) = F_{\text{element}}(\theta, \phi) \times F_{\text{array}}(\theta, \phi)$$

> [!important] Key Fact
> **Pattern Multiplication Principle:** The total far-field radiation pattern of an array of identical, identically oriented elements equals the **product** of the radiation pattern of a single isolated element (the **Element Factor**, $\text{EF}$) and the radiation pattern of the exact same geometric array of hypothetical point **isotropic sources** carrying the same complex excitations (the **Array Factor**, $\text{AF}$). Consequently, **any null in either $\text{EF}$ or $\text{AF}$ produces a null in the total array pattern**!

### 17.1.4 Array factor

The **Array Factor ($\text{AF}$)** depends **exclusively** on the array geometry ($\mathbf{r}_n$), operating wavenumber ($\beta = 2\pi/\lambda$), relative excitation amplitudes ($I_n$), and relative excitation phases ($\alpha_n$)—completely independent of the physical antenna type used at each element:

$$\text{AF}(\theta, \phi) \triangleq \sum_{n=1}^{N} I_n\, e^{j(\beta\,\mathbf{r}_n \cdot \mathbf{a}_r + \alpha_n)}$$

![Figure 17.1](./assets/Figure-17.1.png)
> *Figure 17.1: Two-element array geometry showing two identical elements separated by spacing $d$ along the $z$-axis, parallel-ray far-field path difference $\Delta r = d\cos\theta$, progressive phase shift $\alpha$, and the Pattern Multiplication Principle ($F_{\text{total}} = \text{Element Factor} \times \text{Array Factor}$).*

---

## 17.2 Linear Arrays of Isotropic Sources

### 17.2.1 N-element uniform linear array

An **$N$-element Uniform Linear Array (ULA)** consists of $N$ identical isotropic point sources arranged equally along a straight line (taken as the $z$-axis at positions $z_n = (n - 1)d$ for $n = 1, 2, \dots, N$ with uniform spacing $d$) excited by:
1. **Uniform Amplitudes:** $I_1 = I_2 = \dots = I_N = I_0$ (normalized to $I_0 = 1$).
2. **Progressive Linear Phase Shift:** Each successive element leads the preceding element by a constant phase increment $\alpha$ ($\alpha_n = (n - 1)\alpha$).

### 17.2.2 Array factor derivation

**Complete Geometric-Series Derivation:**
1. Define the total progressive phase difference $\psi$ between adjacent elements in direction $\theta$:
   $$\psi \triangleq \beta d\cos\theta + \alpha = \frac{2\pi d}{\lambda}\cos\theta + \alpha$$
2. Sum the complex contributions of all $N$ elements referenced to Element 1 at the origin:
   $$\text{AF}(\psi) = \sum_{n=1}^{N} e^{j(n - 1)\psi} = 1 + e^{j\psi} + e^{j2\psi} + \dots + e^{j(N - 1)\psi}$$
3. Multiply both sides by $e^{j\psi}$ and subtract the original series ($\text{AF}\cdot e^{j\psi} - \text{AF} = e^{jN\psi} - 1$):
   $$\text{AF}(\psi) = \frac{e^{jN\psi} - 1}{e^{j\psi} - 1} = \frac{e^{j\frac{N\psi}{2}}\left(e^{j\frac{N\psi}{2}} - e^{-j\frac{N\psi}{2}}\right)}{e^{j\frac{\psi}{2}}\left(e^{j\frac{\psi}{2}} - e^{-j\frac{\psi}{2}}\right)} = e^{j\frac{(N - 1)}{2}\psi}\,\frac{\sin\!\left(\dfrac{N\psi}{2}\right)}{\sin\!\left(\dfrac{\psi}{2}\right)}$$
4. Shifting the phase reference to the geometric center of the array eliminates the linear phase factor $e^{j\frac{(N-1)}{2}\psi}$. Applying L'Hôpital's rule as $\psi \to 0$ gives $\lim_{\psi \to 0} \frac{\sin(N\psi/2)}{\sin(\psi/2)} = N$, yielding the **normalized Array Factor** $\text{AF}_n(\psi)$:

$$\text{AF}_n(\psi) = \frac{1}{N}\left[\frac{\sin\!\left(\dfrac{N\psi}{2}\right)}{\sin\!\left(\dfrac{\psi}{2}\right)}\right] \approx \frac{\sin\!\left(\dfrac{N\psi}{2}\right)}{\dfrac{N\psi}{2}} = \operatorname{sinc}\!\left(\frac{N\psi}{2\pi}\right) \qquad (\text{for small } \psi \text{ and large } N)$$

### 17.2.3 Nulls, maxima, and side-lobe level

1. **Pattern Nulls (Zeros):** Occur where the numerator vanishes ($\sin(N\psi/2) = 0$) while the denominator remains nonzero ($\sin(\psi/2) \ne 0$):
   $$\frac{N\psi_k}{2} = \pm k\pi \implies \psi_k = \beta d\cos\theta_k + \alpha = \pm\frac{2k\pi}{N}, \qquad k = 1, 2, 3, \dots \quad (k \ne mN)$$
   Solving for the null angles $\theta_k$:
   $$\theta_k = \arccos\!\left[\frac{\lambda}{2\pi d}\left(-\alpha \pm \frac{2k\pi}{N}\right)\right]$$
2. **Principal Maxima (Main Beam Peaks):** Occur where both numerator and denominator vanish simultaneously ($\psi = 2m\pi$, $m = 0, \pm 1, \pm 2, \dots$), yielding $\left|\text{AF}_n\right| = 1$:
   $$\beta d\cos\theta_m + \alpha = 2m\pi \implies \theta_m = \arccos\!\left[\frac{\lambda}{2\pi d}\left(2m\pi - \alpha\right)\right]$$
   The $m = 0$ solution ($\psi = 0 \implies \cos\theta_0 = -\frac{\alpha}{\beta d}$) defines the desired **main-beam steering angle** $\theta_0$, whereas any $m \ne 0$ solution falling within $|\cos\theta_m| \le 1$ produces an undesired **grating lobe**.
3. **Minor (Side-Lobe) Maxima & Side-Lobe Level ($\text{SLL}$):** Secondary peaks occur approximately where the numerator peaks ($\frac{N\psi_s}{2} = \pm\frac{(2s + 1)\pi}{2}$, $s = 1, 2, 3, \dots$). For the **first (highest) side lobe** ($s = 1 \implies \psi_1 = \pm\frac{3\pi}{N}$) in a large array ($N \gg 1$):
   $$\big|\text{AF}_n(\psi_1)\big| \approx \frac{1}{N\sin\!\left(\dfrac{3\pi}{2N}\right)} \approx \frac{2}{3\pi} \approx 0.2122 \implies \text{SLL}_{\text{dB}} = 20\log_{10}(0.2122) \approx -13.46\ \text{dB}$$
   *(This $-13.46\ \text{dB}$ first side-lobe level is a universal property of all large uniformly weighted linear arrays and apertures!)*

### 17.2.4 Beamwidth

1. **First-Null Beamwidth ($\text{FNBW}$):** Setting $k = 1$ ($\psi_1 = \pm\frac{2\pi}{N}$) around the main-beam angle $\theta_0$ gives $\cos\theta_{\text{null},\pm} = \cos\theta_0 \pm \frac{\lambda}{N d}$.
   * **Broadside Array ($\theta_0 = 90^\circ$, $\alpha = 0$):**
     $$\text{FNBW}_{\text{broadside}} = \pi - 2\arccos\!\left(\frac{\lambda}{N d}\right) = 2\arcsin\!\left(\frac{\lambda}{N d}\right) \approx \frac{2\lambda}{N d} = \frac{2\lambda}{L}\ \text{rad} = \frac{114.6^\circ}{L/\lambda} \qquad (L = Nd \gg \lambda)$$
   * **Ordinary End-Fire Array ($\theta_0 = 0^\circ$ or $180^\circ$):**
     $$\text{FNBW}_{\text{end-fire}} = 2\arccos\!\left(1 - \frac{\lambda}{N d}\right) \approx 2\sqrt{\frac{2\lambda}{N d}} = 2\sqrt{\frac{2\lambda}{L}}\ \text{rad}$$
2. **Half-Power Beamwidth ($\text{HPBW}$):** Setting $\frac{\sin(N\psi_h/2)}{N\sin(\psi_h/2)} = \frac{1}{\sqrt{2}}$ yields $\frac{N\psi_h}{2} \approx \pm 1.391\ \text{rad}$ for large $N$:
   * **Broadside Array ($\theta_0 = 90^\circ$):**
     $$\text{HPBW}_{\text{broadside}} \approx 2\arcsin\!\left(\frac{1.391\lambda}{\pi N d}\right) \approx 0.886\,\frac{\lambda}{N d}\ \text{rad} = \frac{50.8^\circ}{N d / \lambda}$$
   * **Scanned Array at Angle $\theta_0$:** As the beam steers away from broadside ($\theta_0 = 90^\circ$) toward end-fire ($\theta_0 \to 0^\circ$ or $180^\circ$), the projected effective aperture shrinks by $\sin\theta_0$, broadening the beamwidth as:
     $$\text{HPBW}(\theta_0) \approx \frac{\text{HPBW}_{\text{broadside}}}{\sin\theta_0} = \frac{0.886\lambda}{N d \sin\theta_0}\ \text{rad} \qquad (\text{valid away from } \theta_0 = 0^\circ, 180^\circ)$$

### 17.2.5 Directivity of a uniform array

Integrating $|\text{AF}_n(\theta)|^2$ over $4\pi\ \text{sr}$ for a large $N$-element uniform linear array of isotropic elements ($L = Nd \gg \lambda$, spaced below the grating-lobe limit: $d < \lambda$ for broadside, $d < \lambda/2$ for single-beam ordinary end-fire) yields the **maximum directivity** $D_0$:

1. **Broadside Uniform Array ($\alpha = 0$):**
   $$D_{0,\text{broadside}} \approx 2\left(\frac{N d}{\lambda}\right) = \frac{2 L}{\lambda} \qquad \left(\text{exact } D_0 = N \text{ when } d = \frac{\lambda}{2}\right)$$
2. **Ordinary End-Fire Uniform Array ($\alpha = \mp\beta d$):**
   $$D_{0,\text{end-fire}} \approx 4\left(\frac{N d}{\lambda}\right) = \frac{4 L}{\lambda} \qquad \left(\text{valid for } d < \frac{\lambda}{2}\text{; at } d = \frac{\lambda}{2}\text{ a back-fire grating lobe forms at } \theta = 180^\circ\text{, giving exact } D_0 = N\right)$$

*(Notice that an ordinary end-fire array has **twice ($+3\ \text{dB}$) the directivity** of a broadside array of the same length because it radiates a single conical pencil beam along one axis rather than a full $360^\circ$ toroidal fan beam around the array axis!)*

![Figure 17.2](./assets/Figure-17.2.png)
> *Figure 17.2: $N$-element Uniform Linear Array (ULA) geometry of uniform element spacing $d$ and progressive phase excitation $\alpha$, alongside the normalized Array Factor $|\text{AF}_n(\psi)| = \left|\frac{\sin(N\psi/2)}{N\sin(\psi/2)}\right|$ showing main lobe, nulls, minor lobes, First-Null Beamwidth ($\text{FNBW}$), and $-13.46\ \text{dB}$ first side-lobe level.*

---

## 17.3 Types of Linear Arrays

### 17.3.1 Broadside array

In a **broadside array**, all elements are excited **in phase** ($\alpha = 0$), so signals add constructively perpendicular to the array axis ($\theta_0 = 90^\circ$, the broadside plane):
* **Excitation Condition:** $\alpha = 0 \implies \psi = \beta d\cos\theta$.
* **Maximum Spacing Without Grating Lobes:** Setting $\psi = \pm 2\pi$ at $\theta = 0^\circ, 180^\circ$ requires $\beta d < 2\pi \implies d_{\max} < \lambda$.

### 17.3.2 End-fire array

In an **ordinary end-fire array**, the progressive phase shift $\alpha$ exactly compensates the spatial propagation phase delay $\beta d$ along the array axis, directing a single main beam along one end of the array ($\theta_0 = 0^\circ$ or $\theta_0 = 180^\circ$):
* **Beam Along $+\mathbf{a}_z$ ($\theta_0 = 0^\circ$):** $\psi = \beta d\cos\theta + \alpha = 0$ at $\theta = 0^\circ \implies \alpha = -\beta d = -\dfrac{2\pi d}{\lambda}$.
* **Beam Along $-\mathbf{a}_z$ ($\theta_0 = 180^\circ$):** $\psi = 0$ at $\theta = 180^\circ \implies \alpha = +\beta d = +\dfrac{2\pi d}{\lambda}$.
* **Maximum Spacing Without Grating Lobes:** At $\theta = 180^\circ$ (when $\alpha = -\beta d$), $\psi = -2\beta d$; avoiding a second principal maximum at $\psi = -2\pi$ requires $2\beta d < 2\pi \implies d_{\max} < \dfrac{\lambda}{2}$.

### 17.3.3 Phased (scanning) array

To steer the main beam electronically to an **arbitrary scan angle** $\theta_0 \in [0^\circ, 180^\circ]$, set $\psi(\theta_0) = \beta d\cos\theta_0 + \alpha = 0$:

$$\alpha = -\beta d\cos\theta_0 = -\frac{2\pi d}{\lambda}\cos\theta_0$$

Varying $\alpha$ continuously via electronic phase shifters scans the main beam smoothly across space without moving any mechanical parts.

### 17.3.4 Grating lobes and element spacing

As $\theta$ varies across physical space $[0^\circ, 180^\circ]$, the array phase variable $\psi = \beta d\cos\theta + \alpha$ sweeps across the **visible region** $\psi \in [\alpha - \beta d,\ \alpha + \beta d]$ of total span $2\beta d = \frac{4\pi d}{\lambda}$. Whenever element spacing $d$ is too large, additional principal maxima ($\psi = \pm 2\pi, \pm 4\pi, \dots$) enter the visible region, creating undesired full-gain **grating lobes** that steal power from the main beam and cause false radar targets:
* To prevent any grating lobe from appearing when scanning up to maximum angle $\theta_0$ ($\psi = \beta d(\cos\theta - \cos\theta_0)$), we require $|\psi|_{\max} = \beta d(1 + |\cos\theta_0|) < 2\pi$:

$$\frac{d}{\lambda} < \frac{1}{1 + |\cos\theta_0|} = \frac{1}{1 + |\sin\theta_{\text{scan},\max}|}$$

where $\theta_{\text{scan},\max} = |90^\circ - \theta_0|$ is the maximum scan angle measured from broadside. For full hemispherical scanning ($\theta_{\text{scan},\max} = 90^\circ$), element spacing must satisfy **$d < \dfrac{\lambda}{2}$**!

![Figure 17.4](./assets/Figure-17.4.png)
> *Figure 17.4: Emergence of grating lobes in visible space ($|\psi| \le \beta d$) as element spacing $d$ increases from $d = \lambda/2$ (single main lobe, no grating lobes) to $d = \lambda$ (visible grating lobes at $\theta = 0^\circ, 180^\circ$) and $d > \lambda$ for both broadside and scanned arrays.*

### 17.3.5 Hansen-Woodyard end-fire array

W. W. Hansen and J. R. Woodyard (1938) proved that the directivity of a long end-fire array ($N d \gg \lambda$) can be significantly increased beyond ordinary end-fire by introducing an **extra $\pi/N$ progressive phase shift** beyond $\pm\beta d$:

$$\alpha = -\left(\beta d + \frac{\pi}{N}\right) \quad (\text{beam at } \theta_0 = 0^\circ), \qquad \alpha = +\left(\beta d + \frac{\pi}{N}\right) \quad (\text{beam at } \theta_0 = 180^\circ)$$

* **Physical Mechanism:** Adding $\pi/N$ shifts the peak of $|\text{AF}_n(\psi)|$ slightly outside the visible region ($\psi(\theta_0 = 0^\circ) = -\pi/N$), slicing off the rounded top of the main lobe so the visible beam narrows sharply while moving the first null closer to $\theta = 0^\circ$.
* **Performance Trade-Off:**
  * **Enhanced Directivity:** $D_{0,\text{HW}} \approx 1.805\,D_{0,\text{ordinary}} \approx 1.805\left(\dfrac{4 N d}{\lambda}\right) \approx 7.22\left(\dfrac{N d}{\lambda}\right)$ (**$+2.56\ \text{dB}$** boost!).
  * **Higher Side-Lobe Level:** Because visible peak normalization drops to $\left|\text{AF}_n(-\pi/N)\right| \approx \frac{2}{\pi} \approx 0.637$, the relative first side-lobe level degrades from $-13.46\ \text{dB}$ to **$\approx -8.9\ \text{dB}$**, and element spacing must satisfy $d \approx \frac{\lambda}{4}\left(1 - \frac{1}{N}\right) < \frac{\lambda}{2}$ to suppress back-lobe growth.

| Linear Array Type | Progressive Phase $\alpha$ | Main-Beam Direction $\theta_0$ | Max Spacing $d_{\max}$ (No Grating Lobes) | Approximate Directivity $D_0$ (Large $N$) | First Side-Lobe Level | 
| :--- | :--- | :--- | :--- | :--- | :--- | 
| **Broadside Array** | $0$ | $90^\circ$ (perpendicular to axis) | $d < \lambda$ | $2\left(\dfrac{N d}{\lambda}\right)$ | $-13.46\ \text{dB}$ | 
| **Ordinary End-Fire** | $\mp\beta d$ | $0^\circ$ ($-$) or $180^\circ$ ($+$) | $d < \dfrac{\lambda}{2}$ | $4\left(\dfrac{N d}{\lambda}\right)$ | $-13.46\ \text{dB}$ | 
| **Phased (Scanning)** | $-\beta d\cos\theta_0$ | Arbitrary $\theta_0 \in [0^\circ, 180^\circ]$ | $d < \dfrac{\lambda}{1 + |\cos\theta_0|}$ | $\approx 2\left(\dfrac{N d}{\lambda}\right)\sin\theta_0$ | $-13.46\ \text{dB}$ | 
| **Hansen-Woodyard** | $\mp\left(\beta d + \dfrac{\pi}{N}\right)$ | $0^\circ$ ($-$) or $180^\circ$ ($+$) | $d \approx \dfrac{\lambda}{4}\left(1 - \dfrac{1}{N}\right)$ | $7.22\left(\dfrac{N d}{\lambda}\right)$ | $\approx -8.9\ \text{dB}$ | 

![Figure 17.3](./assets/Figure-17.3.png)
> *Figure 17.3: Polar radiation patterns of linear arrays comparing (a) Broadside array ($\alpha = 0$, main beam at $\theta_0 = 90^\circ$), (b) Ordinary End-Fire array ($\alpha = \mp \beta d$, main beam at $\theta_0 = 0^\circ$ or $180^\circ$), (c) Electronic Phased Scanning array ($\alpha = -\beta d\cos\theta_0$), and (d) Hansen-Woodyard enhanced end-fire array ($\alpha = \mp(\beta d + \pi/N)$) achieving narrower beamwidth and higher directivity.*

---

## 17.4 Non-Uniform Arrays

The $-13.46\ \text{dB}$ first side-lobe level of a uniform array is unacceptable in radar and satellite communications where strong interferers or ground clutter can enter through side lobes. **Tapering (weighting) the element current amplitudes** $a_n$ smoothly from a peak at the array center to lower values at the outer edges suppresses side lobes dramatically.

For a symmetric $N$-element linear array with element spacing $d$, substituting $z = e^{j\psi}$ expresses the array factor as a polynomial of degree $N - 1$:

$$\text{AF}(\psi) = \sum_{n=0}^{N-1} a_n e^{j n \psi} = \sum_{n=0}^{N-1} a_n z^n$$

### 17.4.1 Binomial array

Proposed by John Stone Stone (1929), a **binomial array** selects element excitation amplitudes $a_n$ proportional to the **binomial coefficients** in the expansion of $(1 + z)^{N-1}$:

$$a_k = \binom{N - 1}{k} = \frac{(N - 1)!}{k!(N - 1 - k)!}, \qquad k = 0, 1, \dots, N - 1$$

*(For example:* $N = 3 \implies [1, 2, 1]$*;* $N = 4 \implies [1, 3, 3, 1]$*;* $N = 5 \implies [1, 4, 6, 4, 1]$*.)*
* **Array Factor:** $\text{AF}_n(\psi) = \cos^{N-1}\!\left(\dfrac{\psi}{2}\right)$.
* **Properties:**
  1. **Zero Side Lobes:** For element spacing $d \le \lambda/2$, the pattern has **no side lobes whatsoever** ($\text{SLL} = -\infty\ \text{dB}$)!
  2. **Broadest Beamwidth & Low Aperture Efficiency:** Has the widest main beam ($\text{HPBW} \approx \frac{1.06}{\sqrt{N - 1}}\frac{\lambda}{d}$ for $d = \lambda/2$) and extreme amplitude dynamic range for large $N$ (e.g., $N = 10$ requires a $126 : 1$ edge-to-center amplitude ratio, making feed-network design difficult).

### 17.4.2 Dolph-Chebyshev array

C. L. Dolph (1946) applied **Chebyshev polynomials** $T_m(x)$ to solve the optimal array synthesis problem:
* **Chebyshev Polynomials:** Defined recursively by $T_0(x) = 1$, $T_1(x) = x$, and $T_m(x) = 2x\,T_{m-1}(x) - T_{m-2}(x)$, satisfying:
  $$T_m(x) = \begin{cases} \cos\big(m\arccos x\big), & |x| \le 1 \quad (\text{oscillates uniformly between } -1 \text{ and } +1) \\ \cosh\big(m\operatorname{arcosh} x\big), & |x| > 1 \quad (\text{grows monotonically and rapidly}) \end{cases}$$
* **Synthesis Mapping:** For an $N$-element symmetric array ($m = N - 1$), equate the normalized array factor to $T_{N-1}(x)$ via the linear change of variable $x = x_0 \cos(\psi / 2)$:
  $$\text{AF}_n(\psi) = \frac{1}{R_0}\,T_{N-1}\!\left(x_0 \cos\frac{\psi}{2}\right)$$
  where $R_0 = 10^{-\text{SLL}_{\text{dB}}/20} > 1$ is the desired voltage main-lobe-to-side-lobe ratio, and $x_0 > 1$ is fixed by $T_{N-1}(x_0) = R_0$:
  $$x_0 = \cosh\!\left[\frac{1}{N - 1}\operatorname{arcosh}(R_0)\right]$$
* **Optimality Theorem:** A **Dolph-Chebyshev array** produces **all side lobes at the exact same constant level** ($-20\log_{10} R_0\ \text{dB}$) and is mathematically proven to achieve the **narrowest possible first-null and half-power beamwidth for any specified side-lobe level** (and conversely, the lowest possible side-lobe level for any specified beamwidth)!
  *(Note: For very large $N$ and low SLL, Dolph-Chebyshev weights develop sharp upward spikes on the two outermost edge elements to maintain non-decaying far-out side lobes.)*

### 17.4.3 Taylor distribution

To eliminate the impractical outer-edge current spikes and high-frequency tolerance sensitivity of Dolph-Chebyshev arrays for large $N$, T. T. Taylor (1955) modified the Chebyshev pattern so that:
1. The first $\bar{n} - 1$ inner side lobes adjacent to the main beam remain at a **nearly constant specified level** (e.g., $-30\ \text{dB}$ or $-40\ \text{dB}$), while
2. All outer side lobes ($n \ge \bar{n}$) **decay smoothly as $1/\psi$** (matching ideal uniform-aperture asymptotic decay), yielding a smooth, monotonic edge taper easily realized in practical PCB and waveguide feed networks.

### 17.4.4 Side-lobe level versus beamwidth trade-off

| Excitation Taper | Amplitude Distribution $a_n$ | Side-Lobe Behavior | Relative Beamwidth ($\text{HPBW}$) | Aperture Efficiency & Practicality | 
| :--- | :--- | :--- | :--- | :--- | 
| **Uniform** | $a_n = 1$ (constant) | High first SLL ($-13.46\ \text{dB}$), decays as $1/\psi$ | **Narrowest** ($1.00\times$ baseline) | Highest directivity/aperture efficiency ($100\%$); simplest feed | 
| **Taylor** | Smooth bell-shaped edge taper | First $\bar{n}-1$ lobes flat at target SLL, outer lobes decay as $1/\psi$ | Moderate ($1.15\text{--}1.35\times$) | High aperture efficiency ($75\text{--}90\%$); standard in modern radars | 
| **Dolph-Chebyshev** | Chebyshev polynomial coefficients | **All side lobes equal** at target SLL ($\text{SLL}_{\text{dB}} = -20\log_{10} R_0$) | **Minimum possible** for given SLL ($1.10\text{--}1.30\times$) | Optimal SLL-beamwidth trade-off; outer edge spikes at large $N$ | 
| **Binomial** | $a_k = \binom{N-1}{k}$ | **Zero side lobes** ($\text{SLL} = -\infty$) for $d \le \lambda/2$ | **Broadest** ($1.50\text{--}2.50\times$) | Lowest directivity; extreme center-to-edge current ratio for large $N$ | 

![Figure 17.5](./assets/Figure-17.5.png)
> *Figure 17.5: Comparison of non-uniform amplitude excitation distributions and resulting array factor patterns for a 10-element linear array: (a) Uniform taper (narrowest beamwidth, $-13.5\ \text{dB}$ SLL), (b) Binomial taper (zero side lobes, broadest beamwidth), (c) Dolph-Chebyshev taper (all side lobes at equal $-30\ \text{dB}$ level, narrowest beamwidth for specified SLL), and (d) Taylor taper (smoothly decaying near-in side lobes).*

---

## 17.5 Planar and Other Arrays

### 17.5.1 Planar arrays

Whereas a linear array scans a fan beam in only **one angular coordinate** ($\theta$), arranging $M \times N$ elements on a two-dimensional rectangular grid in the $xy$-plane (spacings $d_x, d_y$; progressive phases $\alpha_x, \alpha_y$) produces a symmetric **3D pencil beam** steerable in **both elevation ($\theta_0$) and azimuth ($\phi_0$)**:

1. **Separable Planar Array Factor:** When element weights factor as $I_{mn} = I_{xm} I_{yn}$, the 2D array factor is the product of two orthogonal linear array factors:
   $$\text{AF}_{\text{planar}}(\theta, \phi) = \text{AF}_x(\psi_x) \cdot \text{AF}_y(\psi_y) = \left[\frac{\sin(M\psi_x / 2)}{M\sin(\psi_x / 2)}\right]\left[\frac{\sin(N\psi_y / 2)}{N\sin(\psi_y / 2)}\right]$$
   where:
   $$\psi_x = \beta d_x \sin\theta\cos\phi + \alpha_x, \qquad \psi_y = \beta d_y \sin\theta\sin\phi + \alpha_y$$
2. **2D Electronic Pencil-Beam Steering:** To point the main beam toward $(\theta_0, \phi_0)$, set $\psi_x = 0$ and $\psi_y = 0$:
   $$\alpha_x = -\beta d_x \sin\theta_0\cos\phi_0, \qquad \alpha_y = -\beta d_y \sin\theta_0\sin\phi_0$$
3. **Planar Array Directivity:** For a large planar array of physical aperture area $A_{\text{phys}} = (M d_x)(N d_y)$ scanned to angle $\theta_0$ from broadside ($\theta_0 = 0^\circ$):
   $$D_{0,\text{planar}}(\theta_0) \approx \pi \cos\theta_0\,D_{0x}\,D_{0y} = \frac{4\pi A_{\text{phys}}}{\lambda^2}\cos\theta_0$$
   *(The $\cos\theta_0$ factor reflects the projected aperture foreshortening as the beam scans toward the horizon.)*

### 17.5.2 Circular arrays

A **circular array** places $N$ elements equally around a circle of radius $a$ in the $xy$-plane at azimuthal angles $\phi_n = \frac{2\pi n}{N}$ ($n = 1, \dots, N$):

$$\text{AF}(\theta, \phi) = \sum_{n=1}^{N} I_n\,e^{j\big[\beta a\sin\theta\cos(\phi - \phi_n) + \alpha_n\big]}$$

To steer the main beam to $(\theta_0, \phi_0)$, set $\alpha_n = -\beta a\sin\theta_0\cos(\phi_0 - \phi_n)$. Because of its $360^\circ$ rotational symmetry, a circular array steers its beam **uniformly across all $360^\circ$ of azimuth without beam broadening** (ideal for direction finding, air-traffic control TACAN/VOR beacons, and cellular base stations).

### 17.5.3 Conformal arrays

A **conformal array** conforms directly to a non-planar curved host structure—such as an aircraft fuselage, missile nose cone, ship mast, or automotive roof—eliminating aerodynamic drag and bulky radomes while providing wide angular coverage. Because element normals $\mathbf{a}_{n,i}$ point in different directions and element coordinates $\mathbf{r}_n$ lie on a curved surface, pattern synthesis must compute element-by-element phase delays $-\beta(\mathbf{r}_n \cdot \mathbf{a}_{r0})$ alongside polarization vector projection for each element.

### 17.5.4 Mutual coupling in arrays

In closely spaced arrays ($d \sim \lambda/2$), electromagnetic fields radiated by each element induce currents in neighboring elements through near-field and surface-wave interactions (**mutual coupling**). Modeling the $N$-element array as an $N$-port network governed by mutual impedance matrix $[Z]$:

$$V_m = \sum_{n=1}^{N} Z_{mn} I_n \implies Z_{\text{active},m}(\theta_0, \phi_0) = \frac{V_m}{I_m} = Z_{mm} + \sum_{\substack{n=1 \\ n \ne m}}^{N} Z_{mn}\frac{I_n}{I_m}$$

> [!warning] Common Pitfall
> **Active Impedance Variation & Scan Blindness:** Because the phase ratios $I_n / I_m = e^{j(n-m)\alpha}$ change continuously as a phased array scans its beam angle $(\theta_0, \phi_0)$, the **active input impedance** $Z_{\text{active},m}(\theta_0, \phi_0)$ of every element varies with scan angle! At certain critical scan angles, forced surface-wave resonance can drive $|\Gamma_{\text{active}}| \to 1$, causing complete reflection of transmitter power (**scan blindness**).

![Figure 17.6](./assets/Figure-17.6.png)
> *Figure 17.6: Multi-dimensional and curved array geometries: (a) $M \times N$ planar rectangular array in the $xy$-plane steering a 3D pencil beam toward $(\theta_0, \phi_0)$, (b) $N$-element circular ring array of radius $a$ providing $360^\circ$ azimuthal coverage, and (c) conformal array mounted flush on a curved aerodynamic surface.*

---

## 17.6 Smart and Adaptive Antennas

### 17.6.1 Beamforming

**Smart antennas** combine an antenna array with real-time digital signal processing (DSP) to dynamically shape the radiation pattern in response to the electromagnetic environment:
1. **Switched-Beam Systems:** Use a fixed Butler matrix or lens feed to generate a discrete set of overlapping pre-formed beams and switch to whichever beam yields the highest received signal strength.
2. **Adaptive Digital Beamforming (DBF):** Multiplies the complex baseband signal $x_n(t)$ received at each element $n$ by an adaptive complex weight $w_n = a_n e^{j\phi_n}$ ($y(t) = \mathbf{w}^H \mathbf{x}(t)$). Using algorithms such as **MVDR (Capon)**, **LMS**, or **RLS**, the processor steers the main-beam maximum toward the **Signal of Interest (SOI)** while simultaneously placing **up to $N - 1$ deep pattern nulls** toward co-channel interferers and jammers—maximizing the **Signal-to-Interference-plus-Noise Ratio ($\text{SINR}$)**!

```mermaid
flowchart LR
    A1["Array Elements x1(t) ... xN(t)"] --> W["Complex Digital Weights w1* ... wN*"]
    W --> S["Summation y(t) = w^H x(t)"]
    S --> DSP["Adaptive DSP Engine (MVDR / LMS / RLS)"]
    DSP -- "Updates Weights to Maximize SINR" --> W
```

### 17.6.2 Phased-array systems

1. **Passive Electronically Scanned Array (PESA):** Uses a **single centralized high-power transmitter** (e.g., TWT or klystron) and single central receiver feeding $N$ passive phase shifters through a corporate manifold. High insertion loss in phase shifters and feed lines limits efficiency and precludes simultaneous multi-beam operation.
2. **Active Electronically Scanned Array (AESA):** Places a dedicated solid-state **Transmit/Receive (T/R) module**—integrating a GaN/GaAs Power Amplifier (PA), Low-Noise Amplifier (LNA), digital phase shifter, and variable attenuator—directly behind **every single radiating element**. AESAs eliminate feed-network loss before amplification, offer ultra-high reliability (no single point of failure), and form multiple independent simultaneous beams for radar tracking, electronic warfare, and communications.

### 17.6.3 MIMO antenna concepts

**Multiple-Input Multiple-Output (MIMO)** systems deploy $N_t$ transmitting antennas and $N_r$ receiving antennas (with element spacing $\ge \lambda/2$ for low envelope correlation) to exploit rich multipath scattering ($\mathbf{y} = \mathbf{H}\mathbf{x} + \mathbf{n}$, where $\mathbf{H}$ is the $N_r \times N_t$ complex channel matrix):
1. **Spatial Diversity:** Combats deep multipath fading by sending/combining the same data stream across independently fading spatial paths (achieving diversity order up to $N_t N_r$).
2. **Array / Beamforming Gain:** Coherently aligns transmit/receive weights with the dominant singular vectors of $\mathbf{H}$ to boost average SNR.
3. **Spatial Multiplexing:** Transmits up to $r = \min(N_t, N_r)$ **independent parallel data streams simultaneously at the exact same frequency and time**, multiplying Shannon channel capacity linearly with antenna count:
   $$C = \log_2 \det\!\left(\mathbf{I}_{N_r} + \frac{\text{SNR}}{N_t}\,\mathbf{H}\mathbf{H}^\dagger\right) \qquad \left[\text{bits/s/Hz}\right]$$

![Figure 17.7](./assets/Figure-17.7.png)
> *Figure 17.7: Smart adaptive beamforming and MIMO antenna architectures: (a) adaptive digital beamformer applying complex weights $w_n = a_n e^{j\phi_n}$ to steer a main beam toward a desired user while placing deep pattern nulls toward interferers, and (b) $N_t \times N_r$ MIMO spatial multiplexing / diversity channel model.*

---

## 17.7 Feed Networks and Applications

### 17.7.1 Corporate and series feeds

| Feed Architecture | Topology & Signal Path | Frequency Behavior (Beam Squint) | Amplitude Control & Complexity | 
| :--- | :--- | :--- | :--- | 
| **Corporate (Parallel) Feed** | Binary tree of $1 : 2$ power dividers (Wilkinson, T-junctions, directional couplers) providing **equal electrical path lengths** from input port to every element | **Zero beam squint** across wide frequency bands because differential path delay between elements is zero | Independent amplitude tapering at each divider; larger PCB footprint and higher line loss for large $N$ | 
| **Series Feed** | Single continuous transmission line or waveguide tapping off power sequentially to elements spaced by $d$ | **Frequency-dependent beam squint** ($\Delta\theta_0 / \Delta f \ne 0$) because electrical spacing $\beta d = \frac{2\pi f d}{v_p}$ shifts phase linearly with frequency | Compact, low-loss layout; tightly coupled element impedances require careful traveling-wave or resonant design | 

### 17.7.2 Phase shifters

Electronic beam steering relies on low-loss, reciprocal or non-reciprocal **phase shifters** inserted in each element path:
1. **Digital Switched-Line / Loaded-Line Phase Shifters:** Cascade $B$ binary phase bits ($180^\circ, 90^\circ, 45^\circ, 22.5^\circ, \dots$) switched by PIN diodes, GaAs FETs, or RF MEMS switches, providing discrete phase resolution $\Delta\phi_{\min} = \dfrac{360^\circ}{2^B}$ (phase quantization introduces periodic **quantization side lobes** of level $\approx -6 B\ \text{dB}$).
2. **Analog Phase Shifters:** Continuously vary insertion phase using voltage-controlled **varactor diodes**, **ferroelectric BST capacitors**, or current-controlled **magnetized ferrite toroids**.
3. **True-Time-Delay (TTD) Lines:** Switched physical transmission-line lengths that introduce constant time delay $\Delta\tau$ rather than constant phase shift $\Delta\phi$, eliminating **beam squint** in ultra-wideband phased arrays!

### 17.7.3 Radar and communication arrays

1. **Multi-Function Air-Defense & Naval AESA Radars:** Planar arrays of $1,000\text{--}10,000$ GaN T/R elements performing simultaneous horizon search, multi-target missile tracking, and electronic countermeasures.
2. **5G / 6G Millimeter-Wave Massive MIMO Base Stations:** Hybrid analog-digital planar arrays ($64\text{--}256$ elements at $28/39\ \text{GHz}$) overcoming high free-space path loss through high-gain pencil beamforming and multi-user spatial multiplexing.
3. **LEO Satellite Broadband Constellations:** Flat-panel electronically steered phased-array user terminals and satellite payloads that seamlessly hand off high-speed beams between fast-moving Low Earth Orbit satellites without mechanical gimbals.
4. **Radio Astronomy Interferometers:** Continent-wide sparse arrays (such as the VLA and Event Horizon Telescope) using aperture synthesis to achieve micro-arcsecond angular resolution.

![Figure 17.8](./assets/Figure-17.8.png)
> *Figure 17.8: Array RF feed network architectures: (a) Corporate (parallel) binary power-divider feed network providing equal path lengths and wide instantaneous bandwidth, and (b) Series traveling-wave / resonant feed network offering compact layout with frequency-dependent beam squint.*

---

[[INDEX|← Syllabus]] | [[16-Wire-Antennas|← Previous]] | [[18-Aperture-Microstrip-and-Special-Antennas|Next →]]