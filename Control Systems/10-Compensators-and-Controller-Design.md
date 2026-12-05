---
subject: "Control Systems"
topic: 10
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[09-Polar-Plots-and-Nyquist-Stability-Criterion|← Previous]] | [[11-State-Space-Modeling-and-Canonical-Realizations|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 10: Compensators and Controller Design

> **Big-Picture Intuition:** Chapters 4 through 9 taught us how to *analyze* an existing plant—measuring its overshoot, steady-state error, root locus, and stability margins. In real engineering, however, simply turning up a single amplifier gain $K$ almost never satisfies all specifications at once: cranking $K$ up improves steady-state accuracy but pushes closed-loop poles toward the Right-Half Plane and erodes Phase Margin. **Compensation** inserts purposeful dynamic shaping networks (Lead, Lag, Lag-Lead, or industrial P/PI/PD/PID controllers) into the loop to bend the root locus or sculpt the Bode plot—achieving fast, well-damped transients *and* tight steady-state accuracy simultaneously.

```mermaid
mindmap
  root((Compensators and Controller Design))
    Compensation Fundamentals
      Limits of Gain Adjustment
      Cascade Feedback Feedforward
      Speed Accuracy Noise Tradeoff
    Phase Lead Compensator
      RC and OpAmp Circuits
      Zero Closer to Origin
      Max Phase Lead Derivation
      Root Locus and Bode Design
    Phase Lag Compensator
      RC and OpAmp Circuits
      Pole Closer to Origin
      High Frequency Attenuation
      Steady State Error Reduction
    Lag Lead Compensator
      Combined Transfer Function
      Dual Improvement
      Lead Lag LagLead Comparison
    Industrial PID Controllers
      P PI PD PID Laws
      Practical Filtered Derivative
      Windup and Derivative Kick
      Ziegler Nichols Tuning
```

---

## 10.1 Fundamentals of Compensation

**Intuition:** Think of a proportional gain knob $K$ as sliding beads strictly along a fixed wire (the plant's uncompensated root locus). If the desired closed-loop pole location $s_d$ does not lie on that wire, *no setting of $K$ can ever reach it*. A compensator physically adds new poles and zeros to the loop, reshaping the wire itself so it passes straight through $s_d$—or, in the frequency domain, reshaping the open-loop Bode magnitude and phase around the crossover region so both low-frequency gain and crossover phase margin meet specification.

### 10.1.1 Why simple gain adjustment cannot simultaneously meet transient, steady-state, and stability specs

Consider a typical Type 1 third-order plant $G(s) = \frac{K}{s(s+p_1)(s+p_2)}$ under unity negative feedback:
1. **Steady-state accuracy** demands a large velocity error constant $K_v = \frac{K}{p_1 p_2} \implies$ **large $K$**.
2. **Relative stability and low overshoot** demand small-to-moderate damping angle (or high Phase Margin) $\implies$ **small $K$**, because increasing $K$ drives the complex conjugate root-locus branches toward the $j\omega$-axis and eventually into the RHP for $K > K_{\text{cr}}$.
3. **Speed of response** (small $t_s = 4/(\zeta\omega_n)$) requires pushing closed-loop poles deeper into the LHP, yet the root locus asymptote centroid $\sigma_a = -\frac{p_1 + p_2}{3}$ is fixed by the plant and cannot be moved by gain $K$ alone.

Because a single scalar parameter $K$ provides only **one degree of freedom**, it cannot independently control low-frequency gain (steady-state error), mid-frequency phase (damping/stability margin), and crossover frequency (speed/bandwidth). Dynamic **compensation** introduces additional degrees of freedom via poles and zeros placed at strategic frequencies.

### 10.1.2 Compensation configurations: cascade (series), feedback (parallel), and feedforward compensation

Control designers insert a compensator $G_c(s)$ in one of three fundamental topologies:

1. **Cascade (Series) Compensation:** $G_c(s)$ is placed directly in series with the plant $G(s)$ inside the forward path, processing the error signal $E(s)$ before actuation:
   $$
   T(s) = \frac{G_c(s)G(s)}{1 + G_c(s)G(s)H(s)}
   $$
   *Strength:* Simplest to design via classical Bode/root-locus methods; operates at low signal power levels ahead of the power actuator.
2. **Feedback (Parallel / Minor-Loop) Compensation:** $G_c(s)$ is placed in an inner feedback path around part or all of the plant (e.g., tachometer velocity feedback $H_c(s) = K_t s$ around a motor):
   $$
   T(s) = \frac{G(s)}{1 + G(s)\big[H(s) + G_c(s)\big]}
   $$
   *Strength:* Naturally adds damping without introducing a closed-loop finite zero (avoiding derivative kick and excessive overshoot); improves robustness against inner-plant parameter variations and nonlinearities.
3. **Feedforward Compensation:** $G_{ff}(s)$ acts directly on the reference input $R(s)$ (or a measured disturbance $D(s)$) outside the feedback loop:
   $$
   T(s) = \frac{\big[G_c(s) + G_{ff}(s)\big]G(s)}{1 + G_c(s)G(s)H(s)}
   $$
   *Strength:* Alters closed-loop **zeros** (accelerating command tracking or canceling measurable disturbances before error even develops) **without touching the characteristic equation $1 + G_c G H = 0$**, hence posing zero threat to closed-loop stability.

![Figure 10.1](./assets/Figure-10.1.png)
*Figure 10.1: Fundamental compensation topologies comparing (a) cascade (series) compensation in the forward path, (b) parallel (minor-loop) feedback compensation, and (c) feedforward reference/disturbance compensation.*

### 10.1.3 Trade-off between speed/bandwidth, steady-state error, and high-frequency noise amplification

From the loop-shaping identity $S(j\omega) + T(j\omega) = 1$ (Chapter 1) and the Bode sensitivity integral, every practical controller balances three competing frequency bands:

| Frequency Band | Design Goal | Required Loop Gain $|L(j\omega)| = |G_c G H|$ | Consequence of Over-Pushing |
| :--- | :--- | :--- | :--- |
| **Low frequency** ($\omega \ll \omega_{gc}$) | Small tracking error $e_{ss}$, strong load-disturbance rejection | Very large ($|L| \gg 1$, steep negative slope, integrators) | Adds phase lag that must recover before $\omega_{gc}$ to preserve stability. |
| **Crossover region** ($\omega \approx \omega_{gc}$) | Crisp damping, high Phase Margin ($\text{PM} \approx 45^\circ\text{–}65^\circ$) | Gentle slope near $-20\text{ dB/dec}$ spanning $\sim 1$ decade around $\omega_{gc}$ | Too high a $\omega_{gc}$ demands excessive actuator power and excites unmodeled structural resonances. |
| **High frequency** ($\omega \gg \omega_{gc}$) | Sensor noise rejection ($|T| \approx |L| \ll 1$) and robustness to unmodeled dynamics | Rapid roll-off ($|L| \ll 1$, slope $\le -40\text{ dB/dec}$) | High-frequency gain boost (as in ideal PD or aggressive lead) amplifies sensor noise and saturates actuators. |

```mermaid
flowchart TD
    A["Inspect uncompensated system performance"] --> B{"Transient speed and PM acceptable?"}
    B -- Yes --> C{"Steady-state error acceptable?"}
    C -- Yes --> D["No dynamic compensator needed; adjust gain K"]
    C -- No --> E["Use Phase-Lag or PI Compensator"]
    B -- No --> F{"Steady-state error also unacceptable?"}
    F -- No --> G["Use Phase-Lead or PD Compensator"]
    F -- Yes --> H["Use Phase Lag-Lead or PID Compensator"]
```

---

## 10.2 Phase-Lead Compensator

**Intuition:** A **phase-lead compensator** is a physical, band-limited approximation to a differentiator (PD controller). Over a targeted mid-frequency band around the gain crossover frequency $\omega_{gc}$, its output sinusoid **leads** its input sinusoid in phase—injecting positive phase angle that pushes the Nyquist plot away from $-1 + j0$ (increasing Phase Margin) and bends the root locus sharply to the **left** (faster settling and higher damping)—while flattening out at very high frequencies so noise amplification remains bounded.

### 10.2.1 Passive RC network and active op-amp realization

**1. Passive RC Lead Network:**
Place a resistor $R_1$ in parallel with a capacitor $C$ in the series input branch, feeding a shunt resistor $R_2$ to ground. Taking the impedance ratio (assuming zero source impedance and infinite load impedance):

$$
Z_1(s) = R_1 \parallel \frac{1}{sC} = \frac{R_1}{1 + sR_1 C}, \qquad Z_2(s) = R_2
$$

$$
\frac{V_o(s)}{V_i(s)} = \frac{Z_2(s)}{Z_1(s) + Z_2(s)} = \frac{R_2}{\dfrac{R_1}{1 + sR_1 C} + R_2} = \frac{R_2(1 + sR_1 C)}{R_1 + R_2 + sR_1 R_2 C}
$$

Factoring out $(R_1 + R_2)$ from the denominator:

$$
G_c(s) = \left(\frac{R_2}{R_1 + R_2}\right) \frac{1 + s R_1 C}{1 + s\left(\frac{R_2}{R_1 + R_2}\right) R_1 C} = \alpha\,\frac{1 + s\tau}{1 + s\alpha\tau}
$$

where the **time constant** and **attenuation factor** are:

$$
\tau = R_1 C, \qquad \alpha = \frac{R_2}{R_1 + R_2} \qquad (0 < \alpha < 1)
$$

Because the passive network attenuates DC signals by $\alpha < 1$, a practical cascade design typically pairs it with an isolated amplifier of gain $K_c = 1/\alpha$ (so the DC gain returns to unity while high-frequency gain rises to $1/\alpha$).

**2. Active Op-Amp Realization:**
Using an inverting operational amplifier with input impedance $Z_1(s) = R_1 \parallel \frac{1}{sC_1}$ and feedback impedance $Z_2(s) = R_2 \parallel \frac{1}{sC_2}$ (followed by a unity-gain inverter if non-inverting polarity is required):

$$
G_c(s) = \frac{Z_2(s)}{Z_1(s)} = \left(\frac{R_2}{R_1}\right)\frac{1 + sR_1 C_1}{1 + sR_2 C_2} = K_c\,\frac{1 + s\tau}{1 + s\alpha\tau}, \qquad \tau = R_1 C_1, \quad \alpha = \frac{R_2 C_2}{R_1 C_1} < 1
$$

The active op-amp realization eliminates inter-stage loading and freely supplies DC gain $K_c = R_2/R_1$ without an extra buffer amplifier.

### 10.2.2 Transfer function $G_c(s) = \alpha \frac{1 + s\tau}{1 + s\alpha\tau}$ ($0 < \alpha < 1$) and pole-zero geometry

Rewriting the lead compensator in pole-zero form (often with compensating gain $K_c = 1/\alpha$ absorbed, giving $G_{c,\text{amp}}(s) = \frac{1 + s\tau}{1 + s\alpha\tau} = \frac{1}{\alpha}\frac{s + 1/\tau}{s + 1/(\alpha\tau)}$):

$$
G_c(s) = \alpha\,\frac{1 + s\tau}{1 + s\alpha\tau} = \frac{s + z_c}{s + p_c}, \qquad z_c = \frac{1}{\tau}, \qquad p_c = \frac{1}{\alpha\tau}
$$

Since $0 < \alpha < 1$, we have $\frac{1}{\alpha\tau} > \frac{1}{\tau}$, meaning $|p_c| > |z_c|$:
- **Defining geometric signature:** On the negative real axis of the $s$-plane, the **zero at $-1/\tau$ is strictly closer to the origin than the pole at $-1/(\alpha\tau)$**.
- Consequently, at *every* frequency $\omega > 0$, the zero vector contributes a larger positive angle than the pole vector subtracts, guaranteeing strictly **positive phase lead** $\phi(\omega) > 0$ for all $0 < \omega < \infty$:
  $$
  \phi(\omega) = \angle G_c(j\omega) = \arctan(\omega\tau) - \arctan(\omega\alpha\tau) > 0
  $$

### 10.2.3 Derivation of maximum phase lead $\phi_m = \arcsin\left(\frac{1-\alpha}{1+\alpha}\right)$ and frequency $\omega_m = \frac{1}{\tau\sqrt{\alpha}}$

**Step-by-step calculus derivation:**
Start from the exact phase angle $\phi(\omega) = \arctan(\omega\tau) - \arctan(\omega\alpha\tau)$ and take its derivative with respect to $\omega$, setting $\frac{d\phi}{d\omega} = 0$:

$$
\frac{d\phi}{d\omega} = \frac{\tau}{1 + \omega^2 \tau^2} - \frac{\alpha\tau}{1 + \omega^2 \alpha^2 \tau^2} = 0
$$

Cross-multiply and simplify (canceling $\tau > 0$):

$$
1 + \omega_m^2 \alpha^2 \tau^2 = \alpha(1 + \omega_m^2 \tau^2) \implies 1 - \alpha = \omega_m^2 \tau^2 \alpha(1 - \alpha)
$$

Since $\alpha \ne 1$, divide both sides by $(1 - \alpha)$:

$$
\omega_m^2 = \frac{1}{\alpha \tau^2} \implies \omega_m = \frac{1}{\tau\sqrt{\alpha}} = \sqrt{\left(\frac{1}{\tau}\right)\left(\frac{1}{\alpha\tau}\right)} = \sqrt{z_c\, p_c}
$$

**Key geometric insight:** The frequency of maximum phase lead $\omega_m$ is the exact **geometric mean** of the zero corner frequency $z_c = 1/\tau$ and pole corner frequency $p_c = 1/(\alpha\tau)$—so on a logarithmic Bode frequency axis, $\log\omega_m$ sits **dead center** midway between $\log z_c$ and $\log p_c$!

Now substitute $\omega_m\tau = \frac{1}{\sqrt{\alpha}}$ and $\omega_m\alpha\tau = \sqrt{\alpha}$ into the tangent-difference identity:

$$
\tan\phi_m = \frac{\tan(\arctan(\omega_m\tau)) - \tan(\arctan(\omega_m\alpha\tau))}{1 + (\omega_m\tau)(\omega_m\alpha\tau)} = \frac{\frac{1}{\sqrt{\alpha}} - \sqrt{\alpha}}{1 + 1} = \frac{1 - \alpha}{2\sqrt{\alpha}}
$$

Construct a right triangle with opposite side $(1 - \alpha)$ and adjacent side $2\sqrt{\alpha}$; the hypotenuse is:

$$
\sqrt{(1 - \alpha)^2 + (2\sqrt{\alpha})^2} = \sqrt{1 - 2\alpha + \alpha^2 + 4\alpha} = \sqrt{(1 + \alpha)^2} = 1 + \alpha
$$

Reading $\sin\phi_m$ directly from this right triangle yields the celebrated **maximum phase-lead formula** (and its inverse for design):

$$
\sin\phi_m = \frac{1 - \alpha}{1 + \alpha} \quad \Longleftrightarrow \quad \phi_m = \arcsin\left(\frac{1 - \alpha}{1 + \alpha}\right) \quad \Longleftrightarrow \quad \alpha = \frac{1 - \sin\phi_m}{1 + \sin\phi_m}
$$

**Exact magnitude at $\omega = \omega_m$:**
For the unity-DC-gain lead compensator $G_{c,\text{amp}}(j\omega) = \frac{1 + j\omega\tau}{1 + j\omega\alpha\tau}$:

$$
\left|G_{c,\text{amp}}(j\omega_m)\right| = \sqrt{\frac{1 + (\omega_m\tau)^2}{1 + (\omega_m\alpha\tau)^2}} = \sqrt{\frac{1 + 1/\alpha}{1 + \alpha}} = \frac{1}{\sqrt{\alpha}}
$$

In decibels, at $\omega = \omega_m$ the compensator contributes exactly **$+10\log_{10}(1/\alpha) = -10\log_{10}\alpha\text{ dB}$** (precisely half of its total high-frequency boost $+20\log_{10}(1/\alpha)\text{ dB}$). (Without the $1/\alpha$ DC boost amplifier, the passive network magnitude at $\omega_m$ is $\sqrt{\alpha}$, i.e., $+10\log_{10}\alpha\text{ dB}$.)

### 10.2.4 Bode magnitude/phase characteristics and high-frequency gain boost

For the amplified unity-DC-gain form $G_{c,\text{amp}}(j\omega) = \frac{1 + j\omega\tau}{1 + j\omega\alpha\tau}$ ($0 < \alpha < 1$):
- **Low frequencies ($\omega \ll 1/\tau$):** Flat $0\text{ dB}$ magnitude, $0^\circ$ phase.
- **Mid-band ($1/\tau < \omega < 1/(\alpha\tau)$):** Magnitude rises at **$+20\text{ dB/dec}$** (a shelving high-pass filter), while phase forms a symmetric bell-shaped positive hump peaking at $+\phi_m$ precisely at $\omega_m = 1/(\tau\sqrt{\alpha})$.
- **High frequencies ($\omega \gg 1/(\alpha\tau)$):** Magnitude levels off at a **high-frequency gain boost of $+20\log_{10}(1/\alpha)\text{ dB}$**, while phase returns to $0^\circ$.
- **Practical ceiling on $\alpha$:** Although $\phi_m \to 90^\circ$ as $\alpha \to 0$, choosing $\alpha < 0.05$ creates a high-frequency gain boost $> 26\text{ dB}$ (20× noise amplification) and extreme resistor ratios. Consequently, a single lead stage is restricted to **$\alpha \ge 0.05\text{–}0.1$** ($\phi_m \le 55^\circ\text{–}65^\circ$). If more than $60^\circ$ of phase lead is required, cascade two identical lead stages.

![Figure 10.2](./assets/Figure-10.2.png)
*Figure 10.2: Phase-lead compensator showing (a) passive RC network and active op-amp realization, (b) $s$-plane pole-zero plot with zero $-1/\tau$ closer to origin than pole $-1/(\alpha\tau)$, and (c) Bode magnitude and phase curves highlighting $\omega_m = 1/(\tau\sqrt{\alpha})$, peak phase $\phi_m$, and $+20\log_{10}(1/\alpha)\text{ dB}$ high-frequency boost.*

### 10.2.5 Root-locus and frequency-domain design procedure, advantages, and noise limitations

**1. Frequency-Domain (Bode) Lead Design Algorithm:**
1. Set the DC loop gain $K$ (absorbing $1/\alpha$ into $K_c$) to satisfy the required steady-state error constant ($K_p, K_v,$ or $K_a$).
2. Evaluate the uncompensated Bode plot $K G(j\omega)$ and read its existing Phase Margin $\text{PM}_{\text{uncomp}}$.
3. Compute the required extra phase lead, adding a **$5^\circ\text{–}12^\circ$ safety margin** (because the lead compensator pushes $\omega_{gc}$ upward where the plant has slightly more phase lag):
   $$
   \phi_m = \text{PM}_{\text{desired}} - \text{PM}_{\text{uncomp}} + (5^\circ\text{ to }12^\circ)
   $$
4. Calculate $\alpha = \frac{1 - \sin\phi_m}{1 + \sin\phi_m}$.
5. Locate the **new gain crossover frequency $\omega_{gc,\text{new}}$** where the *uncompensated* plant magnitude equals $-10\log_{10}(1/\alpha) = +10\log_{10}\alpha\text{ dB}$ (a negative dB value). Place the peak phase lead right there: **$\omega_m = \omega_{gc,\text{new}}$**, because adding $+10\log_{10}(1/\alpha)\text{ dB}$ from the compensator makes the compensated magnitude cross $0\text{ dB}$ precisely at $\omega_m$!
6. Solve for the corner frequencies: $z_c = \frac{1}{\tau} = \omega_m\sqrt{\alpha}$ and $p_c = \frac{1}{\alpha\tau} = \frac{\omega_m}{\sqrt{\alpha}}$.
7. Verify final PM, GM, and bandwidth.

**2. Root-Locus Lead Design Algorithm:**
1. Translate transient specs ($\%M_p, t_s$) into desired dominant closed-loop pole $s_d = -\sigma_d + j\omega_d$.
2. Compute the **angle deficiency** $\phi_{\text{def}} = 180^\circ - \angle G(s_d)H(s_d)$ that the lead compensator must supply at $s_d$:
   $$
   \angle(s_d + z_c) - \angle(s_d + p_c) = \phi_{\text{def}}
   $$
3. Choose $z_c$ and $p_c$ (e.g., place $z_c$ directly beneath $s_d$ or cancel a slow plant pole, or use the **angle-bisector construction** which maximizes $\alpha$ and minimizes noise gain) so the difference of their angles at $s_d$ equals $\phi_{\text{def}}$.
4. Determine gain $K_c$ from the magnitude condition $|G_c(s_d)G(s_d)H(s_d)| = 1$ and verify closed-loop stability of remaining non-dominant poles.

**Summary of Advantages & Limitations:**
- **Advantages:** Increases Phase Margin and damping; increases gain crossover frequency $\omega_{gc}$ and closed-loop bandwidth $\omega_{\text{BW}}$ (faster rise time and settling time); bends root locus leftward.
- **Limitations:** High-frequency gain boost amplifies measurement noise; does *not* improve steady-state error unless extra gain is added; ineffective if uncompensated plant phase drops too steeply near crossover (increasing $\omega_{gc}$ loses more plant phase than the lead supplies).

---

## 10.3 Phase-Lag Compensator

**Intuition:** Suppose your plant already has plenty of Phase Margin at a lower frequency, or you need to raise low-frequency gain by $10\times$ to slash steady-state error without destabilizing the loop. Instead of trying to *add* phase lead at a high frequency, a **phase-lag compensator** takes the opposite strategy: it keeps low-frequency gain high (preserving the big $K_v$) while **attenuating** mid- and high-frequency gain by a factor $1/\beta$ so the magnitude curve drops through $0\text{ dB}$ at a much **lower** crossover frequency $\omega_{gc,\text{new}}$ where the plant naturally enjoys plenty of Phase Margin!

### 10.3.1 Passive RC network and active op-amp realization

**1. Passive RC Lag Network:**
Place a series resistor $R_1$ feeding a shunt branch consisting of resistor $R_2$ in series with capacitor $C$:

$$
Z_1(s) = R_1, \qquad Z_2(s) = R_2 + \frac{1}{sC} = \frac{1 + sR_2 C}{sC}
$$

$$
G_c(s) = \frac{V_o(s)}{V_i(s)} = \frac{Z_2(s)}{Z_1(s) + Z_2(s)} = \frac{1 + sR_2 C}{1 + s(R_1 + R_2)C} = \frac{1 + s\tau}{1 + s\beta\tau}
$$

where:

$$
\tau = R_2 C, \qquad \beta = \frac{R_1 + R_2}{R_2} > 1
$$

Notice that at DC ($s = 0$), $G_c(0) = 1$ (**zero DC attenuation**)—so unlike a passive lead network, a passive lag network does not require an extra amplifier to restore DC gain!

**2. Active Op-Amp Realization:**
Using an inverting op-amp with series input branch $R_1$ in series with $C_1$ (or parallel RC networks with $R_2 C_2 > R_1 C_1$):

$$
G_c(s) = K_c\,\frac{1 + s\tau}{1 + s\beta\tau}, \qquad \beta > 1
$$

### 10.3.2 Transfer function $G_c(s) = \frac{1 + s\tau}{1 + s\beta\tau}$ ($\beta > 1$) and pole-zero placement near origin

Rewriting the lag transfer function in pole-zero form:

$$
G_c(s) = \frac{1 + s\tau}{1 + s\beta\tau} = \frac{1}{\beta}\cdot\frac{s + z_c}{s + p_c}, \qquad z_c = \frac{1}{\tau}, \qquad p_c = \frac{1}{\beta\tau}
$$

Because $\beta > 1$, we have $\frac{1}{\beta\tau} < \frac{1}{\tau}$, meaning $|p_c| < |z_c|$:
- **Defining geometric signature:** On the negative real axis of the $s$-plane, the **pole at $-1/(\beta\tau)$ is strictly closer to the origin than the zero at $-1/\tau$**.
- Because the pole dominates first as $\omega$ rises, the phase $\phi(\omega) = \arctan(\omega\tau) - \arctan(\omega\beta\tau)$ is strictly **negative (lagging)** for all $0 < \omega < \infty$, reaching its maximum negative lag at $\omega_m = \frac{1}{\tau\sqrt{\beta}}$ with magnitude:
  $$
  \phi_{\min} = -\arcsin\left(\frac{\beta - 1}{\beta + 1}\right)
  $$
- **Crucial design insight:** We do **not** use the phase lag itself—in fact, phase lag hurts stability! Therefore we place the entire pole-zero dipole **far below the new gain crossover frequency** (typically $z_c = 1/\tau \le 0.1\,\omega_{gc,\text{new}}$) so that by the time the loop reaches $\omega_{gc,\text{new}}$, the compensator's phase lag has already decayed back near $0^\circ$ (less than $-5^\circ\text{ to }-6^\circ$), leaving pure, clean magnitude attenuation!

### 10.3.3 Attenuation at high frequency ($-20\log_{10}\beta$) while preserving low-frequency gain

Inspect the Bode plot of $G_c(j\omega) = \frac{1 + j\omega\tau}{1 + j\omega\beta\tau}$ ($\beta > 1$):
- **Low frequencies ($\omega \ll 1/(\beta\tau)$):** Flat **$0\text{ dB}$** magnitude (gain $= 1$) and $0^\circ$ phase. All static error constants ($K_p, K_v, K_a$) are scaled solely by the boosted gain $K$ (increased by factor $\beta$).
- **Transition band ($1/(\beta\tau) < \omega < 1/\tau$):** Magnitude slopes downward at **$-20\text{ dB/dec}$** (a shelving low-pass filter), accompanied by a negative phase dip.
- **High frequencies ($\omega \gg 1/\tau$):** Magnitude flattens at a constant attenuation of **$-20\log_{10}\beta\text{ dB}$** (gain $= 1/\beta$), while phase returns to $0^\circ$.
- Because high-frequency gain is *reduced* rather than boosted, a phase-lag compensator naturally **attenuates high-frequency sensor noise**!

![Figure 10.3](./assets/Figure-10.3.png)
*Figure 10.3: Phase-lag compensator showing (a) passive RC network, (b) $s$-plane pole-zero dipole near the origin with pole $-1/(\beta\tau)$ closer to origin than zero $-1/\tau$, and (c) Bode magnitude and phase curves highlighting $-20\log_{10}\beta\text{ dB}$ high-frequency attenuation.*

### 10.3.4 Root-locus and Bode design procedure, improved steady-state accuracy, and bandwidth reduction

**1. Frequency-Domain (Bode) Lag Design Algorithm:**
1. Set the loop gain $K$ to meet the desired steady-state error specification ($K_p, K_v,$ or $K_a$).
2. Plot the uncompensated Bode response $K G(j\omega)$. (Usually its PM is now too small or even negative.)
3. Find the lower frequency $\omega_{gc,\text{new}}$ where the uncompensated phase equals:
   $$
   \angle K G(j\omega_{gc,\text{new}}) = -180^\circ + \text{PM}_{\text{desired}} + (5^\circ\text{ to }12^\circ)
   $$
   (The $5^\circ\text{–}12^\circ$ buffer absorbs the residual phase lag of the compensator at $\omega_{gc,\text{new}}$.)
4. Read the uncompensated magnitude $M_{\text{dB}} = 20\log_{10}|K G(j\omega_{gc,\text{new}})| > 0$ at that frequency. To pull the magnitude down to $0\text{ dB}$ at $\omega_{gc,\text{new}}$, set the lag attenuation equal to $M_{\text{dB}}$:
   $$
   20\log_{10}\beta = M_{\text{dB}} \implies \beta = 10^{M_{\text{dB}}/20}
   $$
5. Place the compensator zero roughly one decade (factor of $5\text{ to }10$) below $\omega_{gc,\text{new}}$ so its phase lag is negligible at crossover:
   $$
   z_c = \frac{1}{\tau} = \frac{\omega_{gc,\text{new}}}{10}, \qquad p_c = \frac{1}{\beta\tau} = \frac{z_c}{\beta}
   $$
6. Verify final PM and GM.

**2. Root-Locus Lag Design Algorithm:**
1. Verify that the uncompensated root locus already passes near acceptable transient poles $s_d$ at some gain $K_0$, giving an uncompensated error constant $K_{v,0}$ that is smaller than desired $K_{v,\text{des}}$.
2. Set $\beta \approx \frac{K_{v,\text{des}}}{K_{v,0}} > 1$.
3. Place the pole-zero dipole ($p_c = z_c/\beta$) very close to the origin ($|z_c|, |p_c| \ll |s_d|$) so that at $s_d$:
   - The net angle contribution $\angle(s_d + z_c) - \angle(s_d + p_c) \approx -2^\circ\text{ to }-5^\circ$ barely disturbs the root locus geometry.
   - The vector length ratio $\frac{|s_d + z_c|}{|s_d + p_c|} \approx 1$, so the gain $K$ at $s_d$ remains nearly unchanged while DC gain scales up by $\frac{z_c}{p_c} = \beta$!
4. **Hidden settling-time caveat:** Placing a pole-zero dipole very close to the origin introduces a slow closed-loop pole right next to the compensator zero $-z_c$. Although its residue is small (because of near pole-zero cancellation), it creates a long, slow "tail" in the step response if $z_c$ is placed too close to the origin.

**Summary of Advantages & Limitations:**
- **Advantages:** Dramatically improves steady-state accuracy (by factor $\beta$); suppresses high-frequency sensor noise; requires no extra high-frequency power from actuators.
- **Limitations:** **Reduces gain crossover frequency $\omega_{gc}$ and closed-loop bandwidth $\omega_{\text{BW}}$**, making the transient response slower (longer rise time and settling time).

---

## 10.4 Phase Lag-Lead Compensator

**Intuition:** What if an uncompensated plant suffers from *both* poor steady-state accuracy *and* sluggish or poorly damped transient dynamics? A pure lead compensator cannot boost DC error constants by $20\times$, while a pure lag compensator slows the system down. A **phase lag-lead compensator** cascades both mechanisms into one two-pole, two-zero network: the **lag section** acts at low frequencies to elevate $K_v$ without wrecking crossover, while the **lead section** acts around the desired higher crossover frequency to boost Phase Margin and speed up transients.

### 10.4.1 Circuit realization and transfer function combining lag and lead sections

**1. Ideal Cascaded Transfer Function:**
Combining a lead section ($\tau_1, \gamma_1 < 1$, often written with $\beta > 1$ as $\alpha = 1/\beta$ when using a single passive network) and a lag section ($\tau_2, \beta > 1$):

$$
G_c(s) = \underbrace{\left(\frac{1 + s\tau_1}{1 + s\alpha\tau_1}\right)}_{\text{Lead section } (0 < \alpha < 1)} \underbrace{\left(\frac{1 + s\tau_2}{1 + s\beta\tau_2}\right)}_{\text{Lag section } (\beta > 1)} \qquad (\tau_2 \gg \tau_1)
$$

In the **standard single passive RC lag-lead network** (series branch $R_1 \parallel C_1$ feeding shunt branch $R_2$ in series with $C_2$), loading couples the two time constants so that the passive transfer function satisfies the exact constraint $\alpha\beta = 1$ (i.e., $\alpha = 1/\beta$, written with $\beta > 1$):

$$
G_{c,\text{passive}}(s) = \frac{(1 + s\tau_1)(1 + s\tau_2)}{\left(1 + s\frac{\tau_1}{\beta}\right)(1 + s\beta\tau_2)} = \frac{(1 + s R_1 C_1)(1 + s R_2 C_2)}{1 + s(R_1 C_1 + R_2 C_2 + R_1 C_2) + s^2 R_1 R_2 C_1 C_2}
$$

Equating coefficients yields:

$$
\tau_1 = R_1 C_1, \qquad \tau_2 = R_2 C_2, \qquad \tau_1\tau_2 = \left(\frac{\tau_1}{\beta}\right)(\beta\tau_2), \qquad \frac{\tau_1}{\beta} + \beta\tau_2 = R_1 C_1 + R_2 C_2 + R_1 C_2
$$

Because $R_1 C_2 > 0$, this passive network enforces $\beta > 1$ automatically, with symmetric attenuation and recovery: DC gain is $1$ ($0\text{ dB}$), mid-band drops to $-20\log_{10}\beta\text{ dB}$, and high-frequency gain returns to $1$ ($0\text{ dB}$). Using two buffered op-amp stages decouples $\alpha$ and $\beta$ so they can be selected independently ($\alpha\beta \ne 1$).

### 10.4.2 Simultaneous improvement of steady-state accuracy and transient speed/phase margin

On the Bode plot of $G_{c,\text{passive}}(j\omega)$ (with $\beta > 1$ and $\tau_2 \gg \tau_1$), the four corner frequencies appear in strict ascending order:

$$
\frac{1}{\beta\tau_2} \;<\; \frac{1}{\tau_2} \;<\; \frac{1}{\tau_1} \;<\; \frac{\beta}{\tau_1}
$$

1. **Low-frequency band ($\omega < 1/\tau_2$):** Acts as a **phase-lag network**, preserving high DC gain ($0\text{ dB}$) to deliver large $K_p/K_v/K_a$ and then stepping magnitude down toward $-20\log_{10}\beta\text{ dB}$.
2. **Mid-to-high-frequency band ($\omega > 1/\tau_1$):** Acts as a **phase-lead network**, injecting positive phase lead up to $+\arcsin\left(\frac{\beta - 1}{\beta + 1}\right)$ right around the desired higher crossover frequency $\omega_{gc,\text{new}}$ to elevate Phase Margin, expand closed-loop bandwidth, and shorten settling time.

![Figure 10.4](./assets/Figure-10.4.png)
*Figure 10.4: Passive RC phase lag-lead compensator showing (a) circuit schematic, (b) $s$-plane two-pole, two-zero constellation, and (c) U-shaped Bode magnitude notch with low-frequency lag phase dip followed by mid-band positive lead phase hump.*

### 10.4.3 Summary comparison table of Lead, Lag, and Lag-Lead compensators

| Property / Metric | Phase-Lead Compensator | Phase-Lag Compensator | Phase Lag-Lead Compensator |
| :--- | :--- | :--- | :--- |
| **Transfer Function** | $\alpha\dfrac{1+s\tau}{1+s\alpha\tau}$ ($0 < \alpha < 1$) | $\dfrac{1+s\tau}{1+s\beta\tau}$ ($\beta > 1$) | $\dfrac{(1+s\tau_1)(1+s\tau_2)}{(1+s\tau_1/\beta)(1+s\beta\tau_2)}$ ($\beta > 1$) |
| **Pole-Zero Geometry** | Zero closer to origin ($|z_c| < |p_c|$) | Pole closer to origin ($|p_c| < |z_c|$) | Lag dipole near origin + lead pair farther left |
| **Filter Analog** | High-pass shelving filter (approximates PD) | Low-pass shelving filter (approximates PI) | Band-stop (notch) shelving filter (approximates PID) |
| **Primary Objective** | Improve transient response (faster $t_r, t_s$, higher PM/$\zeta$) | Improve steady-state accuracy (higher $K_p, K_v, K_a$) | Simultaneously improve **both** steady-state accuracy and transient speed/PM |
| **Effect on Root Locus** | Shifts branches **leftward** (more stable) | Leaves dominant locus nearly unchanged | Shifts dominant locus leftward while scaling DC gain up |
| **Bandwidth ($\omega_{\text{BW}}$) & Speed** | **Increases** (faster response) | **Decreases** (slower response) | **Increases** (or tailored freely) |
| **High-Frequency Noise** | **Amplifies** noise ($+20\log_{10}(1/\alpha)$ boost) | **Attenuates** noise ($-20\log_{10}\beta$) | Moderate (bounded near $0\text{ dB}$ in passive form) |
| **When NOT to Use** | Plant phase drops steeply near $\omega_{gc}$ or heavy sensor noise | Plant is inherently unstable or requires faster rise time | Unnecessary complexity when a single lead or lag suffices |

---

## 10.5 Industrial Controllers (P, PI, PD, and PID)

**Intuition:** Over 90% of real-world industrial control loops—from chemical reactors and CNC spindles to quadcopter attitude stabilizers—run some variant of the **PID (Proportional–Integral–Derivative)** controller. Its enduring power comes from how transparently its three actions interpret the error signal $e(t) = r(t) - c(t)$ across time:
- **P (Present):** Reacts immediately in proportion to *how big the error is right now*.
- **I (Past):** Accumulates *how long the error has persisted*, refusing to rest until steady-state offset reaches zero.
- **D (Future):** Senses *how fast the error is changing*, applying anticipatory braking before the output overshoots the target.

### 10.5.1 Proportional (P) control: gain, offset, and stability limits

**Control law and transfer function:**

$$
u(t) = K_p\,e(t) \qquad \Longleftrightarrow \qquad G_c(s) = K_p
$$

- **Effect on steady-state error:** For a Type 0 plant $G(s) = \frac{K_0}{1 + sT}$, proportional control leaves a permanent **steady-state step offset (droop)** $e_{ss} = \frac{1}{1 + K_p K_0}$. Increasing $K_p$ shrinks this offset but can never drive it strictly to zero for finite $K_p$.
- **Effect on transients & stability:** Increases loop stiffness and speeds up first-order systems, reduces damping ratio $\zeta \propto 1/\sqrt{K_p}$ in second-order plants (increasing overshoot), and destabilizes third- or higher-order plants once $K_p > K_{\text{cr}}$.

### 10.5.2 Integral (I) and Proportional-Integral (PI) control: zero steady-state step error vs. phase lag

**1. Pure Integral (I) Control:**

$$
u(t) = K_i \int_0^t e(\tau)\,d\tau \qquad \Longleftrightarrow \qquad G_c(s) = \frac{K_i}{s}
$$

Adding a pole at the origin increases the **System Type by $1$**, driving steady-state step error of a Type 0 plant identically to **zero** ($K_p \to \infty$). However, pure integral action injects a constant **$-90^\circ$ phase lag at all frequencies**, severely degrading stability and slowing transient response.

**2. Proportional-Integral (PI) Control:**

$$
u(t) = K_p\,e(t) + K_i \int_0^t e(\tau)\,d\tau = K_p\left(e(t) + \frac{1}{T_i}\int_0^t e(\tau)\,d\tau\right)
$$

$$
G_{\text{PI}}(s) = K_p + \frac{K_i}{s} = K_p\left(1 + \frac{1}{sT_i}\right) = K_p\,\frac{s + z_i}{s}, \qquad z_i = \frac{K_i}{K_p} = \frac{1}{T_i}
$$

where $T_i = K_p/K_i$ is the **integral (reset) time**.
- **Pole-zero action:** Places a **pole at the origin** (raising System Type by $1$ $\implies$ zero steady-state step error and finite ramp error) *and* a **finite LHP zero at $-1/T_i$** that recovers the $-90^\circ$ phase lag back toward $0^\circ$ for frequencies $\omega \gg 1/T_i$.
- **Relation to Phase-Lag:** A PI controller is the limiting case of a phase-lag compensator whose pole has been pushed all the way to $s = 0$ ($\beta \to \infty$). If $z_i = 1/T_i$ is placed too high (small $T_i$), its residual phase lag near $\omega_{gc}$ erodes Phase Margin and increases overshoot.

### 10.5.3 Derivative (D) and Proportional-Derivative (PD) control: anticipatory damping vs. high-frequency noise

**1. Pure Derivative (D) Control:** $u(t) = K_d \frac{de(t)}{dt}$ is never used alone because its output is zero for any constant nonzero error (zero steady-state correction).

**2. Proportional-Derivative (PD) Control:**

$$
u(t) = K_p\,e(t) + K_d\,\frac{de(t)}{dt} = K_p\left(e(t) + T_d\,\frac{de(t)}{dt}\right)
$$

$$
G_{\text{PD}}(s) = K_p + K_d s = K_p(1 + sT_d) = K_d(s + z_d), \qquad z_d = \frac{K_p}{K_d} = \frac{1}{T_d}
$$

where $T_d = K_d/K_p$ is the **derivative (rate) time**.
- **Pole-zero action:** Adds a **single LHP zero at $-1/T_d$** with no pole, injecting up to $+90^\circ$ of phase lead, pulling the root locus strongly leftward, increasing damping ratio $\zeta$ and Phase Margin, and accelerating response time—while leaving System Type unchanged.
- **Physical non-causality and noise amplification:** Because $|G_{\text{PD}}(j\omega)| = K_p\sqrt{1 + (\omega T_d)^2} \to \infty$ as $\omega \to \infty$, an ideal PD controller is **improper** ($m > n$) and amplifies high-frequency measurement noise without bound. In hardware, it is always band-limited by a high-frequency filter pole—turning it directly into a **phase-lead compensator**.

### 10.5.4 Proportional-Integral-Derivative (PID) control law in ideal and practical filtered form

**1. Ideal (Academic / Parallel) PID Control Law:**

$$
u(t) = K_p\,e(t) + K_i\int_0^t e(\tau)\,d\tau + K_d\,\frac{de(t)}{dt} = K_p\left(e(t) + \frac{1}{T_i}\int_0^t e(\tau)\,d\tau + T_d\,\frac{de(t)}{dt}\right)
$$

$$
G_{\text{PID,ideal}}(s) = K_p + \frac{K_i}{s} + K_d s = K_p\left(1 + \frac{1}{sT_i} + sT_d\right) = \frac{K_d s^2 + K_p s + K_i}{s}
$$

An ideal PID controller places **one pole at the origin** (Type $+1$ steady-state perfection) and **two adjustable zeros** (real or complex conjugate) to shape both transient damping and speed—functioning as the limiting form of a **lag-lead compensator** with infinite DC gain.

**2. Practical Filtered (Realizable) PID Control Law:**
To prevent infinite high-frequency noise gain and make the controller strictly proper/biproper, a first-order low-pass filter with time constant $T_d/N$ (typically $N \in [8, 20]$) is always cascaded with the derivative term:

$$
G_{\text{PID,practical}}(s) = K_p\left(1 + \frac{1}{sT_i} + \frac{sT_d}{1 + s(T_d/N)}\right)
$$

At low and crossover frequencies ($\omega \ll N/T_d$), the derivative term behaves identically to $sT_d$; at high frequencies ($\omega \gg N/T_d$), its gain safely saturates at $N K_p$ instead of growing to infinity.

### 10.5.5 Practical PID issues: integrator windup (anti-windup) and derivative kick

Even a textbook-perfect linear PID design can misbehave dramatically in physical hardware because of two nonlinear/discontinuous realities:

1. **Integrator Windup and Anti-Windup Schemes:**
   - *Mechanism:* Every real actuator has hard saturation limits $u_{\min} \le u_{\text{act}}(t) \le u_{\max}$ (e.g., max motor voltage or fully open valve). During a large setpoint change or heavy load disturbance, the actuator saturates while error $e(t)$ remains large and positive. Unaware that the actuator is already maxed out, the integrator keeps accumulating $\int e\,dt$ to an enormous value ("winds up"). When the output finally reaches the setpoint ($e = 0$), the bloated integrator stays positive and pins the actuator at $u_{\max}$, causing **massive overshoot and prolonged sluggish recovery** while the integrator slowly unwinds.
   - *Anti-Windup Solutions:*
     - **Conditional integration (clamping):** Freeze the integrator whenever the actuator is saturated *and* $e(t)$ has the same sign as the saturation limit.
     - **Back-calculation (tracking anti-windup):** Feed the saturation discrepancy $e_s(t) = u_{\text{act}}(t) - u_{\text{cmd}}(t)$ back into the integrator input through tracking gain $1/T_t$ so the integrator state dynamically tracks the actual saturated actuator output.

2. **Derivative Kick (Setpoint Kick) and Derivative-on-Measurement:**
   - *Mechanism:* When the operator applies a sudden step change in reference setpoint $r(t)$, the error $e(t) = r(t) - c(t)$ has a step discontinuity. Differentiating $e(t)$ produces an **impulse spike** $\frac{dr}{dt} = \Delta r\,\delta(t)$ that slams the actuator into saturation and mechanically jolts the plant.
   - *Solution (**Derivative-on-Measurement** / **I-PD** or **PI-D** structure):* Because $\frac{de}{dt} = \frac{dr}{dt} - \frac{dc}{dt}$ and $r(t)$ is constant between setpoint changes, apply the derivative action strictly to the **negative measured output** $-c(t)$ rather than to $e(t)$:
     $$
     U(s) = K_p\left(E(s) + \frac{1}{sT_i}E(s) - \frac{sT_d}{1 + s(T_d/N)}C(s)\right)
     $$
     The loop characteristic equation (and hence disturbance rejection and closed-loop poles) stays **100% identical**, while abrupt setpoint steps produce zero derivative impulse! (Moving proportional action onto $-c(t)$ as well gives the ultra-smooth **I-PD** topology.)

![Figure 10.5](./assets/Figure-10.5.png)
*Figure 10.5: Practical PID controller architecture incorporating (a) derivative-on-measurement filtering to eliminate setpoint derivative kick, and (b) actuator saturation model with back-calculation anti-windup feedback loop.*

### 10.5.6 Ziegler-Nichols tuning principles: open-loop reaction-curve method and closed-loop ultimate-gain method

**Intuition:** In industrial process plants (boilers, distillation columns, thermal chambers), an exact analytical transfer function $G(s)$ is rarely known from first principles. John Ziegler and Nathaniel Nichols (1942) developed two celebrated **empirical experimental tuning rules** targeting a **quarter-amplitude decay ratio** (each successive peak in the disturbance step response is $1/4$ the height of the previous peak, corresponding roughly to $\zeta \approx 0.21\text{–}0.25$ and aggressive disturbance rejection).

**Method 1 — Open-Loop Process Reaction-Curve Method (S-Shaped Step Response):**
Applicable to open-loop stable plants with no integrators and no dominant underdamped oscillations whose open-loop unit-step response is S-shaped (approximated as a First-Order Plus Dead Time, FOPDT, model $G(s) \approx \frac{K e^{-sL}}{1 + sT}$):
1. Apply a unit step in open loop and draw the **inflection tangent line** at the point of steepest slope $R = K/T$.
2. Read the **apparent delay (dead) time $L$** (time axis intercept of the tangent line) and **apparent time constant $T$** (time from $L$ until the tangent reaches steady-state value $K$, where $a = RL = KL/T$).
3. Set PID parameters from the Ziegler-Nichols First Method table (for normalized gain $K = 1$; divide $K_p$ by $K$ if plant DC gain $K \ne 1$):

| Controller | $K_p$ | $T_i$ | $T_d$ |
| :--- | :---: | :---: | :---: |
| **P** | $\dfrac{T}{L}$ | $\infty$ | $0$ |
| **PI** | $0.9\,\dfrac{T}{L}$ | $\dfrac{L}{0.3} = 3.33\,L$ | $0$ |
| **PID** | $1.2\,\dfrac{T}{L}$ | $2L$ | $0.5\,L$ |

*(Notice that for PID, $T_i = 4T_d$, placing a **double real zero** at $s = -1/L$!)*

**Method 2 — Closed-Loop Ultimate-Gain (Continuous Cycling) Method:**
Applicable to any plant that can be driven safely to sustained oscillation under pure proportional feedback (note: requires a plant with phase reaching $-180^\circ$, i.e., relative degree $\ge 3$ or dead time):
1. Disable integral and derivative action ($T_i = \infty$, $T_d = 0$) and close the loop with pure proportional gain $K_p$.
2. Slowly increase $K_p$ until the closed-loop output exhibits **sustained, constant-amplitude oscillations** (marginal stability, poles on the $j\omega$-axis).
3. Record this critical gain as the **ultimate gain $K_u$** ($K_{\text{cr}}$) and the oscillation period as the **ultimate period $P_u$** ($P_{\text{cr}} = 2\pi/\omega_{pc}$).
4. Compute controller settings from the Ziegler-Nichols Second Method table:

| Controller | $K_p$ | $T_i$ | $T_d$ |
| :--- | :---: | :---: | :---: |
| **P** | $0.5\,K_u$ | $\infty$ | $0$ |
| **PI** | $0.45\,K_u$ | $\dfrac{1}{1.2}\,P_u \approx 0.833\,P_u$ | $0$ |
| **PID** | $0.6\,K_u$ | $0.5\,P_u$ | $0.125\,P_u$ |

> [!tip]
> **Practical Fine-Tuning Reality:** Classical Ziegler-Nichols formulas typically yield **40%–60% step overshoot** (aggressive quarter-wave damping). In modern practice they serve as a rapid **first-cut starting point**; engineers then trim $K_p$ down slightly or lengthen $T_i$ (or adopt Tyreus-Luyben / Cohen-Coon rules) to achieve a smoother $10\%\text{–}15\%$ overshoot.

![Figure 10.6](./assets/Figure-10.6.png)
*Figure 10.6: Ziegler-Nichols empirical tuning experiments: (a) open-loop S-shaped process reaction curve extracting dead time $L$ and time constant $T$ from the inflection tangent, and (b) closed-loop sustained oscillation extracting ultimate gain $K_u$ and ultimate period $P_u$.*

---

## Chapter 10 Summary & Key Formulas

| Compensator / Controller | Canonical Transfer Function | Core Parameter Formulas | Primary Control Effect |
| :--- | :--- | :--- | :--- |
| **Phase-Lead** | $G_c(s) = \alpha\dfrac{1+s\tau}{1+s\alpha\tau}$ ($0<\alpha<1$) | $\omega_m = \dfrac{1}{\tau\sqrt{\alpha}}$, $\sin\phi_m = \dfrac{1-\alpha}{1+\alpha}$, $|G_{c,\text{amp}}(j\omega_m)| = \dfrac{1}{\sqrt{\alpha}}$ | Boosts PM, $\zeta$, and $\omega_{\text{BW}}$; bends root locus left; boosts high-$\omega$ noise. |
| **Phase-Lag** | $G_c(s) = \dfrac{1+s\tau}{1+s\beta\tau}$ ($\beta > 1$) | High-$\omega$ attenuation $= -20\log_{10}\beta\text{ dB}$; place $z_c \le 0.1\omega_{gc,\text{new}}$ | Multiplies $K_p, K_v, K_a$ by $\beta$; cuts noise; reduces $\omega_{\text{BW}}$. |
| **Phase Lag-Lead** | $G_c(s) = \dfrac{(1+s\tau_1)(1+s\tau_2)}{(1+s\tau_1/\beta)(1+s\beta\tau_2)}$ | Combines low-$\omega$ lag dipole with mid-$\omega$ lead pair | Improves steady-state error **and** transient speed/PM simultaneously. |
| **PI Controller** | $G_{\text{PI}}(s) = K_p\left(1 + \dfrac{1}{sT_i}\right)$ | Pole at $s=0$, zero at $s = -1/T_i$ | Raises System Type by 1 (zero step error); adds low-$\omega$ phase lag. |
| **PD Controller** | $G_{\text{PD}}(s) = K_p(1 + sT_d)$ | Zero at $s = -1/T_d$ (requires high-$\omega$ filter pole) | Adds damping and anticipatory braking; amplifies high-$\omega$ noise. |
| **Practical PID** | $K_p\!\left(1 + \dfrac{1}{sT_i} + \dfrac{sT_d}{1 + sT_d/N}\right)$ | Anti-windup clamping/back-calc; derivative on $-c(t)$ | Complete industrial steady-state + transient shaping. |
| **Ziegler-Nichols PID** | Open-loop $(L, T)$ or Closed-loop $(K_u, P_u)$ | $K_p = 1.2T/L, T_i = 2L, T_d = 0.5L$ or $0.6K_u, 0.5P_u, 0.125P_u$ | Model-free empirical starting point targeting $1/4$ decay ratio. |

---

[[INDEX|← Syllabus]] | [[09-Polar-Plots-and-Nyquist-Stability-Criterion|← Previous]] | [[11-State-Space-Modeling-and-Canonical-Realizations|Next →]] | [[CHEATSHEET|Cheat Sheet]]
