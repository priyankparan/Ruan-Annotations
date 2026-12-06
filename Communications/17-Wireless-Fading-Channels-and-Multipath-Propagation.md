---
subject: "Communications"
topic: 17
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[16-Spread-Spectrum-Modulation-and-CDMA|← Previous]] | [[18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 17. Wireless Fading Channels and Multipath Propagation

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

Until now, our study of digital communication assumed an almost idealized channel: an **Additive White Gaussian Noise (AWGN)** link whose attenuation is fixed, known, and constant across both frequency and time. That model accurately describes wired coaxial cables, well-aligned microwave relays, and deep-space links. However, the moment a transmitter and receiver communicate through a terrestrial **mobile radio environment**—surrounded by buildings, hills, trees, vehicles, and moving users—the channel becomes radically harsher.

In a wireless channel, the transmitted electromagnetic wave does not travel along a single clean ray. Instead, it bounces off skyscrapers, diffracts around rooftops, and scatters off street lamps, arriving at the receiver as a superposition of dozens of delayed, attenuated, phase-shifted, and Doppler-shifted replicas. As the user moves by even **half a wavelength** ($\lambda/2 \approx 7.5\text{ cm}$ at $2\text{ GHz}$), these replicas can swing from constructive alignment to nearly total destructive cancellation, plunging the received signal power by $30\text{–}40\text{ dB}$. This chapter builds the complete physical and statistical framework of wireless propagation—from **large-scale path loss and shadowing** to **small-scale multipath fading**—and proves the sobering result that turns AWGN's exponential error-rate waterfall into Rayleigh fading's painfully slow inverse-linear decay.

```mermaid
mindmap
  root((17. Wireless Fading Channels))
    17.1 Large-Scale Propagation
      Free-Space Friis d^-2
      Two-Ray Ground Reflection d^-4
      Log-Distance Path Loss gamma
      Log-Normal Shadowing X_sigma
      Outage & Cell Coverage Area
    17.2 Small-Scale Multipath
      Time-Varying h(tau, t) & PDP
      RMS Delay Spread sigma_tau
      Coherence Bandwidth B_c
      Doppler Shift f_d & Spread B_D
      Coherence Time T_c
      4-Quadrant Fading Map
    17.3 Statistical Models & BER
      Clarke/Jakes & Rayleigh NLOS
      Rician LOS K-Factor & Nakagami-m
      LCR & Average Fade Duration
      Rayleigh BER ~ 1/(4*gamma_bar)
      Outage Capacity
```

---

## 17.1 Large-Scale Propagation Modeling

Wireless signal attenuation operates simultaneously across **three distinct spatial scales**:

1. **Path Loss** (macroscopic scale: $100\text{ m}$ to tens of kilometers): Deterministic decay of average received power with transmitter-receiver separation $d$, governed by wavefront spreading and ground reflection.
2. **Shadowing** (mesoscopic scale: $10\text{ m}$ to $100\text{ m}$): Random slow variation around the distance-dependent mean caused by large obstructions (buildings, hills, foliage) blocking the propagation path.
3. **Small-Scale Multipath Fading** (microscopic scale: $\sim \lambda/2$): Rapid amplitude and phase fluctuations caused by constructive and destructive interference among multiple scattered waves.

Path loss and shadowing together constitute **large-scale propagation**, which governs cell radius, base-station placement, and macro-level link budgets.

### 17.1.1 Free-space path loss vs. two-ray ground-reflection model ($d^{-4}$ roll-off beyond crossover distance)

#### Free-Space Propagation (Review from Chapter 12)
In unobstructed free space with transmitter power $P_t$, antenna gains $G_t$ and $G_r$, carrier wavelength $\lambda = c/f_c$, and separation $d$ in the far field ($d \gg d_f = 2D^2/\lambda$), the **Friis transmission equation** yields:
$$P_r(d) = P_t G_t G_r \left(\frac{\lambda}{4\pi d}\right)^2 \propto d^{-2}$$
Expressed in decibels, received power falls by **$20\text{ dB}$ per decade** of distance (or $6\text{ dB}$ per doubling of distance).

#### Two-Ray Ground-Reflection Model
In terrestrial links, the earth's surface acts as a giant reflector. Even in an open flat plain with zero buildings, the receiver picks up at least **two distinct paths**:
1. A direct **Line-of-Sight (LOS)** ray of path length $d_1$ from transmitting antenna height $h_t$ to receiving antenna height $h_r$.
2. A **ground-reflected ray** of path length $d_2$ bouncing off the flat ground with reflection coefficient $\Gamma$.

At grazing incidence angles ($\theta \to 0$, which holds whenever $d \gg h_t + h_r$), the Fresnel reflection coefficient of the earth for both horizontal and vertical polarizations approaches:
$$\Gamma \approx -1$$
meaning the reflected ray undergoes a **$180^\circ$ ($\pi\text{ rad}$) phase reversal** upon reflection.

Let us derive the exact path-length difference $\Delta d = d_2 - d_1$. Using the method of images (placing a mirror transmitter at height $-h_t$ below ground):
$$d_1 = \sqrt{d^2 + (h_t - h_r)^2}, \qquad d_2 = \sqrt{d^2 + (h_t + h_r)^2}$$
For $d \gg h_t, h_r$, apply the binomial expansion $\sqrt{1 + x} \approx 1 + \frac{x}{2}$:
$$d_1 \approx d + \frac{(h_t - h_r)^2}{2d}, \qquad d_2 \approx d + \frac{(h_t + h_r)^2}{2d}$$
Subtracting gives the path-length difference and corresponding phase difference $\Delta \phi$:
$$\Delta d = d_2 - d_1 \approx \frac{(h_t + h_r)^2 - (h_t - h_r)^2}{2d} = \frac{2 h_t h_r}{d}$$
$$\Delta \phi = \frac{2\pi \Delta d}{\lambda} \approx \frac{4\pi h_t h_r}{\lambda d}$$

Assuming nearly equal amplitudes for the two rays ($d_1 \approx d_2 \approx d$) and $\Gamma = -1$, the complex baseband electric field envelope is:
$$E_{\text{tot}}(d) = E_{\text{LOS}}\left(1 + \Gamma e^{-j\Delta\phi}\right) = E_{\text{LOS}}\left(1 - e^{-j\Delta\phi}\right)$$
Taking the squared magnitude (proportional to received power):
$$|1 - e^{-j\Delta\phi}|^2 = (1 - \cos\Delta\phi)^2 + \sin^2\Delta\phi = 2(1 - \cos\Delta\phi) = 4\sin^2\left(\frac{\Delta\phi}{2}\right)$$
Therefore, the received power under the two-ray model is:
$$P_r(d) = P_t G_t G_r \left(\frac{\lambda}{4\pi d}\right)^2 \cdot 4\sin^2\left(\frac{2\pi h_t h_r}{\lambda d}\right)$$

Now examine the **far-field asymptotic behavior** when $d$ is large enough that $\frac{2\pi h_t h_r}{\lambda d} \ll 1$, so $\sin(x) \approx x$:
$$P_r(d) \approx P_t G_t G_r \left(\frac{\lambda}{4\pi d}\right)^2 \cdot 4\left(\frac{2\pi h_t h_r}{\lambda d}\right)^2 = P_t G_t G_r \frac{h_t^2 h_r^2}{d^4}$$

> [!important] Key Result — Two-Ray Asymptotic Path Loss & Crossover Distance
> Beyond the **crossover (breakpoint) distance**
> $$d_c = \frac{4\pi h_t h_r}{\lambda}$$
> the two-ray received power decays as the **fourth power of distance ($d^{-4}$, i.e., $40\text{ dB/decade}$)** and becomes completely **independent of carrier frequency $\lambda$**:
> $$P_r(d) \approx P_t G_t G_r \frac{h_t^2 h_r^2}{d^4} \qquad (d \gg d_c)$$

Notice the remarkable physical insight hidden in $d_c$:
- For $d < d_c$, the $\sin^2(\Delta\phi/2)$ term oscillates rapidly between local maxima ($+6\text{ dB}$ above free space) and deep nulls as the two rays alternate between in-phase and out-of-phase arrival. The local envelope follows $d^{-2}$.
- At the crossover distance $d_c = \frac{4\pi h_t h_r}{\lambda}$ (obtained by intersecting the asymptotic $d^{-4}$ line with the free-space $d^{-2}$ line: $\left(\frac{\lambda}{4\pi d}\right)^2 = \frac{h_t^2 h_r^2}{d^4}$), the average slope transitions permanently from $d^{-2}$ to $d^{-4}$ (while the final constructive peak occurs slightly earlier at $\Delta\phi = \pi$, i.e., $d_{\max} = \frac{4 h_t h_r}{\lambda}$).
- Beyond $d_c$, the phase difference $\Delta\phi$ shrinks monotonically toward zero, so the $180^\circ$ ground-reflection inversion causes progressively stronger destructive cancellation between the direct and reflected rays, doubling the dB roll-off slope from $20\text{ dB/decade}$ to $40\text{ dB/decade}$.

![Figure 17.1](./assets/Figure-17.1.png)
> *Figure 17.1: Received power versus log-distance for the two-ray ground-reflection model compared with free-space Friis propagation, showing near-field interference fringes, the crossover distance $d_c = 4\pi h_t h_r / \lambda$, and the asymptotic $40\text{ dB/decade}$ ($d^{-4}$) decay.*

### 17.1.2 Simplified log-distance path-loss model (path-loss exponent $\gamma$) and log-normal shadowing ($X_\sigma$)

Real urban, suburban, and indoor environments contain hundreds of reflections, diffractions over rooftops, and scattering through trees—far too complex for exact ray tracing. Wireless engineers capture macroscopic attenuation using the **empirical simplified log-distance path-loss model** anchored at a close-in reference distance $d_0$ (typically $d_0 = 1\text{ m}$–$10\text{ m}$ indoors, $d_0 = 100\text{ m}$–$1\text{ km}$ outdoors):
$$\overline{\text{PL}}(d)\text{ [dB]} = \text{PL}(d_0)\text{ [dB]} + 10\gamma \log_{10}\left(\frac{d}{d_0}\right)$$
Equivalently, in linear power ratio:
$$\frac{P_r(d)}{P_t} = K \left(\frac{d_0}{d}\right)^\gamma$$
where $K = G_t G_r \left(\frac{\lambda}{4\pi d_0}\right)^2$ (or an empirical reference constant) and $\gamma$ (often denoted $n$ in Rappaport's text) is the **path-loss exponent**:

| Environment | Typical Path-Loss Exponent $\gamma$ | Physical Interpretation |
| :--- | :---: | :--- |
| Free space | $2.0$ | Pure spherical spreading |
| Urban macrocell (clear / LOS street canyon) | $2.7\text{–}3.5$ | Waveguiding + ground bounce |
| Shadowed urban cellular radio | $3.5\text{–}5.0$ | Heavy building diffraction / clutter |
| In-building LOS (hallways / corridors) | $1.6\text{–}1.8$ | Waveguide effect ($\gamma < 2$!) |
| Obstructed in-building (floors / walls) | $4.0\text{–}6.0$ | Severe wall/floor penetration losses |

#### Log-Normal Shadowing ($X_\sigma$)
Two mobile users standing at the exact same radial distance $d$ from a base station will experience very different average received powers if one stands in an open plaza while the other stands behind a reinforced concrete building. Because the total attenuation in linear scale is the **product** of many independent multiplicative losses across obstacles, its logarithm (in dB) is the **sum** of many independent random variables. By the **Central Limit Theorem**, the random deviation in dB is Gaussian!

Adding a zero-mean Gaussian random variable $X_\sigma \sim \mathcal{N}(0, \sigma_{\text{dB}}^2)$ yields the **combined path-loss and log-normal shadowing model**:
$$\text{PL}(d)\text{ [dB]} = \text{PL}(d_0)\text{ [dB]} + 10\gamma \log_{10}\left(\frac{d}{d_0}\right) + X_\sigma$$
$$P_r(d)\text{ [dBm]} = P_t\text{ [dBm]} + K_{\text{dB}} - 10\gamma \log_{10}\left(\frac{d}{d_0}\right) - X_\sigma$$
Typical shadowing standard deviations are $\sigma_{\text{dB}} = 4\text{–}12\text{ dB}$ ($\approx 8\text{ dB}$ in typical urban macrocells). Notice the terminology: $X_\sigma$ is **normal in dB**, which means the linear power factor $10^{-X_\sigma/10}$ follows a **log-normal** distribution.

### 17.1.3 Outage probability and cell-coverage area estimation under path loss + shadowing

A receiver requires a minimum received power $P_{\min}$ (receiver sensitivity, in dBm) to maintain acceptable communication quality. Because $P_r(d)\text{ [dBm]}$ is Gaussian with mean $\bar{P}_r(d) = P_t + K_{\text{dB}} - 10\gamma\log_{10}(d/d_0)$ and standard deviation $\sigma_{\text{dB}}$, the **outage probability** at distance $d$ is:
$$P_{\text{out}}(d) = P\big(P_r(d) < P_{\min}\big) = P\left(\frac{P_r(d) - \bar{P}_r(d)}{\sigma_{\text{dB}}} < \frac{P_{\min} - \bar{P}_r(d)}{\sigma_{\text{dB}}}\right) = 1 - Q\left(\frac{P_{\min} - \bar{P}_r(d)}{\sigma_{\text{dB}}}\right) = Q\left(\frac{\bar{P}_r(d) - P_{\min}}{\sigma_{\text{dB}}}\right)$$

> [!tip] Watch the Sign Inside $Q(\cdot)$!
> Always perform a sanity check: when the average received power is well **above** the threshold ($\bar{P}_r(d) > P_{\min}$), the outage probability must be **small** ($< 0.5$). Since $Q(x) < 0.5$ for $x > 0$, we must have:
> $$P_{\text{out}}(d) = Q\left(\frac{\bar{P}_r(d) - P_{\min}}{\sigma_{\text{dB}}}\right) \qquad \text{and} \qquad P_{\text{cov}}(d) = 1 - P_{\text{out}}(d) = Q\left(\frac{P_{\min} - \bar{P}_r(d)}{\sigma_{\text{dB}}}\right)$$
> The quantity $M_{\text{sh}} = \bar{P}_r(R) - P_{\min}$ is the **shadowing fade margin** required at the cell edge $r = R$.

#### Cell-Coverage Area Fraction ($C_{\text{area}}$)
Suppose a circular cell of radius $R$ has outage probability $P_{\text{out}}(R)$ at its boundary $r = R$. Inside the cell ($r < R$), users are closer to the base station and enjoy a much higher average power. What fraction $C_{\text{area}}$ of the **entire circular cell area** $\pi R^2$ receives power above $P_{\min}$?

Integrating the coverage probability $P_{\text{cov}}(r)$ over annular rings of area $2\pi r\,dr$:
$$C_{\text{area}} = \frac{1}{\pi R^2} \int_0^R P\big(P_r(r) \ge P_{\min}\big) \cdot 2\pi r\,dr$$
Define the two dimensionless parameters:
$$a = \frac{P_{\min} - \bar{P}_r(R)}{\sigma_{\text{dB}}}, \qquad b = \frac{10\gamma \log_{10} e}{\sigma_{\text{dB}}}$$
Note that $\bar{P}_r(r) - \bar{P}_r(R) = -10\gamma\log_{10}(r/R) = -(10\gamma\log_{10}e)\ln(r/R)$. Substituting $t = \ln(r/R)$ and evaluating the Gaussian integral by parts yields the celebrated **Jakes cell-coverage formula**:
$$C_{\text{area}} = Q(a) + \exp\left(\frac{2 - 2ab}{b^2}\right) Q\left(\frac{2 - ab}{b}\right)$$
**Special case ($\bar{P}_r(R) = P_{\min}$, i.e., $50\%$ boundary coverage so $a = 0$):**
$$C_{\text{area}} = \frac{1}{2} + \exp\left(\frac{2}{b^2}\right) Q\left(\frac{2}{b}\right)$$
Even when the cell edge has only $50\%$ coverage, the interior pulls total area coverage up to $\sim 70\text{–}85\%$!

#### Worked Example 17.1 (Shadowing Margin & Cell Radius)
A cellular base station transmits $P_t = 40\text{ dBm}$ with $K_{\text{dB}} = -30\text{ dB}$ at reference distance $d_0 = 1\text{ m}$. The urban path-loss exponent is $\gamma = 3.5$ and log-normal shadowing has $\sigma_{\text{dB}} = 8\text{ dB}$. If a mobile receiver requires $P_{\min} = -105\text{ dBm}$, find:
1. The maximum cell radius $R$ for at most $10\%$ outage probability at the cell boundary (given $Q(1.28) \approx 0.10$).
2. The resulting fraction of the cell area $C_{\text{area}}$ that meets the sensitivity requirement.

**Solution:**
1. **Boundary outage requirement:**
   $$P_{\text{out}}(R) = Q\left(\frac{\bar{P}_r(R) - P_{\min}}{\sigma_{\text{dB}}}\right) = 0.10 \implies \frac{\bar{P}_r(R) - (-105)}{8} = 1.28$$
   $$\bar{P}_r(R) = -105 + 8(1.28) = -105 + 10.24 = -94.76\text{ dBm}$$
   (Thus a **$10.24\text{ dB}$ shadow margin** is required!)
   Now equate to the log-distance mean power:
   $$\bar{P}_r(R) = 40 - 30 - 35\log_{10}(R) = -94.76 \implies 35\log_{10}(R) = 104.76$$
   $$\log_{10}(R) = 2.9931 \implies R = 10^{2.9931} \approx 984\text{ m}$$
2. **Cell-area coverage fraction:**
   We have $a = \frac{P_{\min} - \bar{P}_r(R)}{\sigma_{\text{dB}}} = -1.28$ and $b = \frac{10(3.5)(0.4343)}{8} = 1.900$.
   - $Q(a) = Q(-1.28) = 1 - Q(1.28) = 0.90$.
   - $\frac{2 - 2ab}{b^2} = \frac{2 - 2(-1.28)(1.900)}{1.900^2} = \frac{2 + 4.864}{3.61} = 1.901 \implies e^{1.901} = 6.695$.
   - $\frac{2 - ab}{b} = \frac{2 - (-1.28)(1.900)}{1.900} = \frac{4.432}{1.900} = 2.333 \implies Q(2.333) \approx 0.00982$.
   $$C_{\text{area}} = 0.90 + 6.695(0.00982) \approx 0.90 + 0.066 = 0.966 \quad (96.6\%)$$
   Guaranteeing $90\%$ reliability at the boundary automatically achieves **$96.6\%$ area-wide coverage**.

---

## 17.2 Small-Scale Multipath Fading and Channel Characterization

Zooming in to displacements on the order of one carrier wavelength $\lambda$, path loss and shadowing remain constant, yet the received envelope fluctuates wildly. To design equalizers, OFDM cyclic prefixes, and channel estimators, we need a rigorous **linear time-varying (LTV) system model** of the multipath wireless channel.

### 17.2.1 Physical origin of multipath waves, time-varying impulse response $h(\tau, t)$, and Power Delay Profile (PDP)

Suppose a bandpass signal $s(t) = \operatorname{Re}\big\{\tilde{s}(t)e^{j2\pi f_c t}\big\}$ is transmitted through a wireless medium containing $N(t)$ propagation paths (LOS + reflections + diffractions + scatterers). The $n$-th path has a time-varying real attenuation $\alpha_n(t)$ and a time-varying propagation delay $\tau_n(t)$. The received passband signal is:
$$r(t) = \sum_{n=1}^{N(t)} \alpha_n(t)\, s\big(t - \tau_n(t)\big) = \operatorname{Re}\left\{ \left[\sum_{n=1}^{N(t)} \alpha_n(t) e^{-j2\pi f_c \tau_n(t)} \tilde{s}\big(t - \tau_n(t)\big)\right] e^{j2\pi f_c t} \right\}$$
Extracting the **complex baseband equivalent channel impulse response** $h(\tau, t)$—defined as the channel response at observation time $t$ to an impulse applied at time $t - \tau$ (i.e., delay $\tau$ earlier):
$$h(\tau, t) = \sum_{n=1}^{N(t)} \alpha_n(t) e^{-j\phi_n(t)} \delta\big(\tau - \tau_n(t)\big), \qquad \phi_n(t) = 2\pi f_c \tau_n(t)$$
and the baseband input-output relation is the time-varying convolution:
$$\tilde{r}(t) = \int_{-\infty}^{\infty} h(\tau, t)\, \tilde{s}(t - \tau)\, d\tau$$

**Why does a tiny displacement cause massive fading?** Look closely at the phase term $\phi_n(t) = 2\pi f_c \tau_n(t) = \frac{2\pi d_n(t)}{\lambda}$. Even if path length $d_n(t)$ changes by only $\lambda/2$ ($7.5\text{ cm}$ at $2\text{ GHz}$), the delay $\tau_n(t)$ changes by only $0.25\text{ ns}$ (barely affecting the envelope $\tilde{s}(t - \tau_n)$), **yet the carrier phase $\phi_n(t)$ rotates by a full $\pi\text{ radians}$ ($180^\circ$)!** Thus each resolvable or unresolvable multipath component spins rapidly in phase, creating wild interference patterns.

#### WSSUS Assumption and Power Delay Profile (PDP)
For analytical tractability, mobile channels are modeled as **Wide-Sense Stationary Uncorrelated Scattering (WSSUS)**:
1. **WSS in time $t$:** The autocorrelation of $h(\tau, t)$ depends only on the time difference $\Delta t$, not absolute time $t$.
2. **Uncorrelated Scattering (US) in delay $\tau$:** Multipath components arriving at different delays $\tau_1 \neq \tau_2$ come from physically separate scatterers and are statistically uncorrelated.

Under WSSUS, the channel autocorrelation factors as:
$$A_h(\tau_1, \tau_2; \Delta t) = \mathbb{E}\big[h^*(\tau_1, t)\, h(\tau_2, t + \Delta t)\big] = A_c(\tau_1; \Delta t)\,\delta(\tau_1 - \tau_2)$$
Setting $\Delta t = 0$ defines the **Power Delay Profile (PDP)** (also called the *multipath intensity profile*):
$$A_c(\tau) \triangleq A_c(\tau; 0) = \mathbb{E}\big[|h(\tau, t)|^2\big]$$
The PDP gives the average received power as a function of **excess delay** $\tau$ relative to the first arriving path ($\tau = 0$).

![Figure 17.2](./assets/Figure-17.2.png)
> *Figure 17.2: Physical multipath propagation from base station to mobile receiver and the corresponding discrete/continuous Power Delay Profile $A_c(\tau)$ highlighting mean excess delay $\bar{\tau}$, RMS delay spread $\sigma_\tau$, and maximum excess delay $\tau_{\max}$.*

### 17.2.2 Delay spread ($\tau_{\max}$, RMS delay spread $\sigma_\tau$) and Coherence Bandwidth ($B_c \approx \frac{1}{5\sigma_\tau}$)

From the PDP $A_c(\tau)$ (or discrete tap powers $P_k$ at delays $\tau_k$), we define three key **time-dispersion parameters** by treating the normalized PDP $p(\tau) = A_c(\tau) / \int A_c(\tau)\,d\tau$ as a probability density function:

1. **Maximum Excess Delay ($\tau_{\max}$ or $T_m$):** The delay duration between the first arriving multipath component and the last component whose power remains above a specified threshold (e.g., $-20\text{ dB}$ below the strongest tap).
2. **Mean Excess Delay ($\bar{\tau}$):** First moment of the PDP:
   $$\bar{\tau} = \frac{\int_0^\infty \tau\, A_c(\tau)\,d\tau}{\int_0^\infty A_c(\tau)\,d\tau} = \frac{\sum_k P_k \tau_k}{\sum_k P_k}$$
3. **Root-Mean-Square (RMS) Delay Spread ($\sigma_\tau$):** Standard deviation of the PDP (the single most important metric for ISI severity):
   $$\sigma_\tau = \sqrt{\overline{\tau^2} - (\bar{\tau})^2}, \qquad \text{where } \overline{\tau^2} = \frac{\sum_k P_k \tau_k^2}{\sum_k P_k}$$

Typical RMS delay spreads:
- **Indoor office:** $\sigma_\tau \approx 20\text{–}100\text{ ns}$
- **Suburban outdoor:** $\sigma_\tau \approx 0.2\text{–}1\ \mu\text{s}$
- **Dense urban macrocell:** $\sigma_\tau \approx 1\text{–}5\ \mu\text{s}$
- **Hilly / mountainous terrain:** $\sigma_\tau \approx 5\text{–}20\ \mu\text{s}$

#### Coherence Bandwidth ($B_c$) — Frequency-Domain Dual of Delay Spread
Take the Fourier transform of $h(\tau, t)$ with respect to delay $\tau$ to obtain the **time-varying frequency response** $H(f, t) = \int h(\tau, t)e^{-j2\pi f\tau}d\tau$. Under WSSUS, the **spaced-frequency correlation function** $A_H(\Delta f) = \mathbb{E}[H^*(f, t)H(f+\Delta f, t)]$ is precisely the Fourier transform of the PDP $A_c(\tau)$!

By the time-frequency uncertainty property of the Fourier transform, a wide delay spread $\sigma_\tau$ creates rapid ripples across frequency $H(f, t)$, whereas a narrow $\sigma_\tau$ keeps $H(f, t)$ flat over a wide band. The **Coherence Bandwidth $B_c$** is the range of frequencies over which the channel frequency response remains strongly correlated (approximately flat in gain and linear in phase):

> [!important] Key Formula — Coherence Bandwidth
> - For **$90\%$ frequency correlation** ($|A_H(\Delta f)| / A_H(0) \ge 0.9$):
>   $$B_c \approx \frac{1}{50\,\sigma_\tau}$$
> - For **$50\%$ frequency correlation** (standard textbook and GATE EC convention):
>   $$B_c \approx \frac{1}{5\,\sigma_\tau}$$

If a transmitted signal has bandwidth $B_s \ll B_c$, all its frequency components experience essentially the same channel gain and phase (**flat fading**). If $B_s > B_c$, different parts of the signal spectrum suffer different attenuations and phase shifts, distorting the pulse shape and causing severe **Inter-Symbol Interference (ISI)** (**frequency-selective fading**).

### 17.2.3 Mobility, Doppler shift ($f_d = \frac{v}{\lambda}\cos\theta$), Doppler spread ($B_D = 2f_{d,\max}$), and Coherence Time ($T_c \approx \frac{0.423}{f_{d,\max}}$)

While **multipath delay spread** governs variation across **frequency**, **relative motion** (between transmitter, receiver, or moving scatterers) governs variation across **time**.

Consider a mobile receiver moving at constant velocity $v$ toward a plane wave arriving at angle $\theta$ relative to the velocity vector. In time $\Delta t$, the mobile moves distance $v\Delta t$, shortening the propagation path by $\Delta d = v\Delta t \cos\theta$. The carrier phase advances by $\Delta\phi = \frac{2\pi\Delta d}{\lambda} = \frac{2\pi v\cos\theta}{\lambda}\Delta t$, producing an instantaneous frequency shift—the **Doppler shift**:
$$f_d = \frac{1}{2\pi}\frac{d\phi}{dt} = \frac{v}{\lambda}\cos\theta = \frac{v f_c}{c}\cos\theta$$

- Maximum positive Doppler shift ($\theta = 0$, moving directly toward the wave): $+f_{d,\max} = +\frac{v}{\lambda}$.
- Maximum negative Doppler shift ($\theta = \pi$, moving directly away): $-f_{d,\max} = -\frac{v}{\lambda}$.
- Zero Doppler shift ($\theta = \pi/2$, moving perpendicular to arrival): $f_d = 0$.

Because multipath waves arrive from all azimuth angles $\theta \in [0, 2\pi)$ simultaneously, a pure transmitted carrier tone at $f_c$ spreads into a band of frequencies spanning $[f_c - f_{d,\max},\ f_c + f_{d,\max}]$. The width of this spectral broadening is the **Doppler Spread**:
$$B_D = 2 f_{d,\max} = \frac{2v}{\lambda}$$

#### Coherence Time ($T_c$) — Time-Domain Dual of Doppler Spread
The spaced-time autocorrelation $A_H(0; \Delta t)$ is the inverse Fourier transform of the **Doppler Power Spectrum** $S_H(\nu)$. Consequently, a large Doppler spread $B_D$ causes the channel impulse response $h(\tau, t)$ to decorrelate rapidly in time. The **Coherence Time $T_c$** is the time duration over which the channel impulse response remains essentially invariant (strongly correlated):

> [!important] Key Formula — Coherence Time
> - Rough inverse relation: $T_c \approx \frac{1}{f_{d,\max}}$
> - Exact **$50\%$ time-correlation** under Clarke/Jakes isotropic scattering ($J_0(2\pi f_{d,\max} T_c) = 0.5$):
>   $$T_c \approx \frac{9}{16\pi f_{d,\max}} \approx \frac{0.179}{f_{d,\max}}$$
> - Standard **geometric mean rule of thumb** (Rappaport / GATE EC standard):
>   $$T_c = \sqrt{\frac{9}{16\pi f_{d,\max}^2}} \approx \frac{0.423}{f_{d,\max}}$$

*(In exams, explicitly state which formula you use; $T_c \approx \frac{0.423}{f_{d,\max}}$ is the universally accepted default for modern digital wireless links.)*

### 17.2.4 Four-quadrant fading classification: Flat vs. Frequency-Selective and Slow vs. Fast fading

Small-scale fading has **two independent axes**:
1. **Frequency selectivity** (caused by **multipath delay spread** $\sigma_\tau \leftrightarrow B_c$) compares the transmitted **signal bandwidth $B_s$** (or symbol duration $T_s$) against the channel's **coherence bandwidth $B_c$** (or RMS delay spread $\sigma_\tau$).
2. **Time selectivity** (caused by **Doppler spread** $B_D \leftrightarrow T_c$) compares the transmitted **symbol duration $T_s$** (or signal bandwidth $B_s$) against the channel's **coherence time $T_c$** (or Doppler spread $B_D$).

| Fading Type | Time-Domain Condition | Frequency-Domain Condition | Channel Effect on Signal |
| :--- | :---: | :---: | :--- |
| **Flat Fading** | $T_s \gg \sigma_\tau$ | $B_s \ll B_c$ | Single complex multiplicative gain $h(t)$; no ISI, amplitude fades uniformly |
| **Frequency-Selective Fading** | $T_s < \sigma_\tau$ | $B_s > B_c$ | Multiple resolvable taps; pulse smearing & severe ISI; needs equalizer or OFDM |
| **Slow Fading** | $T_s \ll T_c$ | $B_s \gg B_D$ | Channel stays constant over many symbols; channel estimation is feasible |
| **Fast Fading** | $T_s > T_c$ | $B_s < B_D$ | Channel changes *within* a single symbol period; Doppler distortion & error floor |

> [!warning] Crucial Exam Trap — "Fast" vs. "Slow" Does NOT Mean High vs. Low Data Rate!
> A very common mistake is thinking high-speed 5G links experience "fast fading." The exact opposite is usually true! A high data rate means a **very short symbol period $T_s$** (wide $B_s$). Even on a $120\text{ km/h}$ highway ($f_{d,\max} \approx 222\text{ Hz}$ at $2\text{ GHz}$, $T_c \approx 1.9\text{ ms}$), a $10\text{ Mbps}$ signal ($T_s = 0.1\ \mu\text{s}$) satisfies $T_s \ll T_c$ (so it is **slow fading**), whereas $T_s \ll \sigma_\tau$ ($0.1\ \mu\text{s} < 2\ \mu\text{s}$) makes it **strongly frequency-selective**! Conversely, a very low-rate narrowband telemetry link ($T_s = 5\text{ ms}$) at the same vehicle speed experiences **fast, flat fading**.

```mermaid
flowchart LR
    CH["Small-Scale Multipath Channel"] --> TD["Time Dispersion<br/>(Multipath Delay Spread σ_τ)"]
    CH --> FD["Frequency Dispersion<br/>(Doppler Spread B_D)"]
    TD --> FLAT["Flat Fading<br/>B_s ≪ B_c , T_s ≫ σ_τ"]
    TD --> FSEL["Frequency-Selective Fading<br/>B_s > B_c , T_s < σ_τ"]
    FD --> SLOW["Slow Fading<br/>T_s ≪ T_c , B_s ≫ B_D"]
    FD --> FAST["Fast Fading<br/>T_s > T_c , B_s < B_D"]
```

![Figure 17.3](./assets/Figure-17.3.png)
> *Figure 17.3: Four-quadrant small-scale fading classification chart illustrating how signal parameters $(B_s, T_s)$ relative to channel parameters $(B_c, T_c)$ determine flat vs. frequency-selective and slow vs. fast fading regimes.*

#### Worked Example 17.2 (PDP, Delay Spread, Doppler, and Fading Classification)
A mobile receiver travels at $v = 72\text{ km/h}$ in an urban macrocell operating at carrier frequency $f_c = 1.8\text{ GHz}$. Measurements yield a three-tap discrete Power Delay Profile:
- Tap 1: $\tau_1 = 0\ \mu\text{s}$, relative power $0\text{ dB}$
- Tap 2: $\tau_2 = 1.0\ \mu\text{s}$, relative power $-3\text{ dB}$
- Tap 3: $\tau_3 = 2.0\ \mu\text{s}$, relative power $-6\text{ dB}$

Determine: (a) $\bar{\tau}$, $\sigma_\tau$, and $50\%$ coherence bandwidth $B_c$; (b) $f_{d,\max}$ and coherence time $T_c$; and (c) the fading classification for a QPSK link with symbol rate $R_s = 1\text{ Mbaud}$ ($B_s \approx 1\text{ MHz}$).

**Solution:**
1. **Linear tap powers:** $P_1 = 1$, $P_2 = 10^{-0.3} \approx 0.5$, $P_3 = 10^{-0.6} \approx 0.25$. Total power $\sum P_k = 1.75$.
   $$\bar{\tau} = \frac{1(0) + 0.5(1) + 0.25(2)}{1.75} = \frac{1.0}{1.75} = 0.571\ \mu\text{s}$$
   $$\overline{\tau^2} = \frac{1(0)^2 + 0.5(1)^2 + 0.25(2)^2}{1.75} = \frac{1.5}{1.75} = 0.857\ (\mu\text{s})^2$$
   $$\sigma_\tau = \sqrt{0.857 - (0.571)^2} = \sqrt{0.857 - 0.326} = \sqrt{0.531} = 0.729\ \mu\text{s}$$
   $$B_c \approx \frac{1}{5\sigma_\tau} = \frac{1}{5 \times 0.729 \times 10^{-6}} \approx 274.3\text{ kHz}$$
2. **Doppler and Coherence Time:**
   $v = 72\text{ km/h} = 20\text{ m/s}$, $\lambda = \frac{3\times 10^8}{1.8\times 10^9} = \frac{1}{6}\text{ m} \approx 0.1667\text{ m}$.
   $$f_{d,\max} = \frac{v}{\lambda} = \frac{20}{1/6} = 120\text{ Hz}, \qquad B_D = 2 f_{d,\max} = 240\text{ Hz}$$
   $$T_c \approx \frac{0.423}{f_{d,\max}} = \frac{0.423}{120} = 3.525\text{ ms}$$
3. **Classification for $R_s = 1\text{ Mbaud}$ ($T_s = 1\ \mu\text{s}$, $B_s \approx 1\text{ MHz}$):**
   - Frequency selectivity: $B_s = 1\text{ MHz} > B_c = 274.3\text{ kHz}$ (and $T_s = 1\ \mu\text{s} \approx \sigma_\tau$) $\implies$ **Frequency-Selective Fading**!
   - Time selectivity: $T_s = 1\ \mu\text{s} \ll T_c = 3.525\text{ ms}$ (and $B_s \gg B_D = 240\text{ Hz}$) $\implies$ **Slow Fading**!
   - Verdict: **Slow, Frequency-Selective Fading** (channel remains nearly constant for $>3{,}500$ symbols, allowing easy channel estimation, yet suffers severe ISI requiring an equalizer or OFDM).

---

## 17.3 Statistical Fading Models and Performance Impact

Focus now on a **flat-fading** channel where the received baseband signal is simply $\tilde{r}(t) = h(t)\tilde{s}(t) + \tilde{n}(t)$, with complex channel gain $h(t) = h_I(t) + j h_Q(t) = R(t)e^{j\Theta(t)}$. What probability distributions govern the fading envelope $R(t) = |h(t)|$ and instantaneous SNR $\gamma(t)$?

### 17.3.1 Clarke/Jakes isotropic scattering model: Rayleigh envelope PDF (NLOS) and exponential instantaneous SNR $\gamma$

In a heavily cluttered urban **Non-Line-of-Sight (NLOS)** environment, a large number $N$ of scattered waves arrive uniformly from all horizontal angles $\theta_n \sim \mathcal{U}[0, 2\pi)$ with independent uniform phases $\phi_n \sim \mathcal{U}[0, 2\pi)$ and roughly comparable amplitudes. By the **Central Limit Theorem**, the in-phase and quadrature components of $h(t)$ converge to **independent, identically distributed zero-mean Gaussian random processes**:
$$h_I(t) \sim \mathcal{N}(0, \sigma^2), \qquad h_Q(t) \sim \mathcal{N}(0, \sigma^2), \qquad \mathbb{E}[|h|^2] = \Omega = 2\sigma^2$$

#### Rayleigh Envelope Distribution
Transforming $(h_I, h_Q)$ to polar coordinates $R = \sqrt{h_I^2 + h_Q^2} \ge 0$ and $\Theta = \tan^{-1}(h_Q/h_I) \in [0, 2\pi)$ (as derived in Chapter 5) yields uniform phase $\Theta \sim \mathcal{U}[0, 2\pi)$ and the **Rayleigh PDF** for the amplitude $R$:
$$f_R(r) = \frac{r}{\sigma^2} \exp\left(-\frac{r^2}{2\sigma^2}\right) u(r) = \frac{2r}{\Omega} \exp\left(-\frac{r^2}{\Omega}\right) u(r)$$
Key moments of Rayleigh envelope $R$:
- Mean: $\mathbb{E}[R] = \sigma\sqrt{\frac{\pi}{2}} \approx 1.253\sigma$
- Mean-square power: $\mathbb{E}[R^2] = 2\sigma^2 = \Omega$
- Variance: $\operatorname{Var}(R) = \left(2 - \frac{\pi}{2}\right)\sigma^2 \approx 0.429\sigma^2$
- CDF: $F_R(r) = P(R \le r) = 1 - \exp\left(-\frac{r^2}{\Omega}\right)$

#### Exponential Instantaneous SNR Distribution
If the un-faded transmitted energy-per-bit to noise PSD is $E_b/N_0$, the **instantaneous received SNR** is $\gamma = R^2 \frac{E_b}{N_0}$, with average received SNR $\bar{\gamma} = \mathbb{E}[\gamma] = \Omega \frac{E_b}{N_0}$. Since $R^2$ is the sum of squares of two i.i.d. zero-mean Gaussians ($\chi_2^2$), the instantaneous SNR $\gamma$ follows an **exponential distribution**:
$$f_\Gamma(\gamma) = \frac{1}{\bar{\gamma}} \exp\left(-\frac{\gamma}{\bar{\gamma}}\right) u(\gamma)$$
The probability that the instantaneous SNR drops more than $X\text{ dB}$ below its mean (e.g., $\gamma < \gamma_{\text{th}}$) is:
$$P_{\text{out}} = P(\gamma < \gamma_{\text{th}}) = 1 - \exp\left(-\frac{\gamma_{\text{th}}}{\bar{\gamma}}\right) \approx \frac{\gamma_{\text{th}}}{\bar{\gamma}} \qquad (\text{for } \gamma_{\text{th}} \ll \bar{\gamma})$$
**Physical shock:** Even if your average SNR is $\bar{\gamma} = 20\text{ dB}$ ($100\times$ above noise), the channel still falls below $0\text{ dB}$ ($\gamma_{\text{th}} = 1$) about $1\%$ of the time!

#### Clarke/Jakes Autocorrelation and U-Shaped Doppler Spectrum
Under Clarke's 2D isotropic scattering model (uniform angle of arrival $\theta \in [0, 2\pi)$ with a vertical omnidirectional antenna), the autocorrelation of $h_I(t)$ and $h_Q(t)$ is the **zeroth-order Bessel function of the first kind**:
$$R_{h_I}(\tau) = \sigma^2 J_0(2\pi f_{d,\max} \tau)$$
Taking the Fourier transform gives the famous **Jakes (bathtub / U-shaped) Doppler Power Spectral Density**:
$$S_J(f) = \begin{cases} \dfrac{\sigma^2}{\pi f_{d,\max} \sqrt{1 - (f / f_{d,\max})^2}}, & |f| < f_{d,\max} \\ 0, & |f| \ge f_{d,\max} \end{cases}$$
Why does the PSD spike sharply at the band edges $\pm f_{d,\max}$? Because $f_d = f_{d,\max}\cos\theta$ has derivative $\frac{df_d}{d\theta} = -f_{d,\max}\sin\theta = 0$ at $\theta = 0, \pi$—a large range of arrival angles near the forward and backward directions all map into frequencies bunched tightly near $\pm f_{d,\max}$.

### 17.3.2 Rician fading PDF (LOS component, $K$-factor) and Nakagami-$m$ fading

#### Rician Fading (Dominant LOS + Diffuse Scatterers)
When a strong deterministic **Line-of-Sight (LOS)** or specular component of amplitude $A$ is present alongside diffuse scattered multipath ($2\sigma^2$ total scattered power), the in-phase component acquires a nonzero mean $h_I \sim \mathcal{N}(A, \sigma^2)$ while $h_Q \sim \mathcal{N}(0, \sigma^2)$. The envelope $R = \sqrt{h_I^2 + h_Q^2}$ follows the **Rician distribution**:
$$f_R(r) = \frac{r}{\sigma^2} \exp\left(-\frac{r^2 + A^2}{2\sigma^2}\right) I_0\left(\frac{rA}{\sigma^2}\right) u(r)$$
where $I_0(\cdot)$ is the zeroth-order modified Bessel function of the first kind.

The strength of the LOS component is quantified by the **Rician $K$-factor**:
$$K = \frac{\text{Power in LOS component}}{\text{Power in scattered (NLOS) components}} = \frac{A^2}{2\sigma^2}, \qquad K_{\text{dB}} = 10\log_{10} K$$
Check the limiting cases:
- **$K = 0$ ($-\infty\text{ dB}$):** $A = 0$, $I_0(0) = 1$ $\implies$ reduces identically to **Rayleigh fading** (pure NLOS).
- **$K \to \infty$ ($+\infty\text{ dB}$):** Scattered power vanishes $\implies$ reduces to a deterministic **non-fading AWGN channel** (impulse at $r = A$).
- Typical values: Urban microcells $K \approx 3\text{–}10\text{ dB}$; suburban/rural LOS or satellite links $K \approx 7\text{–}15\text{ dB}$.

#### Nakagami-$m$ Fading
Empirical field measurements in indoor, cellular, and ionospheric links often exhibit fading either **more severe** or **less severe** than Rayleigh. The **Nakagami-$m$ distribution** offers a mathematically tractable two-parameter family ($\Omega = \mathbb{E}[R^2]$ and shape parameter $m \ge \frac{1}{2}$):
$$f_R(r) = \frac{2 m^m}{\Gamma(m)\,\Omega^m} r^{2m - 1} \exp\left(-\frac{m r^2}{\Omega}\right) u(r), \qquad m = \frac{\Omega^2}{\mathbb{E}[(R^2 - \Omega)^2]} \ge \frac{1}{2}$$
- **$m = 1/2$:** One-sided Gaussian fading (more severe than Rayleigh).
- **$m = 1$:** Exact **Rayleigh fading**.
- **$m > 1$:** Closely approximates **Rician fading** with $m = \frac{(K + 1)^2}{2K + 1}$ (and yields a Gamma-distributed instantaneous SNR $\gamma$, making closed-form BER derivations much easier than Rician!).
- **$m \to \infty$:** Non-fading AWGN channel.

![Figure 17.4](./assets/Figure-17.4.png)
> *Figure 17.4: (a) Fading envelope PDFs comparing Rayleigh ($K=0, m=1$), Rician ($K=3, 10$), and Nakagami-$m$ ($m=0.5, 2$) for unit average power $\Omega = 1$; (b) Clarke/Jakes U-shaped Doppler power spectral density $S_J(f)$ showing spectral peaks at $\pm f_{d,\max}$.*

### 17.3.3 Level Crossing Rate (LCR) and Average Fade Duration (AFD)

Static PDFs tell us *how often* a signal is in a deep fade, but not *how long* each fade lasts—information essential for choosing interleaver depths, error-correcting code block lengths, and packet sizes. Two **second-order fading statistics** fill this gap:

1. **Level Crossing Rate ($N_R$):** The average number of times per second that the fading envelope $R(t)$ crosses a specified threshold $R_{\text{th}}$ in the **positive-going (upward) direction**:
   $$N_R = \int_0^\infty \dot{r}\, f_{R, \dot{R}}(R_{\text{th}}, \dot{r})\, d\dot{r}$$
   Under Clarke/Jakes Rayleigh fading, $R$ and its time derivative $\dot{R}$ are statistically independent, yielding the closed-form formula:
   $$N_R = \sqrt{2\pi}\, f_{d,\max}\, \rho\, e^{-\rho^2}, \qquad \text{where } \rho \triangleq \frac{R_{\text{th}}}{R_{\text{rms}}} = \sqrt{\frac{\gamma_{\text{th}}}{\bar{\gamma}}}$$
   Notice that $N_R$ peaks at $\rho = 1/\sqrt{2}$ ($-3\text{ dB}$ below RMS) and drops off for both very deep thresholds ($\rho \ll 1$) and very high thresholds ($\rho \gg 1$).

2. **Average Fade Duration ($\bar{\tau}_f$):** The average length of time (in seconds) that the received envelope remains **continuously below** threshold $R_{\text{th}}$ during a single fade event. By ergodicity, the fraction of total time spent below $R_{\text{th}}$ equals $P(R \le R_{\text{th}}) = 1 - e^{-\rho^2}$, and also equals $N_R \cdot \bar{\tau}_f$. Therefore:
   $$\bar{\tau}_f = \frac{P(R \le R_{\text{th}})}{N_R} = \frac{1 - e^{-\rho^2}}{\sqrt{2\pi}\, f_{d,\max}\, \rho\, e^{-\rho^2}} = \frac{e^{\rho^2} - 1}{\sqrt{2\pi}\, f_{d,\max}\, \rho}$$
   For deep fades ($\rho \ll 1$, where $e^{\rho^2} - 1 \approx \rho^2$), this simplifies cleanly to:
   $$\bar{\tau}_f \approx \frac{\rho}{\sqrt{2\pi}\, f_{d,\max}}$$
   **Engineering takeaway:** A faster vehicle ($f_{d,\max}$ larger) crosses into fades more frequently ($N_R \propto f_{d,\max}$), **but each individual fade is shorter** ($\bar{\tau}_f \propto 1/f_{d,\max}$), making time interleaving much easier for fast mobiles than for slow pedestrians!

### 17.3.4 Average BER in Rayleigh fading: exact proof of $P_b \approx \frac{1}{4\bar{\gamma}}$ (inverse-linear decay vs. AWGN exponential!) and outage capacity

This derivation is one of the single most important results in all of wireless communications—and a staple of GATE EC and graduate exams.

#### Exact Derivation of Average BER for Coherent BPSK in Flat Slow Rayleigh Fading
In a slow flat-fading channel, conditioned on a fixed instantaneous received bit-SNR $\gamma$, the channel looks locally like an AWGN channel with bit error probability:
$$P_b(\gamma) = Q(\sqrt{2\gamma}) = \frac{1}{2}\operatorname{erfc}(\sqrt{\gamma})$$
Because $\gamma$ is an exponentially distributed random variable with PDF $f_\Gamma(\gamma) = \frac{1}{\bar{\gamma}} e^{-\gamma/\bar{\gamma}}$ for $\gamma \ge 0$, the **average bit error probability** $\bar{P}_b$ is obtained by integrating $P_b(\gamma)$ over $f_\Gamma(\gamma)$:
$$\bar{P}_b = \int_0^\infty Q(\sqrt{2\gamma})\, \frac{1}{\bar{\gamma}} e^{-\gamma/\bar{\gamma}}\, d\gamma$$

**Step-by-step integration by parts:**
Let $u = Q(\sqrt{2\gamma})$ and $dv = \frac{1}{\bar{\gamma}} e^{-\gamma/\bar{\gamma}} d\gamma$. Then:
- $v = -e^{-\gamma/\bar{\gamma}}$
- Differentiating $Q(\sqrt{2\gamma}) = \frac{1}{\sqrt{2\pi}} \int_{\sqrt{2\gamma}}^\infty e^{-t^2/2}\,dt$ via Leibniz's rule:
  $$du = -\frac{1}{\sqrt{2\pi}} e^{-\gamma} \cdot \frac{1}{\sqrt{2\gamma}}\, d\gamma = -\frac{e^{-\gamma}}{2\sqrt{\pi\gamma}}\, d\gamma$$

Applying $\int_0^\infty u\,dv = [uv]_0^\infty - \int_0^\infty v\,du$:
1. Boundary term:
   $$\big[-Q(\sqrt{2\gamma})\, e^{-\gamma/\bar{\gamma}}\big]_0^\infty = 0 - \big(-Q(0)\cdot 1\big) = \frac{1}{2}$$
2. Remaining integral:
   $$-\int_0^\infty \big(-e^{-\gamma/\bar{\gamma}}\big)\left(-\frac{e^{-\gamma}}{2\sqrt{\pi\gamma}}\right) d\gamma = -\frac{1}{2\sqrt{\pi}} \int_0^\infty \gamma^{-1/2} \exp\left[-\gamma\left(1 + \frac{1}{\bar{\gamma}}\right)\right] d\gamma$$
   Substitute $x = \gamma\left(1 + \frac{1}{\bar{\gamma}}\right) \implies \gamma = \frac{x}{1 + 1/\bar{\gamma}}$, $d\gamma = \frac{dx}{1 + 1/\bar{\gamma}}$, and recall the Gamma integral $\int_0^\infty x^{-1/2} e^{-x}\,dx = \Gamma(1/2) = \sqrt{\pi}$:
   $$-\frac{1}{2\sqrt{\pi}} \cdot \frac{1}{\sqrt{1 + 1/\bar{\gamma}}} \int_0^\infty x^{-1/2} e^{-x}\,dx = -\frac{1}{2}\sqrt{\frac{\bar{\gamma}}{1 + \bar{\gamma}}}$$

Combining both terms gives the **exact closed-form BER of coherent BPSK in Rayleigh fading**:

> [!important] Key Result — Coherent BPSK BER in Rayleigh Fading
> $$\bar{P}_b = \frac{1}{2}\left(1 - \sqrt{\frac{\bar{\gamma}}{1 + \bar{\gamma}}}\right)$$
> At high average SNR ($\bar{\gamma} \gg 1$), apply the Taylor expansion $(1 + 1/\bar{\gamma})^{-1/2} \approx 1 - \frac{1}{2\bar{\gamma}}$:
> $$\bar{P}_b \approx \frac{1}{2}\left[1 - \left(1 - \frac{1}{2\bar{\gamma}}\right)\right] = \frac{1}{4\bar{\gamma}}$$

Repeating the exact same derivation across standard binary modulation schemes yields a classic comparison table:

| Modulation Scheme | AWGN $P_b(\gamma)$ | Exact Rayleigh $\bar{P}_b$ | High-SNR Rayleigh Approximation |
| :--- | :---: | :---: | :---: |
| **Coherent BPSK** | $Q(\sqrt{2\gamma})$ | $\frac{1}{2}\left(1 - \sqrt{\frac{\bar{\gamma}}{1 + \bar{\gamma}}}\right)$ | $\dfrac{1}{4\bar{\gamma}}$ |
| **Coherent BFSK** | $Q(\sqrt{\gamma})$ | $\frac{1}{2}\left(1 - \sqrt{\frac{\bar{\gamma}}{2 + \bar{\gamma}}}\right)$ | $\dfrac{1}{2\bar{\gamma}}$ |
| **DPSK** | $\frac{1}{2}e^{-\gamma}$ | $\dfrac{1}{2(1 + \bar{\gamma})}$ | $\dfrac{1}{2\bar{\gamma}}$ |
| **Non-coherent BFSK** | $\frac{1}{2}e^{-\gamma/2}$ | $\dfrac{1}{2 + \bar{\gamma}}$ | $\dfrac{1}{\bar{\gamma}}$ |

#### Why Is This Result So Devastating?
Compare the SNR required to achieve $\bar{P}_b = 10^{-5}$ for coherent BPSK:
- **In AWGN:** $Q(\sqrt{2\gamma}) = 10^{-5} \implies \gamma \approx 9.1\text{ (linear)} \approx \mathbf{9.6\text{ dB}}$.
- **In Rayleigh fading:** $\frac{1}{4\bar{\gamma}} = 10^{-5} \implies \bar{\gamma} = 25{,}000\text{ (linear)} \approx \mathbf{44.0\text{ dB}}$!

Rayleigh fading inflicts a staggering **$34.4\text{ dB}$ ($2{,}750\times$ power) penalty** at $P_b = 10^{-5}$! Why? Because on a log-log plot, $Q(\sqrt{2\gamma})$ plunges like an exponential waterfall, whereas $\frac{1}{4\bar{\gamma}}$ crawls down as a straight line dropping only **one decade of BER per $10\text{ dB}$ of SNR**. Even when $\bar{\gamma}$ is huge, errors are completely dominated by the rare deep-fade events ($\gamma \lesssim 1$) where the receiver is essentially guessing coins with $P_b \approx 0.5$, occurring with probability $\sim 1/\bar{\gamma}$. This catastrophic penalty is the **single motivation for diversity, coding, OFDM, and MIMO** in Chapter 18.

![Figure 17.5](./assets/Figure-17.5.png)
> *Figure 17.5: Bit Error Rate versus average SNR $\bar{\gamma}_b$ (dB) comparing coherent BPSK in AWGN (exponential waterfall) against Rayleigh fading (inverse-linear $-10\text{ dB/decade}$ slope), demonstrating the $34.4\text{ dB}$ fading penalty at $P_b = 10^{-5}$.*

#### Ergodic Capacity vs. Outage Capacity in Fading Channels
In a flat-fading channel with instantaneous SNR $\gamma = |h|^2 \text{SNR}$, Shannon capacity depends on the channel variation timescale relative to codeword duration:
1. **Ergodic (Average) Capacity** (fast fading / long codewords spanning many independent coherence times $T_c$):
   $$C_{\text{erg}} = B\, \mathbb{E}_\gamma\big[\log_2(1 + \gamma)\big] = B \int_0^\infty \log_2(1 + \gamma)\, f_\Gamma(\gamma)\, d\gamma$$
   By Jensen's inequality (since $\log_2(1 + \gamma)$ is strictly concave), $C_{\text{erg}} < B\log_2(1 + \bar{\gamma})$, though the loss at moderate-to-high SNR is only a modest $\approx 2.5\text{ dB}$ ($e^{-\gamma_E} \approx 0.56$, where $\gamma_E = 0.5772$ is Euler's constant).
2. **Outage Capacity ($C_\epsilon$)** (slow / quasi-static fading where an entire packet sees one constant random realization $\gamma$):
   No nonzero rate can be guaranteed with $100\%$ certainty because $\gamma$ has a nonzero chance of dropping arbitrarily close to zero. Instead, we define the **$\epsilon$-outage capacity $C_\epsilon$** as the highest rate $R$ whose outage probability does not exceed $\epsilon$:
   $$P\big(B\log_2(1 + \gamma) < C_\epsilon\big) = \epsilon$$
   For Rayleigh fading ($P(\gamma < x) = 1 - e^{-x/\bar{\gamma}}$), setting $1 - e^{-(2^{C_\epsilon/B} - 1)/\bar{\gamma}} = \epsilon$ yields:
   $$C_\epsilon = B\log_2\Big(1 - \bar{\gamma}\ln(1 - \epsilon)\Big) \approx B\log_2(1 + \epsilon\,\bar{\gamma}) \qquad (\text{for } \epsilon \ll 1)$$
   At $\epsilon = 1\%$ outage, slow Rayleigh fading effectively divides your SNR by $100$ ($20\text{ dB}$ loss)!

#### Worked Example 17.3 (LCR, AFD, and DPSK vs. BPSK in Rayleigh Fading)
A mobile receiver moving at $v = 108\text{ km/h}$ receives a $f_c = 900\text{ MHz}$ signal undergoing Rayleigh fading with average bit-SNR $\bar{\gamma} = 20\text{ dB}$.
1. Find the Level Crossing Rate $N_R$ and Average Fade Duration $\bar{\tau}_f$ for a threshold $10\text{ dB}$ below the RMS signal level ($\rho = 10^{-10/20} = 0.3162$).
2. Compare the exact average BER of coherent BPSK and DPSK at $\bar{\gamma} = 20\text{ dB}$ ($\bar{\gamma} = 100$).

**Solution:**
1. **Doppler, LCR, and AFD:**
   $v = 108\text{ km/h} = 30\text{ m/s}$, $\lambda = \frac{3\times 10^8}{900\times 10^6} = \frac{1}{3}\text{ m}$.
   $$f_{d,\max} = \frac{v}{\lambda} = 90\text{ Hz}$$
   With $\rho = 0.3162$ ($\rho^2 = 0.1$):
   $$N_R = \sqrt{2\pi}(90)(0.3162)e^{-0.1} = 2.5066 \times 90 \times 0.3162 \times 0.9048 \approx 64.55\text{ crossings/s}$$
   $$\bar{\tau}_f = \frac{e^{0.1} - 1}{\sqrt{2\pi}(90)(0.3162)} = \frac{0.10517}{71.335} \approx 1.474\text{ ms}$$
   *(Check: fraction of time in fade $= N_R \bar{\tau}_f = 64.55 \times 0.001474 = 0.09515 = 1 - e^{-0.1}$. Exact match!)*
2. **Exact Rayleigh BER at $\bar{\gamma} = 100$:**
   - Coherent BPSK:
     $$\bar{P}_{b,\text{BPSK}} = \frac{1}{2}\left(1 - \sqrt{\frac{100}{101}}\right) = \frac{1}{2}(1 - 0.995037) = 2.48 \times 10^{-3} \quad \left(\text{approx: }\frac{1}{400} = 2.50 \times 10^{-3}\right)$$
   - DPSK:
     $$\bar{P}_{b,\text{DPSK}} = \frac{1}{2(1 + 100)} = \frac{1}{202} = 4.95 \times 10^{-3} \quad \left(\text{approx: }\frac{1}{200} = 5.00 \times 10^{-3}\right)$$
   Notice that DPSK pays exactly a **$3\text{ dB}$ ($2\times$ BER) penalty** relative to coherent BPSK at high SNR—without needing a carrier phase estimator!

---

## Chapter 17 Summary & Key Formulas

| Concept | Key Mathematical Expression | Physical Meaning / Exam Note |
| :--- | :--- | :--- |
| **Two-Ray Asymptotic Power** | $P_r(d) \approx P_t G_t G_r \dfrac{h_t^2 h_r^2}{d^4},\ d \gg d_c = \dfrac{4\pi h_t h_r}{\lambda}$ | $40\text{ dB/decade}$ roll-off; independent of $\lambda$ |
| **Log-Distance + Shadowing** | $\text{PL}(d) = \text{PL}(d_0) + 10\gamma\log_{10}(d/d_0) + X_\sigma$ | $X_\sigma \sim \mathcal{N}(0, \sigma_{\text{dB}}^2)$; urban $\gamma \approx 3\text{–}5$ |
| **Shadowing Outage** | $P_{\text{out}}(d) = Q\left(\dfrac{\bar{P}_r(d) - P_{\min}}{\sigma_{\text{dB}}}\right)$ | Shadow margin $M_{\text{sh}} = \bar{P}_r(R) - P_{\min}$ |
| **RMS Delay Spread** | $\sigma_\tau = \sqrt{\overline{\tau^2} - \bar{\tau}^2}$ | Controls frequency selectivity & ISI |
| **Coherence Bandwidth** | $B_c \approx \dfrac{1}{5\sigma_\tau}$ ($50\%$ corr.), $\dfrac{1}{50\sigma_\tau}$ ($90\%$) | Flat fading if $B_s \ll B_c$; freq-selective if $B_s > B_c$ |
| **Doppler Shift & Spread** | $f_d = \dfrac{v}{\lambda}\cos\theta,\ B_D = 2f_{d,\max} = \dfrac{2v}{\lambda}$ | Time variation caused by mobility |
| **Coherence Time** | $T_c \approx \dfrac{0.423}{f_{d,\max}}$ | Slow fading if $T_s \ll T_c$; fast fading if $T_s > T_c$ |
| **Rayleigh Envelope & SNR** | $f_R(r) = \dfrac{r}{\sigma^2}e^{-r^2/2\sigma^2},\ f_\Gamma(\gamma) = \dfrac{1}{\bar{\gamma}}e^{-\gamma/\bar{\gamma}}$ | NLOS isotropic scattering ($K = 0, m = 1$) |
| **Rician $K$-Factor** | $K = \dfrac{A^2}{2\sigma^2}$ | $K=0 \to$ Rayleigh; $K\to\infty \to$ AWGN |
| **LCR & AFD (Rayleigh)** | $N_R = \sqrt{2\pi}f_{d,\max}\rho e^{-\rho^2},\ \bar{\tau}_f = \dfrac{e^{\rho^2}-1}{\sqrt{2\pi}f_{d,\max}\rho}$ | $\rho = R_{\text{th}}/R_{\text{rms}}$; $N_R \bar{\tau}_f = 1 - e^{-\rho^2}$ |
| **BPSK BER in Rayleigh** | $\bar{P}_b = \dfrac{1}{2}\left(1 - \sqrt{\dfrac{\bar{\gamma}}{1+\bar{\gamma}}}\right) \approx \dfrac{1}{4\bar{\gamma}}$ | Inverse-linear decay ($-10\text{ dB/dec}$) vs. AWGN exp |
| **Outage Capacity (Rayleigh)** | $C_\epsilon = B\log_2\big(1 - \bar{\gamma}\ln(1-\epsilon)\big)$ | Slow-fading reliable rate at outage $\epsilon$ |

---

[[INDEX|← Syllabus]] | [[16-Spread-Spectrum-Modulation-and-CDMA|← Previous]] | [[18-Diversity-OFDM-MIMO-and-Modern-Cellular-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]
