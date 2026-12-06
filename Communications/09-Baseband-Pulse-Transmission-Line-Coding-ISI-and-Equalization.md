---
subject: "Communications"
topic: 9
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[08-Sampling-Quantization-PCM-and-Delta-Modulation|← Previous]] | [[10-Geometric-Signal-Space-Matched-Filter-and-Optimal-Detection|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 9. Baseband Pulse Transmission, Line Coding, ISI, Nyquist Criterion, and Equalization

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Baseband Pulse Transmission and ISI))
    Line Coding and PSD
      Desirable Properties DC Clocking BW
      Unipolar Polar AMI Manchester HDB3 B8ZS
      General Random Pulse Train PSD
      Exact PSDs and Bandwidth Comparison
    ISI and Eye Pattern
      Baseband PAM Model and Pulse Smearing
      Eye Diagram Noise Margin and Timing Jitter
    Nyquist Criterion and Raised Cosine
      Time and Frequency Zero-ISI Conditions
      Ideal Sinc Pulse Flaws
      Raised-Cosine Roll-Off Alpha and RRC Split
    Correlative Coding and Equalization
      Duobinary 1+D and Modified Duobinary 1-D^2
      Error Propagation and Differential Precoding
      ZF MMSE LMS and Decision-Feedback Equalizers
```

---

## 9.1 Line Coding and Spectral Shaping

After PCM converts an analog waveform into a binary bit sequence $\{b_k\} \in \{0, 1\}$, we must represent those abstract bits as real electrical voltages traveling down a twisted-pair cable, coaxial line, or optical baseband link. Simply mapping `1` $\to +5\text{ V}$ and `0` $\to 0\text{ V}$ sounds obvious—until a string of fifty consecutive `0`s makes the receiver lose clock synchronization, or a transformer-coupled telephone line blocks the DC component and makes the signal baseline wander wildly! **Line coding** designs the exact electrical pulse mapping to match the physical channel.

### 9.1.1 Desirable properties of line codes: zero DC, self-clocking, narrow bandwidth, transparency, and error detection

An ideal baseband line code balances six engineering requirements:

1. **Zero DC Component & Minimal Low-Frequency Energy:** Telephone lines, Ethernet twisted pairs, and AC-coupled amplifiers contain coupling transformers and DC-blocking capacitors that cannot pass $f = 0$. Any nonzero DC power causes **baseline wander** (slow voltage drift shifting pulses across the decision threshold!).
2. **Self-Clocking (Synchronization Capability):** The receiver must extract the exact bit clock $1/T_b$ directly from the incoming waveform's transitions. Long runs of identical bits (`00000000` or `11111111`) with zero transitions starve the timing-recovery PLL and cause bit slips!
3. **Minimal Transmission Bandwidth:** Narrower PSD lets us push higher bit rates $R_b = 1/T_b$ through a bandlimited cable without distortion.
4. **Transparency:** Every possible bit pattern—even 1000 consecutive `0`s or `1`s—must be transmitted faithfully without losing clock sync or triggering false control characters.
5. **High Power Efficiency (Low Error Probability):** For a fixed average transmit power $P_{\text{avg}}$, maximizing the voltage separation between `1` and `0` minimizes BER in AWGN (e.g., Polar $\pm A$ beats Unipolar $0/+A$ by **$3\text{ dB}$**!).
6. **Built-in Error Detection Capability:** Certain codes (like Bipolar AMI) enforce strict algebraic rules on pulse polarities, letting the receiver flag single channel bit errors instantly without waiting for an upper-layer CRC!

### 9.1.2 Unipolar NRZ/RZ, Polar NRZ/RZ, Bipolar AMI, Manchester (split-phase), and HDB3/B8ZS waveforms

Let bit duration be $T_b = 1/R_b$ and pulse amplitude be $A$:

1. **Unipolar NRZ (On–Off Signaling):** `1` $\to +A$ for full $T_b$; `0` $\to 0$.
   * Huge DC component ($A/2$); wastes half its power at DC; loses clock on long runs of `0`s or `1`s.
2. **Unipolar RZ (Return-to-Zero):** `1` $\to +A$ for $T_b/2$, then returns to $0$ for second half; `0` $\to 0$.
   * Produces a discrete spectral line right at $f = R_b$ (helps clock extraction for `1`s!), *but* doubles bandwidth ($2R_b$), keeps DC component, and still goes silent on long `0` runs.
3. **Polar NRZ:** `1` $\to +A$ for full $T_b$; `0` $\to -A$ for full $T_b$.
   * **Zero DC** (for equiprobable bits!) and **best power efficiency** ($3\text{ dB}$ better than unipolar!), narrowest null bandwidth ($R_b$), *but* still has substantial low-frequency PSD near $f = 0$ and loses clock on long runs of identical bits.
4. **Polar RZ:** `1` $\to +A$ for $T_b/2$ then $0$; `0` $\to -A$ for $T_b/2$ then $0$.
   * Guaranteed transition in **every single bit** (excellent self-clocking!), zero DC, *but* doubles bandwidth to $2R_b$.
5. **Bipolar AMI (Alternate Mark Inversion / Pseudoternary):** `0` $\to 0$; consecutive `1`s **strictly alternate** between $+A$ and $-A$!
   * **Exact spectral null at $f = 0$** (zero DC AND negligible low-frequency content—ideal for transformers!).
   * **Built-in single-error detection:** Two consecutive `+A` pulses (a **bipolar violation**) immediately expose a channel error!
   * Narrow null bandwidth ($R_b$, equal to Polar NRZ!), *but* still loses clock on long strings of `0`s.
6. **Manchester (Split-Phase / Bi-Phase) Coding:** `1` $\to +A$ for first $T_b/2$, then $-A$ for second $T_b/2$; `0` $\to -A$ for first $T_b/2$, then $+A$ for second $T_b/2$.
   * Guaranteed **mid-bit transition in EVERY single bit** regardless of data (`0000...` or `1111...`!), **exact zero DC** even on *any* short bit pattern (zero baseline wander!), used in classic **10BASE-T Ethernet** and RFID.
   * **Cost:** Doubles null bandwidth to $2R_b$.
7. **Zero-Substitution Codes (B8ZS & HDB3 — Fixing AMI's Long-Zero Weakness):**
   * **B8ZS (Bipolar with 8-Zero Substitution, North American T1):** Whenever eight consecutive `0`s occur (`00000000`), replace them with `000VB0VB`, where `V` is an intentional **bipolar violation** (same polarity as previous `1`) and `B` is a valid bipolar pulse—preserving exact zero DC while guaranteeing frequent clock transitions! The receiver recognizes the deliberate `V` signature and restores `00000000`.
   * **HDB3 (High-Density Bipolar of Order 3, European E1):** Never allows more than **three** consecutive `0`s; replaces `0000` with `000V` or `B00V` (choosing `B` so consecutive `V` pulses themselves alternate polarity to maintain zero DC!).

![Figure 9.1](./assets/Figure-9.1.png)
> *Figure 9.1: Time-domain line-coding waveforms for the bit sequence `1 0 1 1 0 0 0 1` comparing Unipolar NRZ, Polar NRZ, Polar RZ, Bipolar AMI, and Manchester (Split-Phase) signaling.*

### 9.1.3 General PSD derivation for random binary pulse trains $S_X(f) = \frac{1}{T_b}|P(f)|^2 \sum R_k e^{-j2\pi f k T_b}$

How do we calculate the exact Power Spectral Density of *any* line code in one unified derivation? Model a baseband pulse train as:

$$X(t) = \sum_{n=-\infty}^{\infty} a_n\,p(t - n T_b - \Theta)$$

where $\{a_n\}$ is a WSS discrete sequence of symbol amplitudes with autocorrelation $R_k = E[a_n a_{n+k}]$, $p(t) \leftrightarrow P(f)$ is the basic shaping pulse, and $\Theta \sim \operatorname{Uniform}(0, T_b)$ randomizes the epoch so $X(t)$ is WSS!

Computing the autocorrelation $R_X(\tau) = E[X(t+\tau)X(t)]$ and taking its Fourier transform yields the celebrated **Bennett–Rice Master Formula for the PSD of Digital Pulse Trains**:

$$S_X(f) = \frac{|P(f)|^2}{T_b}\sum_{k=-\infty}^{\infty} R_k\,e^{-j2\pi f k T_b}$$

Splitting $R_k = C_k + \mu_a^2$ (where $C_k = E[(a_n - \mu_a)(a_{n+k} - \mu_a)]$ is the autocovariance and $\mu_a = E[a_n]$ is the symbol mean) and applying the Poisson summation formula $\sum_{k=-\infty}^{\infty} e^{-j2\pi f k T_b} = \frac{1}{T_b}\sum_{m=-\infty}^{\infty}\delta(f - m/T_b)$ separates $S_X(f)$ cleanly into a **continuous spectrum** plus **discrete clock/DC spectral lines**:

$$S_X(f) = \underbrace{\frac{|P(f)|^2}{T_b}\sum_{k=-\infty}^{\infty} C_k\,e^{-j2\pi f k T_b}}_{\text{Continuous Spectrum}} + \underbrace{\frac{\mu_a^2}{T_b^2}\sum_{m=-\infty}^{\infty}\left|P\!\left(\frac{m}{T_b}\right)\right|^2 \delta\!\left(f - \frac{m}{T_b}\right)}_{\text{Discrete Spectral Lines at } f = 0, \pm R_b, \pm 2R_b, \dots}$$

Look how much engineering insight leaps straight out of that one equation!
* A **DC impulse** at $f = 0$ appears iff $\mu_a \ne 0$ AND $P(0) \ne 0$ (e.g., Unipolar NRZ/RZ!).
* A **clock line** at $f = R_b = 1/T_b$ appears iff $\mu_a \ne 0$ AND $P(1/T_b) \ne 0$ (present in Unipolar RZ because $P(1/T_b) \ne 0$, absent in Unipolar NRZ because $\operatorname{sinc}(1) = 0$!).

### 9.1.4 Exact PSD formulas, null bandwidths, and comparison table of major line codes

Assuming equiprobable independent bits ($P(1) = P(0) = \frac{1}{2}$) and pulse amplitude $A$, evaluate $R_k$ and $P(f)$ for each major code:

1. **Polar NRZ:** $a_n \in \{+A, -A\} \implies \mu_a = 0$, $R_0 = A^2$, $R_k = 0$ ($k \ne 0$); $P(f) = T_b\operatorname{sinc}(f T_b)$:
   $$S_{\text{Polar-NRZ}}(f) = A^2 T_b\,\operatorname{sinc}^2(f T_b)$$
   First null at **$B_{\text{null}} = R_b$**; peaks at $f = 0$ (nonzero low-frequency energy!).
2. **Unipolar NRZ:** $a_n \in \{+A, 0\} \implies \mu_a = A/2$, $C_0 = A^2/4$, $C_k = 0$ ($k \ne 0$):
   $$S_{\text{Unipolar-NRZ}}(f) = \frac{A^2 T_b}{4}\operatorname{sinc}^2(f T_b) + \frac{A^2}{4}\delta(f)$$
3. **Bipolar AMI (NRZ):** $a_n \in \{+A, 0, -A\}$ with $P(0)=1/2, P(+A)=P(-A)=1/4 \implies \mu_a = 0$, $R_0 = A^2/2$, $R_{\pm 1} = -A^2/4$ (strict alternation!), $R_k = 0$ ($|k| \ge 2$):
   $$\sum R_k e^{-j2\pi f k T_b} = \frac{A^2}{2}\big(1 - \cos(2\pi f T_b)\big) = A^2\sin^2(\pi f T_b)$$
   $$S_{\text{AMI-NRZ}}(f) = A^2 T_b\,\operatorname{sinc}^2(f T_b)\,\sin^2(\pi f T_b)$$
   Look at the $\sin^2(\pi f T_b)$ factor: **$S(0) = 0$** (zero DC AND tiny low-frequency power!), peaking cleanly at $f = R_b/2$, with first null still at **$B_{\text{null}} = R_b$**!
4. **Manchester (Split-Phase):** $a_n \in \{+A, -A\}$ uncorrelated ($R_0 = A^2$), with split-phase doublet pulse $p(t) = \operatorname{rect}\!\left(\frac{t - T_b/4}{T_b/2}\right) - \operatorname{rect}\!\left(\frac{t - 3T_b/4}{T_b/2}\right) \implies |P(f)| = T_b\big|\operatorname{sinc}(f T_b/2)\sin(\pi f T_b/2)\big|$:
   $$S_{\text{Manchester}}(f) = A^2 T_b\,\operatorname{sinc}^2\!\left(\frac{f T_b}{2}\right)\sin^2\!\left(\frac{\pi f T_b}{2}\right)$$
   Zero DC ($S(0) = 0$), peaking near $0.75 R_b$, first null at **$B_{\text{null}} = 2 R_b$**!

![Figure 9.2](./assets/Figure-9.2.png)
> *Figure 9.2: Normalized Power Spectral Densities $S_X(f)/(A^2 T_b)$ of Polar NRZ, Bipolar AMI (NRZ), and Manchester codes versus $f T_b$, contrasting low-frequency energy around DC and first-null bandwidths ($R_b$ vs. $2R_b$).*

| Line Code | DC Component? | Null BW ($B_{\text{null}}$) | Self-Clocking | Error Detection | Avg. Power ($A$ fixed) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Unipolar NRZ** | Large ($\frac{A^2}{4}\delta(f)$) | $R_b$ | Poor | None | $A^2 / 2$ |
| **Unipolar RZ** | Yes (plus line at $R_b$) | $2R_b$ | Fair (`1`s only) | None | $A^2 / 4$ |
| **Polar NRZ** | Zero impulse, high low-$f$ PSD | $R_b$ | Poor (long runs) | None | $A^2$ (best SNR/power) |
| **Polar RZ** | Zero impulse | $2R_b$ | Excellent | None | $A^2 / 2$ |
| **Bipolar AMI (NRZ)** | **Exact null at $f = 0$** | **$R_b$** | Poor on `0`s (fixed by B8ZS/HDB3) | **Yes** (bipolar violation) | $A^2 / 2$ |
| **Manchester** | **Exact null at $f = 0$** | $2R_b$ | **Guaranteed every bit** | Partial (missing mid-edge) | $A^2$ |

---

## 9.2 Inter-Symbol Interference (ISI) and the Eye Pattern

### 9.2.1 Baseband PAM system model and exact origin of Inter-Symbol Interference in bandlimited channels

When crisp square pulses leave a transmitter and travel through a **bandlimited physical channel** (copper wire, wireless path, optical fiber), cutting off high frequencies inevitably **smears (spreads) every pulse in time**! The decaying tails of past pulses ($k < n$) and future pulses ($k > n$) spill right into the sampling instant $t = nT_s$ of the current symbol $a_n$—a deterministic self-interference called **Inter-Symbol Interference (ISI)**!

```mermaid
flowchart LR
    SYM["Symbols {a_k}"] --> TXF["Transmit Filter G_T(f)"]
    TXF --> CH["Channel H_c(f)"]
    CH --> ADD(("+"))
    W["AWGN w(t)"] --> ADD
    ADD --> RXF["Receive Filter G_R(f)"]
    RXF -->|"y(t)"| SAMP["Sampler (t = n T_s)"]
    SAMP -->|"y[n]"| DEC["Threshold Detector → â_n"]
```

Let the overall cascade pulse response be $p(t) = g_T(t) * h_c(t) * g_R(t) \leftrightarrow P(f) = G_T(f) H_c(f) G_R(f)$ (normalized so $p(0) = 1$). The received baseband waveform before the sampler is:

$$y(t) = \sum_{k=-\infty}^{\infty} a_k\,p(t - k T_s) + n_o(t)$$

Sampling at the $n$-th symbol instant $t = n T_s$ yields:

$$y(n T_s) = \underbrace{a_n\,p(0)}_{\text{Desired Symbol}} + \underbrace{\sum_{\substack{k=-\infty \\ k \ne n}}^{\infty} a_k\,p\!\big((n - k)T_s\big)}_{\text{Inter-Symbol Interference (ISI)}} + \underbrace{n_o(n T_s)}_{\text{Filtered Noise}}$$

> [!warning] Why ISI Is Even Nastier Than Thermal Noise!
> Raising transmit power $A$ easily overpowers thermal noise $n_o(nT_s)$, **but raising transmit power DOES NOT fix ISI!** Scaling $a_k$ by $10\times$ scales both the desired term $a_n p(0)$ AND the ISI term $\sum_{k \ne n} a_k p((n-k)T_s)$ by the exact same $10\times$, creating an irreducible **BER error floor** even at infinite SNR!

### 9.2.2 Eye diagram construction and diagnostic metrics: noise margin, timing jitter, sensitivity to timing error, and zero-crossing distortion

How do lab engineers diagnose ISI, noise, and clock jitter on a live oscilloscope in one glance? Trigger the oscilloscope horizontally at the symbol clock $T_s$ (usually spanning $2T_s$) and superimpose hundreds of overlapping traces of the received baseband waveform $y(t)$! The resulting glowing persistence plot looks like a human eye—the **Eye Pattern (Eye Diagram)**.

![Figure 9.3](./assets/Figure-9.3.png)
> *Figure 9.3: Annotated baseband binary Eye Diagram displaying vertical eye opening (noise margin), optimal sampling instant, slope of eye closure (sensitivity to timing error), horizontal width of zero-crossings (timing jitter), and peak-to-peak ISI distortion.*

Five key diagnostic measurements read straight off an Eye Diagram:
1. **Optimal Sampling Instant ($t_{\text{opt}}$):** The exact horizontal time where the **vertical eye opening is widest**!
2. **Noise Margin (Vertical Eye Opening at $t_{\text{opt}}$):** The distance from the decision threshold to the innermost trace at $t_{\text{opt}}$; directly measures how much additive noise the system can tolerate before making a bit error. If severe ISI closes the eye completely ("closed eye"), errors occur even with zero noise!
3. **Peak Distortion (ISI):** The vertical thickness of the band of traces at $t_{\text{opt}}$ relative to the ideal noiseless level.
4. **Sensitivity to Timing Error (Slope of the Eye):** The steepness of the eyelid curves on either side of $t_{\text{opt}}$—the steeper the slope, the faster the noise margin collapses if the sampling clock drifts slightly off $t_{\text{opt}}$!
5. **Timing Jitter (Horizontal Distortion at Zero Crossings):** The horizontal spread $\Delta t_{\text{jitter}}$ where traces cross the zero-threshold axis; wide spread degrades clock recovery.

---

## 9.3 Nyquist's Criterion for Zero ISI and Raised-Cosine Pulses

Can we transmit $R_s = 1/T_s$ symbols/sec through a **strictly bandlimited** channel with **EXACTLY ZERO ISI**—even though time-limited pulses cannot be bandlimited? Harry Nyquist (1928) proved **YES!** We don't need $p(t)$ to be *zero everywhere* outside its slot—we only need $p(t)$ to pass through **exact zero at every *other* symbol's sampling instant** $t = kT_s$ ($k \ne 0$)!

### 9.3.1 Derivation of Nyquist's first criterion in time ($p(kT_b) = \delta[k]$) and frequency ($\sum P(f - m/T_b) = T_b$)

1. **Time-Domain Zero-ISI Condition:** Looking at $y(nT_s) = a_n p(0) + \sum_{k \ne n} a_k p((n-k)T_s) + n_o(nT_s)$, the ISI term vanishes identically for *all* possible symbol sequences $\{a_k\}$ iff:
   $$p(k T_s) = \begin{cases} 1, & k = 0 \\ 0, & k = \pm 1, \pm 2, \pm 3, \dots \end{cases} \quad \Longleftrightarrow \quad p(k T_s) = \delta[k]$$
2. **Frequency-Domain Derivation (Nyquist's First Criterion):** Sample $p(t)$ with an impulse train at period $T_s = 1/R_s$:
   $$p_\delta(t) = p(t)\sum_{k=-\infty}^{\infty}\delta(t - kT_s) = \sum_{k=-\infty}^{\infty} p(kT_s)\,\delta(t - kT_s) = \delta(t)$$
   Take the Fourier transform of both sides! The RHS transforms to $1$, while the LHS transforms into shifted spectral replicas (exactly as in §8.1.1):
   $$\frac{1}{T_s}\sum_{m=-\infty}^{\infty} P\!\left(f - \frac{m}{T_s}\right) = 1 \quad \Longleftrightarrow \quad \mathbf{\sum_{m=-\infty}^{\infty} P\!\left(f - m R_s\right) = T_s \qquad \forall f}$$

**Physical Meaning:** When you tile identical copies of the overall pulse spectrum $P(f)$ every $R_s = 1/T_s\text{ Hz}$ along the frequency axis, the overlapping skirts **must sum to a perfectly flat constant $T_s$**!
* **Minimum Bandwidth Theorem:** If $P(f) = 0$ for $|f| > B$, can shifted copies spaced by $R_s$ cover the whole axis without leaving gaps? Only if $2B \ge R_s \iff \mathbf{B \ge \dfrac{R_s}{2}}$! Thus **$B_{\text{Nyquist}} = R_s / 2$** (equivalently max symbol rate **$R_{s,\max} = 2B$ symbols/sec**) is the absolute fundamental lower bound on baseband bandwidth for zero-ISI transmission!

### 9.3.2 Ideal Nyquist channel ($\text{sinc}$ pulse) and its practical flaws (non-causality, $1/t$ tail sensitivity)

The unique pulse that hits the exact minimum Nyquist bandwidth $B = R_s/2 = \frac{1}{2T_s}$ is the rectangular brick-wall spectrum $P(f) = T_s\operatorname{rect}(f T_s)$, whose inverse Fourier transform is the **ideal $\operatorname{sinc}$ pulse**:

$$p(t) = \operatorname{sinc}\!\left(\frac{t}{T_s}\right) = \frac{\sin(\pi t / T_s)}{\pi t / T_s}$$

Check $p(kT_s)$: $p(0) = 1$ and $\sin(\pi k) = 0$ for every non-zero integer $k$—**exact zero ISI in $B = R_s/2$!**

**Why we NEVER use an ideal $\operatorname{sinc}$ pulse in practice (Two Fatal Flaws):**
1. **Physically Unrealizable:** A brick-wall filter requires an infinitely long, non-causal impulse response extending from $-\infty$ to $+\infty$.
2. **Catastrophic Sensitivity to Tiny Timing Jitter ($1/t$ Tail Decay!):** The tails of $\operatorname{sinc}(t/T_s)$ decay agonizingly slowly as $1/|t|$. If the receiver's sampling clock slips by even a tiny offset $\epsilon \ne 0$, the worst-case ISI sum $\sum_{k \ne 0} \big|\operatorname{sinc}(k + \epsilon/T_s)\big| \propto \sum_{k=1}^{\infty} \frac{1}{k} = \mathbf{\infty}$ **diverges**—completely slamming the eye diagram shut!

### 9.3.3 Raised-Cosine (RC) roll-off spectrum, roll-off factor $\alpha \in [0, 1]$, bandwidth $B = \frac{R_s}{2}(1 + \alpha)$, and Root-Raised-Cosine (RRC) split

How do we keep **exact zero ISI** while making the time-domain tails decay rapidly as **$1/t^3$** so the eye stays wide open despite timing jitter? **Give up a little excess bandwidth $\alpha \in [0, 1]$** and replace the brick-wall cliff at $f_0 = R_s/2$ with a smooth cosine skirt exhibiting odd (vestigial!) symmetry around $(f_0, T_s/2)$!

This yields the ubiquitous **Raised-Cosine (RC) Roll-Off Spectrum** with **roll-off (excess bandwidth) factor $\alpha \in [0, 1]$** (also denoted $\beta$ or $r$):

$$P_{\text{RC}}(f) = \begin{cases} T_s, & |f| \le \dfrac{1 - \alpha}{2T_s} \\[10pt] \dfrac{T_s}{2}\left[1 + \cos\!\left(\dfrac{\pi T_s}{\alpha}\left(|f| - \dfrac{1 - \alpha}{2T_s}\right)\right)\right], & \dfrac{1 - \alpha}{2T_s} < |f| \le \dfrac{1 + \alpha}{2T_s} \\[10pt] 0, & |f| > \dfrac{1 + \alpha}{2T_s} \end{cases}$$

**Key Properties of the Raised-Cosine Pulse (Memorize Cold for GATE!):**
1. **Exact Baseband Transmission Bandwidth ($B_{\text{RC}}$):**
   $$B_{\text{RC}} = \frac{R_s}{2}(1 + \alpha) = \frac{1 + \alpha}{2T_s}$$
   *(Passband RF bandwidth for QPSK/QAM using RC pulse shaping is double the baseband width: $B_{\text{RF}} = R_s(1 + \alpha)$!)*
   * $\alpha = 0$: Ideal brick-wall $\operatorname{sinc}$ pulse ($B = R_s/2$, $0\%$ excess BW).
   * $\alpha = 1$: Full-cosine roll-off ($B = R_s$, $100\%$ excess BW; extra zero crossings halfway between symbols make clock recovery effortless!).
   * Typical cellular/satellite values: $\alpha = 0.20\text{–}0.35$.
2. **Closed-Form Time-Domain Impulse Response:**
   $$p_{\text{RC}}(t) = \operatorname{sinc}\!\left(\frac{t}{T_s}\right)\cdot\frac{\cos\!\left(\pi\alpha t / T_s\right)}{1 - \left(2\alpha t / T_s\right)^2}$$
   Look at the two factors:
   * $\operatorname{sinc}(t/T_s)$ guarantees **exact zero ISI** at all $t = kT_s$ ($k \ne 0$).
   * The second factor decays as **$1/t^2$**, making the overall pulse decay as **$1/t^3$**—crushing sensitivity to timing jitter!
3. **Root-Raised-Cosine (RRC) Matched-Filter Split:** In an AWGN channel (assuming a flat channel $H_c(f) = 1$), how should we split the total Raised-Cosine response $P_{\text{RC}}(f) = G_T(f) G_R(f)$ between transmitter and receiver to simultaneously achieve **zero ISI** AND **maximum output SNR** (Matched Filter, Chapter 10)? Split it **equally by taking the square root**!
   $$|G_T(f)| = |G_R(f)| = \sqrt{P_{\text{RC}}(f)} \qquad (\text{Root-Raised-Cosine, RRC})$$
   *(Note: an individual RRC pulse alone does NOT have zero ISI—only the cascade $\text{RRC}_{\text{Tx}} * \text{RRC}_{\text{Rx}} = \text{RC}$ achieves exact zero ISI at the receiver sampler!)*

![Figure 9.4](./assets/Figure-9.4.png)
> *Figure 9.4: Raised-Cosine frequency spectra $P_{\text{RC}}(f)$ (top) and time-domain pulses $p_{\text{RC}}(t)$ (bottom) for $\alpha = 0, 0.5,$ and $1.0$, illustrating how increasing excess bandwidth dramatically damps the sidelobe tails from $1/t$ down to $1/t^3$.*

#### Worked Example 9.1: Raised-Cosine Bandwidth & $M$-ary Symbol Rate (GATE Classic)

**Problem:** A binary data stream at $R_b = 12\text{ Mbps}$ is transmitted over a baseband channel of bandwidth $B = 3\text{ MHz}$ using $M$-ary PAM with Raised-Cosine pulse shaping of roll-off factor $\alpha = 0.5$.
(a) Find the minimum required alphabet size $M$ (power of $2$) and actual symbol rate $R_s$.
(b) With that $M$, compute the exact occupied bandwidth and maximum allowable roll-off factor $\alpha_{\max}$ that still fits inside $3\text{ MHz}$.

**Solution:**
1. **Symbol rate & required $M$:**
   With $k = \log_2 M$ bits/symbol, $R_s = R_b / k$. Requiring $B_{\text{RC}} = \frac{R_s}{2}(1 + \alpha) \le 3\text{ MHz}$:
   $$\frac{12 \times 10^6 / k}{2}(1 + 0.5) \le 3 \times 10^6 \implies \frac{9}{k} \le 3 \implies k \ge 3 \implies \mathbf{M = 2^3 = 8\text{-PAM}}$$
   Actual symbol rate: $R_s = 12\text{ Mbps} / 3 = \mathbf{4\text{ Mbaud}}$.
2. **Occupied bandwidth & $\alpha_{\max}$:**
   * At $\alpha = 0.5$: $B_{\text{RC}} = \frac{4\text{ M}}{2}(1 + 0.5) = \mathbf{3.0\text{ MHz}}$ (exact fit!).
   * Hence $\alpha_{\max} = \mathbf{0.5}$ (if $M = 16$, $R_s = 3\text{ Mbaud}$, allowing $\alpha_{\max} = 1.0$).

---

## 9.4 Correlative-Level (Partial-Response) Coding and Equalization

### 9.4.1 Controlled ISI: Duobinary ($1 + D$) and Modified Duobinary ($1 - D^2$) signaling achieving $R_b/2$ bandwidth

Wait—is there a clever way to achieve the theoretical minimum Nyquist bandwidth **$B = R_b/2$** *without* using an impossible brick-wall $\operatorname{sinc}$ pulse? Adam Lender (1963) gave a brilliant answer: **instead of banning ISI completely, introduce a KNOWN, CONTROLLED amount of ISI between adjacent symbols, and simply subtract it out at the receiver!**

#### 1. Duobinary Signaling ($1 + D$ Correlative Coder)

Pass binary polar symbols $a_k \in \{+1, -1\}$ through a simple 1-tap digital filter $H_{\text{duo}}(z) = 1 + z^{-1}$ (often written $1 + D$, where $D$ is a 1-symbol delay) followed by an ideal Nyquist LPF of bandwidth $R_b/2$:

$$c_k = a_k + a_{k-1} \in \{-2, 0, +2\} \qquad (\text{3 levels instead of 2!})$$

Look at the overall frequency response $H(f) = T_b\big(1 + e^{-j2\pi f T_b}\big) = 2T_b\cos(\pi f T_b)\,e^{-j\pi f T_b}$ for $|f| \le \frac{1}{2T_b}$:
* Unlike the discontinuous rectangular brick wall, $|H(f)| = 2T_b\cos(\pi f T_b)$ drops **smoothly to zero right at the Nyquist edge $f = \pm \frac{1}{2T_b}$**!
* Its impulse response $h(t) = \operatorname{sinc}(t/T_b) + \operatorname{sinc}((t - T_b)/T_b)$ decays rapidly as **$1/t^2$**—physically realizable AND strictly confined inside **$B = R_b/2$**!
* **Price paid:** Because the output has **3 levels** ($\{-2, 0, +2\}$) instead of 2, duobinary suffers a modest **$2.1\text{ dB}$ SNR penalty** relative to ideal binary antipodal signaling.

#### 2. Modified Duobinary Signaling ($1 - D^2$ Correlative Coder)

Plain duobinary still peaks at $f = 0$ (nonzero DC!). Replacing $1 + D$ with **$1 - D^2$** ($c_k = a_k - a_{k-2} \in \{-2, 0, +2\}$) gives magnitude response:

$$|H_{\text{mod}}(f)| = 2T_b\big|\sin(2\pi f T_b)\big|, \qquad |f| \le \frac{1}{2T_b}$$

Now the spectrum hits **exact zero BOTH at $f = 0$ (zero DC!) AND at the Nyquist edge $f = \pm \frac{1}{2T_b}$**—ideal for transformer-coupled cables!

### 9.4.2 Error propagation problem and differential precoding solution

Suppose we decode plain duobinary directly via $\hat{a}_k = \hat{c}_k - \hat{a}_{k-1}$. Notice the danger: **if a single channel noise glitch causes one wrong decision $\hat{a}_{k-1}$, that error feeds straight into $\hat{a}_k$, then $\hat{a}_{k+1}$, causing an endless avalanche of Error Propagation!**

**Fix — Differential Precoding at the Transmitter:**
Before mapping bits to $\pm 1$, convert input bits $b_k \in \{0, 1\}$ into precoded bits $d_k \in \{0, 1\}$ via modulo-2 subtraction (XOR):

$$d_k = b_k \oplus d_{k-1} \qquad (\text{for Modified Duobinary: } d_k = b_k \oplus d_{k-2})$$

Then map $d_k \to a_k = 2d_k - 1 \in \{-1, +1\}$ and form $c_k = a_k + a_{k-1} \in \{-2, 0, +2\}$. Check the four combinations of $(d_k, d_{k-1})$:
* If $b_k = 0 \implies d_k = d_{k-1} \implies a_k = a_{k-1} \implies c_k = \mathbf{\pm 2}$ (i.e., $|c_k| = 2$)!
* If $b_k = 1 \implies d_k \ne d_{k-1} \implies a_k = -a_{k-1} \implies c_k = \mathbf{0}$!

**Memoryless Decision Rule (Zero Error Propagation!):**

$$\hat{b}_k = \begin{cases} 0, & |\hat{c}_k| > 1 \quad (\text{i.e., } c_k = \pm 2) \\ 1, & |\hat{c}_k| < 1 \quad (\text{i.e., } c_k = 0) \end{cases}$$

The receiver decides $\hat{b}_k$ purely from the **current** sample $|y_k|$ without ever referring to $\hat{b}_{k-1}$—completely eliminating error propagation!

#### Worked Example 9.2: Precoded Duobinary Sequence Trace

**Problem:** Encode the binary input sequence $b_k = [1, 0, 1, 1, 0, 1]$ using precoded duobinary signaling (assume initial precoder bit $d_0 = 0$) and verify memoryless recovery at the receiver.

**Solution:**

| Index $k$ | $0$ (init) | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Input bit $b_k$ | — | $1$ | $0$ | $1$ | $1$ | $0$ | $1$ |
| Precoded $d_k = b_k \oplus d_{k-1}$ | $0$ | $1$ | $1$ | $0$ | $1$ | $1$ | $0$ |
| Polar level $a_k = 2d_k - 1$ | $-1$ | $+1$ | $+1$ | $-1$ | $+1$ | $+1$ | $-1$ |
| Duobinary output $c_k = a_k + a_{k-1}$ | — | $0$ | $+2$ | $0$ | $0$ | $+2$ | $0$ |
| Decoded $\hat{b}_k$ ($0$ if $\|c_k\|=2$, $1$ if $c_k=0$) | — | **$1$** | **$0$** | **$1$** | **$1$** | **$0$** | **$1$** |

Every bit recovers identically with zero dependency on previous decisions!

### 9.4.3 Adaptive channel equalization: Zero-Forcing (ZF) equalizer, MMSE equalizer, LMS algorithm, and Decision-Feedback Equalizer (DFE)

Real channels (copper loops, time-varying wireless multipath) are unknown in advance and drift over time, so static RRC filters alone cannot cancel channel-induced ISI. Receivers therefore insert an **Adaptive Equalizer**—a discrete-time tapped-delay-line (FIR) filter $W(z) = \sum_{n=-N}^{N} w_n z^{-n}$ whose tap weights $\{w_n\}$ automatically learn to undo the channel $H_c(f)$!

```mermaid
flowchart LR
    RX["Distorted Samples y[k]"] --> FFF["Feedforward FIR Filter W(z)"]
    FFF --> SUM(("Σ (+ / -)"))
    SUM -->|"z[k]"| SLICER["Slicer / Detector"]
    SLICER -->|"â[k]"| OUT["Detected Symbols"]
    SLICER --> FBF["Feedback FIR Filter B(z) (Cancels Post-Cursor ISI)"]
    FBF --> SUM
    SUM -.->|"Error e[k] = â[k] - z[k]"| LMS["LMS Weight Update"]
    LMS -.-> FFF
    LMS -.-> FBF
```

![Figure 9.5](./assets/Figure-9.5.png)
> *Figure 9.5: Structure of a linear tapped-delay-line adaptive equalizer (Zero-Forcing / MMSE updated via LMS) contrasted with a nonlinear Decision-Feedback Equalizer (DFE) canceling post-cursor ISI without noise enhancement.*

Compare the three foundational equalization algorithms:

1. **Zero-Forcing (ZF) Linear Equalizer:** Forces the cascade channel + equalizer to be strictly flat, inverting the channel directly:
   $$W_{\text{ZF}}(f) = \frac{1}{H_c(f)}$$
   * **Strength:** Eliminates 100% of ISI completely (perfect in noiseless channels).
   * **Fatal Weakness (Noise Enhancement!):** If the channel has a deep spectral null ($|H_c(f_0)| \approx 0$, common in wireless multipath!), $|W_{\text{ZF}}(f_0)| = 1/|H_c(f_0)| \to \infty$ **amplifies receiver noise catastrophically** right at the null frequency!
2. **Minimum Mean-Square Error (MMSE) Linear Equalizer:** Minimizes the *combined* variance of residual ISI + enhanced noise, $J = E\big[|a_k - z_k|^2\big]$, yielding the Wiener solution:
   $$W_{\text{MMSE}}(f) = \frac{H_c^*(f)}{|H_c(f)|^2 + \dfrac{N_0}{P_s}} = \frac{H_c^*(f)}{|H_c(f)|^2 + \text{SNR}^{-1}}$$
   * At high SNR ($N_0/P_s \to 0$), MMSE converges to ZF!
   * At a deep spectral null ($H_c(f_0) \to 0$), the $N_0/P_s$ term in the denominator **regularizes the gain to zero**, preventing noise blow-up!
   * **LMS (Least Mean Squares) Adaptive Algorithm:** Updates tap weight vector $\mathbf{w}[k]$ iteratively using stochastic gradient descent (first using a known **training preamble** $d_k = a_k$, then switching to **decision-directed** mode $d_k = \hat{a}_k$):
     $$e[k] = d[k] - \mathbf{w}^H[k]\mathbf{y}[k], \qquad \mathbf{w}[k+1] = \mathbf{w}[k] + \mu\,e^*[k]\,\mathbf{y}[k]$$
     where step size $0 < \mu < \frac{2}{\lambda_{\max}}$ controls convergence speed vs. steady-state misadjustment.
3. **Decision-Feedback Equalizer (DFE):** A **nonlinear** equalizer combining a **Feedforward Filter (FFF)** (cancels pre-cursor ISI) and a **Feedback Filter (FBF)** driven by *already-decided clean symbols* $\hat{a}_{k-1}, \hat{a}_{k-2}, \dots$ to subtract post-cursor ISI directly! Because the feedback symbols are **noise-free**, DFE cancels deep-null post-cursor ISI with **ZERO noise enhancement**, vastly outperforming linear ZF/MMSE equalizers on severe multipath channels (at the minor risk of brief error propagation if a decision is wrong).

---

## Chapter 9 Summary & Key Formulas

| Concept | Key Formula | Core Engineering Takeaway |
| :--- | :--- | :--- |
| **Pulse-Train Master PSD** | $S_X(f) = \dfrac{|P(f)|^2}{T_b}\sum_k R_k e^{-j2\pi f k T_b}$ | Separates continuous PSD from discrete DC / clock lines. |
| **Key Line-Code Null BWs** | Polar NRZ / AMI: $R_b$; Manchester / RZ: $2R_b$ | AMI & Manchester have exact spectral nulls at DC ($S(0) = 0$). |
| **Nyquist First Criterion** | $p(kT_s) = \delta[k] \iff \sum_m P(f - m R_s) = T_s$ | Zero ISI requires minimum baseband bandwidth $B \ge R_s/2$. |
| **Raised-Cosine (RC) Pulse** | $B_{\text{RC}} = \dfrac{R_s}{2}(1 + \alpha)$, $\;p_{\text{RC}}(t) \propto \dfrac{1}{t^3}$ | Trades excess BW $\alpha \in [0, 1]$ for rapid tail decay; split as RRC–RRC for AWGN optimality. |
| **Duobinary ($1+D$ / $1-D^2$)** | $B = R_b/2$ (realizable!); precoding $d_k = b_k \oplus d_{k-1}$ | Controlled 3-level ISI hits Nyquist rate; precoding eliminates error propagation. |
| **ZF vs. MMSE vs. DFE** | $W_{\text{ZF}} = \dfrac{1}{H_c}$; $\;W_{\text{MMSE}} = \dfrac{H_c^*}{|H_c|^2 + \text{SNR}^{-1}}$ | MMSE prevents noise blow-up at nulls; DFE cancels post-cursor ISI noise-free. |

---

[[INDEX|← Syllabus]] | [[08-Sampling-Quantization-PCM-and-Delta-Modulation|← Previous]] | [[10-Geometric-Signal-Space-Matched-Filter-and-Optimal-Detection|Next →]] | [[CHEATSHEET|Cheat Sheet]]
