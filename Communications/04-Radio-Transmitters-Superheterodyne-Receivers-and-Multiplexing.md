---
subject: "Communications"
topic: 4
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[03-Angle-Modulation-PM-and-FM|← Previous]] | [[05-Probability-Theory-and-Random-Variables-for-Communications|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 4. Radio Transmitters, Superheterodyne Receivers, and Multiplexing

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Transmitters Receivers and Multiplexing))
    Analog Radio Transmitters
      Low-Level vs High-Level AM Transmitters
      FM Stereo Multiplexing L+R Pilot and L-R
      Heterodyning Mixing and Sideband Inversion
    Superheterodyne Receivers
      TRF Receiver Limitations
      RF Stage LO Mixer IF Strip Detector AGC
      IF Choice 455 kHz AM and 10.7 MHz FM
      Image Frequency IRR and Double Conversion
      Selectivity Sensitivity Fidelity and Tracking
    Multiplexing Techniques
      FDM Guard Bands and Telephony Hierarchy
      TDM Commutator Frame Sync and Bandwidth
      FDM vs TDM Engineering Comparison
```

---

## 4.1 Analog Radio Transmitters

In Chapters 2 and 3 we derived the waveforms of AM and FM. Turning those clean mathematical equations into a $50\text{ kW}$ broadcast radio station—without wasting tens of kilowatts as heat or spraying harmonic interference onto neighboring bands—requires carefully engineered **transmitter architectures**.

### 4.1.1 Low-level vs. high-level AM broadcast transmitter architectures

An AM transmitter must combine three functions: generating an ultra-stable RF carrier, modulating its amplitude linearly, and boosting the output to high RF power. Depending on *where* modulation happens in the power chain, AM transmitters split into two classic designs:

```mermaid
flowchart LR
    subgraph LowLevel["Low-Level AM Transmitter"]
      direction LR
      XO1["Crystal Osc + Buffer"] --> MOD1["Low-Power AM Modulator"]
      AF1["Audio Amp"] --> MOD1
      MOD1 --> LIN["Linear Class-A/AB/B RF Power Amps"] --> ANT1["Antenna"]
    end
    subgraph HighLevel["High-Level AM Transmitter"]
      direction LR
      XO2["Crystal Osc + Buffer"] --> RFDRV["Class-C RF Driver"] --> PA["Class-C Modulated Final PA"] --> ANT2["Antenna"]
      AF2["High-Power Class-B Audio Modulator"] --> PA
    end
```

1. **Low-Level AM Transmitter:**
   * Modulation is performed at very low power (milliwatts), so the audio modulating amplifier is tiny and inexpensive.
   * **The catch:** Every subsequent RF power amplifier stage *after* the modulator must amplify an amplitude-varying envelope without clipping or flattening peaks. That forces the final high-power RF stages to operate as **linear amplifiers** (Class A, Class AB, or push–pull Class B), whose collector efficiency is only $\approx 30\%\text{–}55\%$.
   * **Where used:** Low-power AM transmitters, SSB/VSB transmitters (where high-level modulation is impossible because the envelope and phase both carry information), and television transmitters.
2. **High-Level AM Transmitter (Collector / Plate Modulated):**
   * The unmodulated constant-amplitude carrier is first amplified all the way up to full carrier power using ultra-efficient **Class-C RF amplifiers** ($\sim 75\%\text{–}85\%$ efficiency).
   * Only at the **final power stage** is the high-power audio signal injected directly in series with the DC collector supply voltage $V_{CC}$ of the Class-C final amplifier, varying the RF peak swing linearly with $m(t)$!
   * **Power trade-off:** The audio modulator must supply the entire sideband power ($P_{\text{audio}} = \frac{1}{2}P_c$ at $100\%$ single-tone modulation—e.g., $25\text{ kW}$ of audio for a $50\text{ kW}$ AM station!), requiring a hefty Class-B push–pull audio power amplifier and a massive modulation transformer. Despite that bulk, overall DC-to-RF power efficiency is vastly higher, making high-level modulation the universal standard for high-power AM broadcasting.

### 4.1.2 Direct and Armstrong FM stereo broadcast transmitter architectures

Because an FM wave has a **strictly constant envelope**, *every* RF power amplifier stage after either a Direct VCO or Indirect Armstrong modulator (§3.3) operates in high-efficiency **Class-C mode**!

What makes modern commercial FM broadcasting ($88\text{–}108\text{ MHz}$) especially ingenious is **backward-compatible FM Stereo Multiplexing** (FCC / ITU pilot-tone system): how do you transmit *two* independent audio channels—Left ($L$) and Right ($R$), each $30\text{ Hz}\text{–}15\text{ kHz}$—inside one FM carrier so that an old **mono** radio hears the full music ($L + R$) seamlessly while a **stereo** radio separates $L$ and $R$ cleanly?

The composite baseband stereo signal $m_{\text{stereo}}(t)$ sent to the FM modulator stacks three non-overlapping signals in frequency:

$$m_{\text{stereo}}(t) = \underbrace{\big[L(t) + R(t)\big]}_{0\text{–}15\text{ kHz (Mono compatible)}} + \underbrace{A_p\cos(2\pi \cdot 19\text{ kHz}\cdot t)}_{19\text{ kHz Pilot Tone}} + \underbrace{\big[L(t) - R(t)\big]\cos(2\pi \cdot 38\text{ kHz}\cdot t)}_{23\text{–}53\text{ kHz (DSB-SC Sub-channel)}}$$

*(Optionally, a $57\text{ kHz}$ ($3 \times 19\text{ kHz}$) subcarrier carries digital **RDS/RBDS** station/song text, and a $67\text{ kHz}$ SCA channel carries background audio.)*

![Figure 4.1](./assets/Figure-4.1.png)
> *Figure 4.1: Baseband frequency spectrum of commercial FM stereo broadcasting showing the mono-compatible $(L+R)$ sum channel ($0\text{–}15\text{ kHz}$), the $19\text{ kHz}$ pilot tone, the $38\text{ kHz}$ DSB-SC $(L-R)$ difference channel ($23\text{–}53\text{ kHz}$), and the $57\text{ kHz}$ RDS subcarrier.*

**Why this design is pure elegance:**
* A **mono FM receiver** simply low-pass filters the discriminator output at $15\text{ kHz}$ and hears $L + R$ cleanly (complete backward compatibility!).
* A **stereo FM receiver** extracts the $19\text{ kHz}$ pilot tone with a narrow bandpass filter, passes it through a **frequency doubler** ($\times 2$) to regenerate an exact, phase-coherent **$38\text{ kHz}$ carrier**, coherently demodulates the $23\text{–}53\text{ kHz}$ DSB-SC channel to recover $L - R$, and finally runs a simple resistor sum/difference matrix:
  $$\frac{(L + R) + (L - R)}{2} = L(t), \qquad \frac{(L + R) - (L - R)}{2} = R(t)$$

### 4.1.3 Frequency translation (heterodyning/mixing) and sideband inversion

**Frequency translation (heterodyning or mixing)** shifts a modulated signal centered at $f_1$ to a brand-new carrier frequency $f_2$—without changing its modulation type or bandwidth! Multiply $s_1(t) = A(t)\cos(2\pi f_1 t + \phi(t))$ by a local oscillator $2\cos(2\pi f_{\text{LO}} t)$:

$$s_1(t)\cdot 2\cos(2\pi f_{\text{LO}} t) = A(t)\cos\!\big(2\pi(f_1 + f_{\text{LO}})t + \phi(t)\big) + A(t)\cos\!\big(2\pi(f_1 - f_{\text{LO}})t + \phi(t)\big)$$

Passing this product through a BPF selects either the **sum frequency** ($f_1 + f_{\text{LO}}$, **up-conversion**) or the **difference frequency** ($|f_1 - f_{\text{LO}}|$, **down-conversion**).

> [!warning] Subtle Sign Trap: Sideband Inversion in High-Side Mixing!
> Look carefully at the difference term when **$f_{\text{LO}} > f_1$** (high-side injection, standard in superheterodyne receivers!):
> $$\cos\!\big(2\pi(f_1 - f_{\text{LO}})t + \phi(t)\big) = \cos\!\big(2\pi(f_{\text{LO}} - f_1)t - \phi(t)\big)$$
> Because $\cos(-\theta) = \cos(+\theta)$, subtracting $f_1$ from a *higher* $f_{\text{LO}}$ **flips the sign of the phase $\phi(t)$** and **reverses the Upper and Lower Sidebands**:
> * An incoming USB tone at $f_1 + f_m$ translates to $f_{\text{LO}} - (f_1 + f_m) = f_{\text{IF}} - f_m$ (now the **LSB**!).
> * An incoming LSB tone at $f_1 - f_m$ translates to $f_{\text{LO}} - (f_1 - f_m) = f_{\text{IF}} + f_m$ (now the **USB**!).
> For symmetric DSB/AM this inversion is invisible, for FM it merely flips the output polarity ($-\phi(t)$), and for **SSB/VSB** the demodulator must account for the swapped USB/LSB!

---

## 4.2 Radio Receivers and the Superheterodyne Architecture

### 4.2.1 Tuned Radio Frequency (TRF) receiver limitations (variable selectivity and stability)

The earliest radio receivers were **Tuned Radio Frequency (TRF)** receivers: a cascade of 2 or 3 variable-tuned RF amplifiers tuned directly to the desired station $f_s$, followed by a detector and audio amplifier. While conceptually simple, TRF receivers fail badly across wide tuning bands (like AM broadcast $535\text{–}1605\text{ kHz}$, a $3:1$ frequency ratio) for three fundamental reasons:

1. **Variable Selectivity (Bandwidth Varies with Station Frequency):** A tuned LC tank with fixed quality factor $Q$ has bandwidth $B = f_s / Q$. If $Q = 100$ gives a crisp $10\text{ kHz}$ bandwidth at $f_s = 1000\text{ kHz}$, then at the low end ($540\text{ kHz}$) the bandwidth shrinks to $5.4\text{ kHz}$ (muffling treble audio!), while at the high end ($1600\text{ kHz}$) it widens to $16\text{ kHz}$ (letting neighboring stations bleed in!).
2. **Instability / Self-Oscillation:** Cascading multiple high-gain amplifier stages all tuned to the *exact same* RF frequency invites parasitic feedback through stray capacitances, turning the receiver into an unwanted oscillator.
3. **Difficult Multi-Stage Ganged Tracking:** Tuning 3 or 4 separate variable LC filters in exact unison across a wide band is mechanically expensive and prone to misalignment.

### 4.2.2 Superheterodyne receiver block diagram: RF amplifier, local oscillator, mixer, IF strip, detector, and AGC

Edwin Armstrong's **Superheterodyne ("superhet") receiver** (1918) solved *every* TRF flaw with one revolutionary insight: **translate EVERY incoming radio station—whatever its RF frequency $f_s$—down to one FIXED Intermediate Frequency ($f_{\text{IF}}$) before performing the bulk of the amplification and razor-sharp filtering!**

```mermaid
flowchart LR
    ANT["Antenna"] --> RFA["Tuned RF Amplifier (Preselector)"]
    RFA -->|"f_s"| MIX["Mixer"]
    LO["Variable Local Oscillator (f_LO = f_s + f_IF)"] --> MIX
    MIX -->|"f_IF = |f_LO - f_s|"| IFA["Fixed High-Gain IF Amplifier Strip"]
    IFA --> DET["Detector (Envelope / Discriminator)"]
    DET --> AF["Audio Amplifier"] --> SPK["Speaker"]
    DET -.->|"DC level"| AGC["AGC Loop"]
    AGC -.-> RFA
    AGC -.-> IFA
```

![Figure 4.2](./assets/Figure-4.2.png)
> *Figure 4.2: Complete block diagram of a superheterodyne radio receiver showing ganged RF preselector and local oscillator tuning, frequency conversion to fixed $f_{\text{IF}}$, sharp IF selectivity, detection, and AGC feedback.*

Walk through each stage and its exact job:
1. **Tuned RF Amplifier (Preselector):** Provides modest RF gain (setting the receiver's low **Noise Figure** via Friis's formula, §6.3.3), isolates the local oscillator from leaking out the antenna, and—crucially—**rejects the image frequency** $f_{si}$ *before* it reaches the mixer!
2. **Local Oscillator (LO) & Mixer:** The LO frequency $f_{\text{LO}}$ is mechanically or electronically **ganged** with the RF tuning stage so that the difference $|f_{\text{LO}} - f_s| = f_{\text{IF}}$ stays strictly constant as you tune across the band. The nonlinear mixer multiplies $s(t)$ and $c_{\text{LO}}(t)$ to translate the desired station onto $f_{\text{IF}}$.
3. **Intermediate Frequency (IF) Amplifier Strip:** The true heart of the superhet! Because $f_{\text{IF}}$ is **strictly fixed** (e.g., $455\text{ kHz}$ for AM, $10.7\text{ MHz}$ for FM), engineers use fixed, factory-aligned double-tuned transformers, ceramic filters, or SAW filters to deliver **huge stable gain** ($60\text{–}100\text{ dB}$) and **uniform, brick-wall adjacent-channel selectivity** across the *entire* broadcast band!
4. **Detector (Demodulator):** Envelope detector for AM; limiter + discriminator / PLL for FM; product detector for SSB.
5. **Automatic Gain Control (AGC):** Low-pass filters the detector's average DC carrier level and feeds it back to reduce the gain of the RF/IF amplifiers on strong nearby stations and boost gain on weak distant stations—preventing IF saturation and keeping volume constant as you tune or drive through fading.

### 4.2.3 Choice of Intermediate Frequency ($455\text{ kHz}$ AM, $10.7\text{ MHz}$ FM) and high-side vs. low-side injection

#### Why $455\text{ kHz}$ (AM) and $10.7\text{ MHz}$ (FM)?

Choosing $f_{\text{IF}}$ is a fundamental engineering compromise:
* **If $f_{\text{IF}}$ is TOO HIGH:**
  - Adjacent-channel selectivity gets harder (fixed bandwidth $B$ at high $f_{\text{IF}}$ demands much higher filter $Q = f_{\text{IF}}/B$).
  - High-frequency transistors have lower stable gain and higher parasitic feedback.
* **If $f_{\text{IF}}$ is TOO LOW:**
  - The **image frequency** ($f_s + 2f_{\text{IF}}$) sits dangerously close to the desired station $f_s$, making image rejection by the broad RF preselector nearly impossible!
  - The IF passband must not fall *inside* the broadcast tuning band itself (otherwise a strong station at $f_s = f_{\text{IF}}$ leaks straight through the mixer into the IF strip!).

Standard international compromises:
* **AM Broadcast ($535\text{–}1605\text{ kHz}$, channel BW $= 10\text{ kHz}$):** $f_{\text{IF}} = \mathbf{455\text{ kHz}}$ (just below the lowest AM station at $535\text{ kHz}$).
* **FM Broadcast ($88\text{–}108\text{ MHz}$, channel BW $= 200\text{ kHz}$):** $f_{\text{IF}} = \mathbf{10.7\text{ MHz}}$.
* **Analog Television (VHF/UHF):** $f_{\text{IF}} = 38.9\text{ MHz}$ (PAL) / $45.75\text{ MHz}$ (NTSC video).

#### High-Side vs. Low-Side Injection (Why $f_{\text{LO}} > f_s$ Wins!)

To produce $f_{\text{IF}} = |f_{\text{LO}} - f_s|$, we can tune the local oscillator either *above* the signal (**high-side injection**, $f_{\text{LO}} = f_s + f_{\text{IF}}$) or *below* the signal (**low-side injection**, $f_{\text{LO}} = f_s - f_{\text{IF}}$). **Almost all broadcast receivers use high-side injection ($f_{\text{LO}} = f_s + f_{\text{IF}}$). Why?**

Compute the required **LO tuning frequency ratio** $f_{\text{LO},\max}/f_{\text{LO},\min}$ across the AM band ($535\text{–}1605\text{ kHz}$) with $f_{\text{IF}} = 455\text{ kHz}$:
* **High-side ($f_{\text{LO}} = f_s + 455\text{ kHz}$):** Tunes from $990\text{ kHz}$ to $2060\text{ kHz} \implies$ frequency ratio $= 2060 / 990 = \mathbf{2.08}$, requiring variable capacitance ratio $C_{\max}/C_{\min} = (2.08)^2 = \mathbf{4.33}$ (easy with a standard variable capacitor!).
* **Low-side ($f_{\text{LO}} = f_s - 455\text{ kHz}$):** Tunes from $80\text{ kHz}$ to $1150\text{ kHz} \implies$ frequency ratio $= 1150 / 80 = \mathbf{14.4}$, requiring $C_{\max}/C_{\min} = (14.4)^2 = \mathbf{207}$ (physically impossible with a single LC variable capacitor!).

### 4.2.4 Image frequency ($f_{si} = f_s + 2f_{\text{IF}}$), image-rejection ratio (IRR), and double-conversion receivers

Here is the single biggest vulnerability of the superheterodyne architecture—and the #1 GATE exam topic from Chapter 4!

Suppose a receiver uses high-side injection ($f_{\text{LO}} = f_s + f_{\text{IF}}$). The mixer produces $f_{\text{IF}}$ whenever an incoming signal sits at $|f_{\text{in}} - f_{\text{LO}}| = f_{\text{IF}}$. That equation has **two** distinct solutions:

1. **Desired signal:** $f_s = f_{\text{LO}} - f_{\text{IF}}$
2. **Unwanted Image Frequency ($f_{si}$):**
   $$f_{si} = f_{\text{LO}} + f_{\text{IF}} = f_s + 2f_{\text{IF}} \quad (\text{high-side injection})$$
   *(For low-side injection $f_{\text{LO}} = f_s - f_{\text{IF}}$, the image sits below: $f_{si} = f_{\text{LO}} - f_{\text{IF}} = f_s - 2f_{\text{IF}}$.)*

![Figure 4.3](./assets/Figure-4.3.png)
> *Figure 4.3: Superheterodyne spectral map illustrating high-side LO injection ($f_{\text{LO}} = f_s + f_{\text{IF}}$), the mirror-symmetric image frequency at $f_{si} = f_s + 2f_{\text{IF}}$, and the mandatory preselector RF bandpass filter attenuating $f_{si}$ prior to mixing.*

> [!warning] Critical Physical Fact: The IF Strip CANNOT Reject the Image!
> Once an interfering signal at $f_{si}$ enters the mixer, it beats with $f_{\text{LO}}$ and lands **smack on top of $f_{\text{IF}}$**, completely indistinguishable from the desired station! Therefore, **ONLY the tuned RF preselector stage BEFORE the mixer can suppress the image frequency.**

#### Image-Rejection Ratio (IRR) Derivation

Model the RF preselector as a single-tuned parallel RLC bandpass filter centered at $f_s$ with loaded quality factor $Q$. Its normalized voltage gain at any frequency $f$ relative to resonance $f_s$ is:

$$\left|\frac{H(f)}{H(f_s)}\right| = \frac{1}{\sqrt{1 + Q^2 \rho^2}}, \qquad \text{where } \rho = \frac{f}{f_s} - \frac{f_s}{f}$$

Evaluating at $f = f_{si}$, the **Image-Rejection Ratio (IRR)** (also denoted $\alpha$ in some Indian textbooks)—the ratio of gain at the desired signal $f_s$ to gain at the image $f_{si}$—is:

$$\text{IRR} = \left|\frac{H(f_s)}{H(f_{si})}\right| = \sqrt{1 + Q^2 \rho^2}, \qquad \rho = \frac{f_{si}}{f_s} - \frac{f_s}{f_{si}}$$

$$\text{IRR}_{\text{dB}} = 20\log_{10}\!\left(\sqrt{1 + Q^2\rho^2}\right) = 10\log_{10}\!\big(1 + Q^2\rho^2\big)$$

If the RF front-end has **$N$ identical cascaded single-tuned stages** (each with quality factor $Q$), their gains multiply:

$$\text{IRR}_N = \big(1 + Q^2\rho^2\big)^{N/2}, \qquad \text{IRR}_{N,\text{dB}} = 10N\log_{10}\!\big(1 + Q^2\rho^2\big)$$

Notice what happens as $f_s$ rises to very high frequencies (say $f_s = 30\text{ MHz}$ shortwave) while $f_{\text{IF}} = 455\text{ kHz}$: the image sits at $30.91\text{ MHz}$—only $3\%$ away from $f_s$! Then $\rho \approx 0.06$, so even $Q = 50$ gives a weak $\text{IRR} \approx 3.16$ ($10\text{ dB}$).

#### Double-Conversion (Dual-IF) Superheterodyne Receiver

How do communications/shortwave/radar receivers achieve **both** huge image rejection *and* razor-sharp adjacent-channel selectivity at high RF ($30\text{ MHz}\text{–}10\text{ GHz}$)? **Use TWO IF stages!**
1. **First IF ($f_{\text{IF1}}$ is HIGH, e.g., $10.7\text{ MHz}$ or $70\text{ MHz}$):** Pushes the first image $f_{si1} = f_s + 2f_{\text{IF1}}$ far away from $f_s$, making RF preselector image rejection trivial ($> 60\text{ dB}$)!
2. **Second IF ($f_{\text{IF2}}$ is LOW, e.g., $455\text{ kHz}$):** Down-converts $f_{\text{IF1}}$ via a fixed crystal second LO to a low $f_{\text{IF2}}$, where inexpensive filters deliver razor-sharp adjacent-channel selectivity!

#### Worked Example 4.1: Superheterodyne Image Frequency, IRR, and RF Tuning

**Problem:** An AM superheterodyne receiver with $f_{\text{IF}} = 455\text{ kHz}$ uses high-side injection and has **two** identical cascaded single-tuned RF amplifier stages, each with $Q = 40$, tuned to receive a station at $f_s = 1200\text{ kHz}$.
(a) Find the local oscillator frequency $f_{\text{LO}}$ and the image frequency $f_{si}$.
(b) Calculate the overall Image-Rejection Ratio ($\text{IRR}$) in linear ratio and in dB.
(c) If the receiver instead tunes to $f_s = 600\text{ kHz}$ with the same $Q = 40$, explain whether image rejection improves or worsens and compute the new $\text{IRR}_{\text{dB}}$.

**Solution:**
1. **LO and image frequency at $f_s = 1200\text{ kHz}$:**
   $$f_{\text{LO}} = f_s + f_{\text{IF}} = 1200 + 455 = 1655\text{ kHz}$$
   $$f_{si} = f_s + 2f_{\text{IF}} = 1200 + 2(455) = 2110\text{ kHz}$$
2. **Overall IRR (with $N = 2$ stages, $Q = 40$):**
   $$\rho = \frac{f_{si}}{f_s} - \frac{f_s}{f_{si}} = \frac{2110}{1200} - \frac{1200}{2110} = 1.7583 - 0.5687 = 1.1896$$
   * Per-stage IRR: $\sqrt{1 + (40 \times 1.1896)^2} = \sqrt{1 + 2264.2} = 47.59$.
   * Two-stage overall IRR:
     $$\text{IRR}_2 = (47.59)^2 = 1 + Q^2\rho^2 = 2265.2 \implies \text{IRR}_{2,\text{dB}} = 20\log_{10}(2265.2) = \mathbf{67.1\text{ dB}}$$
3. **At lower station frequency $f_s = 600\text{ kHz}$:**
   Now $f_{si} = 600 + 910 = 1510\text{ kHz}$, so the *fractional* separation is much wider:
   $$\rho = \frac{1510}{600} - \frac{600}{1510} = 2.5167 - 0.3974 = 2.1193$$
   $$\text{IRR}_{2,\text{dB}} = 20\log_{10}\!\big(1 + (40 \times 2.1193)^2\big) = 20\log_{10}(7187.4) = \mathbf{77.1\text{ dB}}$$
   **Physical insight:** Image rejection is always **worst at the HIGHEST tuned frequency** of a band (where $2f_{\text{IF}}/f_s$ is smallest), so designers always specify preselector $Q$ at $f_{s,\max}$!

### 4.2.5 Adjacent-channel selectivity, sensitivity, fidelity, and receiver tracking (three-point tracking)

Four classic receiver quality metrics govern commercial radio specifications:

1. **Selectivity:** Ability to accept the desired channel while rejecting unwanted adjacent channels (determined primarily by the **IF filter** skirts) and image channels (determined by the **RF preselector**). Quantified by the **shape factor** $= B_{-60\text{ dB}} / B_{-3\text{ dB}}$ (ideal brick-wall $= 1$; good ceramic/crystal IF filters achieve $1.5\text{–}2.5$).
2. **Sensitivity:** The *minimum* RF input signal voltage (typically in $\mu\text{V}$ or dBm) needed at the antenna terminals to produce a specified standard output SNR (e.g., $10\text{ dB}$ SINAD) and audio power. Determined jointly by overall receiver gain and **front-end Noise Figure** (§6.3.3).
3. **Fidelity:** Accuracy with which the receiver reproduces all baseband frequencies of the original message without amplitude or phase distortion. Notice the classic **Selectivity vs. Fidelity trade-off**: narrowing the IF passband boosts adjacent-channel selectivity *but* slices off high-frequency audio sidebands, degrading fidelity!
4. **Receiver Tracking (Three-Point Tracking):** Because the RF preselector tunes $f_s = \frac{1}{2\pi\sqrt{L_{\text{RF}} C}}$ while the ganged LO must maintain a *constant frequency offset* $f_{\text{LO}} = f_s + f_{\text{IF}}$ (NOT a constant ratio!) as a single shaft turns two identical variable capacitors, a slight tracking error occurs across the band. Engineers add a small parallel **trimmer capacitor** (sets exact alignment at the high-frequency end) and a series **padder capacitor** (sets exact alignment at the low-frequency end and mid-band), achieving exact zero tracking error at three frequencies (**three-point tracking**) and $< 2\text{ kHz}$ error everywhere in between!

---

## 4.3 Multiplexing Techniques (FDM and TDM)

In real networks—undersea optical cables, satellite transponders, cellular towers, and telephone trunks—a single high-capacity physical channel must simultaneously carry **hundreds or thousands of independent user conversations**. **Multiplexing** combines $N$ separate messages onto one shared channel so the receiver (**demultiplexer**) can separate them cleanly without crosstalk. The two foundational orthogonal domains are **frequency** (FDM) and **time** (TDM).

### 4.3.1 Frequency-Division Multiplexing (FDM): carrier allocation, guard bands, and telephony group/supergroup hierarchy

In **Frequency-Division Multiplexing (FDM)**, $N$ continuous baseband signals $m_1(t), \dots, m_N(t)$ (each of bandwidth $W$) are modulated onto $N$ distinct subcarriers $f_1, f_2, \dots, f_N$ so their spectra occupy **non-overlapping frequency slots** simultaneously for all time!

```mermaid
flowchart LR
    M1["m_1(t)"] --> MOD1["SSB Mod f_1"] --> SUM(("Σ"))
    M2["m_2(t)"] --> MOD2["SSB Mod f_2"] --> SUM
    MN["m_N(t)"] --> MODN["SSB Mod f_N"] --> SUM
    SUM -->|"Composite FDM Signal"| CH["Wideband Channel"]
    CH --> BPF1["BPF f_1"] --> DEM1["Demod f_1"] --> O1["m̂_1(t)"]
    CH --> BPF2["BPF f_2"] --> DEM2["Demod f_2"] --> O2["m̂_2(t)"]
    CH --> BPFN["BPF f_N"] --> DEMN["Demod f_N"] --> ON["m̂_N(t)"]
```

![Figure 4.4](./assets/Figure-4.4.png)
> *Figure 4.4: Frequency-Division Multiplexing (FDM) composite spectrum showing $N$ SSB-modulated voice channels allocated at distinct subcarriers separated by finite guard bands $B_g$ to accommodate practical filter roll-off.*

* **Why SSB is standard in analog FDM:** Using SSB-SC halves the occupied bandwidth per channel compared to DSB/AM!
* **Guard Bands ($B_g$):** Because physical bandpass filters cannot drop instantaneously from passband to stopband, an empty buffer gap $B_g$ separates adjacent channels to prevent adjacent-channel crosstalk. Total FDM bandwidth for $N$ SSB channels (each of message width $W$ plus guard band $B_g$) is:
  $$B_{\text{FDM}} = N W + (N - 1)B_g \approx N(W + B_g)$$
* **Classic ITU/Bell Analog Telephony FDM Hierarchy** (frequently asked in university & ESE exams):
  - **1 Voice Channel:** Speech $300\text{–}3400\text{ Hz}$ packed into a **$4\text{ kHz}$** slot ($900\text{ Hz}$ total guard margin).
  - **Basic Group:** $12$ voice channels SSB-multiplexed $\implies 12 \times 4 = \mathbf{48\text{ kHz}}$ ($60\text{–}108\text{ kHz}$).
  - **Supergroup:** $5$ groups $= \mathbf{60}$ voice channels $\implies \mathbf{240\text{ kHz}}$ ($312\text{–}552\text{ kHz}$).
  - **Mastergroup:** $10$ supergroups $= \mathbf{600}$ voice channels (Bell system; ITU uses $5$ supergroups $= 300$ channels).
* **Major FDM Impairment:** **Intermodulation (IM) distortion** in nonlinear wideband repeater amplifiers creates sum/difference cross-terms ($f_i \pm f_j$, $2f_i - f_j$) that fall straight inside *other* users' channels as **crosstalk**!

### 4.3.2 Time-Division Multiplexing (TDM): commutator/decommutator, frame synchronization, and Nyquist bandwidth

In **Time-Division Multiplexing (TDM)**, all $N$ users share the **entire channel bandwidth**—not simultaneously, but by taking rapid, non-overlapping **time turns**! Because a signal bandlimited to $W$ is completely determined by its periodic samples taken at rate $f_s \ge 2W$ (Nyquist Sampling Theorem, Chapter 8), the huge dead time between two consecutive samples of User 1 can be filled with samples from Users $2, 3, \dots, N$!

```mermaid
flowchart LR
    U1["m_1(t) + LPF"] --> COMM["Rotating Commutator (Sampling Rate f_s ≥ 2W)"]
    U2["m_2(t) + LPF"] --> COMM
    UN["m_N(t) + LPF"] --> COMM
    COMM -->|"Interleaved PAM/PCM Frames"| CH["Channel (BW ≥ N f_s / 2)"]
    CH --> DECOMM["Synchronized Decommutator"]
    DECOMM --> L1["LPF 1"] --> O1["m̂_1(t)"]
    DECOMM --> L2["LPF 2"] --> O2["m̂_2(t)"]
    DECOMM --> LN["LPF N"] --> ON["m̂_N(t)"]
```

![Figure 4.5](./assets/Figure-4.5.png)
> *Figure 4.5: Time-Division Multiplexing (TDM) frame structure illustrating one complete commutator revolution ($T_s = 1/f_s$) partitioned into $N$ user sample slots plus a frame-synchronization marker and inter-slot guard times.*

#### Exact TDM Frame Math & Minimum Transmission Bandwidth

Suppose $N$ identical signals, each bandlimited to $W\text{ Hz}$, are sampled at rate $f_s \ge 2W$ (frame duration $T_f = T_s = 1/f_s$):
1. **Composite Pulse (Sample) Rate:** One complete rotation of the commutator (**one frame**) emits $N$ samples (plus $k_{\text{sync}}$ framing pulses if used). Ignoring sync overhead:
   $$R_{\text{pulse}} = N f_s \ge 2 N W \quad \text{samples/sec}$$
2. **Time-Slot Duration:** Each channel receives a slot width $T_{\text{slot}} = \dfrac{T_s}{N} = \dfrac{1}{N f_s}$.
3. **Minimum Ideal Nyquist Bandwidth for Analog PAM-TDM:** To transmit $R_{\text{pulse}}$ independent pulses per second with zero inter-symbol interference (Nyquist's first criterion, Chapter 9), the baseband channel bandwidth must satisfy:
   $$B_{\text{TDM, min}} = \frac{R_{\text{pulse}}}{2} = \frac{N f_s}{2} \ge N W$$
   **Remarkable duality:** Ideally, $N$-channel baseband **TDM** ($B \ge NW$) and $N$-channel SSB **FDM** ($B \ge NW$) require the **exact same minimum bandwidth**!
4. **Unequal Bandwidth Signals in TDM:** If channels have *different* bandwidths $W_1, W_2, \dots, W_N$, we do **not** waste slots sampling slow channels at the fastest rate! Instead, the total composite Nyquist sample rate is simply the sum of individual Nyquist rates:
   $$R_{\text{total}} = \sum_{i=1}^{N} f_{s,i} \ge 2\sum_{i=1}^{N} W_i \implies B_{\text{TDM, min}} = \frac{R_{\text{total}}}{2} = \sum_{i=1}^{N} W_i$$
   Achieved in hardware via **supercommutation** (assigning faster channels multiple evenly spaced slots per commutator revolution)!
5. **Synchronization Requirement:** While FDM needs sharp analog filters, TDM demands rock-solid **bit and frame synchronization**—if the receiver's decommutator slips by even one slot, User 1's voice gets routed straight into User 2's ear! Practical TDM frames (such as North American **T1**: $24$ PCM voice channels $\times 8\text{ bits} + 1\text{ framing bit} = 193\text{ bits/frame}$ at $8\text{ kHz} \implies 1.544\text{ Mbps}$, and European **E1**: $32$ slots $\times 8\text{ bits} = 256\text{ bits/frame}$ at $8\text{ kHz} \implies 2.048\text{ Mbps}$) embed dedicated **frame-sync bits** to lock the decommutator.

#### Worked Example 4.2: Multi-Rate TDM Commutator Design & Bandwidth (Classic GATE Problem)

**Problem:** Five baseband signals with bandwidths $W_1 = 1\text{ kHz}$, $W_2 = 1\text{ kHz}$, $W_3 = 2\text{ kHz}$, $W_4 = 4\text{ kHz}$, and $W_5 = 4\text{ kHz}$ are to be time-division multiplexed using PAM. Each signal is sampled at **25% above its Nyquist rate**.
(a) Calculate the individual sampling rates and the composite pulse rate $R_{\text{pulse}}$.
(b) Determine the minimum commutator speed (revolutions per second) and total number of contacts per commutator revolution so every signal is sampled uniformly.
(c) Find the minimum baseband transmission bandwidth required for zero-ISI TDM transmission.

**Solution:**
1. **Individual sampling rates ($f_{s,i} = 1.25 \times 2 W_i = 2.5 W_i$):**
   * $f_{s,1} = f_{s,2} = 2.5 \times 1\text{ kHz} = 2.5\text{ kHz}$
   * $f_{s,3} = 2.5 \times 2\text{ kHz} = 5.0\text{ kHz}$
   * $f_{s,4} = f_{s,5} = 2.5 \times 4\text{ kHz} = 10.0\text{ kHz}$
   * Total composite pulse rate:
     $$R_{\text{pulse}} = 2.5 + 2.5 + 5.0 + 10.0 + 10.0 = \mathbf{30\text{ ksamples/s}}$$
2. **Commutator speed and contacts:**
   * Base revolution speed equals the **GCD** of all sampling rates (the slowest channel's rate): $f_{\text{rev}} = \mathbf{2.5\text{ k rev/s}}$ ($2500\text{ frames/s}$).
   * Contacts per channel per revolution $= f_{s,i} / f_{\text{rev}}$:
     - Signal 1: $1$ contact; Signal 2: $1$ contact; Signal 3: $2$ contacts (spaced $180^\circ$ apart); Signal 4: $4$ contacts (spaced $90^\circ$ apart); Signal 5: $4$ contacts (spaced $90^\circ$ apart).
   * Total commutator contacts $= 1 + 1 + 2 + 4 + 4 = \mathbf{12\text{ contacts}}$ (Check: $12 \times 2.5\text{ k} = 30\text{ ksamples/s}$ $\checkmark$).
3. **Minimum baseband transmission bandwidth:**
   $$B_{\text{TDM, min}} = \frac{R_{\text{pulse}}}{2} = \frac{30\text{ kHz}}{2} = \mathbf{15\text{ kHz}}$$

### 4.3.3 Comparison of FDM and TDM and role of multiplexing in modern communication networks

| Parameter | Frequency-Division Multiplexing (FDM) | Time-Division Multiplexing (TDM) |
| :--- | :--- | :--- |
| **Resource shared** | Frequency axis partitioned; all users transmit continuously | Time axis partitioned; each user gets full channel bandwidth during its slot |
| **Guard separation** | **Guard bands** (frequency gaps) | **Guard times** (brief silent gaps between pulses) |
| **Synchronization** | Not required (only stable local carriers) | **Strictly required** (frame & slot synchronization) |
| **Primary crosstalk cause** | Nonlinear amplifier **intermodulation distortion** | Bandlimited channel dispersion causing **inter-symbol interference (ISI)** |
| **Circuit complexity** | Bulky analog RF/IF mixers and sharp crystal filters | Clean digital logic (shift registers, switches, microprocessors) |
| **Ideal minimum bandwidth** | $NW$ (for $N$ SSB channels) | $NW$ (for $N$ Nyquist-sampled PAM channels) |
| **Best suited for** | Analog broadcast radio/TV, optical **WDM**, multicarrier **OFDM** | Digital telephony (T1/E1/SONET), GSM cellular, Ethernet/packet networks |

**Modern Synthesis:** Today's 4G LTE, 5G NR, Wi-Fi 6/7, and long-haul optical networks do **not** choose between FDM and TDM—they fuse them together! An **OFDMA** wireless resource grid simultaneously divides **frequency** into orthogonal subcarriers (FDM) *and* divides **time** into millisecond subframes (TDM), while optical fiber backbones pack $100+$ wavelengths (**DWDM**, optical FDM) with each wavelength carrying $400\text{ Gbps}$ of high-speed **TDM** digital streams!

---

## Chapter 4 Summary & Key Formulas

| Topic | Key Formula / Value | Core Engineering Insight |
| :--- | :--- | :--- |
| **AM Transmitter Types** | Low-level (linear Class A/AB PA) vs. High-level (Class-C PA) | High-level collector modulation maximizes DC-to-RF efficiency for high-power broadcast. |
| **FM Stereo Multiplex** | $(L+R)[0\text{–}15\text{k}] + 19\text{k pilot} + (L-R)\cos(2\pi\cdot 38\text{k}\,t)$ | Mono radios read $L+R$; stereo radios double $19\text{ kHz}$ pilot to coherently decode $L-R$. |
| **High-Side Mixing** | $f_{\text{LO}} = f_s + f_{\text{IF}}$ | Minimizes LO tuning ratio ($C_{\max}/C_{\min}$); causes **sideband inversion** (USB $\leftrightarrow$ LSB). |
| **Standard IFs** | AM: $f_{\text{IF}} = 455\text{ kHz}$; FM: $f_{\text{IF}} = 10.7\text{ MHz}$ | Fixed IF enables uniform, high-gain, razor-sharp adjacent-channel selectivity. |
| **Image Frequency** | $f_{si} = f_s + 2f_{\text{IF}}$ (high-side); $f_s - 2f_{\text{IF}}$ (low-side) | Rejected **only** by the RF preselector before the mixer; worst at highest tuned $f_s$. |
| **Image-Rejection Ratio** | $\text{IRR}_N = (1 + Q^2\rho^2)^{N/2}$, $\;\rho = \dfrac{f_{si}}{f_s} - \dfrac{f_s}{f_{si}}$ | Double-conversion uses high $f_{\text{IF1}}$ (image rejection) + low $f_{\text{IF2}}$ (selectivity). |
| **FDM Bandwidth** | $B_{\text{FDM}} = NW + (N-1)B_g$ (SSB) | Analog telephony: $12$ ch $= 48\text{ kHz}$ group; $60$ ch $= 240\text{ kHz}$ supergroup. |
| **TDM Rate & Bandwidth** | $R_{\text{pulse}} = \sum f_{s,i}$, $\;B_{\text{TDM, min}} = \dfrac{R_{\text{pulse}}}{2} \ge \sum W_i$ | Matches ideal SSB-FDM bandwidth; needs tight frame sync instead of sharp analog filters. |

---

[[INDEX|← Syllabus]] | [[03-Angle-Modulation-PM-and-FM|← Previous]] | [[05-Probability-Theory-and-Random-Variables-for-Communications|Next →]] | [[CHEATSHEET|Cheat Sheet]]
