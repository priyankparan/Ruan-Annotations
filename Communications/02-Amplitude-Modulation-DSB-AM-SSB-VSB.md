---
subject: "Communications"
topic: 2
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[01-Introduction-to-Communication-Systems-and-Spectral-Review|← Previous]] | [[03-Angle-Modulation-PM-and-FM|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 2. Amplitude Modulation: DSB-SC, Conventional AM, SSB, and VSB

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Amplitude Modulation))
    DSB-SC
      Waveform and 2W Spectrum
      Balanced and Ring Modulators
      Coherent Demodulation and Phase Error
      Quadrature Carrier Multiplexing QCM
    Conventional AM DSB-LC
      Modulation Index and Overmodulation
      Single-Tone and Multi-Tone Power Efficiency
      Square-Law and Switching Modulators
      Envelope Detector RC Design and Diagonal Clipping
    SSB-SC
      Canonical Hilbert Formula USB and LSB
      Frequency Discrimination Filtering Method
      Hartley Phase-Shift and Weaver Methods
      Coherent Demodulation and Phase Distortion
    VSB
      Low-Frequency Video Motivation
      Exact Vestigial Symmetry Condition
      AM DSB-SC SSB-SC VSB Comparison
```

---

## 2.1 Double-Sideband Suppressed-Carrier (DSB-SC) Modulation

In **linear (amplitude) modulation**, the amplitude of a high-frequency sinusoidal carrier $c(t) = A_c\cos(2\pi f_c t)$ varies linearly with a baseband message signal $m(t)$ whose spectrum $M(f)$ is bandlimited to $W\text{ Hz}$ (with $f_c \gg W$). The conceptually purest form of linear modulation simply multiplies $m(t)$ directly by the carrier—producing **Double-Sideband Suppressed-Carrier (DSB-SC)** modulation.

### 2.1.1 Time-domain waveform, frequency spectrum, and transmission bandwidth ($2W$)

Multiplying the message $m(t)$ by the carrier $A_c\cos(2\pi f_c t)$ yields the DSB-SC signal:

$$s_{\text{DSB-SC}}(t) = A_c\,m(t)\cos(2\pi f_c t)$$

Let us examine both its time-domain geometry and its frequency-domain structure:

1. **Time-Domain Behavior (Phase Reversal at Zero Crossings):** Whenever $m(t)$ changes sign (crosses zero), $A_c m(t)\cos(2\pi f_c t)$ flips polarity—equivalent to a **$180^\circ$ phase reversal** of the carrier! Consequently, the true mathematical *envelope* $|A_c m(t)|$ is a full-wave rectified version of $m(t)$ rather than $m(t)$ itself. That single geometric fact explains why a simple diode envelope detector **cannot** demodulate DSB-SC without severe distortion.
2. **Frequency-Domain Spectrum:** Applying the Fourier modulation property (§1.2.1):
   $$S_{\text{DSB-SC}}(f) = \frac{A_c}{2}\Big[M(f - f_c) + M(f + f_c)\Big]$$
   Looking at positive frequencies ($f > 0$), the baseband spectrum $M(f)$ spanning $[-W, +W]$ is translated symmetrically around $+f_c$ into $[f_c - W, f_c + W]$:
   * **Upper Sideband (USB):** Frequencies in $[f_c, f_c + W]$ (corresponding to $f > 0$ of $M(f)$).
   * **Lower Sideband (LSB):** Frequencies in $[f_c - W, f_c]$ (corresponding to $f < 0$ of $M(f)$, i.e., a mirror image of the USB).
   * **Suppressed Carrier:** Notice there is **no** spectral impulse $\delta(f \pm f_c)$ at the carrier frequency (assuming $m(t)$ has zero DC component). Every single watt of transmitted power goes strictly into the information-bearing sidebands!
3. **Transmission Bandwidth and Power:**
   $$B_{\text{DSB-SC}} = (f_c + W) - (f_c - W) = 2W$$
   Assuming $f_c \gg W$ so $\cos^2(2\pi f_c t) = \frac{1}{2}[1 + \cos(4\pi f_c t)]$ has its double-frequency term orthogonal to $m^2(t)$, the average transmitted power is:
   $$P_{\text{DSB-SC}} = \left\langle A_c^2 m^2(t)\cos^2(2\pi f_c t) \right\rangle = \frac{A_c^2}{2}\,P_m$$
   where $P_m = \langle m^2(t)\rangle$ is the average message power. Because **100%** of this power resides in the sidebands, DSB-SC achieves **100% power efficiency** ($\eta = 100\%$).

![Figure 2.1](./assets/Figure-2.1.png)
> *Figure 2.1: DSB-SC modulation in time and frequency—showing $180^\circ$ carrier phase reversals at every zero crossing of $m(t)$ and the symmetric two-sided passband spectrum of bandwidth $2W$ with no carrier impulse.*

### 2.1.2 Generation circuits: product modulators, balanced modulators, and ring (switching) modulators

Because DSB-SC requires multiplying two time-varying voltages $m(t)$ and $\cos(2\pi f_c t)$, linear resistors/capacitors alone can never generate it; a **nonlinear** or **time-varying (switching)** device is mandatory.

1. **Product Modulator (Analog Multiplier IC):** An integrated four-quadrant Gilbert-cell multiplier (such as AD633 or MC1496) directly computes $v_o(t) = k\,m(t)\,c(t)$. Clean and wideband, though limited in linearity at very high RF powers.
2. **Balanced Modulator (Cancellation of Carrier & Baseband):** Uses *two* identical nonlinear AM modulators (e.g., matched diodes or JFETs with transfer law $v_o = a_1 v_i + a_2 v_i^2$) driven in **push–pull** fashion:
   * Modulator 1 input: $v_1(t) = c(t) + m(t) \implies y_1(t) = a_1(c + m) + a_2(c^2 + 2cm + m^2)$
   * Modulator 2 input: $v_2(t) = c(t) - m(t) \implies y_2(t) = a_1(c - m) + a_2(c^2 - 2cm + m^2)$
   * Subtracting the two outputs via a center-tapped transformer cancels $c(t)$, $c^2(t)$, and $m^2(t)$ simultaneously:
     $$v_{\text{out}}(t) = y_1(t) - y_2(t) = 2a_1 m(t) + 4a_2 m(t)c(t)$$
   A simple bandpass filter (BPF) centered at $f_c$ with bandwidth $2W$ removes the baseband term $2a_1 m(t)$, leaving pure DSB-SC $4a_2 A_c m(t)\cos(2\pi f_c t)$.
3. **Ring Modulator (Double-Balanced Diode Switching Modulator):** Four matched diodes arranged in a ring are switched hard ON and OFF solely by a strong carrier square/sine wave $c(t)$ (with $A_c \gg |m(t)|$). During the positive half-cycle of $c(t)$, diodes $D_1, D_2$ conduct and connect $m(t)$ straight to the output transformer ($+m(t)$); during the negative half-cycle, $D_3, D_4$ conduct and invert the connection ($-m(t)$). Mathematically, the ring multiplies $m(t)$ by a periodic bipolar square wave $p(t) = \operatorname{sgn}[\cos(2\pi f_c t)]$:
   $$v_{\text{ring}}(t) = m(t)\cdot \frac{4}{\pi}\left[\cos(2\pi f_c t) - \frac{1}{3}\cos(6\pi f_c t) + \frac{1}{5}\cos(10\pi f_c t) - \cdots\right]$$
   Notice that **both** the carrier $c(t)$ *and* the baseband message $m(t)$ are completely balanced out at the output! Passing $v_{\text{ring}}(t)$ through a BPF centered at $f_c$ isolates the fundamental DSB-SC term $\frac{4}{\pi}m(t)\cos(2\pi f_c t)$ cleanly, provided $f_c > W$ (in fact, even harmonics vanish, so no overlap occurs as long as $3f_c - W > f_c + W \iff f_c > W$).

![Figure 2.2](./assets/Figure-2.2.png)
> *Figure 2.2: Double-balanced diode ring modulator circuit showing carrier-controlled polarity switching ($+m(t)$ vs. $-m(t)$) and its odd-harmonic output spectrum filtered to extract DSB-SC.*

### 2.1.3 Coherent (synchronous) demodulation and sensitivity to carrier phase and frequency errors

Because the envelope $|m(t)|$ loses the sign of $m(t)$, DSB-SC requires **coherent (synchronous) detection**: multiplying the received signal $s(t) = A_c m(t)\cos(2\pi f_c t)$ by a locally generated carrier synchronized in both frequency and phase, followed by a low-pass filter (LPF) of bandwidth $W$.

```mermaid
flowchart LR
    IN["s(t) = A_c m(t) cos(2πf_c t)"] --> MUL(("×"))
    LO["Local Oscillator: cos(2π(f_c + Δf)t + φ)"] --> MUL
    MUL -->|"v(t)"| LPF["Low-Pass Filter (BW = W)"]
    LPF --> OUT["v_o(t) = (A_c/2) m(t) cos(2πΔf t + φ)"]
```

Let the local oscillator (LO) have a frequency error $\Delta f$ and a phase error $\phi$: $c_{\text{LO}}(t) = \cos\!\big(2\pi(f_c + \Delta f)t + \phi\big)$. Multiplying gives:

$$v(t) = A_c m(t)\cos(2\pi f_c t)\cos\!\big(2\pi(f_c + \Delta f)t + \phi\big)$$

Applying $\cos A \cos B = \frac{1}{2}[\cos(A - B) + \cos(A + B)]$:

$$v(t) = \frac{A_c}{2}\,m(t)\cos(2\pi \Delta f\, t + \phi) + \frac{A_c}{2}\,m(t)\cos\!\big(2\pi(2f_c + \Delta f)t + \phi\big)$$

The LPF rejects the high-frequency component centered at $2f_c$, yielding the demodulated output:

$$v_o(t) = \frac{A_c}{2}\,m(t)\cos(2\pi \Delta f\, t + \phi)$$

Analyze the two synchronization impairments:
1. **Constant Phase Error ($\Delta f = 0, \phi \neq 0$):** Output is scaled by $\cos\phi$:
   $$v_o(t) = \frac{A_c}{2}\cos\phi \cdot m(t)$$
   If $\phi = 0$, output is maximum. As $|\phi|$ increases, the signal weakens until at $\phi = \pm 90^\circ$ ($\pi/2$), $\cos\phi = 0$ and the output **vanishes completely**! This catastrophic fade is called the **quadrature null effect**.
2. **Frequency Error ($\Delta f \neq 0$):** The message is multiplied by a slow beating sinusoid $\cos(2\pi\Delta f\, t + \phi)$, causing rhythmic amplitude fading and garbling of speech at rate $\Delta f$. Hence coherent DSB-SC receivers require carrier-recovery loops—specifically a **Costas Loop** or a **Squaring Loop** (studied in detail in Chapter 12).

### 2.1.4 Quadrature-Carrier Multiplexing (QCM) and phase-error crosstalk

Wait—that **quadrature null effect** we just saw is actually a superpower in disguise! Because $\cos(2\pi f_c t)$ and $\sin(2\pi f_c t)$ are mutually orthogonal at the same carrier frequency $f_c$, we can transmit **two completely independent messages** $m_1(t)$ and $m_2(t)$ simultaneously inside the *same* $2W$ bandwidth:

$$s_{\text{QCM}}(t) = A_c\,m_1(t)\cos(2\pi f_c t) + A_c\,m_2(t)\sin(2\pi f_c t)$$

This is **Quadrature-Carrier Multiplexing (QCM)** (also known as **QAM** in analog color TV chroma and the direct ancestor of digital QPSK/$M$-QAM!). At a coherent receiver with local phase error $\phi$:
* **In-phase branch** (multiply by $2\cos(2\pi f_c t + \phi)$ and LPF):
  $$y_1(t) = A_c\,m_1(t)\cos\phi - A_c\,m_2(t)\sin\phi$$
* **Quadrature branch** (multiply by $2\sin(2\pi f_c t + \phi)$ and LPF):
  $$y_2(t) = A_c\,m_2(t)\cos\phi + A_c\,m_1(t)\sin\phi$$

When $\phi = 0$, $y_1 = A_c m_1$ and $y_2 = A_c m_2$ with **zero interference**, doubling spectral efficiency (two $W$-Hz messages inside $2W$ Hz). However, any non-zero phase error $\phi$ does *more* than attenuate the desired channel by $\cos\phi$: it leaks the *other* message directly into it scaled by $\sin\phi$ (**co-channel crosstalk**). Even a tiny $5.7^\circ$ phase error produces $\sin(5.7^\circ) \approx 0.10$ ($-20\text{ dB}$ crosstalk)!

---

## 2.2 Conventional Amplitude Modulation (AM / DSB-LC)

In commercial AM broadcasting, one expensive transmitter serves *millions* of cheap portable radios. Requiring a complex phase-locked Costas loop in every low-cost pocket radio is economically impossible. How do we make the message readable by a single diode and an RC circuit? **Add a large unmodulated carrier** so the waveform's envelope never touches zero!

### 2.2.1 AM signal equation, modulation index ($\mu$), overmodulation distortion, and envelope condition

Adding a DC offset to $m(t)$ before multiplying by the carrier gives **Conventional AM (DSB-LC, Double-Sideband Large Carrier)**:

$$s_{\text{AM}}(t) = A_c\big[1 + k_a m(t)\big]\cos(2\pi f_c t)$$

where $A_c$ is the unmodulated carrier amplitude and $k_a$ (in $\text{V}^{-1}$) is the **amplitude sensitivity** of the modulator. Define the normalized message $m_n(t) = m(t)/m_p$ where $m_p = \max|m(t)|$ (for symmetric messages) or more generally $\mu = k_a \max|m(t)|$ is the **modulation index** (or **percent modulation** $= 100\mu\%$).

The mathematical envelope of $s_{\text{AM}}(t)$ is:

$$E(t) = A_c\big|1 + k_a m(t)\big|$$

For the envelope $E(t)$ to be an *exact* undistorted replica of $1 + k_a m(t)$—with **zero phase reversals**—we require two conditions:

1. **No-Overmodulation Condition:**
   $$1 + k_a m(t) \ge 0 \quad \forall t \iff |k_a m(t)| \le 1 \iff \mu \le 1 \quad (100\%\text{ modulation max})$$
   If $\mu > 1$ (**overmodulation**), $1 + k_a m(t)$ dips negative, causing carrier phase reversals and folding the bottom of the envelope upward—producing harsh clipping distortion in an envelope detector.
2. **Narrowband Carrier Condition:** $f_c \gg W$, so the carrier completes many oscillations within a single cycle of $m(t)$, letting the peaks trace out a smooth envelope.

#### Measuring $\mu$ Directly from an Oscilloscope Trace

For a symmetric message (like a sinusoid $m(t) = A_m\cos(2\pi f_m t)$), the positive envelope swings between a peak maximum $A_{\max} = A_c(1 + \mu)$ and a trough minimum $A_{\min} = A_c(1 - \mu)$. Adding and subtracting immediately yields the classic lab & GATE formula:

$$\mu = \frac{A_{\max} - A_{\min}}{A_{\max} + A_{\min}}, \qquad A_c = \frac{A_{\max} + A_{\min}}{2}$$

![Figure 2.3](./assets/Figure-2.3.png)
> *Figure 2.3: Conventional AM waveforms for undermodulation ($\mu = 0.5$), critical $100\%$ modulation ($\mu = 1.0$), and overmodulation ($\mu = 1.4$) demonstrating envelope folding and phase reversal when $1 + k_a m(t) < 0$.*

### 2.2.2 Single-tone and multi-tone AM spectra, total sideband power, and power efficiency ($\eta$)

#### Case 1: Single-Tone AM

Let $m(t) = A_m\cos(2\pi f_m t)$ with $\mu = k_a A_m \le 1$:

$$s_{\text{AM}}(t) = A_c\big[1 + \mu\cos(2\pi f_m t)\big]\cos(2\pi f_c t)$$

Using $\cos A \cos B = \frac{1}{2}[\cos(A+B) + \cos(A-B)]$:

$$s_{\text{AM}}(t) = \underbrace{A_c\cos(2\pi f_c t)}_{\text{Carrier}} + \underbrace{\frac{\mu A_c}{2}\cos\!\big(2\pi(f_c + f_m)t\big)}_{\text{Upper Sideband (USB)}} + \underbrace{\frac{\mu A_c}{2}\cos\!\big(2\pi(f_c - f_m)t\big)}_{\text{Lower Sideband (LSB)}}$$

Because these three sinusoids sit at distinct frequencies ($f_c$, $f_c + f_m$, $f_c - f_m$), they are mutually orthogonal and their average powers add directly (assuming a $1\,\Omega$ reference load):

* **Carrier Power:** $P_c = \dfrac{A_c^2}{2}$
* **USB Power = LSB Power:** $P_{\text{USB}} = P_{\text{LSB}} = \dfrac{1}{2}\left(\dfrac{\mu A_c}{2}\right)^2 = \dfrac{\mu^2 A_c^2}{8} = \dfrac{\mu^2}{4} P_c$
* **Total Sideband Power:** $P_{\text{SB}} = P_{\text{USB}} + P_{\text{LSB}} = \dfrac{\mu^2}{2} P_c$
* **Total Transmitted Power:**
  $$P_T = P_c + P_{\text{SB}} = P_c\left(1 + \frac{\mu^2}{2}\right)$$
* **Transmitted Antenna Current Relation** (since $P \propto I_{\text{rms}}^2$):
  $$I_T = I_c\sqrt{1 + \frac{\mu^2}{2}}$$

Define the **power (transmission) efficiency** $\eta$ as the fraction of total power that actually carries message information (i.e., sideband power divided by total power):

$$\eta = \frac{P_{\text{SB}}}{P_T} = \frac{\mu^2 / 2}{1 + \mu^2 / 2} = \frac{\mu^2}{2 + \mu^2} \quad (\text{single-tone AM})$$

At the absolute maximum distortionless modulation ($\mu = 1$):

$$\eta_{\max} = \frac{1}{2 + 1} = \frac{1}{3} = 33.33\%$$

**At least two-thirds (66.7%) of an AM broadcast transmitter's power is wasted in the unmodulated carrier!** At typical speech modulation ($\mu \approx 0.3$), $\eta$ plunges to a dismal $4.3\%$. That power penalty is the exact price we pay for cheap envelope detectors.

#### Case 2: Multi-Tone AM and General Messages

For a general zero-mean message $m(t)$, $P_T = P_c\big(1 + k_a^2 P_m\big)$, so $\eta = \dfrac{k_a^2 P_m}{1 + k_a^2 P_m}$. Specifically, for a multi-tone message consisting of $N$ non-harmonically-related sinusoids with individual modulation indices $\mu_1, \mu_2, \dots, \mu_N$:

$$s_{\text{AM}}(t) = A_c\left[1 + \sum_{i=1}^{N} \mu_i \cos(2\pi f_i t)\right]\cos(2\pi f_c t)$$

* **Effective (RMS) Modulation Index** (for power calculations):
  $$\mu_{\text{eff}} = \sqrt{\mu_1^2 + \mu_2^2 + \cdots + \mu_N^2} \implies P_T = P_c\left(1 + \frac{\mu_{\text{eff}}^2}{2}\right), \quad \eta = \frac{\mu_{\text{eff}}^2}{2 + \mu_{\text{eff}}^2}$$
* **No-Overmodulation Condition** (worst-case peak alignment when all cosines hit $-1$ simultaneously!):
  $$\mu_1 + \mu_2 + \cdots + \mu_N \le 1$$

> [!warning] GATE Favorite Trap: Effective $\mu_{\text{eff}}$ vs. Peak Sum $\sum \mu_i$
> Never confuse the two! To compute **power and current**, use the root-sum-square $\mu_{\text{eff}} = \sqrt{\sum \mu_i^2}$. To verify **zero overmodulation**, check the linear sum $\sum \mu_i \le 1$. (And note: if the message is a symmetric square wave of amplitude $\pm 1$ with $\mu = 1$, then $P_m = 1$, giving $\eta_{\max} = \frac{1}{1+1} = 50\%$—the absolute upper bound for *any* conventional AM wave!)

### 2.2.3 Generation of AM: square-law modulator and switching modulator

1. **Square-Law Modulator** (low-power AM): Sums the message and carrier $v_1(t) = A_c\cos(2\pi f_c t) + m(t)$ into a nonlinear device (diode or FET operating in its square-law region) modeled by $v_2(t) = a_1 v_1(t) + a_2 v_1^2(t)$:
   $$v_2(t) = a_1 m(t) + a_2 m^2(t) + \frac{a_2 A_c^2}{2}\big[1 + \cos(4\pi f_c t)\big] + \underbrace{a_1 A_c\left[1 + \frac{2a_2}{a_1}m(t)\right]\cos(2\pi f_c t)}_{\text{Desired AM wave with } k_a = 2a_2/a_1}$$
   The undesired $m^2(t)$ term spans $[-2W, +2W]$. For a BPF centered at $f_c$ (passband $[f_c - W, f_c + W]$) to extract the AM signal cleanly without spectral overlap from $m^2(t)$, we must satisfy:
   $$f_c - W > 2W \implies f_c > 3W$$
2. **Switching Modulator:** Sums a small message $m(t)$ with a *large* carrier $A_c\cos(2\pi f_c t)$ ($A_c \gg |m(t)|$) across a diode behaving as an ideal carrier-driven ON/OFF switch $g_p(t) \in \{0, 1\}$:
   $$v_2(t) = \big[A_c\cos(2\pi f_c t) + m(t)\big]\left[\frac{1}{2} + \frac{2}{\pi}\cos(2\pi f_c t) - \frac{2}{3\pi}\cos(6\pi f_c t) + \cdots\right]$$
   Collecting all terms centered at $f_c$ gives the exact AM wave after bandpass filtering:
   $$v_{\text{AM}}(t) = \frac{A_c}{2}\left[1 + \frac{4}{\pi A_c}m(t)\right]\cos(2\pi f_c t)$$
   Because $m^2(t)$ is absent, spectral separation only requires $f_c - W > W \implies f_c > 2W$.

### 2.2.4 Non-coherent envelope detector: RC time-constant design and diagonal clipping condition

The beauty of conventional AM is that its demodulator needs just **three passive components**: a diode, a resistor $R$, and a capacitor $C$ (plus a DC-blocking capacitor at the output).

```mermaid
flowchart LR
    IN["s_AM(t)"] --> D["Diode D"]
    D --> N(("Node v_c(t)"))
    N --> C["Capacitor C to GND"]
    N --> R["Resistor R to GND"]
    N --> DC["DC Blocker"] --> OUT["k·m(t)"]
```

**Physical Operation:**
* When $s_{\text{AM}}(t) > v_c(t)$, the diode turns ON and rapidly charges $C$ (with tiny forward resistance $r_s \ll R$) up to the carrier peak.
* Once the carrier wave falls below $v_c(t)$, the diode turns OFF and $C$ discharges slowly through $R$ with time constant $\tau = RC$ until the next carrier peak arrives.

Choosing $RC$ faces a classic Goldilocks trade-off:
1. **Lower bound (prevent excessive carrier ripple):** The capacitor must discharge *slowly* compared to one carrier cycle $T_c = 1/f_c$:
   $$RC \gg \frac{1}{f_c}$$
2. **Upper bound (prevent diagonal clipping):** If $RC$ is *too* large, the capacitor voltage cannot fall fast enough when the message envelope slopes downward steeply, so $v_c(t)$ cuts straight across the trough of the envelope—a distortion called **diagonal clipping** (or **failure-to-follow distortion**).

#### Exact Derivation of the Diagonal Clipping Condition

For a single-tone AM envelope $E(t) = A_c\big[1 + \mu\cos(\omega_m t)\big]$, when the diode opens at time $t_0$, the capacitor decays exponentially as $v_c(t) = E(t_0)e^{-(t-t_0)/(RC)}$ with initial discharge slope:

$$\left.\frac{dv_c}{dt}\right|_{t=t_0} = -\frac{E(t_0)}{RC}$$

To guarantee zero diagonal clipping at every instant $t_0$, the capacitor's downward slope must be *at least as steep* as the envelope's downward slope $\frac{dE}{dt} = -A_c\mu\omega_m\sin(\omega_m t_0)$:

$$-\frac{E(t_0)}{RC} \le \frac{dE(t_0)}{dt} \implies \frac{1}{RC} \ge -\frac{1}{E(t_0)}\frac{dE(t_0)}{dt} = \frac{\mu\omega_m\sin(\omega_m t_0)}{1 + \mu\cos(\omega_m t_0)}$$

Let us maximize $g(\theta) = \frac{\mu\sin\theta}{1 + \mu\cos\theta}$ with respect to $\theta = \omega_m t_0$:

$$\frac{dg}{d\theta} = \frac{\mu\cos\theta(1 + \mu\cos\theta) - \mu\sin\theta(-\mu\sin\theta)}{(1 + \mu\cos\theta)^2} = \frac{\mu(\cos\theta + \mu)}{(1 + \mu\cos\theta)^2} = 0 \implies \cos\theta^* = -\mu$$

At this steepest point, $\sin\theta^* = \sqrt{1 - \mu^2}$, so the maximum fractional slope is:

$$g_{\max} = \frac{\mu\sqrt{1 - \mu^2}}{1 - \mu^2} = \frac{\mu}{\sqrt{1 - \mu^2}}$$

Substituting back yields the **exact RC design inequality** for an envelope detector (for message bandwidth $W = f_{m,\max}$):

$$\frac{1}{f_c} \ll RC \le \frac{\sqrt{1 - \mu^2}}{2\pi f_m\,\mu}$$

*(In approximate form for small $\mu$, textbooks often write $RC \ll 1/W$, but the exact bound $\frac{\sqrt{1-\mu^2}}{\omega_m \mu}$ is heavily tested in GATE! Notice that as $\mu \to 1$, the maximum permissible $RC \to 0$—proving that 100% AM always suffers tiny diagonal clipping near the sharp zero trough.)*

![Figure 2.4](./assets/Figure-2.4.png)
> *Figure 2.4: Envelope detector output waveform comparing proper $RC$ tracking against excessive carrier ripple ($RC$ too small) and diagonal clipping distortion ($RC$ too large to follow the steepest downward envelope slope).*

#### Worked Example 2.1: Multi-Tone AM Power, Efficiency, and Envelope Detector RC Limit

**Problem:** A $1\text{ MHz}$ carrier of amplitude $A_c = 100\text{ V}$ is amplitude-modulated simultaneously by two sinusoids: $m_1(t)$ at $2\text{ kHz}$ with $\mu_1 = 0.4$ and $m_2(t)$ at $5\text{ kHz}$ with $\mu_2 = 0.3$. (a) Verify whether overmodulation occurs. (b) Find the carrier power, total sideband power, total transmitted power (into a $50\,\Omega$ antenna), and power efficiency $\eta$. (c) If only the $5\text{ kHz}$ tone ($\mu = 0.6$) were present, find the maximum allowable capacitance $C$ in an envelope detector using $R = 10\text{ k}\Omega$ to avoid diagonal clipping.

**Solution:**
1. **Overmodulation check:** $\mu_1 + \mu_2 = 0.4 + 0.3 = 0.7 \le 1 \implies$ **No overmodulation.**
2. **Powers and efficiency (into $R_L = 50\,\Omega$):**
   * Unmodulated carrier power:
     $$P_c = \frac{A_c^2}{2R_L} = \frac{100^2}{2 \times 50} = 100\text{ W}$$
   * Effective modulation index:
     $$\mu_{\text{eff}} = \sqrt{0.4^2 + 0.3^2} = \sqrt{0.25} = 0.5$$
   * Total sideband power:
     $$P_{\text{SB}} = P_c \frac{\mu_{\text{eff}}^2}{2} = 100 \times \frac{0.25}{2} = 12.5\text{ W}$$
   * Total transmitted power: $P_T = 100 + 12.5 = 112.5\text{ W}$.
   * Power efficiency:
     $$\eta = \frac{P_{\text{SB}}}{P_T} = \frac{12.5}{112.5} = \frac{1}{9} \approx 11.11\%$$
3. **Maximum $C$ for zero diagonal clipping ($f_m = 5\text{ kHz}$, $\mu = 0.6$, $R = 10\text{ k}\Omega$):**
   $$RC \le \frac{\sqrt{1 - 0.6^2}}{2\pi(5000)(0.6)} = \frac{0.8}{6000\pi} \approx 42.44\text{ }\mu\text{s}$$
   $$C_{\max} = \frac{42.44 \times 10^{-6}}{10 \times 10^3} \approx 4.24\text{ nF}$$
   Checking the carrier ripple bound: $1/f_c = 1\text{ }\mu\text{s} \ll 42.44\text{ }\mu\text{s}$, so selecting e.g. $C = 2.2\text{ nF}$ ($RC = 22\text{ }\mu\text{s}$) yields clean, ripple-free, clipping-free demodulation.

---

## 2.3 Single-Sideband (SSB-SC) Modulation

DSB-SC cured the wasted carrier power of AM, yet it still suffers a glaring inefficiency: because the message $m(t)$ is real, its positive and negative frequencies are mirror images ($M(-f) = M^*(f)$). Therefore, the **USB and LSB carry 100% redundant copies of the exact same message**! Throwing away one sideband cuts the required transmission bandwidth in half—from $2W$ down to **$W$**—while keeping $100\%$ power efficiency.

### 2.3.1 Bandwidth halving ($W$): canonical Hilbert-transform time-domain representation of USB and LSB

Let us derive the exact time-domain equation of an SSB-SC signal using the analytic signal tools from Chapter 1 (§1.3.3)!

Recall that $M_+(f) = 2u(f)M(f)$ contains *only* the positive frequencies of $M(f)$, and $M_-(f) = 2u(-f)M(f)$ contains *only* the negative frequencies.
* To create the **Upper Sideband (USB)** spectrum $S_{\text{USB}}(f)$: shift $M_+(f)$ up to $+f_c$ (occupying $[f_c, f_c + W]$) and shift $M_-(f)$ down to $-f_c$ (occupying $[-f_c - W, -f_c]$):
  $$S_{\text{USB}}(f) = \frac{A_c}{4}\Big[M_+(f - f_c) + M_-(f + f_c)\Big]$$
* Taking the inverse Fourier transform using $m_+(t) = m(t) + j\hat{m}(t)$ and $m_-(t) = m(t) - j\hat{m}(t)$:
  $$s_{\text{USB}}(t) = \frac{A_c}{4}\Big[(m(t) + j\hat{m}(t))e^{j2\pi f_c t} + (m(t) - j\hat{m}(t))e^{-j2\pi f_c t}\Big]$$
  Grouping the real parts via $e^{j\theta} + e^{-j\theta} = 2\cos\theta$ and $j(e^{j\theta} - e^{-j\theta}) = -2\sin\theta$ yields the **canonical SSB-SC time-domain formula**:

$$s_{\text{SSB}}(t) = \frac{A_c}{2}\Big[m(t)\cos(2\pi f_c t) \mp \hat{m}(t)\sin(2\pi f_c t)\Big]$$

> [!tip] Easy Sign Mnemonic (Never Mix Up USB and LSB!)
> Test with a single tone $m(t) = \cos(\omega_m t)$, whose Hilbert transform is $\hat{m}(t) = \sin(\omega_m t)$:
> * **Minus sign ($-$) $\implies$ USB:** $\cos\omega_m t\cos\omega_c t - \sin\omega_m t\sin\omega_c t = \cos\!\big((\omega_c + \omega_m)t\big)$.
> * **Plus sign ($+$) $\implies$ LSB:** $\cos\omega_m t\cos\omega_c t + \sin\omega_m t\sin\omega_c t = \cos\!\big((\omega_c - \omega_m)t\big)$.

**Bandwidth and Power of SSB-SC:**
* Transmission bandwidth: $B_{\text{SSB}} = W$ (half of DSB-SC and AM!).
* Because $m(t)$ and $\hat{m}(t)$ have equal power ($P_{\hat{m}} = P_m$) and $\cos(2\pi f_c t) \perp \sin(2\pi f_c t)$, the average transmitted power is:
  $$P_{\text{SSB}} = \frac{A_c^2}{8}P_m + \frac{A_c^2}{8}P_{\hat{m}} = \frac{A_c^2}{4}P_m$$
  (Exactly half the power of $A_c m(t)\cos(2\pi f_c t)$ because we removed one of the two equal-power sidebands!)

![Figure 2.5](./assets/Figure-2.5.png)
> *Figure 2.5: Spectral comparison of DSB-SC (bandwidth $2W$), SSB-USB (bandwidth $W$), SSB-LSB (bandwidth $W$), and VSB (bandwidth $W + f_v$) highlighting the sharp filter transition problem near $f_c$ when $M(f)$ has energy near DC.*

### 2.3.2 Frequency-discrimination (filtering) method and guard-band limitation

The most straightforward way to generate SSB-SC is to generate a DSB-SC wave first, then pass it through a sharp **sideband-selection bandpass filter** that passes $[f_c, f_c + W]$ (USB) and completely rejects $[f_c - W, f_c]$ (LSB).

**The Practical Catch:** If $m(t)$ contains DC or very low frequencies (like a video waveform or digital data), the USB and LSB touch *right at* $f_c$. Separating them would require a physically impossible "brick-wall" filter with infinite roll-off slope at $f_c$!

Luckily, **human speech** has negligible energy below $300\text{ Hz}$. That creates a $600\text{ Hz}$ empty **guard band** ($f_c - 300\text{ Hz}$ to $f_c + 300\text{ Hz}$) between LSB and USB. Even then, if $f_c = 10\text{ MHz}$, a filter with a $600\text{ Hz}$ transition band requires a fractional transition width of $6 \times 10^{-5}$—impossible for ordinary LC filters. Practical SSB transmitters solve this via **multi-stage modulation**:
1. First modulate onto a low intermediate carrier (e.g., $f_{c1} = 100\text{ kHz}$), where a sharp **crystal** or **mechanical** bandpass filter easily slices off the unwanted sideband across the $600\text{ Hz}$ gap.
2. Then upconvert the clean SSB signal to the final RF frequency (e.g., $10\text{ MHz}$) via a second mixer + broad RF bandpass filter (since the unwanted image is now $200\text{ kHz}$ away!).

### 2.3.3 Phase-discrimination (Hartley) method and Weaver's third method

#### 1. Phase-Discrimination (Hartley) Method

Instead of filtering *after* modulation, Hartley's modulator directly synthesizes the canonical formula $\frac{A_c}{2}[m(t)\cos\omega_c t \mp \hat{m}(t)\sin\omega_c t]$ using two balanced modulators and two $90^\circ$ phase shifters:

```mermaid
flowchart LR
    M["Message m(t)"] --> BM1["Balanced Modulator 1"]
    M --> HT["Wideband -90° Hilbert Phase Shifter"]
    HT -->|"m̂(t)"| BM2["Balanced Modulator 2"]
    LO["Carrier cos(2πf_c t)"] --> BM1
    LO --> PS["-90° Carrier Shifter"]
    PS -->|"sin(2πf_c t)"| BM2
    BM1 --> SUM(("Σ (+ / -)"))
    BM2 --> SUM
    SUM --> OUT["SSB-SC Output"]
```

* **Advantage:** Eliminates ultra-sharp crystal bandpass filters; works at any RF frequency in one step.
* **Limitation:** Designing an accurate **wideband $-90^\circ$ phase shifter** over several octaves of baseband audio (e.g., $300\text{ Hz}$ to $3.4\text{ kHz}$) is difficult; any amplitude imbalance $\Delta A$ or phase error $\Delta\theta$ between the two arms leaves residual unwanted sideband leakage (image rejection $\approx 20\log_{10}(2/\Delta\theta)$).

#### 2. Weaver's Third Method

Weaver cleverly avoids *both* sharp high-$Q$ RF filters *and* wideband audio Hilbert transformers!
1. Multiply $m(t)$ (bandlimited to $[0, W]$) by quadrature **sub-carriers** at the *center* of the message band, $f_0 = W/2$: $\cos(\pi W t)$ and $\sin(\pi W t)$. This folds the message down to $[-W/2, +W/2]$.
2. Pass both arms through identical, easy-to-build **low-pass filters** of cutoff $W/2$ (eliminating the upper translated copy at $W$).
3. Modulate the two LPF outputs onto quadrature RF carriers at $f_c + W/2$ (for USB) or $f_c - W/2$ (for LSB) and sum/subtract.

Because Weaver's method uses only low-pass filters and fixed-frequency $90^\circ$ oscillators, it is widely used in modern **software-defined radio (SDR)** and digital CMOS transceivers!

### 2.3.4 Coherent demodulation of SSB and effect of local-oscillator phase/frequency offset

Like DSB-SC, SSB-SC has no carrier and requires **coherent demodulation**. Multiply $s_{\text{USB}}(t) = \frac{A_c}{2}[m(t)\cos(2\pi f_c t) - \hat{m}(t)\sin(2\pi f_c t)]$ by $2\cos(2\pi(f_c + \Delta f)t + \phi)$ and low-pass filter to bandwidth $W$:

1. **Pure Phase Error ($\Delta f = 0, \phi \neq 0$):**
   $$v_o(t) = \frac{A_c}{2}\Big[m(t)\cos\phi + \hat{m}(t)\sin\phi\Big]$$
   Look at the Fourier transform of this output:
   $$V_o(f) = \frac{A_c}{2}M(f)\Big[\cos\phi - j\operatorname{sgn}(f)\sin\phi\Big] = \frac{A_c}{2}M(f)\,e^{-j\phi\operatorname{sgn}(f)}$$
   **Remarkable contrast with DSB-SC:**
   * Notice $|V_o(f)| = \frac{A_c}{2}|M(f)|$ for **all** $\phi$! **SSB-SC NEVER suffers a quadrature null!** Even at $\phi = 90^\circ$, the output is $\frac{A_c}{2}\hat{m}(t)$—the full-strength Hilbert transform of $m(t)$!
   * For **human speech**, the ear is largely insensitive to constant phase shifts across frequencies, so a static phase error $\phi$ in SSB voice radio is virtually inaudible!
   * For **digital pulses or video waveforms**, however, a phase shift $\phi$ severely distorts the time-domain waveshape (turning square pulses into sharp spikes via $\hat{m}(t)$), which is why SSB is unsuitable for pulse/video transmission.
2. **Frequency Error ($\Delta f \neq 0$):** Shifts every frequency component of $m(t)$ by $\Delta f$ (not a simple amplitude fade like DSB-SC). In speech, a frequency error $|\Delta f| > 20\text{–}30\text{ Hz}$ destroys harmonic pitch relationships, creating the classic **"Donald Duck"** voice distortion.

---

## 2.4 Vestigial Sideband (VSB) Modulation

### 2.4.1 Motivation for VSB (video/TV signals with low-frequency content) and vestigial shaping filter

We just hit a fundamental dilemma for wideband signals that carry vital **DC and very low-frequency information**—most famously analog television video ($0\text{ Hz}$ to $4.5\text{ MHz}$) and high-speed baseband data:
* **DSB-SC / AM** wastes huge RF bandwidth ($2 \times 4.5 = 9\text{ MHz}$ per TV channel).
* **SSB-SC** halves bandwidth to $4.5\text{ MHz}$, *but* cannot be filtered cleanly because there is no guard band around DC, and phase shifts distort video edges!

**Vestigial Sideband (VSB)** is the brilliant engineering compromise: transmit **one full sideband** (say USB, width $W$) plus a small, smoothly tapered **vestige** (width $f_v \ll W$) of the *other* sideband (LSB), allowing a practical, finite-slope filter $H_{\text{VSB}}(f)$ with smooth transition across $[f_c - f_v, f_c + f_v]$!

$$B_{\text{VSB}} = W + f_v \quad (\text{typically } f_v \approx 0.15W \text{ to } 0.25W)$$

For example, classic NTSC broadcast TV had video bandwidth $W = 4.2\text{ MHz}$ and vestige $f_v = 1.25\text{ MHz}$, fitting cleanly inside a $6\text{ MHz}$ RF channel (including audio carrier) instead of the $9+\text{ MHz}$ that DSB would have needed!

### 2.4.2 Exact vestigial symmetry condition $H(f_c + f) + H(f_c - f) = 2H(f_c)$ for distortionless recovery

How can a receiver recover $m(t)$ with **zero distortion** when part of the USB near $f_c$ has been attenuated by the VSB filter's sloping skirt? Because the missing slice of the USB is **exactly compensated** by the retained vestige of the LSB when both fold back on top of each other during coherent demodulation!

Let us prove the exact mathematical condition!
1. Generate DSB-SC: $S_{\text{DSB}}(f) = \frac{A_c}{2}[M(f - f_c) + M(f + f_c)]$.
2. Pass through the VSB shaping filter $H(f)$:
   $$S_{\text{VSB}}(f) = \frac{A_c}{2}\Big[M(f - f_c) + M(f + f_c)\Big]H(f)$$
3. Coherently demodulate by multiplying $s_{\text{VSB}}(t)$ by $2\cos(2\pi f_c t)$ and passing through a low-pass filter of bandwidth $W$. Shifting $S_{\text{VSB}}(f)$ by $\pm f_c$ and keeping only the baseband ($|f| \le W$) terms gives:
   $$V_o(f) = \frac{A_c}{2}\,M(f)\Big[H(f + f_c) + H(f - f_c)\Big] \quad \text{for } |f| \le W$$
   *(Since $H(f)$ is real-valued in time, $H(-f) = H^*(f)$, and for real/zero-phase magnitude shaping $H(f - f_c) = H(f_c - f)$.)*
4. For **distortionless recovery** ($V_o(f) = \text{const} \cdot M(f)$ across $|f| \le W$), the sum of the filter responses symmetrically around $f_c$ must remain constant:

$$H(f_c + f) + H(f_c - f) = 2H(f_c) = \text{constant} \qquad \text{for all } |f| \le W$$

Equivalently, normalizing $H(f_c) = \frac{1}{2}$ so the sum equals $1$: the filter skirt $H(f)$ must exhibit **odd symmetry** about the half-amplitude point $\big(f_c, \frac{1}{2}\big)$ over the vestigial transition band $[f_c - f_v, f_c + f_v]$!

![Figure 2.6](./assets/Figure-2.6.png)
> *Figure 2.6: VSB shaping filter frequency response $H(f)$ displaying odd (complementary) symmetry about $(f_c, 0.5)$ across $[f_c - f_v, f_c + f_v]$, so that folding the LSB vestige onto the tapered USB yields a perfectly flat baseband sum.*

> [!note] VSB + Large Carrier (Analog TV Standard)
> Commercial analog television transmitted **VSB + Large Carrier (VSB-LC)** so home TV sets could use a cheap envelope detector! Although the asymmetric vestige creates a small quadrature component $m_q(t)$ that causes slight envelope distortion, keeping the carrier sufficiently large suppresses this quadrature distortion to negligible levels.

#### Worked Example 2.2: Checking Vestigial Symmetry & Computing VSB Output

**Problem:** A baseband message $m(t) = 2\cos(2\pi \cdot 1000 t) + 4\cos(2\pi \cdot 5000 t)$ is DSB-SC modulated onto $f_c = 100\text{ kHz}$ (with $A_c = 1$) and passed through a VSB filter $H(f)$ (zero phase) defined for $f > 0$ as:
$$H(f) = \begin{cases} 0, & f < 98\text{ kHz} \\ 0.5 + \dfrac{f - 100\text{ kHz}}{4\text{ kHz}}, & 98\text{ kHz} \le f \le 102\text{ kHz} \\ 1, & 102\text{ kHz} < f \le 110\text{ kHz} \\ 0, & f > 110\text{ kHz} \end{cases}$$
(a) Verify that $H(f)$ satisfies the vestigial symmetry condition for $W = 10\text{ kHz}$ and find $B_{\text{VSB}}$. (b) Explicitly verify distortionless recovery of both tones upon coherent demodulation with $2\cos(2\pi f_c t)$.

**Solution:**
1. **Symmetry check & bandwidth:**
   Here $f_c = 100\text{ kHz}$ and vestige width $f_v = 2\text{ kHz}$.
   * For $|f| \le 2\text{ kHz}$:
     $$H(100 + f) + H(100 - f) = \left(0.5 + \frac{f}{4}\right) + \left(0.5 - \frac{f}{4}\right) = 1 = 2H(100\text{ kHz}) \quad \checkmark$$
   * For $2\text{ kHz} < |f| \le 10\text{ kHz}$: one side sits at $1$ and the other sits at $0$, so $1 + 0 = 1$ $\checkmark$.
   * Transmission bandwidth: $B_{\text{VSB}} = W + f_v = 10 + 2 = 12\text{ kHz}$ (saving $40\%$ bandwidth over DSB-SC's $20\text{ kHz}$!).
2. **Explicit tone-by-tone recovery:**
   * **$1\text{ kHz}$ tone:** DSB sidebands lie at $99\text{ kHz}$ and $101\text{ kHz}$, each of amplitude $\frac{2}{2} = 1$. After $H(f)$:
     - $H(99\text{ kHz}) = 0.5 - 0.25 = 0.25$
     - $H(101\text{ kHz}) = 0.5 + 0.25 = 0.75$
     - VSB components: $0.25\cos(2\pi \cdot 99\text{k}\,t) + 0.75\cos(2\pi \cdot 101\text{k}\,t)$.
     - Multiply by $2\cos(2\pi \cdot 100\text{k}\,t)$ and LPF: $(0.25 + 0.75)\cos(2\pi \cdot 1\text{k}\,t) = 1.0\cos(2\pi \cdot 1000 t)$.
   * **$5\text{ kHz}$ tone:** DSB sidebands lie at $95\text{ kHz}$ and $105\text{ kHz}$, each of amplitude $\frac{4}{2} = 2$. After $H(f)$:
     - $H(95\text{ kHz}) = 0$, $H(105\text{ kHz}) = 1$.
     - VSB component: $2\cos(2\pi \cdot 105\text{k}\,t)$.
     - Multiply by $2\cos(2\pi \cdot 100\text{k}\,t)$ and LPF: $2\cos(2\pi \cdot 5000 t)$.
   * Combined output: $v_o(t) = \cos(2\pi \cdot 1000 t) + 2\cos(2\pi \cdot 5000 t) = \frac{1}{2}m(t)$—**exact, distortion-free recovery!**

### 2.4.3 Comprehensive comparison of AM, DSB-SC, SSB-SC, and VSB systems

| Parameter | Conventional AM (DSB-LC) | DSB-SC | SSB-SC | VSB (SC / LC) |
| :--- | :--- | :--- | :--- | :--- |
| **Time-domain equation** | $A_c[1 + k_a m(t)]\cos\omega_c t$ | $A_c m(t)\cos\omega_c t$ | $\frac{A_c}{2}[m(t)\cos\omega_c t \mp \hat{m}(t)\sin\omega_c t]$ | $s_{\text{DSB}}(t) * h_{\text{VSB}}(t)$ |
| **Bandwidth ($B_T$)** | $2W$ | $2W$ | $W$ (minimum possible) | $W + f_v$ ($f_v \ll W$) |
| **Power efficiency ($\eta$)** | $\le 33.3\%$ (single tone), $\le 50\%$ (general) | $100\%$ | $100\%$ | $100\%$ (VSB-SC); lower with carrier |
| **Carrier present?** | Yes (large) | Suppressed | Suppressed | Optional (LC in analog TV) |
| **Demodulator** | Simple envelope detector (non-coherent) | Coherent (Costas / squaring loop) | Coherent (tolerant to $\phi$ for voice) | Coherent (VSB-SC) or Envelope (VSB-LC) |
| **Phase error effect** | N/A (envelope) | Attenuation $\cos\phi$; null at $90^\circ$ | Phase distortion only (no null!) | Quadrature distortion if severe |
| **Transmitter complexity** | Low | Moderate | High (crystal BPF or wideband $90^\circ$) | Moderate (smoothly tapered filter) |
| **DC / low-freq support** | Excellent | Excellent | Poor (needs guard band) | Excellent |
| **Primary applications** | AM radio broadcast ($535\text{–}1605\text{ kHz}$) | Stereo FM sub-channel, analog QAM | HF voice, military/ham radio, FDM telephony | Analog broadcast TV (NTSC/PAL), ATSC 8-VSB |

---

## Chapter 2 Summary & Key Formulas

| Topic | Key Equation | Key Engineering Takeaway |
| :--- | :--- | :--- |
| **DSB-SC Spectrum & Power** | $S(f) = \frac{A_c}{2}[M(f-f_c)+M(f+f_c)]$, $\;B_T = 2W$, $\;P = \frac{A_c^2}{2}P_m$ | $100\%$ power efficiency, but phase reversals forbid envelope detection. |
| **Coherent Demodulation Error** | $v_o(t) = \frac{A_c}{2}m(t)\cos(2\pi\Delta f t + \phi)$ | Quadrature null at $\phi = \pm 90^\circ$; causes $\sin\phi$ crosstalk in QCM. |
| **Conventional AM Power** | $P_T = P_c\left(1 + \frac{\mu_{\text{eff}}^2}{2}\right)$, $\;\eta = \frac{\mu_{\text{eff}}^2}{2 + \mu_{\text{eff}}^2} \le 33.3\%$ | Wastes $\ge 66.7\%$ power in carrier to enable ultra-cheap envelope detectors. |
| **Modulation Index (Trace)** | $\mu = \dfrac{A_{\max} - A_{\min}}{A_{\max} + A_{\min}} \le 1$; multi-tone: $\sum \mu_i \le 1$ | $\mu > 1$ causes envelope folding / overmodulation distortion. |
| **Envelope Detector RC Bound** | $\dfrac{1}{f_c} \ll RC \le \dfrac{\sqrt{1-\mu^2}}{2\pi f_m \mu}$ | Too small $\implies$ carrier ripple; too large $\implies$ diagonal clipping. |
| **SSB-SC Canonical Form** | $s_{\text{SSB}}(t) = \frac{A_c}{2}\big[m(t)\cos\omega_c t \mp \hat{m}(t)\sin\omega_c t\big]$ | Minus = USB, Plus = LSB; $B_T = W$, $100\%$ power efficiency, no quadrature null. |
| **VSB Symmetry Condition** | $H(f_c + f) + H(f_c - f) = 2H(f_c)$ for $|f| \le W$ | Complementary skirt around $f_c$ recovers DC/video in $W + f_v$ bandwidth. |

---

[[INDEX|← Syllabus]] | [[01-Introduction-to-Communication-Systems-and-Spectral-Review|← Previous]] | [[03-Angle-Modulation-PM-and-FM|Next →]] | [[CHEATSHEET|Cheat Sheet]]
