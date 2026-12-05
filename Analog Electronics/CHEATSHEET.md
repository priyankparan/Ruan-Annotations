---
subject: "Analog Electronics"
type: cheatsheet
tags:
  - ec
  - analog-electronics
  - cheatsheet
---

[[INDEX|← Back to Syllabus]]

# Analog Electronics — Master Formula Cheat Sheet

---

## 1. Diodes & Rectifiers

- **Shockley Diode Equation:** $I_D = I_S\left(e^{V_D/(\eta V_T)} - 1\right)$, $\quad V_T = \frac{kT}{q} \approx 26\text{ mV}$ at $300\text{ K}$.
- **Dynamic Resistance:** $r_d = \frac{\eta V_T}{I_{DQ}}$.

| Rectifier | $V_{\text{DC}}$ | $V_{\text{rms}}$ | Ripple Factor $\gamma$ | Max Efficiency $\eta$ | PIV |
|---|---|---|---|---|---|
| Half-Wave | $\frac{V_m}{\pi}$ | $\frac{V_m}{2}$ | $1.21$ | $40.6\%$ | $V_m$ |
| Full-Wave Center-Tap | $\frac{2V_m}{\pi}$ | $\frac{V_m}{\sqrt{2}}$ | $0.482$ | $81.2\%$ | $2V_m$ |
| Full-Wave Bridge | $\frac{2V_m}{\pi}$ | $\frac{V_m}{\sqrt{2}}$ | $0.482$ | $81.2\%$ | $V_m$ |

- **Capacitor Filter Ripple:** $V_{r,\text{pp}} \approx \frac{I_{\text{DC}}}{f_{\text{ripple}} C}$ ($f_{\text{ripple}} = f$ for HWR, $2f$ for FWR).

---

## 2. BJT & MOSFET Small-Signal Parameters

| Parameter | BJT (Active) | MOSFET (Saturation) |
|---|---|---|
| DC Current | $I_C = \beta I_B = I_S e^{V_{BE}/V_T}$ | $I_D = \frac{1}{2}\mu_n C_{ox}\frac{W}{L}(V_{GS}-V_{\text{th}})^2(1+\lambda V_{DS})$ |
| Transconductance $g_m$ | $\frac{I_{CQ}}{V_T}$ | $\sqrt{2\mu_n C_{ox}\frac{W}{L}I_{DQ}} = \frac{2I_{DQ}}{V_{OV}}$ |
| Input Resistance | $r_\pi = \frac{\beta}{g_m},\quad r_e = \frac{\alpha}{g_m}$ | $r_{\text{in,gate}} \to \infty$ |
| Output Resistance $r_o$ | $\frac{V_A}{I_{CQ}}$ | $\frac{1}{\lambda I_{DQ}}$ |

---

## 3. Single-Stage Amplifiers (Midband, ignoring $r_o$ for quick check)

| Topology | $A_v$ | $R_{\text{in}}$ | $R_{\text{out}}$ | Phase |
|---|---|---|---|---|
| **CE (bypassed $R_E$)** | $-g_m (R_C \parallel R_L)$ | $R_B \parallel r_\pi$ | $R_C \parallel r_o$ | $180^\circ$ |
| **CE (unbypassed $R_E$)** | $\approx -\frac{R_C \parallel R_L}{r_e + R_E}$ | $R_B \parallel [r_\pi + (\beta+1)R_E]$ | $\approx R_C$ | $180^\circ$ |
| **CC (Emitter Follower)** | $\approx \frac{R_E \parallel R_L}{r_e + (R_E \parallel R_L)} \approx 1$ | $R_B \parallel [r_\pi + (\beta+1)(R_E \parallel R_L)]$ | $R_E \parallel \left(r_e + \frac{R_{\text{sig}} \parallel R_B}{\beta+1}\right)$ | $0^\circ$ |
| **CB** | $+g_m (R_C \parallel R_L)$ | $r_e \parallel R_E$ | $R_C \parallel r_o$ | $0^\circ$ |
| **CS (bypassed $R_S$)** | $-g_m (R_D \parallel R_L \parallel r_o)$ | $R_G$ | $R_D \parallel r_o$ | $180^\circ$ |
| **CD (Source Follower)** | $\frac{g_m(R_S \parallel R_L)}{1 + g_m(R_S \parallel R_L)}$ | $R_G$ | $\frac{1}{g_m} \parallel R_S$ | $0^\circ$ |
| **CG** | $+g_m (R_D \parallel R_L)$ | $\frac{1}{g_m} \parallel R_S$ | $R_D \parallel r_o$ | $0^\circ$ |

---

## 4. Feedback & Oscillators

- **Closed-Loop Gain:** $A_f = \frac{A}{1 + A\beta}$, $\quad \text{BW}_f = \text{BW}(1 + A\beta)$.
- **Barkhausen Criterion:** $|A(j\omega_0)\beta(j\omega_0)| = 1$ and $\angle A\beta = 0^\circ$ (or $360^\circ$).
- **RC Phase-Shift Oscillator:** $f_0 = \frac{1}{2\pi RC\sqrt{6}}$ (3-section), $|A| \ge 29$.
- **Wien Bridge Oscillator:** $f_0 = \frac{1}{2\pi RC}$, $A \ge 3$.
- **LC Tank:** $f_0 = \frac{1}{2\pi\sqrt{L_{\text{eq}} C_{\text{eq}}}}$.

---

## 5. Op-Amp Core Configurations

- **Inverting:** $A_v = -\frac{R_f}{R_1}$, $\quad R_{\text{in}} = R_1$.
- **Non-Inverting:** $A_v = 1 + \frac{R_f}{R_1}$, $\quad R_{\text{in}} \to \infty$.
- **Instrumentation Amplifier (3 Op-Amps):** $V_o = \left(1 + \frac{2R_1}{R_G}\right)\frac{R_3}{R_2}(V_2 - V_1)$.
- **Differential Amplifier CMRR:** $\text{CMRR}_{\text{dB}} = 20\log_{10}\!\left|\frac{A_d}{A_{cm}}\right|$.
