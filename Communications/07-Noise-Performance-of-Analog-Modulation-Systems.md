---
subject: "Communications"
topic: 7
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[06-Random-Processes-PSD-and-AWGN|← Previous]] | [[08-Sampling-Quantization-PCM-and-Delta-Modulation|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 7. Noise Performance of Analog Modulation Systems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Noise Performance of Analog Modulation))
    Receiver Model and FOM
      Baseband Reference Gamma = S_T / N_0 W
      Output SNR and Figure of Merit FOM
    Linear Modulation Noise
      Coherent DSB-SC FOM = 1
      Coherent SSB-SC FOM = 1
      Conventional AM FOM <= 1/3
      AM Envelope Detector Threshold Effect
    Angle Modulation Noise
      High-CNR FM Discriminator Phasor Model
      Parabolic Noise PSD and SNR_o = 1.5 beta^2 gamma
      WBFM Power-Bandwidth Trade-Off vs PM
      FM Threshold Clicks and Capture Effect
    Pre-Emphasis and De-Emphasis
      Boosting Treble Before FM Modulator
      Exact RC Improvement Factor Derivation
      Master Analog Modulation Comparison
```

---

## 7.1 Receiver Noise Model and Figure of Merit

Now we cash in all our probability and random-process machinery from Chapters 5 and 6 to answer the central engineering question of analog communications: **Given the exact same received signal power $S_T$, the same AWGN density $N_0/2$, and the same message bandwidth $W$, which modulation scheme (AM, DSB-SC, SSB-SC, PM, or FM) delivers the cleanest audio at the speaker?**

### 7.1.1 Baseband reference system: channel signal-to-noise ratio $\gamma = \text{SNR}_c = S_T / (N_0 W)$

To compare apples with apples across modulations that occupy wildly different RF bandwidths ($W$ for SSB, $2W$ for AM, $12W$ for commercial FM!), we benchmark every system against a universal **Baseband Reference System**:
* Transmit the unmodulated baseband message $m(t)$ (bandwidth $W$) directly through an AWGN channel ($S_W(f) = N_0/2$) at received average signal power $S_T$.
* Pass the received waveform through an ideal low-pass filter of bandwidth $W$.
* Output signal power $= S_T$; output noise power $= \int_{-W}^{W} \frac{N_0}{2}\,df = N_0 W$.

This defines the **Channel Signal-to-Noise Ratio** (also called the **Baseband Reference SNR**), denoted $\gamma$ (or $\text{SNR}_c$):

$$\gamma = \text{SNR}_c \equiv \frac{S_T}{N_0 W}$$

> [!tip] Watch Out for the Two Different "Input" SNRs!
> * **Channel SNR ($\gamma = \text{SNR}_c = S_T / (N_0 W)$):** Uses the *message* bandwidth $W$ in the denominator—**independent of modulation bandwidth $B_T$!** Always use $\gamma$ when comparing two different modulation schemes!
> * **Pre-Detection / IF Input SNR ($\text{SNR}_i = S_T / (N_0 B_T)$):** Uses the *transmission* bandwidth $B_T$ of the IF bandpass filter ($2W$ for AM/DSB, $W$ for SSB, $2(\Delta f + W)$ for FM). Notice $\text{SNR}_i = \frac{W}{B_T}\gamma$.

### 7.1.2 Definition of Output SNR ($\text{SNR}_o$) and Figure of Merit ($\text{FOM} = \text{SNR}_o / \text{SNR}_c$)

```mermaid
flowchart LR
    RX["r(t) = s(t) + w(t) (Power S_T, PSD N_0/2)"] --> BPF["Ideal IF BPF (BW = B_T)"]
    BPF -->|"s(t) + n(t) (SNR_i = S_T / N_0 B_T)"| DEM["Demodulator + Baseband LPF (BW = W)"]
    DEM --> OUT["y_o(t) = s_o(t) + n_o(t) (SNR_o = S_o / N_o)"]
```

At the demodulator output (after the final message LPF of bandwidth $W$), we measure the **Output Signal-to-Noise Ratio**:

$$\text{SNR}_o = \frac{S_o}{N_o} = \frac{\text{Average demodulated message power}}{\text{Average output noise power in } [-W, W]}$$

To quantify whether a modulation scheme *helps* or *hurts* relative to direct baseband transmission at equal received power $S_T$, we define the **Figure of Merit (FOM)** (Lathi/Haykin standard):

$$\text{FOM} \equiv \frac{\text{SNR}_o}{\gamma} = \frac{\text{SNR}_o}{\text{SNR}_c} = \frac{\text{SNR}_o}{S_T / (N_0 W)}$$

* **$\text{FOM} = 1$:** Matches ideal baseband noise immunity (zero power penalty).
* **$\text{FOM} < 1$:** Worse than baseband (e.g., Conventional AM wastes power in the carrier!).
* **$\text{FOM} \gg 1$:** **Beats baseband** by trading extra RF bandwidth for massive noise suppression (WBFM!).

> [!warning] Textbook Convention Alert (Haykin vs. Lathi!)
> * **Lathi & Ding** define $\text{FOM} = \text{SNR}_o / \gamma = \text{SNR}_o / (S_T/(N_0 W))$ (so DSB-SC $= 1$, SSB $= 1$, AM $\le 1/3$).
> * **Simon Haykin** defines $\text{FOM}_{\text{Haykin}} = \text{SNR}_o / \text{SNR}_i$ (using $B_T$ in the denominator), under which DSB-SC gets $\text{SNR}_o/\text{SNR}_i = 2$ (the "3 dB coherent gain" from discarding $n_Q(t)$!), whereas SSB gets $1$—making students mistakenly think DSB-SC beats SSB! In truth, **at equal received power $S_T$, DSB-SC and SSB-SC have the EXACT SAME $\text{SNR}_o = \gamma$!** Always check whether an exam asks for $\text{SNR}_o / \gamma$ or $\text{SNR}_o / \text{SNR}_i$.

---

## 7.2 Noise in Linear (Amplitude) Modulation Receivers

### 7.2.1 Coherent DSB-SC receiver in AWGN: exact proof that $\text{SNR}_o = \gamma$ ($\text{FOM} = 1$)

Let $s(t) = A_c m(t)\cos(2\pi f_c t)$ with average received power $S_T = \frac{1}{2}A_c^2 P_m$ (where $P_m = E[m^2(t)]$) and transmission bandwidth $B_T = 2W$.

1. **After the IF Bandpass Filter ($B_T = 2W$, centered at $f_c$):**
   The input to the coherent multiplier is $r(t) = s(t) + n(t)$, where by Rice's representation (§6.4):
   $$n(t) = n_I(t)\cos(2\pi f_c t) - n_Q(t)\sin(2\pi f_c t), \qquad S_{n_I}(f) = S_{n_Q}(f) = N_0 \quad \text{for } |f| \le W$$
   Note the IF input SNR is $\text{SNR}_i = \frac{S_T}{N_0(2W)} = \frac{\gamma}{2}$.
2. **Coherent Multiplication by $2\cos(2\pi f_c t)$ + Baseband LPF ($W$):**
   $$v(t) = 2\big[A_c m(t) + n_I(t)\big]\cos^2(2\pi f_c t) - 2n_Q(t)\sin(2\pi f_c t)\cos(2\pi f_c t)$$
   Low-pass filtering eliminates all $2f_c$ terms—**completely eliminating the quadrature noise $n_Q(t)$!**
   $$y_o(t) = \underbrace{A_c m(t)}_{s_o(t)} + \underbrace{n_I(t)}_{n_o(t)}$$
3. **Output Signal Power & Output Noise Power:**
   $$S_o = A_c^2 P_m = 2 S_T$$
   $$N_o = E\big[n_I^2(t)\big] = \int_{-W}^{W} S_{n_I}(f)\,df = \int_{-W}^{W} N_0\,df = 2 N_0 W$$
4. **Output SNR & FOM:**
   $$\text{SNR}_{o,\text{DSB-SC}} = \frac{S_o}{N_o} = \frac{2 S_T}{2 N_0 W} = \frac{S_T}{N_0 W} = \gamma \implies \text{FOM}_{\text{DSB-SC}} = \frac{\text{SNR}_o}{\gamma} = \mathbf{1}$$
   *(And relative to IF input SNR: $\text{SNR}_o / \text{SNR}_i = \gamma / (\gamma/2) = 2$ because coherent detection throws away the orthogonal quadrature noise $n_Q(t)$, cutting noise power in half!)*

### 7.2.2 Coherent SSB-SC receiver in AWGN: exact proof that $\text{SNR}_o = \gamma$ ($\text{FOM} = 1$) despite half bandwidth

Students often wonder: *"Wait—SSB only has half the bandwidth ($B_T = W$) of DSB-SC ($2W$), so shouldn't SSB have HALF the noise and DOUBLE the SNR?!"* Let us do the exact math and see why nature is completely fair!

Let $s_{\text{USB}}(t) = \frac{A_c}{2}\big[m(t)\cos(2\pi f_c t) - \hat{m}(t)\sin(2\pi f_c t)\big]$ with average received power:

$$S_T = \frac{A_c^2}{8}P_m + \frac{A_c^2}{8}P_{\hat{m}} = \frac{A_c^2}{4}P_m$$

1. **After the SSB IF Bandpass Filter ($B_T = W$, spanning $[f_c, f_c + W]$):**
   Because the passband sits asymmetrically on ONE side of $f_c$ (only $[f_c, f_c + W]$ and $[-f_c - W, -f_c]$), compute $S_{n_I}(f) = S_N(f - f_c) + S_N(f + f_c)$ carefully!
   * For $0 < f < W$: $S_N(f + f_c) = N_0/2$ (inside $[f_c, f_c+W]$), while $S_N(f - f_c) = 0$ (outside $[-f_c-W, -f_c]$)!
   * For $-W < f < 0$: $S_N(f - f_c) = N_0/2$, while $S_N(f + f_c) = 0$!
   Therefore, unlike DSB-SC (where both sides folded on top of each other to give height $N_0$), in SSB **only ONE side contributes at each $f$**, giving:
   $$S_{n_I}(f) = S_{n_Q}(f) = \frac{N_0}{2} \qquad \text{for } |f| \le W$$
2. **Coherent Multiplication by $2\cos(2\pi f_c t)$ + Baseband LPF ($W$):**
   Again the $\sin(2\pi f_c t)$ terms (both $\hat{m}(t)$ AND $n_Q(t)$!) vanish after the LPF:
   $$y_o(t) = \underbrace{\frac{A_c}{2}m(t)}_{s_o(t)} + \underbrace{n_I(t)}_{n_o(t)}$$
3. **Output Signal Power & Output Noise Power:**
   $$S_o = \frac{A_c^2}{4}P_m = S_T, \qquad N_o = \int_{-W}^{W} \frac{N_0}{2}\,df = N_0 W$$
4. **Output SNR & FOM:**
   $$\text{SNR}_{o,\text{SSB-SC}} = \frac{S_o}{N_o} = \frac{S_T}{N_0 W} = \gamma \implies \text{FOM}_{\text{SSB-SC}} = \mathbf{1}$$

**Physical Resolution of the Paradox:** Yes, SSB cuts the RF noise bandwidth in half ($N_o$ drops by $2\times$), *but* in DSB-SC the two identical sidebands add **coherently** in voltage ($2\times$ voltage $\implies 4\times$ signal power) whereas their independent upper/lower noise bands add **incoherently** in power ($2\times$ noise power)—so DSB-SC gains an exact factor of $4/2 = 2$ during coherent demodulation, tying SSB-SC **dead even** at $\text{SNR}_o = \gamma$! SSB-SC wins strictly on **bandwidth** ($W$ vs. $2W$), not SNR!

### 7.2.3 Conventional AM with coherent and envelope detection: derivation of $\text{FOM} = \frac{\mu^2 P_{m_n}}{1 + \mu^2 P_{m_n}} \le \frac{1}{3}$ (for single tone)

Write conventional AM using the normalized message $m_n(t) = m(t)/m_p$ ($|m_n(t)| \le 1$) and modulation index $\mu = k_a m_p \le 1$:

$$s_{\text{AM}}(t) = A_c\big[1 + \mu m_n(t)\big]\cos(2\pi f_c t)$$

Its total received power splits between carrier and sidebands:

$$S_T = \frac{A_c^2}{2}\big(1 + \mu^2 P_{m_n}\big), \qquad \text{where } P_{m_n} = E\big[m_n^2(t)\big]$$

#### Case A: Coherent Detection (Exact for ALL SNR!) & High-CNR Envelope Detection

Adding narrowband IF noise $n(t) = n_I(t)\cos\omega_c t - n_Q(t)\sin\omega_c t$ (with $S_{n_I}(f) = N_0$ for $|f| \le W$) gives:

$$r(t) = \Big[A_c\big(1 + \mu m_n(t)\big) + n_I(t)\Big]\cos(2\pi f_c t) - n_Q(t)\sin(2\pi f_c t)$$

* **Coherent detector** (multiply by $2\cos\omega_c t$, LPF, DC block) yields $y_o(t) = A_c\mu m_n(t) + n_I(t)$ at *any* SNR.
* **Envelope detector** extracts $R(t) = \sqrt{\big[A_c(1 + \mu m_n(t)) + n_I(t)\big]^2 + n_Q^2(t)}$. At **high Carrier-to-Noise Ratio** ($A_c \gg \sigma_n$), $n_Q^2$ is negligible compared to the carrier term, so:
  $$R(t) \approx A_c\big[1 + \mu m_n(t)\big] + n_I(t) \xrightarrow{\text{DC block}} y_o(t) \approx A_c\mu m_n(t) + n_I(t)$$
  **Key insight:** At high CNR, a cheap diode envelope detector achieves the **exact same output SNR** as an expensive coherent AM detector!

Now compute $\text{SNR}_o$ and $\text{FOM}$:
* Output signal power: $S_o = A_c^2 \mu^2 P_{m_n}$
* Output noise power: $N_o = \int_{-W}^{W} N_0\,df = 2N_0 W$
* Substituting $A_c^2 = \dfrac{2 S_T}{1 + \mu^2 P_{m_n}}$:

$$\text{SNR}_{o,\text{AM}} = \frac{A_c^2 \mu^2 P_{m_n}}{2 N_0 W} = \frac{\mu^2 P_{m_n}}{1 + \mu^2 P_{m_n}}\cdot \frac{S_T}{N_0 W} = \left(\frac{\mu^2 P_{m_n}}{1 + \mu^2 P_{m_n}}\right)\gamma$$

$$\text{FOM}_{\text{AM}} = \frac{\mu^2 P_{m_n}}{1 + \mu^2 P_{m_n}} = \eta \quad (\text{exactly equals AM power efficiency!})$$

For **single-tone sinusoidal modulation** ($m_n(t) = \cos(2\pi f_m t) \implies P_{m_n} = \frac{1}{2}$):

$$\text{FOM}_{\text{AM, tone}} = \frac{\mu^2}{2 + \mu^2} \le \frac{1}{3} \quad (\text{at } \mu = 1, \text{ a } \mathbf{-4.77\text{ dB}}\text{ minimum power penalty vs. DSB-SC/SSB!})$$

### 7.2.4 AM threshold effect in envelope detectors at low carrier-to-noise ratio

What happens to the **envelope detector** when the received carrier becomes *weaker* than the noise ($A_c \ll \sigma_n$, i.e., low $\text{CNR} \lesssim 10\text{ dB}$)? Look at the exact envelope $R(t) = \sqrt{(A_c[1+\mu m_n] + n_I)^2 + n_Q^2}$:
* Rewriting in polar noise coordinates $n(t) = r_n(t)\cos(\omega_c t + \psi(t))$ when $r_n(t) \gg A_c$:
  $$R(t) \approx r_n(t) + A_c\big[1 + \mu m_n(t)\big]\cos\psi(t)$$
* Because the random noise phase $\psi(t)$ swings wildly over $[0, 2\pi)$, the message $m_n(t)$ gets **multiplied by random $\cos\psi(t)$**—completely scrambling the message into noise!

This sudden nonlinear collapse of $\text{SNR}_o$ below $\text{SNR}_i \approx 10\text{ dB}$ is called the **AM Threshold Effect**. Notice that a **coherent detector** is strictly linear (noise + signal never cross-multiply!), so coherent detection **NEVER exhibits a threshold effect**!

![Figure 7.1](./assets/Figure-7.1.png)
> *Figure 7.1: Output SNR versus channel SNR $\gamma$ (in dB) comparing DSB-SC/SSB-SC (linear $\text{FOM}=1$), coherent AM ($-4.77\text{ dB}$ offset, no threshold), and envelope-detected AM showing abrupt threshold degradation below $\gamma \approx 10\text{ dB}$.*

---

## 7.3 Noise in Angle Modulation (PM and FM) Receivers

Now comes one of the most celebrated derivations in all of electrical engineering: proving **quantitatively** why wideband FM radio sounds crystal-clear compared to AM!

### 7.3.1 High-CNR phasor analysis of narrowband noise entering an ideal FM discriminator

Consider an FM signal $s(t) = A_c\cos\big(2\pi f_c t + \phi(t)\big)$ (where $\phi(t) = 2\pi k_f \int m(\tau)\,d\tau$ and received power is $S_T = A_c^2/2$) entering an ideal IF BPF of bandwidth $B_T = 2(\Delta f + W)$ alongside AWGN ($S_W(f) = N_0/2$).

Because the discriminator is nonlinear, we analyze the **high-CNR regime** ($A_c \gg \sigma_n$, above threshold) where signal and noise effects decouple cleanly:
1. To isolate output noise PSD, set the message to zero ($m(t) = 0$)—the unmodulated carrier $A_c\cos(2\pi f_c t)$ plus narrowband IF noise $n(t) = n_I(t)\cos(2\pi f_c t) - n_Q(t)\sin(2\pi f_c t)$ (with $S_{n_I}(f) = S_{n_Q}(f) = N_0$ for $|f| \le B_T/2$) gives:
   $$r(t) = \big[A_c + n_I(t)\big]\cos(2\pi f_c t) - n_Q(t)\sin(2\pi f_c t) = R(t)\cos\!\big(2\pi f_c t + \theta_n(t)\big)$$
2. The **hard limiter** strips away $R(t)$ completely (eliminating $n_I(t)$!), leaving only the **noise-induced phase jitter** $\theta_n(t)$:
   $$\theta_n(t) = \arctan\!\left(\frac{n_Q(t)}{A_c + n_I(t)}\right) \approx \frac{n_Q(t)}{A_c} \qquad (\text{since } A_c \gg |n_I|, |n_Q|)$$
3. Now feed the angle $\theta_i(t) = 2\pi f_c t + \phi(t) + \theta_n(t)$ into the **ideal FM discriminator** (gain $\frac{1}{2\pi}\frac{d}{dt}$, outputting instantaneous frequency deviation $f_i(t) - f_c$):
   $$v_d(t) = \underbrace{k_f m(t)}_{s_o(t)} + \underbrace{\frac{1}{2\pi}\frac{d\theta_n(t)}{dt}}_{n_d(t)} \approx k_f m(t) + \frac{1}{2\pi A_c}\frac{dn_Q(t)}{dt}$$

### 7.3.2 Parabolic output noise PSD $S_{n_o}(f) = \frac{N_0 f^2}{A_c^2}$ and exact derivation of $\text{SNR}_o = \frac{3}{2}\beta^2 \gamma$ (single tone)

Look at the discriminator noise term $n_d(t) = \dfrac{1}{2\pi A_c}\dfrac{dn_Q(t)}{dt}$! In the frequency domain, differentiation multiplies the transfer function by $j2\pi f$, so passing $n_Q(t)$ through the linear operator $\frac{1}{2\pi A_c}\frac{d}{dt}$ multiplies its PSD by $\left|\dfrac{j2\pi f}{2\pi A_c}\right|^2 = \dfrac{f^2}{A_c^2}$!

Since $S_{n_Q}(f) = N_0$ for $|f| \le B_T/2$ (and $B_T/2 > W$), passing $v_d(t)$ through the final baseband message LPF ($|f| \le W$) yields the iconic **parabolic FM output noise PSD**:

$$S_{n_o}(f) = \begin{cases} \dfrac{N_0 f^2}{A_c^2}, & |f| \le W \\ 0, & |f| > W \end{cases}$$

![Figure 7.2](./assets/Figure-7.2.png)
> *Figure 7.2: Comparison of flat baseband noise PSD in AM/DSB/PM versus the parabolic ($f^2$) output noise PSD of an FM discriminator $S_{n_o}(f) = N_0 f^2 / A_c^2$ over $[-W, +W]$, showing heavy noise concentration at high audio frequencies.*

Now integrate $S_{n_o}(f)$ across $[-W, +W]$ to obtain the **total output noise power $N_o$**:

$$N_o = \int_{-W}^{W} \frac{N_0 f^2}{A_c^2}\,df = \frac{2 N_0}{A_c^2}\left[\frac{f^3}{3}\right]_{0}^{W} = \frac{2 N_0 W^3}{3 A_c^2}$$

Compute the **output signal power**:

$$S_o = k_f^2 E\big[m^2(t)\big] = k_f^2 P_m$$

Dividing $S_o$ by $N_o$ and substituting $A_c^2 = 2 S_T$ gives the **exact general FM Output SNR**:

$$\text{SNR}_{o,\text{FM}} = \frac{S_o}{N_o} = \frac{k_f^2 P_m}{\dfrac{2 N_0 W^3}{3 A_c^2}} = \frac{3 A_c^2 k_f^2 P_m}{2 N_0 W^3} = 3\left(\frac{k_f^2 P_m}{W^2}\right)\frac{S_T}{N_0 W} = 3 D^2 P_{m_n}\,\gamma$$

where $D = \frac{k_f m_p}{W}$ is the deviation ratio and $P_{m_n} = E[m_n^2(t)]$.

#### Single-Tone Sinusoidal FM Special Case (Memorize Cold for GATE!)

For $m(t) = A_m\cos(2\pi f_m t)$ with $f_m = W$ (or maximum tone frequency $W$), $P_{m_n} = \frac{1}{2}$ and $D = \beta = \Delta f / W$:

$$\text{SNR}_{o,\text{FM (tone)}} = \frac{3}{2}\beta^2\,\gamma, \qquad \text{FOM}_{\text{FM (tone)}} = \frac{3}{2}\beta^2$$

*(Wait: what if the test tone $f_m$ is smaller than the receiver's baseband LPF cutoff $W$? Then $k_f^2 P_m = \frac{1}{2}(\Delta f)^2$, so $\text{SNR}_o = \frac{3}{2}\left(\frac{\Delta f}{W}\right)^2 \gamma = \frac{3}{2}D^2\gamma$! Always check whether the denominator is $W^2$ or $f_m^2$—it is ALWAYS the receiver audio LPF bandwidth $W$!)*

### 7.3.3 Power-bandwidth exchange in WBFM ($\text{SNR}_o \propto \beta^2$) vs. PM noise performance

Look at $\text{FOM}_{\text{FM}} = \frac{3}{2}\beta^2$:
* Commercial FM broadcast uses $\beta = D = 5$:
  $$\text{FOM}_{\text{FM}} = \frac{3}{2}(5)^2 = \mathbf{37.5} \quad (\mathbf{+15.74\text{ dB}}\text{ BETTER than ideal baseband!})$$
  Compared to $100\%$ conventional AM ($\text{FOM} = 1/3$), commercial FM achieves a staggering $37.5 / (1/3) = \mathbf{112.5\times}$ (**$+20.5\text{ dB}$**) SNR advantage at the exact same transmitted power!
* Because Carson's bandwidth grows linearly with $\beta$ ($B_T \approx 2W(\beta + 1) \propto \beta$), **doubling the FM transmission bandwidth ($\beta \to 2\beta$) quadruples the output SNR ($+6\text{ dB}$)**—a **quadratic** power–bandwidth exchange!
* Notice the crossover point: FM beats baseband ($\text{FOM} > 1$) only when $\frac{3}{2}\beta^2 > 1 \implies \beta > \sqrt{2/3} \approx \mathbf{0.816}$! Narrowband FM ($\beta \ll 1$) actually has *worse* SNR than DSB-SC!

#### Phase Modulation (PM) Noise Performance

What about a **PM receiver**? A phase demodulator extracts $\phi(t) + \theta_n(t) = k_p m(t) + \dfrac{n_Q(t)}{A_c}$ **without** differentiating! Therefore:
* Output noise PSD is **flat** (NOT parabolic!): $S_{n_o,\text{PM}}(f) = \dfrac{N_0}{A_c^2}$ for $|f| \le W$.
* Output noise power: $N_o = \int_{-W}^{W} \frac{N_0}{A_c^2}\,df = \dfrac{2 N_0 W}{A_c^2}$.
* Output signal power: $S_o = k_p^2 P_m = \beta_p^2 P_{m_n}$ (where $\beta_p = k_p m_p$ is peak phase deviation in radians).
* Substituting $A_c^2 = 2 S_T$:
  $$\text{SNR}_{o,\text{PM}} = \frac{\beta_p^2 P_{m_n}}{2 N_0 W / (2 S_T)} = \beta_p^2 P_{m_n}\,\gamma \implies \text{SNR}_{o,\text{PM (tone)}} = \frac{1}{2}\beta_p^2\,\gamma$$
  Compare FM ($\frac{3}{2}\beta^2 \gamma$) and PM ($\frac{1}{2}\beta_p^2 \gamma$) at equal peak phase deviation ($\beta = \beta_p$): **FM beats PM by a factor of $3$ ($+4.77\text{ dB}$)**! Why? Because the area of a parabola $f^2$ over $[0, W]$ is exactly **one-third** the area of a flat rectangle of height $W^2$ ($\int_0^W f^2 df = W^3/3$ vs. $W^3$)!

### 7.3.4 FM threshold effect (noise clicks), Carson-bandwidth threshold limit, and FM capture effect

Can we push $\beta \to \infty$ (infinite bandwidth) to get infinite FM $\text{SNR}_o$ from a tiny $1\text{ mW}$ transmitter? **NO! Nature enforces a hard cliff called the FM Threshold Effect!**

As you increase $\beta$, Carson's IF filter bandwidth $B_T = 2W(\beta + 1)$ widens, admitting *more* total noise power $\sigma_n^2 = N_0 B_T$ into the discriminator, which **lowers** the IF Carrier-to-Noise Ratio:

$$\text{CNR}_i = \frac{S_T}{N_0 B_T} = \frac{\gamma}{2(\beta + 1)}$$

When $\text{CNR}_i$ drops below roughly **$10\text{–}13\text{ dB}$** ($\text{CNR}_i \lesssim 10\text{–}20$ linear), the random noise phasor $r_n(t)$ occasionally exceeds $A_c$ and drags the resultant signal+noise phasor **all the way around the origin by $\pm 2\pi$ radians**! Differentiating a sudden $2\pi$ phase jump produces a sharp, violent **impulse ("click")** of area $\pm 1\text{ Hz}\cdot\text{s}$ in the audio output—heard as loud crackling/popping ("FM threshold noise")!

![Figure 7.3](./assets/Figure-7.3.png)
> *Figure 7.3: FM threshold behavior—phasor encirclement of the origin producing a $2\pi$ phase jump and sharp discriminator "click" impulse (top), and curves of $\text{SNR}_o$ vs. $\gamma$ showing the steep threshold knee shifting right as $\beta$ increases (bottom).*

**Critical Engineering Consequence:**
* Increasing $\beta$ raises the *plateau* $\text{SNR}_o = \frac{3}{2}\beta^2\gamma$ **above threshold**, *but* also pushes the **threshold $\gamma_{\text{th}} \approx 20(\beta + 1)$** to the right!
* **FM Threshold Extension:** Using a **PLL FM demodulator** (§3.4.3) or **FM with Feedback (FMFB)** tracks the instantaneous carrier frequency with a narrow dynamic loop filter rather than the full static $B_T$, lowering the threshold knee by **$3\text{–}6\text{ dB}$**!
* **FM Capture Effect (Recall §3.4.4):** Above threshold, if two co-channel FM signals arrive simultaneously, the discriminator locks onto the stronger carrier (by as little as $2\text{–}3\text{ dB}$) and suppresses the weaker station—making FM remarkably resilient to co-channel interference.

---

## 7.4 Pre-Emphasis, De-Emphasis, and Overall Analog Comparison

### 7.4.1 Physical motivation: exploiting the parabolic FM noise PSD with first-order RC networks

Look back at Figure 7.2—and notice a tragic mismatch in real audio FM broadcasting:
* **Where does FM noise live?** Its PSD $S_{n_o}(f) = N_0 f^2 / A_c^2$ is tiny at low frequencies and **huge at high audio frequencies** (near $15\text{ kHz}$)!
* **Where does human voice & music power live?** Speech and music energy is concentrated at **low frequencies** ($100\text{ Hz}\text{–}2\text{ kHz}$) and rolls off rapidly above $2\text{ kHz}$!

So high audio frequencies suffer *terrible* SNR while low frequencies barely have any noise at all! **Pre-Emphasis and De-Emphasis** fix this mismatch with two dirt-cheap complementary RC filters:

```mermaid
flowchart LR
    M["Audio m(t)"] --> PE["Pre-Emphasis Filter H_pe(f) (Boosts High Freqs)"]
    PE --> FMTX["FM Transmitter"] --> CH["AWGN Channel"] --> FMRX["FM Discriminator (Adds f² Noise)"]
    FMRX --> DE["De-Emphasis Filter H_de(f) = 1/H_pe(f) (Cuts High Freqs & Noise)"]
    DE --> OUT["Clean m(t) + Suppressed Noise"]
```

1. **At the Transmitter — Pre-Emphasis Filter $H_{\text{pe}}(f)$:** Artificially **boosts** high-frequency audio components above a corner frequency $f_0$ *before* FM modulation (since audio treble power is naturally weak, boosting it barely increases peak deviation $\Delta f$!).
2. **At the Receiver — De-Emphasis Filter $H_{\text{de}}(f) = 1/H_{\text{pe}}(f)$:** Placed *after* the FM discriminator, it **attenuates** high frequencies back down by the exact reciprocal factor—restoring the original flat audio tone balance ($H_{\text{pe}}(f)H_{\text{de}}(f) = 1$) while **crushing the huge parabolic $f^2$ discriminator noise at high frequencies!**

Standard commercial FM broadcast uses a simple first-order RC network with time constant $\tau = RC$:
* **North America / Japan:** $\tau = 75\text{ }\mu\text{s} \implies f_0 = \dfrac{1}{2\pi\tau} \approx \mathbf{2.12\text{ kHz}}$.
* **Europe / India / Australia:** $\tau = 50\text{ }\mu\text{s} \implies f_0 = \dfrac{1}{2\pi\tau} \approx \mathbf{3.18\text{ kHz}}$.

$$H_{\text{de}}(f) = \frac{1}{1 + j(f/f_0)}, \qquad H_{\text{pe}}(f) = 1 + j(f/f_0) \quad (\text{capped above } W)$$

![Figure 7.4](./assets/Figure-7.4.png)
> *Figure 7.4: Complementary magnitude responses of first-order Pre-Emphasis ($+20\text{ dB/dec}$ above $f_0 = 2.1\text{ kHz}$) and De-Emphasis ($-20\text{ dB/dec}$) RC filters, and the resulting dramatic suppression of parabolic FM output noise PSD across $[-W, +W]$.*

### 7.4.2 Exact derivation of Pre-Emphasis / De-Emphasis SNR improvement factor ($I_{\text{PE/DE}}$)

Because $H_{\text{pe}}(f)H_{\text{de}}(f) = 1$ across $[-W, +W]$, the output signal power $S_o$ is **unchanged**! The entire SNR gain comes from reducing the output noise power from $N_o$ (without de-emphasis) down to $N_{o,\text{de}}$ (with de-emphasis):

1. **Output noise power WITHOUT de-emphasis** (from §7.3.2):
   $$N_o = \int_{-W}^{W} \frac{N_0 f^2}{A_c^2}\,df = \frac{2 N_0 W^3}{3 A_c^2}$$
2. **Output noise power WITH de-emphasis** ($|H_{\text{de}}(f)|^2 = \dfrac{1}{1 + (f/f_0)^2}$):
   $$N_{o,\text{de}} = \int_{-W}^{W} \frac{N_0 f^2}{A_c^2}\cdot\frac{1}{1 + (f/f_0)^2}\,df = \frac{2 N_0 f_0^2}{A_c^2}\int_{0}^{W} \frac{(f/f_0)^2}{1 + (f/f_0)^2}\,df$$
   Substitute $u = f/f_0$ ($df = f_0\,du$) and rewrite $\dfrac{u^2}{1+u^2} = 1 - \dfrac{1}{1+u^2}$:
   $$N_{o,\text{de}} = \frac{2 N_0 f_0^3}{A_c^2}\int_{0}^{W/f_0}\left(1 - \frac{1}{1 + u^2}\right)du = \frac{2 N_0 f_0^3}{A_c^2}\left[\frac{W}{f_0} - \arctan\!\left(\frac{W}{f_0}\right)\right]$$
3. **Exact SNR Improvement Factor ($I_{\text{PE/DE}} = N_o / N_{o,\text{de}}$):**

$$I_{\text{PE/DE}} = \frac{N_o}{N_{o,\text{de}}} = \frac{1}{3}\cdot\frac{(W/f_0)^3}{\dfrac{W}{f_0} - \arctan\!\left(\dfrac{W}{f_0}\right)}$$

*(For $W \gg f_0$, $\arctan(W/f_0) \approx \pi/2$, giving the quick estimate $I_{\text{PE/DE}} \approx \frac{1}{3}(W/f_0)^2$.)*

> [!note] Why Don't We Use Pre-Emphasis / De-Emphasis in AM?
> In AM, the output noise PSD is **already flat** (not concentrated at high frequencies), and boosting high audio frequencies before AM modulation would directly increase sideband power and cause overmodulation—yielding little net gain. It works magic in FM *specifically* because of the $f^2$ parabolic noise spectrum!

#### Worked Example 7.1: Commercial FM SNR & Pre-Emphasis / De-Emphasis Gain

**Problem:** A commercial FM broadcast link operates with $\Delta f = 75\text{ kHz}$, audio bandwidth $W = 15\text{ kHz}$, received power $S_T = 10^{-10}\text{ W}$, and AWGN two-sided PSD $N_0/2 = 10^{-17}\text{ W/Hz}$.
(a) Compute the channel SNR $\gamma$ (in dB), the IF pre-detection $\text{CNR}_i$ (using Carson's bandwidth) to verify operation above threshold, and the single-tone FM output $\text{SNR}_o$ without pre-emphasis.
(b) Now add a standard $\tau = 75\text{ }\mu\text{s}$ ($f_0 = 2.122\text{ kHz}$) pre-emphasis/de-emphasis pair. Compute the exact improvement factor $I_{\text{PE/DE}}$ in dB and the new output $\text{SNR}_o$.

**Solution:**
1. **Channel SNR $\gamma$ and IF $\text{CNR}_i$:**
   * $N_0 = 2 \times 10^{-17}\text{ W/Hz}$, so $N_0 W = (2 \times 10^{-17})(15 \times 10^3) = 3 \times 10^{-13}\text{ W}$.
   * $\gamma = \dfrac{S_T}{N_0 W} = \dfrac{10^{-10}}{3 \times 10^{-13}} = 333.3 \implies \gamma_{\text{dB}} = 10\log_{10}(333.3) = \mathbf{25.23\text{ dB}}$.
   * Deviation ratio $D = \beta = 75/15 = 5$, Carson's bandwidth $B_T = 2(75 + 15) = 180\text{ kHz}$.
   * $\text{CNR}_i = \dfrac{S_T}{N_0 B_T} = \dfrac{10^{-10}}{(2 \times 10^{-17})(180 \times 10^3)} = 27.78 \implies \mathbf{14.44\text{ dB}}$ (safely above the $\sim 12\text{ dB}$ FM threshold!).
   * Single-tone FM output SNR (without PE/DE):
     $$\text{SNR}_o = \frac{3}{2}\beta^2\gamma = \frac{3}{2}(25)(333.3) = 12{,}500 \implies \mathbf{40.97\text{ dB}}$$
     *(Check: $25.23\text{ dB} + 15.74\text{ dB} = 40.97\text{ dB}$ $\checkmark$.)*
2. **Pre-Emphasis / De-Emphasis Gain ($W / f_0 = 15 / 2.122 = 7.069$):**
   * $\arctan(7.069) = 1.430\text{ rad}$.
   * Exact improvement factor:
     $$I_{\text{PE/DE}} = \frac{1}{3}\cdot\frac{(7.069)^3}{7.069 - 1.430} = \frac{353.2}{3 \times 5.639} = \mathbf{20.88} \implies 10\log_{10}(20.88) = \mathbf{+13.20\text{ dB!}}$$
   * **Final Output SNR:** $40.97 + 13.20 = \mathbf{54.17\text{ dB}}$ (hi-fi broadcast quality—using just two tiny passive RC components!).

### 7.4.3 Master performance comparison table of Baseband, DSB-SC, SSB-SC, AM, PM, and FM

![Figure 7.5](./assets/Figure-7.5.png)
> *Figure 7.5: Unified performance landscape comparing $\text{SNR}_o$ versus channel SNR $\gamma$ (dB) across Baseband, DSB-SC/SSB-SC, $100\%$ AM, WBFM ($\beta = 2, 5$), and WBFM with $75\text{ }\mu\text{s}$ pre-emphasis/de-emphasis.*

| Modulation Scheme | Transmission BW ($B_T$) | General $\text{SNR}_o$ | Single-Tone $\text{FOM} = \text{SNR}_o / \gamma$ | Threshold Effect? | Key Trade-Off |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Baseband** | $W$ | $\gamma$ | $1$ ($0\text{ dB}$) | No | Reference benchmark; cannot radiate wirelessly |
| **DSB-SC (Coherent)** | $2W$ | $\gamma$ | $1$ ($0\text{ dB}$) | No | $100\%$ power efficient, needs coherent LO |
| **SSB-SC (Coherent)** | $W$ | $\gamma$ | $1$ ($0\text{ dB}$) | No | **Best linear BW efficiency**; ties DSB-SC in SNR |
| **Conventional AM** | $2W$ | $\dfrac{\mu^2 P_{m_n}}{1+\mu^2 P_{m_n}}\gamma$ | $\dfrac{\mu^2}{2+\mu^2} \le \dfrac{1}{3}$ ($\le -4.77\text{ dB}$) | Yes (envelope); No (coherent) | Simplest receiver, worst power & noise efficiency |
| **PM (High CNR)** | $\approx 2(\Delta f_{\text{PM}} + W)$ | $\beta_p^2 P_{m_n}\gamma$ | $\dfrac{1}{2}\beta_p^2$ | Yes (at low CNR) | Flat output noise; $4.77\text{ dB}$ worse than FM at equal $\beta$ |
| **FM (High CNR)** | $\approx 2W(D + 1)$ | $3 D^2 P_{m_n}\gamma$ | $\dfrac{3}{2}\beta^2$ ($+15.7\text{ dB}$ at $\beta=5$) | Yes ($\text{CNR}_i \lesssim 12\text{ dB}$) | Quadratic BW-for-SNR trade-off + capture effect |
| **FM + PE/DE** | $\approx 2W(D + 1)$ | $3 D^2 P_{m_n} I_{\text{PE/DE}}\,\gamma$ | $\dfrac{3}{2}\beta^2 I_{\text{PE/DE}}$ ($+29\text{ dB}$ at $\beta=5$) | Yes | Exploits parabolic $f^2$ noise for massive audio SNR boost |

---

## Chapter 7 Summary & Key Formulas

| Concept | Key Formula | Exam Quick Check |
| :--- | :--- | :--- |
| **Channel SNR & FOM** | $\gamma = \dfrac{S_T}{N_0 W}$, $\;\text{FOM} = \dfrac{\text{SNR}_o}{\gamma}$ | Always use message BW $W$ in $\gamma$ for fair cross-system comparison. |
| **DSB-SC & SSB-SC** | $\text{SNR}_o = \gamma \implies \text{FOM} = 1$ | Equal noise performance at equal $S_T$; SSB uses half the bandwidth ($W$ vs. $2W$). |
| **Conventional AM** | $\text{FOM} = \dfrac{\mu^2 P_{m_n}}{1+\mu^2 P_{m_n}} \xrightarrow{\text{tone}} \dfrac{\mu^2}{2+\mu^2} \le \dfrac{1}{3}$ | Envelope detector matches coherent AM above $\text{CNR}_i \approx 10\text{ dB}$, collapses below. |
| **FM Output Noise PSD** | $S_{n_o}(f) = \dfrac{N_0 f^2}{A_c^2}$ for $|f| \le W \implies N_o = \dfrac{2N_0 W^3}{3A_c^2}$ | Differentiation turns flat $n_Q(t)$ into parabolic $f^2$ noise. |
| **FM vs. PM Output SNR** | $\text{SNR}_{o,\text{FM}} = \frac{3}{2}\beta^2\gamma$; $\;\text{SNR}_{o,\text{PM}} = \frac{1}{2}\beta_p^2\gamma$ | FM beats PM by $3\times$ ($4.77\text{ dB}$); beats baseband iff $\beta > \sqrt{2/3} = 0.816$. |
| **Pre-Emphasis / De-Emphasis** | $I_{\text{PE/DE}} = \dfrac{(W/f_0)^3}{3\big[(W/f_0) - \arctan(W/f_0)\big]}$ | Adds $+13.2\text{ dB}$ in broadcast FM ($\tau = 75\text{ }\mu\text{s}$, $W = 15\text{ kHz}$). |

---

[[INDEX|← Syllabus]] | [[06-Random-Processes-PSD-and-AWGN|← Previous]] | [[08-Sampling-Quantization-PCM-and-Delta-Modulation|Next →]] | [[CHEATSHEET|Cheat Sheet]]
