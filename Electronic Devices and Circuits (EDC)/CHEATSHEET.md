---
subject: "Solid State Electronic Devices"
status: complete
tags:
  - ec
  - solid-state-electronic-devices
  - cheatsheet
---

[[INDEX|← Syllabus]] | [[01-Crystal-Properties-and-Growth-of-Semiconductors|Chapter 1]] | [[18-Device-Modeling-and-Characterization|Chapter 18]]

# Solid State Electronic Devices — Master Cheatsheet

---

## 1. Fundamental Constants & Silicon Room-Temperature ($300\text{ K}$) Reference Values

| Constant / Parameter | Symbol | Value |
| :--- | :--- | :--- |
| **Elementary Charge** | $q$ | $1.602 \times 10^{-19}\text{ C}$ |
| **Boltzmann Constant** | $k_B$ | $8.617 \times 10^{-5}\text{ eV/K} = 1.381 \times 10^{-23}\text{ J/K}$ |
| **Thermal Voltage ($300\text{ K}$)** | $V_T = k_B T / q$ | $0.02585\text{ V} \approx 25.9\text{ mV}$ |
| **Planck Constant / Reduced** | $h,\ \hbar = h/2\pi$ | $6.626 \times 10^{-34}\text{ J}\cdot\text{s},\quad 1.055 \times 10^{-34}\text{ J}\cdot\text{s}$ |
| **Free Electron Rest Mass** | $m_0$ | $9.109 \times 10^{-31}\text{ kg}$ |
| **Free-Space Permittivity** | $\varepsilon_0$ | $8.854 \times 10^{-14}\text{ F/cm}$ |
| **Silicon Band Gap ($300\text{ K}$)** | $E_g$ | $1.12\text{ eV}$ (Indirect); $\text{Ge}: 0.66\text{ eV}$; $\text{GaAs}: 1.424\text{ eV}$ (Direct) |
| **Silicon Intrinsic Density ($300\text{ K}$)** | $n_i$ | $1.0 \times 10^{10}\text{ cm}^{-3}$ ($\text{Ge}: 2.0\times 10^{13}$; $\text{GaAs}: 2.1\times 10^6$) |
| **Silicon Effective DOS ($300\text{ K}$)** | $N_c,\ N_v$ | $N_c = 2.8 \times 10^{19}\text{ cm}^{-3},\quad N_v = 1.04 \times 10^{19}\text{ cm}^{-3}$ |
| **Silicon Permittivity & Electron Affinity** | $\varepsilon_{r,\text{Si}},\ \chi_{\text{Si}}$ | $\varepsilon_{r,\text{Si}} = 11.7$ ($\text{SiO}_2: \varepsilon_{r,\text{ox}} = 3.9$),\quad $\chi_{\text{Si}} = 4.05\text{ V}$ |
| **Silicon Bulk Mobilities ($300\text{ K}$)** | $\mu_n,\ \mu_p$ | $\mu_n \approx 1400\text{ cm}^2/\text{V}\cdot\text{s},\quad \mu_p \approx 450\text{ cm}^2/\text{V}\cdot\text{s}$ |

---

## 2. Crystal Lattices, Quantum Mechanics & Band Structure

* **Cubic Unit Cells ($a$ = lattice constant):**
  * **SC:** $1\text{ atom/cell},\ d_{\text{nn}} = a,\ \text{APF} = 52.4\%$ | **BCC:** $2\text{ atoms/cell},\ d_{\text{nn}} = \frac{\sqrt{3}}{2}a,\ \text{APF} = 68.0\%$
  * **FCC:** $4\text{ atoms/cell},\ d_{\text{nn}} = \frac{\sqrt{2}}{2}a,\ \text{APF} = 74.0\%$ | **Diamond / Zinc-Blende:** $8\text{ atoms/cell},\ d_{\text{nn}} = \frac{\sqrt{3}}{4}a,\ \text{APF} = 34.0\%$
  * **Cubic Interplanar Spacing:** $d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}$ | **Scheil Segregation:** $C_s(f_s) = k_0 C_0 (1 - f_s)^{k_0 - 1}$
* **Quantum Relations & Bloch Theorem:**
  * **de Broglie & Heisenberg:** $\lambda = \frac{h}{p} = \frac{2\pi}{k}$, $\quad \Delta x\,\Delta p_x \ge \frac{\hbar}{2}$, $\quad \Delta E\,\Delta t \ge \frac{\hbar}{2}$
  * **1D Infinite Well ($0 < x < L$):** $\psi_n(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{n\pi x}{L}\right)$, $\quad E_n = \frac{n^2 \pi^2 \hbar^2}{2m L^2}$
  * **WKB Barrier Tunneling ($E < V_0$):** $T \approx T_0 \exp\left(-2W\sqrt{\frac{2m(V_0 - E)}{\hbar^2}}\right)$
  * **Bloch Wave Function & Effective Mass:** $\psi_{\mathbf{k}}(\mathbf{r}) = u_{\mathbf{k}}(\mathbf{r})e^{i\mathbf{k}\cdot\mathbf{r}}$, $\quad m^* = \hbar^2 \left(\frac{d^2 E}{dk^2}\right)^{-1}$

---

## 3. Equilibrium Carrier Statistics, Transport & Excess Carriers

* **Equilibrium Concentrations & Law of Mass Action:**
  $$n_0 = N_c \exp\left(-\frac{E_c - E_F}{k_B T}\right) = n_i \exp\left(\frac{E_F - E_i}{k_B T}\right), \qquad p_0 = N_v \exp\left(-\frac{E_F - E_v}{k_B T}\right) = n_i \exp\left(\frac{E_i - E_F}{k_B T}\right)$$
  $$n_0 p_0 = n_i^2 = N_c N_v \exp\left(-\frac{E_g}{k_B T}\right), \qquad p_0 + N_d^+ = n_0 + N_a^-$$
* **Drift-Diffusion Currents, Einstein Relation & Built-In Field:**
  $$\mathbf{J}_n = q n \mu_n \boldsymbol{\mathcal{E}} + q D_n \nabla n = \mu_n n \nabla E_{Fn}, \qquad \mathbf{J}_p = q p \mu_p \boldsymbol{\mathcal{E}} - q D_p \nabla p = \mu_p p \nabla E_{Fp}$$
  $$\frac{D_n}{\mu_n} = \frac{D_p}{\mu_p} = \frac{k_B T}{q} = V_T, \qquad \sigma = \frac{1}{\rho} = q(n\mu_n + p\mu_p), \qquad \mathcal{E}_{\text{bi}}(x) = -\frac{V_T}{N_d(x)}\frac{dN_d(x)}{dx}$$
* **Hall Effect & Four-Point Probe:**
  $$R_H = \frac{V_H t}{I_x B_z} = \begin{cases} +1/(qp) & (p\text{-type}) \\ -1/(qn) & (n\text{-type}) \end{cases}, \qquad \mu_H = \frac{|R_H|}{\rho}, \qquad R_s = \frac{\rho}{t} = \frac{\pi}{\ln 2}\frac{V}{I} \approx 4.532\frac{V}{I}$$
* **Continuity, Diffusion Length & Quasi-Fermi Levels:**
  $$\frac{\partial (\Delta n)}{\partial t} = D_n \frac{\partial^2 (\Delta n)}{\partial x^2} - \frac{\Delta n}{\tau_n} + g_{\text{op}}, \qquad L_n = \sqrt{D_n \tau_n},\quad L_p = \sqrt{D_p \tau_p}, \qquad np = n_i^2 \exp\left(\frac{E_{Fn} - E_{Fp}}{k_B T}\right)$$

---

## 4. PN Junctions, Schottky Barriers & Optoelectronics

* **Abrupt PN Junction Electrostatics & Shockley Diode Equation:**
  $$V_{\text{bi}} = V_T \ln\left(\frac{N_a N_d}{n_i^2}\right), \qquad W(V_A) = \sqrt{\frac{2\varepsilon_s(V_{\text{bi}} - V_A)}{q}\left(\frac{1}{N_a} + \frac{1}{N_d}\right)}, \qquad |\mathcal{E}_{\max}| = \frac{2(V_{\text{bi}} - V_A)}{W}$$
  $$I = I_0\left(e^{qV_A / \eta k_B T} - 1\right), \qquad I_0 = q A n_i^2 \left(\frac{D_p}{L_p N_d} + \frac{D_n}{L_n N_a}\right), \qquad r_d = \frac{\eta V_T}{I_D}$$
* **Junction Capacitances & Charge Control:**
  $$C_j(V_A) = \frac{\varepsilon_s A}{W(V_A)} = \frac{C_{j0}}{(1 - V_A/V_{\text{bi}})^m}, \qquad C_d = \frac{1}{2}\tau_p g_d = \frac{\tau_p I_D}{2\eta V_T} \;\;(\text{long diode; } \tau_T g_d \text{ with SPICE } \tau_T = \tau_p/2), \qquad i_D(t) = \frac{Q_p(t)}{\tau_p} + \frac{dQ_p}{dt}$$
* **Schottky Barrier & Heterojunctions:**
  $$q\Phi_{Bn} = q(\Phi_m - \chi), \qquad I = A A^* T^2 \exp\left(-\frac{q\Phi_{Bn}}{k_B T}\right)\left(e^{qV_A / \eta k_B T} - 1\right), \qquad \Delta E_c = q(\chi_1 - \chi_2),\quad \Delta E_g = \Delta E_c + \Delta E_v$$
* **Photodiodes, Solar Cells & Lasers:**
  $$\mathcal{R} = \frac{I_L}{P_{\text{opt}}} = \frac{\eta_{\text{ext}} q \lambda}{hc}, \qquad V_{\text{oc}} = \frac{\eta k_B T}{q}\ln\left(\frac{I_{\text{sc}}}{I_0} + 1\right), \qquad \text{FF} = \frac{I_m V_m}{I_{\text{sc}} V_{\text{oc}}}, \qquad \Gamma g_{\text{th}} = \alpha_i + \frac{1}{2L}\ln\left(\frac{1}{R_1 R_2}\right)$$

---

## 5. Bipolar Junction Transistors (BJT & HBT)

* **Current Gains & Leakage:**
  $$\gamma = \frac{I_{nE}}{I_{nE} + I_{pE}} \approx \frac{1}{1 + \frac{D_E N_{AB} W_B}{D_B N_{DE} L_E}}, \qquad \alpha_T = \frac{1}{\cosh(W_B/L_B)} \approx 1 - \frac{W_B^2}{2L_B^2}, \qquad \alpha_F = \gamma \alpha_T, \qquad \beta_F = \frac{\alpha_F}{1 - \alpha_F}$$
  $$I_{CEO} = (\beta_F + 1)I_{CBO}, \qquad BV_{CEO} = \frac{BV_{CBO}}{(\beta_F)^{1/m}}$$
* **Active-Mode Currents, Early Effect & High-Frequency Small-Signal:**
  $$I_C = I_S e^{q V_{BE}/k_B T}\left(1 + \frac{V_{CE}}{V_A}\right), \qquad g_m = \frac{I_C}{V_T}, \qquad r_\pi = \frac{\beta_0}{g_m}, \qquad r_o = \frac{V_A}{I_C}, \qquad \tau_F = \frac{W_B^2}{2D_B}$$
  $$f_T = \frac{g_m}{2\pi(C_\pi + C_\mu)} = \frac{1}{2\pi \tau_{ec}}, \qquad f_{\max} = \sqrt{\frac{f_T}{8\pi r_b C_{jc}}}$$

---

## 6. MOS Capacitor, MOSFET, JFET & Power Devices

* **MOS Electrostatics & Threshold Voltage ($n$-Channel):**
  $$\phi_F = \frac{k_B T}{q}\ln\left(\frac{N_a}{n_i}\right), \qquad W_{d,\max} = \sqrt{\frac{4\varepsilon_s \phi_F}{q N_a}}, \qquad V_{\text{FB}} = \Phi_{ms} - \frac{Q_{\text{ox}}}{C_{\text{ox}}}, \qquad C_{\text{ox}} = \frac{\varepsilon_{\text{ox}}}{t_{\text{ox}}}$$
  $$V_{T0} = V_{\text{FB}} + 2\phi_F + \frac{\sqrt{4q\varepsilon_s N_a \phi_F}}{C_{\text{ox}}}, \qquad V_T(V_{SB}) = V_{T0} + \gamma\left(\sqrt{2\phi_F + V_{SB}} - \sqrt{2\phi_F}\right), \qquad \gamma = \frac{\sqrt{2q\varepsilon_s N_a}}{C_{\text{ox}}}$$
* **MOSFET Square-Law $I\text{-}V$, Subthreshold Swing & Cutoff Frequency:**
  $$I_{D,\text{lin}} = \mu_n C_{\text{ox}}\frac{W}{L}\left[(V_{GS} - V_T)V_{DS} - \frac{1}{2}V_{DS}^2\right], \qquad I_{D,\text{sat}} = \frac{1}{2}\mu_n C_{\text{ox}}\frac{W}{L}(V_{GS} - V_T)^2 (1 + \lambda V_{DS})$$
  $$I_{D,\text{sat,vel}} \approx W C_{\text{ox}} v_{\text{sat}}(V_{GS} - V_T), \qquad SS = n \cdot 2.303 V_T \ge 60\text{ mV/dec}, \qquad f_T = \frac{g_m}{2\pi(C_{gs} + C_{gd})}$$
* **Nanoscale Scaling & Natural Length:**
  $$\text{EOT} = \frac{3.9}{\kappa_{\text{high-}\kappa}} t_{\text{high-}\kappa}, \qquad \lambda = \sqrt{\frac{\varepsilon_s}{N_{\text{gates}} \varepsilon_{\text{ox}}} t_s t_{\text{ox}}} \quad (L_g \ge 5\text{–}6\,\lambda)$$
* **JFET / MESFET Shockley Equation & Power Baliga FOM:**
  $$I_{D,\text{sat}} = I_{DSS}\left(1 - \frac{V_{GS}}{V_P}\right)^2, \qquad g_{m0} = -\frac{2 I_{DSS}}{V_P}, \qquad R_{\text{on,sp}} = \frac{4 V_{\text{BR}}^2}{\varepsilon_s \mu_n \mathcal{E}_{\text{crit}}^3} = \frac{4 V_{\text{BR}}^2}{\text{BFOM}}$$

---

## 7. IC Fabrication & Device Electronic Noise

* **Deal-Grove Oxidation & Fick's Diffusion:**
  $$x_o^2 + A x_o = B(t + \tau), \qquad C_{\text{const}}(x, t) = C_s\,\text{erfc}\left(\frac{x}{2\sqrt{Dt}}\right), \qquad C_{\text{lim}}(x, t) = \frac{Q_0}{\sqrt{\pi Dt}}\exp\left(-\frac{x^2}{4Dt}\right)$$
* **Rayleigh Lithography & Yield:**
  $$R = k_1 \frac{\lambda}{\text{NA}}, \qquad \text{DOF} = k_2 \frac{\lambda}{\text{NA}^2}, \qquad Y_{\text{Poisson}} = e^{-A D_0}$$
* **Device Noise Power Spectral Densities:**
  * **Thermal (Johnson-Nyquist):** $\overline{v_n^2} = 4 k_B T R\,\Delta f$ (Resistor); $\quad \overline{i_{nd}^2} = 4 k_B T \gamma_n g_m\,\Delta f$ (MOSFET channel)
  * **Shot Noise:** $\overline{i_n^2} = 2 q I\,\Delta f$ (PN/Schottky junctions, BJT collector/base currents)
  * **Flicker ($1/f$) Noise:** $\overline{v_{ng}^2} = \frac{K_F}{C_{\text{ox}}^2 W L\, f}\Delta f$

---

[[INDEX|← Syllabus]] | [[01-Crystal-Properties-and-Growth-of-Semiconductors|Chapter 1]] | [[18-Device-Modeling-and-Characterization|Chapter 18]]