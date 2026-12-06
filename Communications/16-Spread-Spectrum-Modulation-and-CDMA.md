---
subject: "Communications"
topic: 16
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC|← Previous]] | [[17-Wireless-Fading-Channels-and-Multipath-Propagation|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 16. Spread-Spectrum Modulation (DSSS, FHSS) and CDMA

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Spread Spectrum and CDMA))
    Principles and Spreading Codes
      Anti-Jamming LPI Multipath and Multiple Access
      LFSR m-Sequences Balance Run and Two-Valued R(k)
      Gold Codes and Walsh-Hadamard Orthogonal Codes
    Direct-Sequence DSSS
      DSSS/BPSK Spreading and Despreading
      Processing Gain G_p and Jamming Margin
      Narrowband Jammer Rejection Mechanism
      PN Acquisition and Delay-Locked Loop DLL
    Frequency-Hopping FHSS
      Slow FH vs Fast FH Architectures
      Partial-Band Jamming and DSSS vs FHSS
    CDMA Multiple Access
      Multi-User Interference SINR and Soft Capacity
      Near-Far Problem Power Control and RAKE Receiver
```

---

## 16.1 Principles of Spread-Spectrum Communications

Throughout Chapters 2, 9, and 11 we fought fiercely to squeeze signals into the *narrowest* possible bandwidth! **Spread-Spectrum (SS)** turns that instinct upside down: we deliberately expand a narrowband data signal ($R_b$) into a **vastly wider transmission bandwidth** ($W_{ss} \gg R_b$) using a deterministic, noise-like **spreading code** known *only* to the transmitter and intended receiver!

### 16.1.1 Motivation: anti-jamming, low probability of intercept (LPI), multipath resolution, and multiple access

Why on earth would any engineer intentionally expand bandwidth by $100\times$ or $1000\times$? Five extraordinary payoffs:

1. **Anti-Jamming & Narrowband Interference Rejection:** An adversary blasting a powerful narrowband jamming tone onto your frequency gets smeared across the huge bandwidth $W_{ss}$ during despreading, reducing its in-band power by the **Processing Gain $G_p = W_{ss}/R_b$** ($20\text{–}40\text{ dB}$!).
2. **Low Probability of Intercept (LPI) / Covertness:** Spreading fixed transmit power $P_t$ across a huge bandwidth drops its Power Spectral Density $P_t / W_{ss}$ **below the ambient thermal noise floor $N_0$**! To an eavesdropper without the secret code, the transmission is literally invisible noise—yet GPS signals arrive **$20\text{ dB}$ below thermal noise** and still lock cleanly!
3. **Multipath Resolution & Ranging (GPS & RAKE):** Wide bandwidth $W_{ss}$ corresponds to ultra-short chip duration $T_c = 1/W_{ss}$, allowing the receiver to resolve individual delayed radio echoes (separating paths just nanoseconds apart) and measure propagation distance to sub-meter accuracy (the physical engine of **GPS**!).
4. **Code-Division Multiple Access (CDMA):** Dozens of users transmit **simultaneously in the exact same frequency band at the exact same time**, separated cleanly by distinct orthogonal or low-cross-correlation spreading codes!
5. **Unchanged AWGN Performance:** Crucially, **spreading buys ZERO improvement against wideband white thermal noise (AWGN)!** Because white noise is already flat across all frequencies, multiplying AWGN by a spreading code leaves it just as white and flat ($P_b = Q(\sqrt{2E_b/N_0})$ unchanged!). Spread spectrum fights **structured/narrowband interference, multipath, and multi-user interference**—NOT white noise!

### 16.1.2 Pseudo-Noise (PN) maximal-length ($m$-sequence) generation via LFSRs: balance, run, and two-valued autocorrelation properties

A spreading code must look completely random to outsiders, yet be 100% deterministic and reproducible by tiny hardware at the receiver! An $m$-stage **Linear Feedback Shift Register (LFSR)** wired according to a **primitive polynomial** over $\text{GF}(2)$ generates a **Maximal-Length Sequence ($m$-sequence)** of maximum possible period:

$$N = 2^m - 1 \qquad (\text{excludes the locked all-zero state!})$$

Mapping binary `0` $\to +1$ and `1` $\to -1$, every $m$-sequence satisfies **Golomb's Three Randomness Postulates**:
1. **Balance Property:** In one full period of length $N = 2^m - 1$, the number of `1`s ($2^{m-1}$) exceeds the number of `0`s ($2^{m-1} - 1$) by **exactly $1$** (nearly exact zero DC!).
2. **Run Property:** Among runs of consecutive identical bits (`0`s or `1`s), $1/2$ have length $1$, $1/4$ have length $2$, $1/8$ have length $3$, ..., matching a fair coin flip!
3. **Two-Valued Periodic Autocorrelation Property (The Crown Jewel!):** For chip duration $T_c$ and bipolar waveform $c(t) \in \{+1, -1\}$:
   $$R_c(k T_c) = \frac{1}{N}\sum_{i=0}^{N-1} c_i c_{i+k} = \begin{cases} +1, & k = 0, \pm N, \pm 2N, \dots \\[4pt] -\dfrac{1}{N}, & \text{all other integer } k \end{cases}$$
   Between integer chip shifts, $R_c(\tau)$ drops linearly as a sharp triangle of base width **$2T_c$** down to the tiny flat floor $-1/N$! (For $m = 10$, $N = 1023 \implies$ off-peak correlation is $-1/1023 \approx -60\text{ dB}$!)

![Figure 16.1](./assets/Figure-16.1.png)
> *Figure 16.1: Periodic autocorrelation function $R_c(\tau)$ of an $m$-sequence (period $N T_c$) exhibiting a razor-sharp triangular peak of base width $2T_c$ and constant tiny off-peak floor $-1/N$.*

### 16.1.3 Gold codes and Walsh-Hadamard orthogonal spreading codes

While a single $m$-sequence has superb *auto*-correlation, arbitrary pairs of $m$-sequences can exhibit unexpectedly large *cross*-correlation spikes—bad for multi-user CDMA! Two specialized code families solve multi-user separation:

1. **Gold Codes (Used in GPS C/A & 3G WCDMA):** Formed by XORing a carefully chosen **"preferred pair"** of $m$-sequences of length $N = 2^m - 1$ at all $N$ relative cyclic shifts, yielding **$N + 2 = 2^m + 1$ distinct codes** whose periodic cross-correlation is strictly bounded by just three tiny values $\{-1, -t(m), t(m) - 2\}/N$ (where $t(m) = 1 + 2^{\lfloor(m+2)/2\rfloor}$)! Works even when users are **asynchronous** (e.g., mobile uplinks or GPS satellites at different distances!).
2. **Walsh–Hadamard Orthogonal Codes (Used in IS-95 / cdma2000 & 3G Downlinks):** Generated recursively via Hadamard matrices $\mathbf{H}_1 = [+1]$ and $\mathbf{H}_{2n} = \begin{bmatrix}\mathbf{H}_n & \mathbf{H}_n \\ \mathbf{H}_n & -\mathbf{H}_n\end{bmatrix}$:
   $$\mathbf{H}_4 = \begin{bmatrix} +1 & +1 & +1 & +1 \\ +1 & -1 & +1 & -1 \\ +1 & +1 & -1 & -1 \\ +1 & -1 & -1 & +1 \end{bmatrix}$$
   Every pair of distinct rows has **EXACT ZERO cross-correlation** ($\mathbf{w}_i^T \mathbf{w}_j = 0$ for $i \ne j$!) when all users are **strictly bit-synchronized** (easy on a cellular base-station downlink, where one tower transmits all $64$ Walsh channels in lockstep!). Warning: Walsh codes lose orthogonality under arbitrary time shifts (multipath/asynchronous uplinks), so downlinks scramble them with a long PN sequence!

---

## 16.2 Direct-Sequence Spread Spectrum (DSSS)

### 16.2.1 DSSS/BPSK transmitter and despreading receiver: chip rate $R_c \gg R_b$ and spectral spreading

In **Direct-Sequence Spread Spectrum (DSSS/BPSK)**, we multiply the slow bipolar data waveform $b(t) \in \{+1, -1\}$ (bit duration $T_b$, bit rate $R_b$) directly by a fast bipolar PN **chip sequence** $c(t) \in \{+1, -1\}$ (chip duration $T_c \ll T_b$, chip rate $R_c = 1/T_c \gg R_b$), and BPSK-modulate the product onto carrier $f_c$:

$$s(t) = \sqrt{2P_s}\,b(t)\,c(t)\cos(2\pi f_c t)$$

Because $c(t)$ flips polarity $G_p = T_b / T_c$ times inside every single bit, the null-to-null passband bandwidth explodes from $2R_b$ out to **$W_{ss} \approx 2R_c$**!

```mermaid
flowchart LR
    B["Data b(t) (Rate R_b)"] --> M1(("×"))
    C1["PN Code c(t) (Rate R_c ≫ R_b)"] --> M1
    M1 --> MOD["BPSK Modulator"] --> CH["Channel + Jammer j(t) + AWGN"]
    CH --> DEM["Coherent BPSK Demod"] --> M2(("× Despreader"))
    C2["Synced Local PN c(t)"] --> M2
    M2 --> INT["Integrate over T_b (BW ~ R_b)"] --> DEC["Slicer → b̂_k"]
```

**Why Despreading Works Magic:** At the synchronized receiver, multiplying $r(t)$ by the *exact same* synchronized PN code $c(t)$ uses the identity **$c^2(t) = (\pm 1)^2 \equiv +1$**:

$$y(t) = \Big[\sqrt{2P_s}\,b(t)c(t) + j(t) + w(t)\Big]\cdot c(t) = \underbrace{\sqrt{2P_s}\,b(t)}_{\text{Collapsed back to narrow BW } R_b!} + \underbrace{j(t)\,c(t)}_{\text{SPREAD across huge BW } R_c!} + \underbrace{w(t)\,c(t)}_{\text{Still white AWGN}}$$

### 16.2.2 Processing Gain ($G_p = T_b/T_c = W_{ss}/R_b$) and Jamming Margin ($J/S$ tolerance)

Define the **Processing Gain ($G_p$)**—the exact ratio of spread bandwidth to original information rate (equivalently, chips per bit!):

$$G_p = \frac{W_{ss}}{R_b} = \frac{R_c}{R_b} = \frac{T_b}{T_c}, \qquad G_{p,\text{dB}} = 10\log_{10}(G_p)$$

Suppose an enemy jammer injects narrowband (or broadband in-band) jamming power $J$ alongside desired signal power $S = E_b R_b$ across the spread bandwidth $W_{ss}$. After despreading, the jammer's power is smeared uniformly across $W_{ss}$, giving effective equivalent noise PSD $J_0 = J / W_{ss}$! Therefore, the receiver's post-despreading **Signal-to-Jamming Ratio ($E_b / J_0$)** is boosted by **exact factor $G_p$**:

$$\frac{E_b}{J_0} = \frac{S / R_b}{J / W_{ss}} = \left(\frac{W_{ss}}{R_b}\right)\frac{S}{J} = \mathbf{G_p \cdot \frac{S}{J}}$$

Rearranging for the maximum tolerable Jammer-to-Signal Power Ratio $(J/S)_{\max}$—called the **Jamming Margin (JM)**—needed to still meet a target $(E_b / J_0)_{\min}$ (with implementation loss $L_{\text{sys}}$):

$$\text{JM}_{\text{dB}} = \left(\frac{J}{S}\right)_{\max,\text{dB}} = \mathbf{G_{p,\text{dB}} - \left(\frac{E_b}{J_0}\right)_{\min,\text{dB}} - L_{\text{sys, dB}}}$$

### 16.2.3 Narrowband interference rejection intuition (despreading collapses signal while spreading jammer)

Look at what happens visually in the frequency domain during despreading:
* **Before the despreader:** The desired DSSS signal is a wide, ultra-low pancake of width $W_{ss}$, while a strong single-tone jammer $j(t) = A_J\cos(2\pi f_c t)$ is a towering razor-sharp spike right in the middle!
* **After multiplying by $c(t)$:**
  - The desired signal multiplies by $c(t)$ a *second* time ($c^2(t) = 1$), **collapsing all its spread energy back into a tall, narrow $R_b$-wide peak** that passes 100% through the data integrator!
  - The narrowband jammer multiplies by $c(t)$ for the *first* time, **flattening the towering spike into a wide, low pancake of width $W_{ss}$**—so the narrow $R_b$ data filter **slices off $(G_p - 1)/G_p$ ($> 99\%$) of the jammer's power!**

![Figure 16.2](./assets/Figure-16.2.png)
> *Figure 16.2: Spectral view of DSSS anti-jamming—showing the wide, low-PSD desired signal and tall narrowband jammer before despreading (top), and the collapsed narrowband signal with flattened, filtered-out jammer after multiplying by $c(t)$ (bottom).*

### 16.2.4 PN code acquisition (sliding correlator) and tracking (Delay-Locked Loop, DLL)

All of DSSS's magic vanishes unless the receiver's local PN code $c(t - \hat{\tau})$ is aligned with the received code $c(t - \tau)$ to within a **tiny fraction of a single chip ($|\tau - \hat{\tau}| \ll T_c$)**! Code synchronization happens in two stages:

1. **Coarse Acquisition (Search Phase — Sliding Correlator):** Pulls timing error within $\pm T_c/2$. The receiver steps its local PN phase in half-chip increments ($T_c/2$), integrating correlation energy at each hypothesis cell until the correlator output crosses a detection threshold (locking onto the $2T_c$-wide autocorrelation triangle!).
2. **Fine Tracking (Maintain Phase — Delay-Locked Loop, DLL):** Exact chip-domain twin of the Early–Late Gate (§12.2.2)! Two correlators evaluate $R_c(\tau)$ at **Early** ($c(t - \hat{\tau} + T_c/2)$) and **Late** ($c(t - \hat{\tau} - T_c/2)$); subtracting their squared outputs produces an S-curve error voltage steering the chip clock VCO continuously right onto the exact apex $\hat{\tau} = \tau$!

---

## 16.3 Frequency-Hopping Spread Spectrum (FHSS)

Instead of multiplying data by fast chips, **Frequency-Hopping Spread Spectrum (FHSS)** leaves the narrowband modulation (typically non-coherent M-FSK!) intact, and uses a PN code to rapidly **jump (hop) the carrier frequency** pseudo-randomly across $K = 2^m$ distinct frequency channels spanning total bandwidth $W_{ss} = K \cdot B_{\text{ch}}$! (Bluetooth hops $1600\text{ times/sec}$ across $79$ channels in $2.4\text{ GHz}$!)

### 16.3.1 Slow Frequency Hopping (SFH) vs. Fast Frequency Hopping (FFH) architectures and hop-set bandwidth

Compare the hop rate $R_h = 1/T_h$ against the symbol rate $R_s = 1/T_s$:

1. **Slow Frequency Hopping (SFH, $R_h \le R_s$):** **Multiple symbols** are transmitted during each single frequency hop ($T_h \ge T_s$). Simpler synthesizer; used in Bluetooth and military tactical radio.
2. **Fast Frequency Hopping (FFH, $R_h > R_s$):** The carrier hops across **multiple distinct frequencies DURING a single symbol** ($T_h < T_s$, say $L$ hops/symbol)! Even if an enemy jammer destroys 1 or 2 of those hops, majority-vote / soft combining across the remaining clean hops still decodes the bit cleanly—providing built-in **frequency diversity**!

![Figure 16.3](./assets/Figure-16.3.png)
> *Figure 16.3: Time–frequency spectrogram illustrating Slow Frequency Hopping (multiple symbols per hop dwelling on one carrier) versus Fast Frequency Hopping (multiple frequency hops within each single symbol interval).*

### 16.3.2 Partial-band jamming vulnerability and comparison between DSSS and FHSS

A clever jammer facing FHSS doesn't waste power spreading thinly over all $W_{ss}$—instead, it concentrates all power $J$ into a fraction $\alpha \in (0, 1]$ of the hop channels (**Partial-Band Jamming**)! With probability $\alpha$ a hop lands in a jammed slot (at boosted noise density $J_0 / \alpha$), and with probability $1 - \alpha$ it lands in a completely clean slot! Optimizing $\alpha^*$ turns FHSS's exponential BER curve into a harsh **inverse-linear** curve $P_b \propto \frac{1}{E_b/J_0}$—which is precisely why practical FHSS links pair **FFH** or **FEC + interleaving** to defeat partial-band jammers!

| Feature | Direct-Sequence (DSSS) | Frequency-Hopping (FHSS) |
| :--- | :--- | :--- |
| **Spreading mechanism** | Fast bipolar chip multiplication ($R_c \gg R_b$) | Pseudo-random carrier hopping across $K$ channels |
| **Processing gain** | $G_p = T_b / T_c = W_{ss} / R_b$ | $G_p = W_{ss} / B_{\text{ch}} = K$ (number of hop slots) |
| **Modulation** | Usually coherent BPSK / QPSK | Usually non-coherent M-FSK (phase resets each hop!) |
| **Near-far vulnerability** | **Severe** (requires tight power control!) | **Low** (strong interferer hits only rare colliding hops) |
| **Multipath handling** | Resolves echoes via RAKE receiver | Naturally avoids selective fades across hops |
| **Sync requirement** | Tight chip sync ($< T_c/2$) | Looser hop-duration sync |
| **Real-world examples** | GPS, 3G WCDMA / cdma2000, IEEE 802.11b | Bluetooth, military SINCGARS / Link-16 |

---

## 16.4 Code-Division Multiple Access (CDMA)

### 16.4.1 Multi-user interference (MUI) model, SINR, and soft capacity limit of CDMA

In **Direct-Sequence CDMA (DS-CDMA)**, $K$ active users simultaneously transmit over the exact same spread bandwidth $W_{ss}$ using distinct PN spreading sequences $c_1(t), \dots, c_K(t)$. Assuming perfect power control so every user arrives at the base station with **identical received power $S$**:
* When User 1's receiver despreads with $c_1(t)$, User 1 collapses to power $S$ inside $R_b$, while the other **$(K - 1)$ interfering users** remain spread across $W_{ss}$ and act like wideband Gaussian **Multi-User Interference (MUI)** of total power $(K - 1)S$!
* Treating MUI as equivalent noise PSD $I_0 = \dfrac{(K - 1)S}{W_{ss}}$ alongside thermal AWGN $N_0$ yields the exact **CDMA Signal-to-Interference-plus-Noise Ratio (SINR = $E_b / (N_0 + I_0)$)**:

$$\frac{E_b}{N_0 + I_0} = \frac{S / R_b}{N_0 + \dfrac{(K - 1)S}{W_{ss}}} = \frac{1}{\dfrac{N_0}{E_b} + \dfrac{K - 1}{G_p}}$$

In an **interference-limited** CDMA cell ($I_0 \gg N_0$), solving for the maximum number of simultaneous active users $K_{\max}$ that can achieve target $(E_b / I_0)_{\min}$ gives the **CDMA Pole Capacity Formula**:

$$K_{\max} \approx 1 + \frac{G_p}{(E_b / I_0)_{\min}} \quad \xrightarrow{\text{with voice activity } \nu \text{, sectoring } G_s \text{, other-cell } f} \quad K_{\max} \approx 1 + \frac{G_p}{(E_b/I_0)_{\min}}\cdot\frac{G_s}{\nu\,(1 + f)}$$

**Soft Capacity Limit (Why CDMA Feels Different from FDMA/TDMA!):** In FDMA or TDMA, once all 30 frequency/time slots are occupied, Caller #31 gets a hard busy signal! In CDMA, there is **no hard slot limit**—adding Caller #31 simply nudges the MUI floor up by a fraction of a dB for everyone (graceful **soft capacity**)! Moreover, when a talker pauses during a phone call (human speech is silent $\sim 60\%$ of the time, $\nu \approx 0.4$), turning off their transmitter immediately lowers interference for *all* other callers—multiplying CDMA capacity by **$2.5\times$ automatically!**

#### Worked Example 16.1: DSSS Jamming Margin & CDMA User Capacity (GATE Classic)

**Problem:** A DS-CDMA cellular system operates over a spread bandwidth $W_{ss} = 1.25\text{ MHz}$ (IS-95) carrying voice users at $R_b = 9.6\text{ kbps}$, requiring $(E_b/I_0)_{\min} = 6\text{ dB}$ ($= 3.981$ linear).
(a) Calculate the Processing Gain $G_p$ (linear and dB) and single-user Jamming Margin (ignoring system loss).
(b) Find the basic single-cell interference-limited user capacity $K_{\max}$ (assuming perfect power control, omnidirectional antenna, $100\%$ voice activity).
(c) Recompute $K_{\max}$ with 3-sector antennas ($G_s = 2.55$), voice activity factor $\nu = 0.4$, and neighboring-cell interference factor $f = 0.6$.

**Solution:**
1. **Processing Gain & Jamming Margin:**
   $$G_p = \frac{W_{ss}}{R_b} = \frac{1.25 \times 10^6}{9600} = \mathbf{130.2} \implies G_{p,\text{dB}} = 10\log_{10}(130.2) = \mathbf{21.15\text{ dB}}$$
   $$\text{JM}_{\text{dB}} = G_{p,\text{dB}} - (E_b/I_0)_{\min,\text{dB}} = 21.15 - 6.0 = \mathbf{15.15\text{ dB}}$$
   (A jammer can be **$32.7\times$ stronger** than the desired signal and the link STILL works!)
2. **Basic single-cell user capacity:**
   $$K_{\max} = 1 + \left\lfloor \frac{130.2}{3.981} \right\rfloor = 1 + 32 = \mathbf{33\text{ simultaneous users}}$$
3. **Practical multi-cell sectored capacity:**
   $$K_{\max} = 1 + \left\lfloor \frac{130.2}{3.981}\cdot\frac{2.55}{0.4 \times (1 + 0.6)} \right\rfloor = 1 + \lfloor 32.7 \times 3.984 \rfloor = \mathbf{131\text{ simultaneous users!}}$$

### 16.4.2 The Near-Far Problem, closed-loop power control, and the RAKE receiver for multipath combining

#### 1. The Near–Far Problem & Closed-Loop Power Control

What happens in uplink CDMA if User A stands $50\text{ m}$ from the cell tower while User B stands $2\text{ km}$ away, and *both* transmit at full $1\text{ W}$? Because wireless path loss decays as $d^{-4}$, User A's signal slams into the tower $(2000/50)^4 = 2.56 \times 10^6$ (**$+64\text{ dB}$!**) stronger than User B's signal! Even with $21\text{ dB}$ of processing gain, User A's despread crosstalk completely **drowns out User B**! That catastrophic effect is the **Near–Far Problem**.

* **Mandatory Solution — Fast Closed-Loop Power Control:** The base station measures every mobile's received power **800 to 1,500 times per second** (every $0.67\text{–}1.25\text{ ms}$ in IS-95 / WCDMA!) and sends 1-bit `UP / DOWN` ($\pm 1\text{ dB}$) power commands so **every mobile arrives at the base station with the EXACT SAME power $S$** (within $\pm 1\text{ dB}$)!

#### 2. The RAKE Receiver (Turning Multipath from Enemy into Ally!)

In narrowband systems, multipath echoes arriving delayed by $\tau_1, \tau_2, \tau_3$ cause destructive fading and ISI. In wideband DSSS, whenever echoes are separated by more than one chip duration ($\Delta\tau > T_c$), the sharp $2T_c$-wide PN autocorrelation peak **completely isolates each echo!**

A **RAKE Receiver** (Price & Green, 1958—named after a garden rake gathering scattered leaves!) runs **$L$ parallel correlator "fingers"**, each synchronized to a different multipath delay ($\tau_1, \tau_2, \dots, \tau_L$), measures each path's complex channel gain $\hat{\alpha}_l$, and combines them coherently via **Maximal-Ratio Combining (MRC)** (Chapter 18):

$$z = \sum_{l=1}^{L} \hat{\alpha}_l^*\,y_l$$

Multipath fading is transformed into **explicit multipath diversity gain!**

![Figure 16.4](./assets/Figure-16.4.png)
> *Figure 16.4: Architecture of an $L$-finger CDMA RAKE receiver locking separate PN correlator fingers onto individually resolved multipath echoes ($\tau_1, \dots, \tau_L$) and coherently weighting them via MRC.*

---

## Chapter 16 Summary & Key Formulas

| Concept | Key Formula | Core Engineering Takeaway |
| :--- | :--- | :--- |
| **LFSR $m$-Sequences** | $N = 2^m - 1$; $R_c(0) = 1$, $R_c(k) = -1/N$ ($k \ne 0$) | Sharp $2T_c$ autocorrelation peak; Gold codes bound async cross-correlation; Walsh = orthogonal. |
| **DSSS Processing Gain** | $G_p = \dfrac{W_{ss}}{R_b} = \dfrac{R_c}{R_b} = \dfrac{T_b}{T_c}$ | Suppresses narrowband jammer by $G_p$; **no gain against white AWGN!** |
| **Jamming Margin** | $\text{JM}_{\text{dB}} = G_{p,\text{dB}} - (E_b/J_0)_{\min,\text{dB}} - L_{\text{sys, dB}}$ | Max tolerable $J/S$ ratio while maintaining target BER. |
| **FHSS (SFH vs. FFH)** | SFH: $R_h \le R_s$; FFH: $R_h > R_s$; $G_p = K$ channels | Resilient to near-far problem; FFH/FEC defeats partial-band jammers. |
| **CDMA SINR & Capacity** | $\dfrac{E_b}{N_0+I_0} = \dfrac{1}{(N_0/E_b) + (K-1)/G_p}$; $K_{\max} \approx 1 + \dfrac{G_p}{(E_b/I_0)_{\min}}$ | Soft capacity limit; requires fast closed-loop power control to cure Near–Far problem. |
| **RAKE Receiver** | $L$ fingers at delays $\tau_l$ ($\Delta\tau > T_c$) combined via MRC | Converts resolved multipath echoes into diversity gain. |

---

[[INDEX|← Syllabus]] | [[15-Error-Control-Coding-Block-Cyclic-Convolutional-Turbo-LDPC|← Previous]] | [[17-Wireless-Fading-Channels-and-Multipath-Propagation|Next →]] | [[CHEATSHEET|Cheat Sheet]]
