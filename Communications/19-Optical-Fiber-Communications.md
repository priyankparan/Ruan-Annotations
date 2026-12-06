---
subject: "Communications"
topic: 19
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems|← Previous]] | [[20-Satellite-Communications|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 19. Optical Fiber Communications

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

Every wireless cell tower, data center, and transoceanic internet cable rests on a single physical backbone: **optical fiber**. Why? Recall from Chapter 1 that information-carrying bandwidth scales with carrier frequency $f_c$. While copper twisted pairs struggle beyond a few hundred MHz and microwave radio operates around $1\text{–}60\text{ GHz}$, near-infrared light at $\lambda = 1550\text{ nm}$ oscillates at an astonishing carrier frequency of:
$$f_c = \frac{c}{\lambda} = \frac{3 \times 10^8\text{ m/s}}{1.55 \times 10^{-6}\text{ m}} \approx \mathbf{193.5\text{ THz}}$$
Even $1\%$ of that optical carrier represents nearly **$2\text{ THz}$ of usable bandwidth** inside a single strand of ultra-pure fused silica ($\text{SiO}_2$) thinner than a human hair—exhibiting attenuation as low as **$0.18\text{ dB/km}$** (allowing signals to travel $>100\text{ km}$ without electronic regeneration!) and complete immunity to electromagnetic interference (EMI). This chapter develops optical fiber communications from **ray optics and waveguide modes**, through **attenuation and dispersion physics**, to **optical sources, photodetectors, link budgets, EDFAs, and DWDM**.

```mermaid
mindmap
  root((19. Optical Fiber Communications))
    19.1 Ray Optics & Waveguides
      Core n_1, Cladding n_2 & TIR
      Acceptance Angle & NA
      V-Number & Cutoff V < 2.405
      SMF, MMF & GRIN Profiles
    19.2 Attenuation & Dispersion
      Rayleigh lambda^-4, IR, OH-, Bends
      Windows: 850, 1310, 1550 nm
      Intermodal Dispersion & B*L
      Chromatic Dispersion & PMD
    19.3 Sources, Detectors & WDM
      LED vs Laser Diode
      PIN vs APD, Responsivity & Noise
      Power Budget & Rise-Time Budget
      EDFA & DWDM Systems
```

---

## 19.1 Ray Optics and Waveguide Propagation in Optical Fibers

### 19.1.1 Optical fiber structure (core $n_1$, cladding $n_2$, jacket) and Total Internal Reflection (TIR)

A dielectric optical fiber consists of three concentric cylindrical layers:
1. **Core (refractive index $n_1$, radius $a$):** Ultra-pure silica glass ($\text{SiO}_2$) lightly doped with germanium dioxide ($\text{GeO}_2$) to slightly raise its refractive index ($n_1 \approx 1.46\text{–}1.48$). Light propagates primarily within this region.
2. **Cladding (refractive index $n_2 < n_1$, standard outer diameter $125\ \mu\text{m}$):** Pure or fluorine-doped silica with slightly lower refractive index ($n_2$ is typically $0.3\%\text{–}2\%$ smaller than $n_1$). The cladding provides the clean optical boundary for reflection, confines the evanescent field away from surface contaminants, and gives mechanical strength.
3. **Buffer Coating / Protective Jacket ($250\ \mu\text{m}$ acrylate + outer polymer sheath):** Protects the glass from moisture, abrasion, and microbending stresses; plays no optical role.

#### Total Internal Reflection (TIR)
By **Snell's Law**, a light ray traveling inside a denser medium ($n_1$) and striking the interface with a rarer medium ($n_2 < n_1$) at angle of incidence $\theta_i$ (measured from the **interface normal**) refracts at angle $\theta_t$ obeying:
$$n_1 \sin\theta_i = n_2 \sin\theta_t$$
Because $n_1 > n_2$, the refracted ray bends *away* from the normal ($\theta_t > \theta_i$). Setting $\theta_t = 90^\circ$ defines the **critical angle $\theta_c$**:
$$\sin\theta_c = \frac{n_2}{n_1} \implies \theta_c = \arcsin\left(\frac{n_2}{n_1}\right)$$
For any ray striking the core-cladding boundary at $\theta_i > \theta_c$, Snell's law yields $\sin\theta_t > 1$ (no real refracted ray exists): **$100\%$ of the optical power reflects back into the core** with zero Fresnel reflection loss! This lossless guiding mechanism is **Total Internal Reflection (TIR)**.

### 19.1.2 Acceptance angle ($\theta_a$), Numerical Aperture ($\text{NA} = \sqrt{n_1^2 - n_2^2} \approx n_1\sqrt{2\Delta}$), and fractional index difference $\Delta$

Not every light ray launched into the flat end-face of a fiber will strike the core-cladding wall steeply enough ($\theta_i \ge \theta_c$) to stay trapped. Let us derive the **maximum external acceptance angle $\theta_a$** (measured from the fiber axis) for a meridional ray entering from an external medium of refractive index $n_0$ (for air, $n_0 = 1$).

1. **Refraction at the air-core end-face:** A ray entering at angle $\theta_a$ refracts inside the core to angle $\theta_r$ relative to the fiber axis:
   $$n_0 \sin\theta_a = n_1 \sin\theta_r$$
2. **Geometry inside the right triangle:** The angle of incidence at the core-cladding wall is complementary to $\theta_r$, i.e., $\theta_i = 90^\circ - \theta_r$. At the threshold of TIR, $\theta_i = \theta_c$, so:
   $$\sin\theta_r = \cos\theta_c = \sqrt{1 - \sin^2\theta_c} = \sqrt{1 - \left(\frac{n_2}{n_1}\right)^2} = \frac{\sqrt{n_1^2 - n_2^2}}{n_1}$$
3. **Substitute back into Snell's law at the end-face:**
   $$n_0 \sin\theta_a = n_1 \cdot \frac{\sqrt{n_1^2 - n_2^2}}{n_1} = \sqrt{n_1^2 - n_2^2}$$

Defining the **Numerical Aperture ($\text{NA}$)** as the dimensionless light-gathering capability of the fiber (for air, $n_0 = 1$, $\text{NA} = \sin\theta_a$) and the **fractional (relative) refractive index difference $\Delta$**:
$$\Delta \triangleq \frac{n_1^2 - n_2^2}{2 n_1^2} \approx \frac{n_1 - n_2}{n_1} \qquad (\text{since } n_1 + n_2 \approx 2n_1 \text{ for weakly guiding fibers } \Delta \ll 1)$$

> [!important] Key Formulas — Numerical Aperture & Acceptance Angle
> $$\text{NA} = n_0 \sin\theta_a = \sqrt{n_1^2 - n_2^2} = n_1\sqrt{2\Delta}$$
> $$\theta_a = \arcsin\left(\frac{\text{NA}}{n_0}\right) \qquad (\text{full acceptance cone angle} = 2\theta_a)$$

Any ray entering within the **acceptance cone** (half-angle $\theta_a$) is guided down the fiber by TIR; any ray entering steeper than $\theta_a$ refracts out into the cladding and is lost! A larger $\text{NA}$ gathers more light from wide-angle LEDs (higher coupling efficiency $\propto \text{NA}^2$), **but** also admits steeper zigzag rays that suffer worse modal dispersion (Section 19.2.3). Typical values: $\text{NA} \approx 0.10\text{–}0.14$ for SMF, $\text{NA} \approx 0.20\text{–}0.30$ for MMF.

![Figure 19.1](./assets/Figure-19.1.png)
> *Figure 19.1: Optical fiber cross-section and meridional ray path illustrating external acceptance cone ($\theta_a$), air-core refraction ($\theta_r$), critical angle ($\theta_c$) at the core-cladding interface, and guided propagation via Total Internal Reflection.*

### 19.1.3 Normalized frequency ($V$-number), single-mode cutoff condition ($V < 2.405$), and mode count $M \approx V^2/2$

Geometric ray optics predicts a continuous fan of allowed angles $\theta_r \le 90^\circ - \theta_c$, which holds only when the core diameter $2a \gg \lambda$. Because light is an electromagnetic wave obeying **Maxwell's equations** with cylindrical boundary conditions, only a **discrete set of self-consistent standing-wave field patterns**—called **guided modes** (labeled $\text{HE}_{lm}, \text{EH}_{lm}, \text{TE}_{0m}, \text{TM}_{0m}$, or under the weakly guiding approximation $\Delta \ll 1$, linearly polarized **$\text{LP}_{lm}$ modes**)—can propagate with constructive transverse interference!

Every guided mode's propagation behavior is governed by a single dimensionless waveguide parameter: the **Normalized Frequency ($V$-number)** (also called the *fiber parameter*):

> [!important] Key Formulas — $V$-Number, Single-Mode Cutoff, and Mode Count
> $$V = \frac{2\pi a}{\lambda}\,\text{NA} = \frac{2\pi a}{\lambda}\sqrt{n_1^2 - n_2^2}$$
> where $a$ is the **core radius** (careful: $2a = d$ is the core diameter!) and $\lambda$ is the free-space optical wavelength.
> - **Single-Mode Cutoff Condition:** The fundamental mode $\text{LP}_{01}$ ($\text{HE}_{11}$) has zero cutoff ($V = 0$), while the second-order mode $\text{LP}_{11}$ cuts off at the first zero of the Bessel function $J_0(V) = 0$, namely **$V_c = 2.405$**. Therefore, a step-index fiber propagates **strictly a single mode** if and only if:
>   $$V < 2.405 \iff \lambda > \lambda_c = \frac{2\pi a\,\text{NA}}{2.405}$$
>   where $\lambda_c$ is the **cutoff wavelength**.
> - **Total Number of Guided Modes ($M$) for large $V$ ($V \gg 2.405$):**
>   - **Step-Index Multimode Fiber:** $M_{\text{step}} \approx \dfrac{V^2}{2}$
>   - **Parabolic Graded-Index (GRIN, $\alpha = 2$) Fiber:** $M_{\text{GRIN}} \approx \dfrac{V^2}{4}$ (exact half of step-index!)

> [!warning] Classic GATE EC Trap — Core Radius $a$ vs. Core Diameter $d$!
> Nine out of ten numerical errors on $V$-number problems come from plugging the **core diameter $d$** instead of the **core radius $a = d/2$** into $V = \frac{2\pi a}{\lambda}\text{NA} = \frac{\pi d}{\lambda}\text{NA}$! Always double-check whether the problem gives radius or diameter.

### 19.1.4 Step-Index Single-Mode (SMF), Step-Index Multimode (MMF), and Graded-Index (GRIN) fiber profiles

Optical fibers are classified into three major structural families based on their refractive index profile $n(r)$:

1. **Step-Index Multimode Fiber (SI-MMF):**
   - Uniform core index $n(r) = n_1$ for $r < a$, stepping abruptly to $n_2$ for $r \ge a$.
   - Large core diameter ($50\text{–}100\ \mu\text{m}$), large $\Delta \approx 1\text{–}2\%$ ($\text{NA} \approx 0.2\text{–}0.3$), supports hundreds to thousands of modes ($V \gg 2.405$).
   - Easy LED coupling and splicing, **but** suffers severe intermodal dispersion ($B\cdot L \approx 10\text{–}50\text{ MHz}\cdot\text{km}$); limited to very short low-speed links.

2. **Graded-Index Multimode Fiber (GRIN-MMF):**
   - Core refractive index decreases smoothly from a peak $n_1$ at the center axis ($r = 0$) to $n_2$ at the core edge ($r = a$) following a power-law profile:
     $$n(r) = \begin{cases} n_1\sqrt{1 - 2\Delta\left(\dfrac{r}{a}\right)^\alpha}, & r < a \\ n_2, & r \ge a \end{cases}$$
     where $\alpha = 2$ is the near-optimal **parabolic profile** ($\alpha \to \infty$ recovers step-index!).
   - **Physical genius of GRIN:** Rays traveling near the axis take a *shorter* physical path through *high-index* glass (slower velocity $v = c/n_1$). Rays curving farther out take a *longer* sinusoidal path, **but** spend time in *lower-index* glass where light travels *faster* ($v = c/n(r) > c/n_1$)! The two effects nearly cancel, equalizing arrival times across modes and boosting $B\cdot L$ by **$50\text{–}100\times$** (to $\sim 0.5\text{–}2\text{ GHz}\cdot\text{km}$, used in enterprise LANs like OM3/OM4 $50/125\ \mu\text{m}$).

3. **Step-Index Single-Mode Fiber (SMF):**
   - Tiny core diameter ($2a \approx 8\text{–}10\ \mu\text{m}$, e.g., ITU-T G.652 standard $9/125\ \mu\text{m}$) and tiny $\Delta \approx 0.25\text{–}0.35\%$ ($\text{NA} \approx 0.12$) engineered so $V < 2.405$ at $1310\text{ nm}$ and $1550\text{ nm}$.
   - Because only **one mode ($\text{LP}_{01}$)** propagates, **intermodal dispersion is identically ZERO**! Bandwidth-distance product exceeds **$100\text{ GHz}\cdot\text{km}$ to tens of $\text{THz}\cdot\text{km}$**, making SMF the universal medium for metro, long-haul, and submarine cables (requiring precision laser diodes and sub-micron splicing).

![Figure 19.2](./assets/Figure-19.2.png)
> *Figure 19.2: Side-by-side comparison of refractive index profiles $n(r)$, ray trajectories, and output optical pulse spreading for Step-Index Multimode (SI-MMF), Parabolic Graded-Index (GRIN), and Single-Mode (SMF) fibers.*

---

## 19.2 Fiber Attenuation and Dispersion Mechanisms

Two fundamental physical limits restrict any optical link:
- **Attenuation (Loss)** sets the **power-limited distance** (signal becomes too faint to distinguish from photodetector noise).
- **Dispersion (Pulse Broadening)** sets the **bandwidth-limited distance** (adjacent optical pulses smear into one another, creating optical Inter-Symbol Interference!).

### 19.2.1 Attenuation coefficient $\alpha$ ($\text{dB/km}$): intrinsic Rayleigh scattering ($\propto \lambda^{-4}$), IR/UV absorption, OH⁻ water peaks, and bending losses

Optical power decays exponentially along a uniform fiber of length $L$:
$$P(L) = P(0)\, e^{-\alpha_p L} = P(0)\, 10^{-\alpha L / 10}$$
where the **attenuation coefficient $\alpha$ in $\text{dB/km}$** is:
$$\alpha\text{ [dB/km]} = \frac{10}{L\text{ [km]}} \log_{10}\left(\frac{P(0)}{P(L)}\right)$$
(Note the conversion: $\alpha\text{ [dB/km]} = 4.343\,\alpha_p\text{ [km}^{-1}\text{]}$.)

Five distinct physical mechanisms combine to shape the fiber loss spectrum:
1. **Rayleigh Scattering (Intrinsic, Dominant for $\lambda < 1.55\ \mu\text{m}$):** Frozen-in microscopic density and refractive-index fluctuations in silica glass (much smaller than $\lambda$) scatter light isotropically out of the guided mode. Rayleigh scattering scales brutally as the **inverse fourth power of wavelength**:
   $$\alpha_R(\lambda) = \frac{C_R}{\lambda^4} \qquad (C_R \approx 0.8\text{–}1.0\text{ dB}\cdot\mu\text{m}^4/\text{km})$$
   At $850\text{ nm}$, $\alpha_R \approx 1.7\text{ dB/km}$; moving to $1550\text{ nm}$ slashes Rayleigh scattering by $(1.55/0.85)^4 \approx 11\times$ down to **$0.15\text{ dB/km}$**!
2. **Ultraviolet (UV) & Infrared (IR) Intrinsic Absorption:** Electronic bandgap transitions cause UV absorption below $0.4\ \mu\text{m}$ (negligible in telecom windows), while vibrational resonances of $\text{Si–O}$ molecular bonds create a steeply rising **IR absorption wall beyond $1.6\ \mu\text{m}$**. The intersection of the falling $\lambda^{-4}$ Rayleigh floor and rising IR wall creates the fundamental minimum loss of silica glass right at **$1550\text{ nm}$ ($\approx 0.15\text{–}0.20\text{ dB/km}$)**!
3. **Extrinsic Impurity Absorption ($\text{OH}^-$ Water Peaks):** Trace hydroxyl ions ($\text{OH}^-$) trapped in glass during manufacturing cause sharp absorption overtone peaks at **$1383\text{ nm}$** (historically huge, now eliminated in modern ITU-T G.652D "zero-water-peak" fibers), $1240\text{ nm}$, and $950\text{ nm}$.
4. **Macrobending Loss:** Wrapping a fiber around too tight a bend radius ($R_b < 1\text{–}3\text{ cm}$) reduces the incidence angle below $\theta_c$, radiating light out of the outer side of the bend (increases exponentially with smaller $R_b$ and longer $\lambda$).
5. **Microbending Loss:** Microscopic random axial ripples pressed onto the fiber by rough cabling/jackets couple guided core modes into leaky cladding modes.

### 19.2.2 Three low-loss optical transmission windows ($850\text{ nm}$, $1310\text{ nm}$ O-band, $1550\text{ nm}$ C-band)

Driven by the silica attenuation curve and available semiconductor optoelectronic materials, optical communications evolved through **three classic low-loss windows**:

| Window | Wavelength & ITU Band | Typical SMF Loss $\alpha$ | Key Optical Property & Primary Application |
| :---: | :--- | :---: | :--- |
| **1st Window** | **$850\text{ nm}$** | $2.0\text{–}3.0\text{ dB/km}$ | Cheap GaAs/AlGaAs LEDs & VCSELs + Si PINs; short-reach MMF data centers ($<500\text{ m}$) |
| **2nd Window** | **$1310\text{ nm}$** (O-band: $1260\text{–}1360\text{ nm}$) | $0.32\text{–}0.40\text{ dB/km}$ | **Zero chromatic dispersion** in standard SMF! Metro networks, PONs, 10G–400G LR optics |
| **3rd Window** | **$1550\text{ nm}$** (C-band: $1530\text{–}1565\text{ nm}$, L-band: $1565\text{–}1625\text{ nm}$) | **$0.18\text{–}0.22\text{ dB/km}$** | **Absolute minimum silica loss + EDFA optical amplification window!** Long-haul & undersea DWDM |

![Figure 19.3](./assets/Figure-19.3.png)
> *Figure 19.3: Attenuation spectrum ($\text{dB/km}$) of fused-silica optical fiber versus wavelength showing the falling Rayleigh scattering limit ($\propto \lambda^{-4}$), rising infrared absorption tail, $\text{OH}^-$ water absorption peaks, and the $850\text{ nm}$, $1310\text{ nm}$, and $1550\text{ nm}$ transmission windows.*

### 19.2.3 Intermodal (modal) dispersion in step-index vs. GRIN fibers and bandwidth-distance product ($B \cdot L$)

In a **multimode fiber**, a short input pulse splits its energy across many modes that travel at different axial group velocities—causing the pulse to stretch in time by $\Delta \tau_{\text{modal}}$ over fiber length $L$.

#### Exact Derivation for Step-Index Multimode Fiber
- **Fastest ray (axial ray, $\theta_r = 0$):** Travels straight down length $L$ at speed $v = c/n_1$:
  $$t_{\min} = \frac{L}{c/n_1} = \frac{n_1 L}{c}$$
- **Slowest guided ray (critical ray at $\theta_i = \theta_c$):** Zigzags at angle $\theta_r = 90^\circ - \theta_c$, traveling total geometric path length $L / \sin\theta_c = L \cdot \frac{n_1}{n_2}$ at speed $c/n_1$:
  $$t_{\max} = \frac{n_1}{c}\left(\frac{L n_1}{n_2}\right) = \frac{n_1^2 L}{c\, n_2}$$

Subtracting gives the **maximum intermodal pulse spread**:
$$\Delta \tau_{\text{modal, step}} = t_{\max} - t_{\min} = \frac{n_1 L}{c}\left(\frac{n_1 - n_2}{n_2}\right) \approx \frac{n_1 L}{c}\,\Delta \approx \frac{L\,\text{NA}^2}{2 n_1 c}$$
And for a **parabolic Graded-Index (GRIN, $\alpha = 2$) fiber**, the axial-vs.-off-axis speed compensation cancels the first-order $\Delta$ term, leaving only a second-order $\Delta^2$ residual:
$$\Delta \tau_{\text{modal, GRIN}} \approx \frac{n_1 L}{8 c}\,\Delta^2$$
**Shocking comparison:** If $\Delta = 0.01$ ($1\%$), the ratio $\frac{\Delta\tau_{\text{GRIN}}}{\Delta\tau_{\text{step}}} = \frac{\Delta}{8} = \frac{1}{800}$—GRIN shrinks modal pulse spreading by **hundreds of times**!

#### Bit-Rate Limit and Bandwidth-Distance Product ($B \cdot L$)
To prevent adjacent pulses from overlapping severely (ISI), the bit period $T_b = 1/R_b$ must exceed the pulse spread $\Delta\tau$ (or standard RMS spread $\sigma_\tau$):
- Conservative **NRZ rule** (using full peak-to-peak spread $\Delta\tau$): $R_{b,\max} \approx \frac{1}{2\Delta\tau}$ (or $R_{b,\max} \cdot L = \text{const}$).
- Standard **Gaussian-pulse RMS criterion** (limiting ISI eye closure to $<1\text{ dB}$, i.e., $\sigma_\tau \le 0.25\,T_b$):
  $$R_{b,\max} \approx \frac{0.25}{\sigma_\tau} \qquad \text{(with } \sigma_{\tau,\text{step}} = \frac{\Delta\tau_{\text{step}}}{2\sqrt{3}} \approx \frac{n_1 L \Delta}{2\sqrt{3}\,c}\text{)}$$
Since dispersion scales linearly with length ($\Delta\tau \propto L$), the maximum bit rate scales inversely with $L$, making the **Bandwidth-Distance Product $B \cdot L$** (in $\text{MHz}\cdot\text{km}$ or $\text{GHz}\cdot\text{km}$) the universal figure of merit for a fiber!

### 19.2.4 Intramodal (chromatic) dispersion (material + waveguide), zero-dispersion wavelength ($1310\text{ nm}$), dispersion-shifted fibers, and PMD

Even inside a **Single-Mode Fiber** (where intermodal dispersion is strictly zero), an optical pulse still broadens! Why? Because every real optical source (LED or laser) emits a nonzero **spectral linewidth $\Delta\lambda$**, and different wavelength components travel at slightly different group velocities $v_g(\lambda) = \left(\frac{d\beta}{d\omega}\right)^{-1}$! This pulse broadening *within a single mode* is **Intramodal (Chromatic) Dispersion**.

Quantified by the **chromatic dispersion parameter $D(\lambda)$** in $\text{ps}/(\text{nm}\cdot\text{km})$:
$$D(\lambda) \triangleq \frac{d}{d\lambda}\left(\frac{1}{v_g}\right) = -\frac{2\pi c}{\lambda^2}\beta_2, \qquad \Delta\tau_{\text{chrom}} = |D(\lambda)| \cdot \Delta\lambda \cdot L$$
Chromatic dispersion is the algebraic sum of two physical mechanisms:
$$D_T(\lambda) = D_M(\lambda) + D_W(\lambda)$$
1. **Material Dispersion ($D_M$):** The refractive index of silica glass varies nonlinearly with wavelength ($n(\lambda)$ via Sellmeier's equation), giving $D_M(\lambda) = -\frac{\lambda}{c}\frac{d^2 n}{d\lambda^2}$. For pure fused silica, $D_M(\lambda)$ is **negative** below $1276\text{ nm}$ (normal dispersion: longer redder wavelengths travel faster), crosses **zero at $1276\text{ nm}$**, and becomes **positive** above $1276\text{ nm}$ (anomalous dispersion: shorter bluer wavelengths travel faster, reaching $+17\text{ to }+20\text{ ps/(nm}\cdot\text{km)}$ at $1550\text{ nm}$).
2. **Waveguide Dispersion ($D_W$):** Even if glass had constant $n$, the fraction of optical power traveling in the lower-index cladding increases with $\lambda$ (as $V \propto 1/\lambda$ decreases), shifting the mode's effective index $n_{\text{eff}}(\lambda)$. In standard fibers, $D_W(\lambda)$ is always **negative** ($\approx -2\text{ to }-5\text{ ps/(nm}\cdot\text{km)}$).

#### Zero-Dispersion Wavelength & Dispersion-Shifted Fibers
- **Standard SMF (G.652):** Adding small negative $D_W$ to $D_M$ nudges the total zero-dispersion crossing $D_T(\lambda_0) = 0$ from $1276\text{ nm}$ to **$\lambda_0 \approx 1310\text{ nm}$**! At $1550\text{ nm}$ (where loss is lowest), standard SMF has $D_T \approx +17\text{ ps/(nm}\cdot\text{km)}$.
- **Dispersion-Shifted Fiber (DSF, G.653):** By engineering a narrower core with higher $\Delta$ (triangular/segmented index profile), engineers make $D_W$ much more negative so $D_T(\lambda) = 0$ shifts directly to **$1550\text{ nm}$**—simultaneously achieving minimum loss AND zero dispersion!
- **Non-Zero Dispersion-Shifted Fiber (NZ-DSF, G.655):** Surprise! In multi-channel DWDM systems, *exact* zero dispersion at $1550\text{ nm}$ causes severe nonlinear **Four-Wave Mixing (FWM)** crosstalk because all wavelengths stay phase-matched! NZ-DSF keeps a small controlled dispersion ($D_T \approx 2\text{–}6\text{ ps/(nm}\cdot\text{km)}$) to suppress FWM while keeping pulse broadening small, and remaining dispersion is corrected via **Dispersion-Compensating Fiber (DCF)** or coherent digital signal processing (DSP).

#### Polarization Mode Dispersion (PMD)
A nominally circular SMF actually supports **two degenerate orthogonal linear polarizations** ($\text{HE}_{11}^x$ and $\text{HE}_{11}^y$). Slight core ellipticity and external mechanical stress break circular symmetry (**birefringence**, $n_x \neq n_y$), causing the two polarizations to travel at slightly different group velocities. Because fiber stress varies randomly along long cables, **PMD grows as the square root of length**:
$$\Delta\tau_{\text{PMD}} = D_{\text{PMD}}\sqrt{L} \qquad \big(D_{\text{PMD}} \approx 0.05\text{–}0.5\text{ ps}/\sqrt{\text{km}}\big)$$
PMD becomes a major impairment at ultra-high per-channel rates ($\ge 40\text{–}100\text{ Gbps}$), overcome today by dual-polarization coherent DSP receivers.

![Figure 19.4](./assets/Figure-19.4.png)
> *Figure 19.4: Chromatic dispersion curves $D(\lambda)$ versus wavelength illustrating material dispersion $D_M$, waveguide dispersion $D_W$, and total dispersion $D_T = D_M + D_W$ crossing zero at $1310\text{ nm}$ for standard SMF and shifted to $1550\text{ nm}$ in Dispersion-Shifted Fiber (DSF).*

---

## 19.3 Optical Sources, Photodetectors, Amplifiers, and WDM

```mermaid
flowchart LR
    DATA["Digital Data"] --> DRV["Laser / LED<br/>Driver"]
    DRV --> TX["Optical Source<br/>(LD / LED)"]
    TX --> FIBER["Optical Fiber<br/>(Loss α, Disp D)"]
    FIBER --> AMP["EDFA<br/>(All-Optical 1550 nm)"]
    AMP --> RX["Photodetector<br/>(PIN / APD)"]
    RX --> TIA["TIA + Clock/Data<br/>Recovery -> Bits"]
```

### 19.3.1 Light-Emitting Diodes (LEDs: spontaneous emission) vs. Laser Diodes (LDs: stimulated emission, coherence, linewidth, threshold current)

Optical transmitters convert electrical current into modulated infrared photons inside a forward-biased **direct-bandgap semiconductor p–n heterojunction** (AlGaAs for $850\text{ nm}$; InGaAsP for $1310/1550\text{ nm}$), where emitted photon wavelength relates to bandgap energy $E_g$ by:
$$E_{\text{ph}} = \frac{hc}{\lambda} \approx E_g \implies \lambda\text{ [}\mu\text{m]} = \frac{1.24}{E_g\text{ [eV]}}$$

| Parameter | Light-Emitting Diode (LED) | Laser Diode (LD: Fabry-Pérot / DFB) |
| :--- | :--- | :--- |
| **Emission Mechanism** | **Spontaneous emission** (random phases & directions) | **Stimulated emission** inside an optical resonant cavity |
| **Optical Output ($L\text{–}I$ curve)** | Nearly linear from $I = 0$ (no threshold) | Negligible below **threshold current $I_{\text{th}}$**; steep linear slope above $I_{\text{th}}$ |
| **Coherence & Beam Divergence** | Incoherent; wide beam ($\pm 40^\circ\text{–}60^\circ$) | Highly coherent; narrow directional beam ($\pm 5^\circ\text{–}15^\circ$) |
| **Spectral Linewidth ($\Delta\lambda$)** | Very wide ($30\text{–}100\text{ nm}$) $\implies$ huge chromatic dispersion! | Ultra-narrow ($1\text{–}3\text{ nm}$ FP; **$<0.05\text{ nm}$** single-frequency **DFB**) |
| **Modulation Bandwidth** | Low ($<200\text{ MHz}$, limited by carrier lifetime) | Very high ($10\text{–}40+\text{ GHz}$ direct or Mach-Zehnder external mod) |
| **Coupled Power into SMF** | Very poor ($-20\text{ to }-15\text{ dBm}$, mainly MMF) | High ($0\text{ to }+13\text{ dBm}$ efficiently into SMF) |
| **Cost & Thermal Stability** | Low cost, simple drive, insensitive to temperature | Higher cost, requires **TEC** temperature & bias control ($I_{\text{th}}$ drifts with $T$) |

### 19.3.2 Photodetectors: PIN photodiode vs. Avalanche Photodiode (APD), quantum efficiency $\eta$, responsivity $\mathcal{R} = \frac{\eta q \lambda}{hc}$, shot & thermal noise

At the receiver, a reverse-biased semiconductor photodiode absorbs incoming photons of energy $h\nu > E_g$, generating electron-hole pairs swept out by the depletion electric field to form photocurrent $I_p$.

#### Quantum Efficiency ($\eta$) and Responsivity ($\mathcal{R}$)
- **Quantum Efficiency ($\eta \in (0, 1]$):** Fraction of incident photons that successfully generate a collected electron-hole pair:
  $$\eta = \frac{\text{Number of electrons collected/s}}{\text{Number of incident photons/s}} = \frac{I_p / q}{P_{\text{in}} / (h\nu)}$$
- **Responsivity ($\mathcal{R}$, in $\text{A/W}$):** Ratio of output photocurrent to incident optical power:

> [!important] Key Formula — Photodiode Responsivity
> $$\mathcal{R} \triangleq \frac{I_p}{P_{\text{in}}} = \frac{\eta q}{h\nu} = \frac{\eta q \lambda}{h c} \approx \frac{\eta \cdot \lambda\text{ [}\mu\text{m]}}{1.24} \quad \text{[A/W]}$$
> *(Notice that at constant $\eta$, responsivity increases linearly with $\lambda$ up to the bandgap cutoff wavelength $\lambda_c = 1.24/E_g$, because longer-wavelength photons carry less energy each—so $1\text{ W}$ contains MORE photons!)*

#### PIN Photodiode vs. Avalanche Photodiode (APD)
1. **PIN Photodiode (p–intrinsic–n):** Inserts a wide undoped **intrinsic ($i$) absorption layer** between $p^+$ and $n^+$ regions. The wide depletion region boosts quantum efficiency ($\eta \approx 0.7\text{–}0.9$) while lowering junction capacitance for fast $10\text{–}50\text{ GHz}$ response at low reverse bias ($5\text{–}10\text{ V}$). Unity internal gain ($M = 1$). Materials: Silicon ($\lambda < 1.1\ \mu\text{m}$), InGaAs ($1.1\text{–}1.65\ \mu\text{m}$).
2. **Avalanche Photodiode (APD):** Operates at high reverse bias ($40\text{–}200\text{ V}$) near breakdown so photo-generated carriers accelerate and trigger **impact ionization**, creating an internal **avalanche multiplication gain $M$** ($M \approx 10\text{–}100$):
   $$I_{p,\text{APD}} = M \mathcal{R} P_{\text{in}}$$
   - **Benefit:** Boosts weak signal photocurrent well above receiver thermal noise, improving receiver sensitivity by **$6\text{–}10\text{ dB}$**!
   - **Trade-off:** Avalanche multiplication is stochastic, introducing an **excess noise factor $F(M) \approx M^x$** ($x \approx 0.3\text{–}0.5$ for Si, $0.7\text{–}1.0$ for InGaAs), creating an **optimal gain $M_{\text{opt}}$** beyond which avalanche shot noise swamps the signal!

#### Photodetector Noise & Electrical SNR
Two primary noise currents degrade an optical receiver of electrical noise bandwidth $B_e$ (with load resistance $R_L$, temperature $T$, dark current $I_d$, and amplifier noise figure $F_n$):
1. **Quantum Shot Noise** (arising from discrete random photon/electron arrivals):
   $$\overline{i_{\text{sh}}^2} = 2 q (I_p + I_d) M^2 F(M) B_e \qquad (\text{for PIN: } M = 1,\ F(1) = 1)$$
2. **Thermal (Johnson-Nyquist) Noise** (from load resistor & transimpedance amplifier):
   $$\overline{i_{\text{th}}^2} = \frac{4 k_B T F_n B_e}{R_L}$$
Combining both gives the **optical receiver electrical SNR**:
$$\text{SNR}_{\text{elec}} = \frac{\big(M \mathcal{R} P_{\text{in}}\big)^2}{2 q (\mathcal{R} P_{\text{in}} + I_d) M^2 F(M) B_e + \dfrac{4 k_B T F_n B_e}{R_L}}$$
- **Thermal-noise-limited regime** (typical PIN receivers): $\text{SNR} \propto P_{\text{in}}^2$ (optical power is squared because $I_p \propto P_{\text{in}}$!). Thus a $1\text{ dB}$ optical power drop causes a **$2\text{ dB}$ electrical SNR drop**!
- **Shot-noise-limited (Quantum-limit) regime** (strong signal or ideal APD): $\text{SNR} \approx \frac{\mathcal{R} P_{\text{in}}}{2q B_e}$ (linear in $P_{\text{in}}$).

### 19.3.3 Optical fiber link power budget and rise-time budget

Designing a practical optical fiber link requires passing **two independent engineering budgets**:

#### 1. Link Power Budget (Ensures Enough Photons Reach the Receiver)
Working cleanly in dBm and dB:
$$P_t\text{ [dBm]} - P_{r,\text{sens}}\text{ [dBm]} = \alpha L + L_{\text{conn}} + L_{\text{splice}} + M_s$$
where:
- $P_t$: average optical power launched into the fiber (dBm),
- $P_{r,\text{sens}}$: minimum required receiver sensitivity for target BER (e.g., $10^{-12}$, in dBm),
- $\alpha L$: total fiber attenuation over length $L$ (dB),
- $L_{\text{conn}} = N_c \alpha_c$: total connector loss (typically $0.3\text{–}0.75\text{ dB}$ per mated pair),
- $L_{\text{splice}} = N_s \alpha_s$: total fusion splice loss (typically $0.05\text{–}0.1\text{ dB}$ per splice),
- $M_s$: **system safety margin** (typically $3\text{–}6\text{ dB}$ to cover laser aging, temperature drift, and future cable repair splices).

#### 2. Link Rise-Time Budget (Ensures Low Dispersion / Clean Eye Opening)
The total system $10\%\text{–}90\%$ step rise time $t_{\text{sys}}$ is the **root-sum-square (RSS)** of transmitter, fiber dispersion, and receiver rise times:
$$t_{\text{sys}} = \sqrt{t_{\text{tx}}^2 + t_{\text{modal}}^2 + t_{\text{chrom}}^2 + t_{\text{rx}}^2}$$
where $t_{\text{rx}} \approx \frac{0.35}{B_{\text{rx}}}$ (for an RC-like front-end of 3-dB bandwidth $B_{\text{rx}}$) and $t_{\text{chrom}} = |D|\cdot \Delta\lambda \cdot L$. To avoid excessive ISI, standard engineering rules require:
- **NRZ signaling:** $t_{\text{sys}} \le 0.70\, T_b = \dfrac{0.70}{R_b}$
- **RZ signaling:** $t_{\text{sys}} \le 0.35\, T_b = \dfrac{0.35}{R_b}$

#### Worked Example 19.1 (End-to-End Single-Mode Fiber Link Design)
A $1550\text{ nm}$ SMF link operates at $R_b = 2.5\text{ Gbps}$ (NRZ) over $L = 60\text{ km}$ using a DFB laser with $P_t = +3\text{ dBm}$, linewidth $\Delta\lambda = 0.2\text{ nm}$, and $t_{\text{tx}} = 80\text{ ps}$. The fiber has core diameter $d = 9\ \mu\text{m}$, $n_1 = 1.468$, $n_2 = 1.463$, attenuation $\alpha = 0.22\text{ dB/km}$, and chromatic dispersion $D = 17\text{ ps/(nm}\cdot\text{km)}$. The link includes $2$ connectors ($0.5\text{ dB}$ each) and $12$ fusion splices ($0.08\text{ dB}$ each). The InGaAs PIN receiver has $\eta = 0.85$, sensitivity $P_{r,\text{sens}} = -24\text{ dBm}$, and $t_{\text{rx}} = 100\text{ ps}$.
1. Verify single-mode operation at $1550\text{ nm}$ ($V < 2.405$).
2. Compute the photodiode responsivity $\mathcal{R}$ and check both the **power budget** (with $6\text{ dB}$ margin) and the **rise-time budget**.

**Solution:**
1. **Single-Mode Check:**
   Core radius $a = d/2 = 4.5\ \mu\text{m}$.
   $$\text{NA} = \sqrt{1.468^2 - 1.463^2} = \sqrt{2.155024 - 2.140369} = \sqrt{0.014655} = 0.1211$$
   $$V = \frac{2\pi a}{\lambda}\text{NA} = \frac{2\pi(4.5\ \mu\text{m})}{1.55\ \mu\text{m}}(0.1211) = \mathbf{2.209 < 2.405} \implies \textbf{Single-mode confirmed!}$$
2. **Responsivity:**
   $$\mathcal{R} = \frac{\eta \cdot \lambda\text{ [}\mu\text{m]}}{1.24} = \frac{0.85 \times 1.55}{1.24} = \mathbf{1.0625\text{ A/W}}$$
3. **Power Budget:**
   - Available power budget: $P_t - P_{r,\text{sens}} = +3 - (-24) = 27.0\text{ dB}$.
   - Total link loss:
     - Fiber: $0.22 \times 60 = 13.20\text{ dB}$
     - Connectors: $2 \times 0.5 = 1.00\text{ dB}$
     - Splices: $12 \times 0.08 = 0.96\text{ dB}$
     - Total loss $= 15.16\text{ dB}$.
   - Remaining margin: $M_s = 27.0 - 15.16 = \mathbf{11.84\text{ dB} > 6\text{ dB}}$ $\implies$ **Power budget PASSES with $5.84\text{ dB}$ surplus!**
4. **Rise-Time Budget (NRZ at $2.5\text{ Gbps} \implies T_b = 400\text{ ps}$):**
   - Allowable system rise time: $t_{\text{max}} = 0.70\, T_b = 0.70(400) = \mathbf{280\text{ ps}}$.
   - Modal dispersion: $t_{\text{modal}} = 0$ (single-mode fiber!).
   - Chromatic dispersion: $t_{\text{chrom}} = |D|\cdot \Delta\lambda \cdot L = 17 \times 0.2 \times 60 = \mathbf{204\text{ ps}}$.
   - Total system rise time:
     $$t_{\text{sys}} = \sqrt{80^2 + 0^2 + 204^2 + 100^2} = \sqrt{6400 + 41616 + 10000} = \sqrt{58016} = \mathbf{240.9\text{ ps} \le 280\text{ ps}}$$
   - **Rise-time budget PASSES!** (Notice that if we had used an LED with $\Delta\lambda = 40\text{ nm}$ instead of a DFB laser, $t_{\text{chrom}}$ would explode to $40{,}800\text{ ps}$—completely destroying the $2.5\text{ Gbps}$ link!)

### 19.3.4 Erbium-Doped Fiber Amplifiers (EDFA at $1550\text{ nm}$) and Dense Wavelength-Division Multiplexing (DWDM)

Before 1990, long-haul fiber cables required expensive **O–E–O (Optical-Electrical-Optical) regenerators** every $60\text{ km}$—converting light to electronics, regenerating a single bit rate, and re-transmitting with a laser. Two synergistic inventions completely transformed global telecommunications:

1. **Erbium-Doped Fiber Amplifier (EDFA):**
   Splice a $10\text{–}30\text{ m}$ coil of silica fiber lightly doped with rare-earth **Erbium ions ($\text{Er}^{3+}$)** directly into the transmission line and pump it with a $980\text{ nm}$ or $1480\text{ nm}$ diode laser. Pump photons excite $\text{Er}^{3+}$ ions to a metastable upper energy level; when weak incoming **$1550\text{ nm}$ C-band** signal photons ($1530\text{–}1565\text{ nm}$) arrive, they trigger **stimulated emission**—directly amplifying the optical signal **purely in the optical domain** by **$20\text{–}35\text{ dB}$** with low noise figure ($\text{NF} \approx 4\text{–}5\text{ dB}$, near the $3\text{ dB}$ quantum limit of Amplified Spontaneous Emission, ASE), completely bit-rate and modulation-format transparent!

2. **Dense Wavelength-Division Multiplexing (DWDM):**
   Just like FDM packs multiple radio stations onto different RF frequencies, **DWDM** launches **$80\text{–}160+$ independent laser wavelengths** ($\lambda_1, \lambda_2, \dots, \lambda_N$, spaced by ITU grids of **$50\text{ GHz}$ ($0.4\text{ nm}$) or $100\text{ GHz}$ ($0.8\text{ nm}$)** across the $35\text{ nm}$ C-band) into a **single strand of single-mode fiber** using Arrayed Waveguide Gratings (AWGs) or thin-film filters!
   - **The Magic Synergy:** A **single EDFA** amplifies **all 100+ DWDM wavelengths simultaneously** in one optical coil!
   - With $100$ wavelengths each carrying $400\text{ Gbps}$ (via dual-polarization coherent 16-QAM/64-QAM DSP), a single glass fiber strand carries **$40\text{ Tbps}$ across entire oceans**!

![Figure 19.5](./assets/Figure-19.5.png)
> *Figure 19.5: (a) Optical power vs. drive current ($L\text{–}I$) and spectral linewidth comparison between LED and Laser Diode (LD); (b) Long-haul DWDM optical link multiplexing $N$ C-band wavelengths amplified simultaneously by in-line Erbium-Doped Fiber Amplifiers (EDFAs).*

---

## Chapter 19 Summary & Key Formulas

| Concept | Key Mathematical Expression | Physical Meaning / Exam Note |
| :--- | :--- | :--- |
| **Critical Angle (TIR)** | $\theta_c = \arcsin\left(\dfrac{n_2}{n_1}\right)$ | Core $n_1 >$ Cladding $n_2$; lossless guiding for $\theta_i > \theta_c$ |
| **Numerical Aperture & $\Delta$** | $\text{NA} = n_0\sin\theta_a = \sqrt{n_1^2 - n_2^2} \approx n_1\sqrt{2\Delta}$ | $\Delta = \dfrac{n_1^2 - n_2^2}{2n_1^2} \approx \dfrac{n_1 - n_2}{n_1}$ |
| **$V$-Number & SMF Cutoff** | $V = \dfrac{2\pi a}{\lambda}\text{NA} < 2.405 \implies \lambda > \lambda_c$ | $a$ is core **radius**! Mode count: $M_{\text{step}} \approx V^2/2$, $M_{\text{GRIN}} \approx V^2/4$ |
| **Fiber Attenuation** | $\alpha\text{ [dB/km]} = \dfrac{10}{L}\log_{10}\left(\dfrac{P(0)}{P(L)}\right)$ | Rayleigh $\propto \lambda^{-4}$; min loss $\approx 0.2\text{ dB/km}$ at $1550\text{ nm}$ |
| **Modal Dispersion** | $\Delta\tau_{\text{step}} \approx \dfrac{n_1 L \Delta}{c},\quad \Delta\tau_{\text{GRIN}} \approx \dfrac{n_1 L \Delta^2}{8c}$ | Zero in SMF; GRIN reduces spread by $\sim 8/\Delta$ |
| **Chromatic Dispersion & PMD** | $\Delta\tau_{\text{chrom}} = |D_M + D_W|\,\Delta\lambda\,L,\quad \Delta\tau_{\text{PMD}} = D_{\text{PMD}}\sqrt{L}$ | $D_T = 0$ at $1310\text{ nm}$ (SMF) or $1550\text{ nm}$ (DSF) |
| **Photodiode Responsivity** | $\mathcal{R} = \dfrac{I_p}{P_{\text{in}}} = \dfrac{\eta q \lambda}{hc} \approx \dfrac{\eta\,\lambda[\mu\text{m}]}{1.24}\text{ A/W}$ | APD multiplies current by $M$ with excess noise $F(M)$ |
| **Photodiode Noise** | $\overline{i_{\text{sh}}^2} = 2q(I_p+I_d)M^2 F(M)B_e,\ \overline{i_{\text{th}}^2} = \dfrac{4k_B T F_n B_e}{R_L}$ | Thermal-limited $\text{SNR}_{\text{elec}} \propto P_{\text{in}}^2$ |
| **Power & Rise-Time Budgets** | $P_t - P_{r,\text{sens}} = \alpha L + L_c + L_s + M_s$<br>$t_{\text{sys}} = \sqrt{t_{\text{tx}}^2 + t_{\text{modal}}^2 + t_{\text{chrom}}^2 + t_{\text{rx}}^2} \le 0.7 T_b\text{ (NRZ)}$ | Both budgets must pass simultaneously ($0.35 T_b$ for RZ) |
| **EDFA & DWDM** | C-band $1530\text{–}1565\text{ nm}$, $50/100\text{ GHz}$ ITU grid | Single all-optical EDFA amplifies 100+ DWDM channels |

---

[[INDEX|← Syllabus]] | [[18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems|← Previous]] | [[20-Satellite-Communications|Next →]] | [[CHEATSHEET|Cheat Sheet]]
