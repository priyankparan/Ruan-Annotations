---
subject: "Solid State Electronic Devices"
topic: 6
status: complete
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[05-Excess-Carriers-in-Semiconductors|← Previous]] | [[07-Metal-Semiconductor-Junctions-and-Heterojunctions|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 6. PN Junctions

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((PN Junctions))
    Fabrication of PN Junctions
      Thermal Oxidation
      Solid-State Diffusion and RTP
      Ion Implantation
      CVD Photolithography Etching Metallization
    Equilibrium Electrostatics
      Built-In Contact Potential Vbi
      Constant Fermi Level
      Space-Charge Depletion Layer
      Electric Field and Potential Profiles
      Depletion Width W
      Abrupt One-Sided Linearly Graded
    Forward and Reverse Bias
      Qualitative Barrier Modulation
      Law of the Junction Injection
      Minority Carrier Profiles
      Quasi-Fermi Levels Under Bias
      Reverse Bias Depletion Expansion
    Current-Voltage Characteristics
      Shockley Ideal Diode Equation
      Reverse Saturation Current I0
      Long vs Short Diode
      Temperature Dependence
      Recombination High-Injection Rs Ideality
      Static and Dynamic Resistance
    Reverse-Bias Breakdown
      Zener Quantum Tunneling
      Avalanche Impact Ionization
      Breakdown Voltage vs Doping
      Junction Curvature Edge Effects
    Transient and AC Behavior
      Stored Charge and Reverse Recovery
      Depletion Capacitance Cj
      Diffusion Capacitance Cd
      Varactor and Small-Signal Model
    Deviations and Charge Control
      Depletion Recombination and Ohmic Drops
      Surface Passivation
      Charge-Control Equation and Transit Time
```

---

## 6.1 Fabrication of PN Junctions

A $p\text{-}n$ junction is not formed by mechanically pressing two separate crystals together (which would create a defective grain boundary), but by selectively introducing donor and acceptor impurities into a single continuous semiconductor crystal using planar semiconductor manufacturing processes.

### 6.1.1 Thermal oxidation

In silicon technology, a dense, electrically insulating layer of silicon dioxide ($\text{SiO}_2$) is grown directly on the wafer surface at $800\text{–}1200^\circ\text{C}$ to serve as a selective dopant diffusion/implantation mask and surface passivation layer:

* **Dry Oxidation:** Uses pure oxygen gas ($\text{Si (s)} + \text{O}_2\text{ (g)} \to \text{SiO}_2\text{ (s)}$), growing slowly to yield ultra-dense, high-dielectric-strength gate oxides.
* **Wet (Steam) Oxidation:** Uses water vapor ($\text{Si (s)} + 2\text{H}_2\text{O (g)} \to \text{SiO}_2\text{ (s)} + 2\text{H}_2\text{ (g)}$), growing much faster to form thick field and masking oxides ($0.3\text{–}1.0\ \mu\text{m}$). Because growing thickness $t_{\text{ox}}$ of $\text{SiO}_2$ consumes $0.44\, t_{\text{ox}}$ of underlying silicon, the $\text{Si/SiO}_2$ interface advances cleanly into the bulk crystal.

### 6.1.2 Diffusion

**Solid-state diffusion** introduces dopants through windows opened in the $\text{SiO}_2$ mask in a high-temperature furnace ($900\text{–}1150^\circ\text{C}$):

1. **Pre-deposition (Constant-Source Diffusion):** The wafer is exposed to a gaseous or liquid dopant source (e.g., $\text{POCl}_3$ for phosphorus, $\text{BBr}_3$ for boron) maintaining a fixed surface concentration $C_s$ (limited by solid solubility). Solving Fick's second law yields a **complementary error function** profile:

$$C(x, t) = C_s \, \text{erfc}\left(\frac{x}{2\sqrt{D t}}\right)$$

2. **Drive-In (Limited-Source Diffusion):** The external dopant source is removed, and the total fixed dose $Q_0$ ($\text{atoms/cm}^2$) deposited during pre-deposition is driven deeper into the wafer at elevated temperature, yielding a **Gaussian** profile:

$$C(x, t) = \frac{Q_0}{\sqrt{\pi D t}} \exp\left(-\frac{x^2}{4 D t}\right)$$

The **metallurgical junction depth** $x_j$ occurs where the diffused dopant concentration equals the background substrate concentration $C_{\text{sub}}$.

### 6.1.3 Rapid thermal processing

**Rapid Thermal Processing (RTP / RTA)** uses high-intensity tungsten-halogen lamp arrays to heat single wafers to $900\text{–}1150^\circ\text{C}$ for only $1\text{–}30\text{ seconds}$. RTP activates implanted dopants and repairs crystal damage while minimizing thermal budget ($Dt$), preventing undesired lateral and vertical dopant diffusion in shallow nanoscale junctions.

### 6.1.4 Ion implantation

**Ion implantation** is the standard modern doping technique: dopant ions (e.g., $\text{B}^+, \text{BF}_2^+, \text{P}^+, \text{As}^+$) are ionized, mass-separated by an analyzing magnet, accelerated through an electrostatic potential ($1\text{ keV}$ to several $\text{MeV}$), and raster-scanned across the wafer:

* Implanted ions stop via nuclear and electronic collisions at a controllable **projected range** $R_p$ with a statistical **straggle** $\Delta R_p$, forming a near-Gaussian profile:

$$C(x) = \frac{\Phi}{\sqrt{2\pi}\,\Delta R_p}\exp\left[-\frac{(x - R_p)^2}{2\Delta R_p^2}\right]$$

where $\Phi$ ($\text{ions/cm}^2$) is the implanted dose.
* **Advantages:** Precise dose control over six orders of magnitude, independent depth control via acceleration energy, low-temperature masking (photoresist can block implants), and ability to place peak doping beneath the surface. A subsequent thermal anneal is required to repair lattice displacement damage and move implanted atoms onto electrically active substitutional sites.

### 6.1.5 Chemical vapor deposition

**Chemical Vapor Deposition (CVD)**—including Low-Pressure CVD (**LPCVD**) and Plasma-Enhanced CVD (**PECVD**)—deposits dielectric films ($\text{SiO}_2$, $\text{Si}_3\text{N}_4$), polycrystalline silicon, and epitaxial layers from reacting gas-phase precursors across the wafer surface.

### 6.1.6 Photolithography

**Photolithography** transfers geometric circuit patterns from a photomask onto the wafer:

1. A light-sensitive polymer (**photoresist**) is spin-coated uniformly onto the wafer and soft-baked.
2. Ultraviolet light exposes the resist through a patterned chrome-on-quartz mask.
3. Chemical development removes exposed regions in **positive photoresist** (or unexposed regions in **negative photoresist**), leaving a protective polymer stencil for subsequent etching or ion implantation.

### 6.1.7 Etching

* **Wet Chemical Etching:** Uses liquid reagents (e.g., buffered $\text{HF}$ for $\text{SiO}_2$) to remove unmasked material. Wet etching offers high material selectivity but is generally **isotropic**, undercutting the mask edge laterally by a distance comparable to the etch depth.
* **Dry Plasma Etching / Reactive Ion Etching (RIE):** Uses energetic ions and reactive radicals generated in an RF plasma to bombard the wafer vertically, achieving **anisotropic** vertical sidewalls essential for high-density integrated circuits.

### 6.1.8 Metallization

Low-resistance metallic interconnects and ohmic contacts (historically $\text{Al}$ with $1\%\ \text{Si}$, and modern $\text{Cu}$ with $\text{Ti/TiN}$ or $\text{Ta/TaN}$ barrier liners and silicide contact interfaces) are deposited via physical vapor deposition (sputtering) or electroplating, patterned, and sintered to form reliable external device terminals.

![Figure 6.1](./assets/Figure-6.1.png)
> *Figure 6.1: Planar fabrication sequence of a diffused or ion-implanted $p\text{-}n$ junction diode showing (a) thermal oxidation, (b) photolithographic window opening, (c) selective $p$-type dopant introduction into an $n$-type substrate, and (d) contact metallization.*

---

## 6.2 Equilibrium Conditions

Consider an idealized **step (abrupt) $p\text{-}n$ junction** formed at $x = 0$ between a uniformly doped $p$-type region (acceptor concentration $N_a$ for $x < 0$) and a uniformly doped $n$-type region (donor concentration $N_d$ for $x > 0$) in **thermal equilibrium** ($V_A = 0$, $I = 0$, uniform temperature $T$).

### 6.2.1 Contact potential

Before the $p$ and $n$ regions are joined, the $n$-side has a huge concentration of electrons ($n_{n0} \approx N_d$) and higher Fermi level, whereas the $p$-side has a huge concentration of holes ($p_{p0} \approx N_a$) and lower Fermi level. When joined:

1. Electrons diffuse from the $n$-side into the $p$-side, and holes diffuse from the $p$-side into the $n$-side.
2. Leaving behind uncompensated, immobile **positively charged donor ions ($+q N_d$)** on the $n$-side ($0 < x < x_n$) and **negatively charged acceptor ions ($-q N_a$)** on the $p$-side ($-x_p < x < 0$).
3. This uncovered dipole of fixed space charge creates an internal **built-in electric field $\mathcal{E}(x)$** pointing from the $n$-side to the $p$-side ($-x$ direction), which opposes further majority-carrier diffusion.
4. Equilibrium is reached when the inward drift current induced by $\mathcal{E}(x)$ exactly cancels the outward diffusion current for both electrons and holes ($J_n = 0$ and $J_p = 0$), establishing a **built-in potential barrier (contact potential)** $V_{\text{bi}}$ (also denoted $V_0$) across the junction.

**Derivation of Built-In Potential $V_{\text{bi}}$:**
From the equilibrium condition $J_p(x) = q p(x)\mu_p \mathcal{E}(x) - q D_p \frac{dp(x)}{dx} = 0$, substituting $\mathcal{E}(x) = -\frac{d\psi}{dx}$ and the Einstein relation $\frac{D_p}{\mu_p} = \frac{k_B T}{q} = V_T$:

$$-q p(x) \mu_p \frac{d\psi}{dx} = q \left(V_T \mu_p\right) \frac{dp}{dx} \implies d\psi = -V_T \frac{dp}{p}$$

Integrating across the transition region from the neutral $p$-side ($x = -x_p$, where $\psi = \psi_p$ and $p = p_{p0} \approx N_a$) to the neutral $n$-side ($x = +x_n$, where $\psi = \psi_n$ and $p = p_{n0} = n_i^2 / N_d$):

$$V_{\text{bi}} \equiv \psi_n - \psi_p = -V_T \int_{p_{p0}}^{p_{n0}} \frac{dp}{p} = V_T \ln\left(\frac{p_{p0}}{p_{n0}}\right) = \frac{k_B T}{q} \ln\left(\frac{N_a N_d}{n_i^2}\right)$$

Equivalently, from the energy band alignment: $q V_{\text{bi}} = E_{Fn,\text{isolated}} - E_{Fp,\text{isolated}} = (E_i - E_{Fp}) + (E_{Fn} - E_i) = k_B T \ln\left(\frac{N_a}{n_i}\right) + k_B T \ln\left(\frac{N_d}{n_i}\right)$.

### 6.2.2 Equilibrium Fermi levels

In thermal equilibrium, the Fermi level $E_F$ must be **spatially constant** across the entire $p\text{-}n$ structure ($\frac{dE_F}{dx} = 0$). Because $E_F$ sits near $E_v$ in the neutral $p$-region and near $E_c$ in the neutral $n$-region, aligning $E_F$ forces the conduction band $E_c(x)$, intrinsic level $E_i(x)$, and valence band $E_v(x)$ to bend upward by $q V_{\text{bi}}$ from the $n$-side to the $p$-side.

### 6.2.3 Space charge at a junction

Under the **depletion (space-charge) approximation**, mobile electrons and holes are assumed to be completely swept out of the transition region $-x_p < x < x_n$ (the **depletion region**), while the bulk regions outside ($x < -x_p$ and $x > x_n$) remain strictly **quasi-neutral** ($\rho_v = 0$, $\mathcal{E} = 0$). Thus, the volumetric space-charge density $\rho_v(x)$ is a piecewise-constant step function:

$$\rho_v(x) = \begin{cases} 0, & x < -x_p \\ -q N_a, & -x_p < x < 0 \\ +q N_d, & 0 < x < x_n \\ 0, & x > x_n \end{cases}$$

Overall **space-charge neutrality** of the dipole requires total negative acceptor charge on the $p$-side to equal total positive donor charge on the $n$-side:

$$q N_a x_p A = q N_d x_n A \qquad \Longrightarrow \qquad N_a x_p = N_d x_n$$

### 6.2.4 Electric field and potential profile

Integrating 1D **Poisson's equation** $\frac{d\mathcal{E}}{dx} = \frac{\rho_v(x)}{\varepsilon_s}$ with boundary conditions $\mathcal{E}(-x_p) = 0$ and $\mathcal{E}(+x_n) = 0$:

* **On the $p$-side ($-x_p \le x \le 0$):**

$$\mathcal{E}(x) = \int_{-x_p}^{x} \frac{-q N_a}{\varepsilon_s}\, dx' = -\frac{q N_a}{\varepsilon_s}(x + x_p)$$

* **On the $n$-side ($0 \le x \le x_n$):**

$$\mathcal{E}(x) = \int_{x_n}^{x} \frac{q N_d}{\varepsilon_s}\, dx' = -\frac{q N_d}{\varepsilon_s}(x_n - x)$$

Continuity of $\mathcal{E}(x)$ at $x = 0$ automatically confirms $N_a x_p = N_d x_n$ and gives the **peak electric field** $\mathcal{E}_{\max}$ right at the metallurgical junction ($x = 0$):

$$\mathcal{E}_{\max} = \mathcal{E}(0) = -\frac{q N_a x_p}{\varepsilon_s} = -\frac{q N_d x_n}{\varepsilon_s}$$

Integrating $\frac{d\psi}{dx} = -\mathcal{E}(x)$ from $x = -x_p$ (choosing reference $\psi(-x_p) = 0$) yields a piecewise-parabolic **electrostatic potential profile** $\psi(x)$:

$$\psi(x) = \begin{cases} 0, & x \le -x_p \\ \dfrac{q N_a}{2\varepsilon_s}(x + x_p)^2, & -x_p \le x \le 0 \\ V_{\text{bi}} - \dfrac{q N_d}{2\varepsilon_s}(x_n - x)^2, & 0 \le x \le x_n \\ V_{\text{bi}}, & x \ge x_n \end{cases}$$

Evaluating the total potential drop across the triangular electric field distribution (area under $-\mathcal{E}(x)$) relates $V_{\text{bi}}$ directly to $\mathcal{E}_{\max}$ and total depletion width $W = x_p + x_n$:

$$V_{\text{bi}} = -\int_{-x_p}^{x_n} \mathcal{E}(x)\, dx = \frac{1}{2} |\mathcal{E}_{\max}| (x_p + x_n) = \frac{1}{2} |\mathcal{E}_{\max}| W$$

### 6.2.5 Depletion width

Substituting $|\mathcal{E}_{\max}| = \frac{q N_a x_p}{\varepsilon_s}$ and $x_p = \frac{N_d}{N_a + N_d} W$ into $V_{\text{bi}} = \frac{1}{2}|\mathcal{E}_{\max}| W$:

$$V_{\text{bi}} = \frac{q}{2\varepsilon_s}\left(\frac{N_a N_d}{N_a + N_d}\right) W^2$$

Solving for the **equilibrium depletion width $W_0$** and its individual penetration depths $x_{p0}$ and $x_{n0}$:

$$W_0 = x_{p0} + x_{n0} = \sqrt{\frac{2\varepsilon_s V_{\text{bi}}}{q}\left(\frac{1}{N_a} + \frac{1}{N_d}\right)} = \sqrt{\frac{2\varepsilon_s V_{\text{bi}}}{q}\left(\frac{N_a + N_d}{N_a N_d}\right)}$$

$$x_{p0} = \frac{N_d}{N_a + N_d} W_0 = \sqrt{\frac{2\varepsilon_s V_{\text{bi}}}{q}\frac{N_d}{N_a(N_a + N_d)}}, \qquad x_{n0} = \frac{N_a}{N_a + N_d} W_0 = \sqrt{\frac{2\varepsilon_s V_{\text{bi}}}{q}\frac{N_a}{N_d(N_a + N_d)}}$$

![Figure 6.2](./assets/Figure-6.2.png)
> *Figure 6.2: Equilibrium electrostatics of an abrupt $p\text{-}n$ junction showing (a) space-charge density $\rho_v(x)$, (b) triangular electric field $\mathcal{E}(x)$ peaking at $x=0$, (c) electrostatic potential $\psi(x)$ rising by $V_{\text{bi}}$, and (d) energy band diagram with constant $E_F$.*

### 6.2.6 Abrupt, one-sided, and linearly graded junctions

1. **One-Sided Abrupt Junction ($p^+ n$ or $n^+ p$):** When one side is much more heavily doped than the other (e.g., $p^+ n$ with $N_a \gg N_d$), charge balance $N_a x_p = N_d x_n$ forces $x_p \ll x_n$. Virtually the entire depletion layer extends into the **lightly doped side** ($W \approx x_n$), and the formula simplifies to:

$$W \approx \sqrt{\frac{2\varepsilon_s V_{\text{bi}}}{q N_B}}, \qquad |\mathcal{E}_{\max}| \approx \frac{q N_B W}{\varepsilon_s} = \sqrt{\frac{2 q N_B V_{\text{bi}}}{\varepsilon_s}}$$

where $N_B$ is the doping concentration of the lightly doped side.
2. **Linearly Graded Junction:** In deeply diffused junctions, the net impurity profile varies linearly across the metallurgical junction: $N_d(x) - N_a(x) = a_g x$, where $a_g$ ($\text{cm}^{-4}$) is the impurity grade constant. Integrating Poisson's equation $\frac{d\mathcal{E}}{dx} = \frac{q a_g x}{\varepsilon_s}$ across $-W/2 \le x \le W/2$ gives a **parabolic electric field** $\mathcal{E}(x) = -\frac{q a_g}{2\varepsilon_s}\left[\left(\frac{W}{2}\right)^2 - x^2\right]$, a cubic potential profile, and a **cube-root depletion width**:

$$W = \left(\frac{12 \varepsilon_s V_{\text{bi}}}{q a_g}\right)^{1/3}, \qquad V_{\text{bi}} = \frac{2 k_B T}{q}\ln\left(\frac{a_g W}{2 n_i}\right)$$

---

## 6.3 Forward- and Reverse-Biased Junctions

Applying an external DC bias voltage $V_A$ (positive terminal to $p$-side, negative terminal to $n$-side) alters the electrostatic potential barrier across the transition region from $V_{\text{bi}}$ to $V_{\text{bi}} - V_A$ (assuming negligible voltage drop across the low-resistance quasi-neutral bulk regions).

### 6.3.1 Qualitative description of current flow

* **Forward Bias ($V_A = V_F > 0$):** The external voltage opposes the built-in potential, reducing the electrostatic barrier to $V_{\text{bi}} - V_F$ and narrowing the depletion width $W$. Because the potential barrier holding back majority carriers drops exponentially, huge numbers of majority holes from the $p$-side diffuse across into the $n$-side, and majority electrons from the $n$-side diffuse into the $p$-side, producing a large **exponentially increasing forward current**.
* **Reverse Bias ($V_A = -V_R < 0$):** The external voltage reinforces the built-in potential, increasing the barrier height to $V_{\text{bi}} + V_R$ and widening the depletion region $W$. Majority-carrier diffusion across the barrier is completely suppressed. Only thermally generated minority carriers within a diffusion length of the depletion edges (or generated inside the depletion region) are swept across by the high electric field, producing a tiny, nearly voltage-independent **reverse saturation current** $I_0$.

### 6.3.2 Carrier injection

**Derivation of the Law of the Junction (Boundary Concentrations):**
Inside the depletion region, the opposing drift and diffusion tendencies remain nearly in balance even under moderate forward bias, meaning the quasi-Fermi levels $E_{Fn}$ and $E_{Fp}$ remain virtually **flat** across the depletion region ($-x_p \le x \le x_n$) and separate by the applied bias energy $E_{Fn} - E_{Fp} = q V_A$. Using $n p = n_i^2 \exp\left(\frac{E_{Fn} - E_{Fp}}{k_B T}\right)$ at the depletion boundaries $x = -x_p$ and $x = +x_n$:

$$n(-x_p) p(-x_p) = n_i^2 e^{q V_A / k_B T}, \qquad n(x_n) p(x_n) = n_i^2 e^{q V_A / k_B T}$$

Under **low-level injection**, majority carrier concentrations at the edges remain unchanged from equilibrium ($p(-x_p) \approx p_{p0} \approx N_a$ and $n(x_n) \approx n_{n0} \approx N_d$). Dividing through gives the **Law of the Junction** for minority carrier concentrations right at the depletion edges:

$$n(-x_p) = \frac{n_i^2}{N_a} e^{q V_A / k_B T} = n_{p0} e^{q V_A / k_B T}, \qquad p(x_n) = \frac{n_i^2}{N_d} e^{q V_A / k_B T} = p_{n0} e^{q V_A / k_B T}$$

Subtracting the equilibrium minority concentrations ($n_{p0}$ and $p_{n0}$) yields the **excess minority carrier concentrations injected at the depletion boundaries**:

$$\Delta n_p(-x_p) = n(-x_p) - n_{p0} = n_{p0}\left(e^{q V_A / k_B T} - 1\right)$$

$$\Delta p_n(x_n) = p(x_n) - p_{n0} = p_{n0}\left(e^{q V_A / k_B T} - 1\right)$$

> [!important] Key Fact
> The Law of the Junction holds for **both** forward bias ($V_A > 0$, where $\Delta n_p(-x_p) > 0$ and $\Delta p_n(x_n) > 0$) and reverse bias ($V_A < 0$, where $e^{q V_A / k_B T} \to 0$, extracting minority carriers down to $n(-x_p) \to 0$ and $p(x_n) \to 0$, so $\Delta n_p(-x_p) \approx -n_{p0}$ and $\Delta p_n(x_n) \approx -p_{n0}$).

### 6.3.3 Minority carrier distributions

In the field-free quasi-neutral $n$-region ($x \ge x_n$) and $p$-region ($x \le -x_p$), injected excess minority carriers obey the steady-state **minority carrier diffusion equations**:

$$\frac{d^2 (\Delta p_n)}{dx^2} - \frac{\Delta p_n}{L_p^2} = 0 \quad (x \ge x_n), \qquad \frac{d^2 (\Delta n_p)}{dx^2} - \frac{\Delta n_p}{L_n^2} = 0 \quad (x \le -x_p)$$

For a **long diode** (neutral region widths $W_n \gg L_p$ and $W_p \gg L_n$, so excess carriers decay to zero at the ohmic contacts), applying the boundary conditions $\Delta p_n(x_n) = p_{n0}(e^{q V_A/k_B T} - 1)$ and $\Delta n_p(-x_p) = n_{p0}(e^{q V_A/k_B T} - 1)$ gives exponential decay profiles:

$$\Delta p_n(x) = p_{n0}\left(e^{q V_A / k_B T} - 1\right) e^{-(x - x_n)/L_p} \qquad (x \ge x_n)$$

$$\Delta n_p(x) = n_{p0}\left(e^{q V_A / k_B T} - 1\right) e^{(x + x_p)/L_n} \qquad (x \le -x_p)$$

### 6.3.4 Quasi-Fermi levels under bias

Under applied bias $V_A$:
* Inside the depletion region ($-x_p \le x \le x_n$), $E_{Fn}$ and $E_{Fp}$ remain nearly constant and separated by $E_{Fn} - E_{Fp} = q V_A$ ($E_{Fn} > E_{Fp}$ under forward bias; $E_{Fn} < E_{Fp}$ under reverse bias).
* Outside the depletion region in the neutral bulk, the minority quasi-Fermi level decays exponentially over a diffusion length $L_p$ (or $L_n$) back toward the flat majority quasi-Fermi level as excess minority carriers recombine.

![Figure 6.3](./assets/Figure-6.3.png)
> *Figure 6.3: Energy band diagrams, quasi-Fermi levels ($E_{Fn}, E_{Fp}$), and minority carrier distributions under (a) forward bias ($V_A > 0$, barrier lowered to $V_{\text{bi}} - V_A$, exponential injection) and (b) reverse bias ($V_A < 0$, barrier raised to $V_{\text{bi}} + |V_A|$, minority extraction).*

### 6.3.5 Reverse bias and depletion width change

Replacing $V_{\text{bi}}$ with $V_{\text{bi}} - V_A$ in the depletion electrostatics yields the bias-dependent **depletion width $W(V_A)$** and **peak electric field $\mathcal{E}_{\max}(V_A)$**:

$$W(V_A) = \sqrt{\frac{2\varepsilon_s (V_{\text{bi}} - V_A)}{q}\left(\frac{1}{N_a} + \frac{1}{N_d}\right)}, \qquad |\mathcal{E}_{\max}(V_A)| = \frac{2(V_{\text{bi}} - V_A)}{W(V_A)}$$

Under reverse bias ($V_A = -V_R < 0$), $V_{\text{bi}} - V_A = V_{\text{bi}} + V_R$, so both $W$ and $|\mathcal{E}_{\max}|$ increase as $\sqrt{V_{\text{bi}} + V_R}$.

---

## 6.4 Current-Voltage Characteristics

### 6.4.1 Ideal diode equation

**Derivation of the Shockley Ideal Diode Equation:**
Assuming (1) the depletion approximation with abrupt boundaries, (2) Boltzmann non-degenerate statistics, (3) low-level injection, and (4) **zero generation-recombination inside the depletion region** so electron and hole currents are individually continuous across $-x_p \le x \le x_n$, the total diode current $I$ equals the sum of the minority hole diffusion current injected at $x = x_n$ and the minority electron diffusion current injected at $x = -x_p$:

$$J = J_p(x_n) + J_n(-x_p)$$

Differentiating the exponential minority carrier profiles from Section 6.3.3:

$$J_p(x_n) = -q D_p \left.\frac{d(\Delta p_n)}{dx}\right|_{x = x_n} = -q D_p \left[-\frac{p_{n0}}{L_p}\left(e^{q V_A / k_B T} - 1\right)\right] = \frac{q D_p p_{n0}}{L_p}\left(e^{q V_A / k_B T} - 1\right)$$

$$J_n(-x_p) = +q D_n \left.\frac{d(\Delta n_p)}{dx}\right|_{x = -x_p} = +q D_n \left[+\frac{n_{p0}}{L_n}\left(e^{q V_A / k_B T} - 1\right)\right] = \frac{q D_n n_{p0}}{L_n}\left(e^{q V_A / k_B T} - 1\right)$$

*(Note that as minority diffusion current decays exponentially away from the junction due to recombination, majority drift current increases correspondingly so total current $J(x) = J_n(x) + J_p(x)$ remains strictly constant at every cross-section $x$!)*

Multiplying by junction cross-sectional area $A$ gives the **Shockley ideal diode equation**:

$$I = I_0 \left[\exp\left(\frac{q V_A}{k_B T}\right) - 1\right] = I_0 \left[\exp\left(\frac{V_A}{V_T}\right) - 1\right]$$

### 6.4.2 Reverse saturation current

The **reverse saturation current** $I_0$ (also denoted $I_S$) is given by:

$$I_0 = q A \left(\frac{D_p p_{n0}}{L_p} + \frac{D_n n_{p0}}{L_n}\right) = q A n_i^2 \left(\frac{D_p}{L_p N_d} + \frac{D_n}{L_n N_a}\right)$$

* For an asymmetric $p^+ n$ junction ($N_a \gg N_d$), the second term is negligible, so current is carried almost exclusively by holes injected from the heavily doped $p^+$ side into the lightly doped $n$ side: $I_0 \approx \frac{q A D_p n_i^2}{L_p N_d}$.
* Because $n_i^2$ is tiny in $\text{Si}$ ($\sim 10^{20}\text{ cm}^{-6}$ at $300\text{ K}$), ideal $I_0$ is on the order of $10^{-15}\text{–}10^{-12}\text{ A}$.

### 6.4.3 Long-diode and short-diode approximations

* **Long Diode ($W_n \gg L_p$ and $W_p \gg L_n$):** Excess minority carriers recombine completely before reaching the ohmic contacts, yielding $I_0 = q A n_i^2 \left(\frac{D_p}{L_p N_d} + \frac{D_n}{L_n N_a}\right)$.
* **Short (Narrow-Base) Diode ($W_n \ll L_p$ and $W_p \ll L_n$):** In modern IC junctions, the neutral region thickness $W_n$ between the depletion edge and the ohmic contact is much shorter than the diffusion length $L_p$. Solving the diffusion equation with $\Delta p_n(x_n + W_n) = 0$ yields a linear excess carrier profile with constant slope $-\Delta p_n(x_n)/W_n$ (replacing $L_p \to W_n$ and $L_n \to W_p$):

$$I_{0,\text{short}} = q A n_i^2 \left(\frac{D_p}{W_n N_d} + \frac{D_n}{W_p N_a}\right)$$

Because $W_n < L_p$, a short diode exhibits a **larger** saturation current $I_0$ and **zero bulk recombination** (all injected carriers reach the contact).

### 6.4.4 Temperature dependence

Because $I_0 \propto n_i^2(T) \propto T^3 \exp\left(-\frac{E_g}{k_B T}\right)$, the reverse saturation current is strongly temperature-sensitive:
* Differentiating $\ln I_0$ gives $\frac{1}{I_0}\frac{dI_0}{dT} \approx \frac{3}{T} + \frac{E_g}{k_B T^2} \approx 0.15\text{ K}^{-1}$ in $\text{Si}$ at $300\text{ K}$, meaning **$I_0$ approximately doubles every $5^\circ\text{C}$** (or increases by $\sim 10\times$ every $15^\circ\text{C}$; including surface leakage, practical reverse current doubles roughly every $8\text{–}10^\circ\text{C}$).
* **Forward Voltage Temperature Coefficient:** At a fixed forward current $I \gg I_0$, $V_F = \frac{k_B T}{q}\ln\left(\frac{I}{I_0}\right)$. Differentiating with respect to $T$ at constant $I$ yields:

$$\left.\frac{dV_F}{dT}\right|_{I=\text{const}} = -\frac{E_{g0}/q - V_F}{T} - \frac{3 k_B}{q} \approx -1.8\text{ to }-2.2\text{ mV/K}\quad (\text{for Si})$$

This predictable negative temperature coefficient enables silicon diodes and base-emitter junctions to serve as accurate integrated temperature sensors.

### 6.4.5 Generation-recombination currents

Real $p\text{-}n$ junctions depart from the Shockley equation due to **SRH trap-assisted generation and recombination inside the depletion region**:

1. **Reverse-Bias Space-Charge Generation Current ($I_{\text{gen}}$):** Under reverse bias ($n, p \ll n_i$ inside $W$), mid-gap SRH traps emit electron-hole pairs at rate $U_{\text{SRH}} \approx -\frac{n_i}{\tau_{n0} + \tau_{p0}} = -\frac{n_i}{2\tau_g}$. Integrating over the depletion volume $A \cdot W(V_R)$ yields:

$$I_{\text{gen}} = \frac{q A n_i W(V_R)}{2\tau_g} \propto \sqrt{V_{\text{bi}} + V_R}$$

In silicon at $300\text{ K}$, $I_{\text{gen}}$ is orders of magnitude larger than the ideal diffusion saturation current $I_0$, explaining why real silicon reverse current is larger than $I_0$ and increases gradually with $\sqrt{V_R}$ rather than saturating completely flat.
2. **Low-Forward-Bias Space-Charge Recombination Current ($I_{\text{rec}}$):** At small forward biases ($V_F \lesssim 0.4\text{ V}$ in $\text{Si}$), injected electrons and holes recombine via mid-gap traps inside the depletion region ($n p = n_i^2 e^{q V_F / k_B T} \implies n \approx p \approx n_i e^{q V_F / (2 k_B T)}$ at the crossover plane), producing a recombination current scaling with $\exp\left(\frac{q V_F}{2 k_B T}\right)$:

$$I_{\text{rec}} = \frac{q A n_i W}{2\tau_r}\exp\left(\frac{q V_F}{2 k_B T}\right)$$

### 6.4.6 High-injection effects

At large forward biases where injected minority carrier concentration becomes comparable to the background majority doping ($\Delta p_n(x_n) \gtrsim N_d$), charge neutrality requires majority carrier concentration to rise alongside minority carriers ($n \approx p \approx n_i e^{q V_F / (2 k_B T)}$). Consequently, the forward current slope transitions from $\exp(q V_F / k_B T)$ back to $\exp(q V_F / 2 k_B T)$ (**Webster / high-injection effect**).

### 6.4.7 Series resistance effects

At very high forward currents, the ohmic voltage drop $I R_s$ across the neutral $p$- and $n$-bulk regions and metal contacts becomes significant, reducing the actual voltage across the metallurgical junction to $V_j = V_A - I R_s$ and causing the $\ln(I)$ versus $V_A$ curve to bend downward (roll over) into a linear ohmic asymptote.

### 6.4.8 Non-ideality factor

Combining diffusion and depletion-recombination currents into a single empirical expression introduces the **ideality (emission) factor** $\eta$ (or $n$, typically $1 \le \eta \le 2$):

$$I = I_0 \left[\exp\left(\frac{q (V_A - I R_s)}{\eta k_B T}\right) - 1\right]$$

* $\eta \approx 1$: Diffusion-dominated current (moderate forward bias in well-passivated $\text{Si}$).
* $\eta \approx 2$: Depletion-region SRH recombination (very low forward bias) or high-level injection.

![Figure 6.4](./assets/Figure-6.4.png)
> *Figure 6.4: Practical $p\text{-}n$ junction $I\text{-}V$ characteristics: (a) linear $I\text{-}V$ curve showing forward turn-on, reverse leakage, and breakdown, and (b) semi-log $\ln I$ versus $V_F$ plot highlighting the $\eta \approx 2$ recombination region, $\eta \approx 1$ ideal diffusion region, high-injection roll-off, and series-resistance $I R_s$ bending.*

### 6.4.9 Diode static and dynamic resistance

* **Static (DC) Resistance:** $R_{\text{DC}} = \frac{V_D}{I_D}$ at a DC operating point $(V_D, I_D)$.
* **Dynamic (Small-Signal AC) Resistance ($r_d$):** Differentiating $I = I_0 (e^{V_D / (\eta V_T)} - 1)$ with respect to $V_D$ at a forward bias $I_D \gg I_0$ gives the small-signal conductance $g_d$ and resistance $r_d$:

$$g_d = \left.\frac{dI}{dV_D}\right|_{Q} = \frac{I_D + I_0}{\eta V_T} \approx \frac{I_D}{\eta V_T} \qquad \Longrightarrow \qquad r_d = \frac{1}{g_d} = \frac{\eta V_T}{I_D}$$

At $300\text{ K}$ with $\eta = 1$, $r_d \approx \frac{25.9\text{ mV}}{I_D(\text{mA})}\ \Omega$.

---

## 6.5 Reverse-Bias Breakdown

When the reverse-bias voltage $V_R$ exceeds a critical **breakdown voltage** $V_{\text{BR}}$, reverse current increases abruptly by orders of magnitude while junction voltage remains nearly clamped at $V_{\text{BR}}$. Breakdown itself is non-destructive provided external circuit resistance limits power dissipation $P = V_{\text{BR}} I_R$ below the thermal destruction threshold. Two distinct physical mechanisms cause reverse breakdown:

### 6.5.1 Zener breakdown

**Zener breakdown** occurs in **heavily doped $p^+ n^+$ junctions** ($N_a, N_d \gtrsim 10^{18}\text{ cm}^{-3}$) where the depletion width $W$ is extremely narrow ($W \lesssim 10\text{ nm}$) and the peak electric field exceeds $|\mathcal{E}_{\max}| \gtrsim 10^6\text{ V/cm}$ at low reverse voltages ($V_{\text{BR}} \lesssim 4\text{–}5\text{ V}$ in $\text{Si}$):

* Under strong reverse bias, the conduction band on the $n$-side is pulled down opposite the filled valence band on the $p$-side across a thin triangular barrier of width $d = E_g / (q |\mathcal{E}|) < 10\text{ nm}$.
* Valence electrons on the $p$-side **quantum-mechanically tunnel** directly through the forbidden band gap into empty conduction-band states on the $n$-side without acquiring kinetic energy from the field.
* **Temperature Coefficient:** Because band gap $E_g(T)$ decreases with rising temperature, tunneling barrier height shrinks, so **Zener breakdown voltage decreases with temperature** ($\frac{dV_{\text{BR}}}{dT} < 0$).

### 6.5.2 Avalanche breakdown

**Avalanche breakdown** dominates in **lightly to moderately doped junctions** ($V_{\text{BR}} \gtrsim 6\text{ V}$ in $\text{Si}$) where the depletion region is too wide for direct band-to-band tunneling:

1. Thermally generated carriers entering the high-field depletion region are accelerated to high kinetic energies ($> E_g$) between phonon collisions.
2. When an energetic carrier collides with the crystal lattice, it breaks a covalent bond and creates a new electron-hole pair—a process called **impact ionization**.
3. The newly created electron and hole are themselves accelerated in opposite directions and generate additional electron-hole pairs, triggering a self-sustaining **carrier multiplication cascade**.

### 6.5.3 Impact ionization and ionization coefficients

The **electron ionization coefficient** $\alpha_n$ ($\text{cm}^{-1}$) and **hole ionization coefficient** $\alpha_p$ ($\text{cm}^{-1}$) represent the number of electron-hole pairs generated per unit distance traveled by an electron or hole, increasing exponentially with electric field ($\alpha \propto \exp(-b/|\mathcal{E}|)$).

For equal ionization rates ($\alpha_n = \alpha_p = \alpha$), a single carrier entering a depletion region of width $W$ produces a **multiplication factor** $M$:

$$M = \frac{I}{I_{\text{prim}}} = \frac{1}{1 - \int_0^W \alpha(\mathcal{E}(x))\, dx} \approx \frac{1}{1 - (V_R / V_{\text{BR}})^m}$$

where $m \approx 3\text{–}6$. **Avalanche breakdown** occurs when the ionization integral reaches unity ($\int_0^W \alpha\, dx = 1$), causing $M \to \infty$.

* **Temperature Coefficient:** As temperature rises, increased lattice phonon scattering shortens the mean free path between collisions, requiring a higher electric field (and higher voltage) for carriers to reach impact-ionization threshold energy. Thus, **avalanche breakdown voltage increases with temperature** ($\frac{dV_{\text{BR}}}{dT} > 0$). *(Around $V_{\text{BR}} \approx 5\text{–}6\text{ V}$ in $\text{Si}$, Zener and avalanche mechanisms coexist and their opposite temperature coefficients nearly cancel, producing zero-temperature-coefficient voltage reference diodes!)*

### 6.5.4 Breakdown voltage versus doping

In a one-sided abrupt junction, avalanche breakdown occurs when the peak electric field reaches the material's **critical breakdown field** $\mathcal{E}_{\text{crit}}$ ($\approx 3\text{–}5 \times 10^5\text{ V/cm}$ in $\text{Si}$, weakly dependent on doping). Setting $|\mathcal{E}_{\max}| = \sqrt{\frac{2 q N_B (V_{\text{bi}} + V_{\text{BR}})}{\varepsilon_s}} = \mathcal{E}_{\text{crit}}$ yields:

$$V_{\text{BR}} \approx \frac{\varepsilon_s \mathcal{E}_{\text{crit}}^2}{2 q N_B} \propto N_B^{-3/4}$$

(including the slight decrease of $\mathcal{E}_{\text{crit}}$ at lower doping). Thus, **high-voltage power diodes require a thick, very lightly doped drift region** ($N_B \sim 10^{13}\text{–}10^{14}\text{ cm}^{-3}$).

![Figure 6.5](./assets/Figure-6.5.png)
> *Figure 6.5: Reverse-bias breakdown mechanisms: (a) band-to-band Zener tunneling in a heavily doped narrow junction, (b) impact-ionization avalanche multiplication in a wide depletion layer, and (c) avalanche breakdown voltage $V_{\text{BR}}$ versus background doping concentration $N_B$.*

### 6.5.5 Junction curvature and edge breakdown

In planar diffused/implanted junctions, dopants diffuse laterally beneath the oxide mask edge, forming a **cylindrical** (along window edges) or **spherical** (at window corners) junction profile of radius of curvature $r_j$. Electric field lines crowd around tight radii of curvature ($r_j \ll W$), intensifying the local electric field and causing premature **edge breakdown** well below the ideal parallel-plane breakdown voltage. High-voltage devices mitigate field crowding using **floating field rings**, **field plates**, or **junction termination extensions (JTE)**.

### 6.5.6 Rectifier and breakdown diodes

* **Power Rectifier Diodes:** Engineered with lightly doped drift layers and field-limiting edge terminations to sustain high reverse blocking voltages ($100\text{ V}$ to several $\text{kV}$) with minimal forward voltage drop.
* **Zener / Avalanche Regulator Diodes:** Engineered with tightly controlled doping profiles to exhibit sharp, repeatable breakdown voltages ($2.4\text{ V}$ to $200\text{ V}$) and low dynamic breakdown impedance $r_z = \Delta V_Z / \Delta I_Z$ for voltage clamping and regulation.

---

## 6.6 Transient and A-C Conditions

### 6.6.1 Time variation of stored charge

Under forward bias $V_F$, excess minority carriers are stored in the quasi-neutral regions adjacent to the depletion edges. Integrating the exponential minority hole profile $\Delta p_n(x) = \Delta p_n(x_n) e^{-(x - x_n)/L_p}$ in a long $p^+ n$ diode yields the **total stored excess minority hole charge $Q_p$**:

$$Q_p = q A \int_{x_n}^{\infty} \Delta p_n(x)\, dx = q A L_p \Delta p_n(x_n) = q A L_p p_{n0}\left(e^{q V_F / k_B T} - 1\right)$$

Comparing $Q_p$ with the forward diffusion current $I = \frac{q A D_p p_{n0}}{L_p}(e^{q V_F / k_B T} - 1)$ and using $L_p^2 = D_p \tau_p$ reveals a direct linear proportionality between stored charge and forward current:

$$Q_p = \tau_p I$$

### 6.6.2 Reverse recovery transient

When a diode conducting steady forward current $I_F$ is abruptly switched at $t = 0$ to reverse bias $-V_R$ through a series resistor $R$, it **cannot immediately block reverse current** because the stored minority charge $Q_p = \tau_p I_F$ must first be removed:

1. **Storage Phase ($0 < t < t_s$):** While excess minority concentration at the depletion edge $\Delta p_n(x_n, t)$ remains positive, the junction voltage stays slightly positive ($\sim +0.6\text{ V}$ in $\text{Si}$), clamping the reverse current at a nearly constant value $I_R \approx -V_R / R$. At $t = t_s$ (**storage time**), excess minority concentration at $x_n$ drops to zero ($\Delta p_n(x_n, t_s) = 0$), and the junction begins to support reverse voltage. Solving the transient charge-control equation gives:

$$t_s = \tau_p \ln\left(1 + \frac{I_F}{I_R}\right)$$

2. **Fall (Recovery) Phase ($t_s < t < t_s + t_f$):** Residual stored charge deeper in the bulk recombines or sweeps out while the depletion capacitance charges up to $-V_R$, causing reverse current to decay exponentially to $-I_0$ over the **fall time** $t_f$. The total **reverse recovery time** is $t_{rr} = t_s + t_f$.

![Figure 6.6](./assets/Figure-6.6.png)
> *Figure 6.6: Diode reverse-recovery switching transient showing (a) minority carrier profile collapse during storage time $t_s$ and fall time $t_f$, and (b) diode current $i_D(t)$ and voltage $v_D(t)$ waveforms during turn-off.*

### 6.6.3 Switching diodes

High-speed switching diodes minimize $t_{rr}$ by reducing minority carrier lifetime $\tau_p$ (via gold or platinum deep-trap doping in $\text{Si}$, or electron irradiation), using narrow-base short-diode geometry ($W_n \ll L_p$, where transit time $\tau_t = W_n^2 / (2 D_p) \ll \tau_p$), or using majority-carrier **Schottky barrier diodes** that eliminate minority charge storage altogether.

### 6.6.4 Capacitance of PN junctions

A $p\text{-}n$ junction exhibits two distinct small-signal capacitances associated with two separate charge-storage mechanisms:

$$C_{\text{total}} = C_j + C_d$$

### 6.6.5 Depletion (transition) capacitance

**Depletion (junction) capacitance $C_j$** arises from the incremental addition and removal of uncovered ionized dopant charge $\pm dQ_j$ at the edges of the space-charge region when applied voltage changes by $dV_A$. For an abrupt junction of area $A$:

$$C_j(V_A) = \left|\frac{dQ_j}{dV_A}\right| = \frac{\varepsilon_s A}{W(V_A)} = A \sqrt{\frac{q \varepsilon_s}{2(V_{\text{bi}} - V_A)}\left(\frac{N_a N_d}{N_a + N_d}\right)} = \frac{C_{j0}}{\left(1 - \dfrac{V_A}{V_{\text{bi}}}\right)^m}$$

where $C_{j0} = \varepsilon_s A / W_0$ is the zero-bias junction capacitance, and $m$ is the **grading coefficient** ($m = 1/2$ for an abrupt junction, $m = 1/3$ for a linearly graded junction). Notice that $C_j$ acts exactly like a parallel-plate capacitor of plate separation $W(V_A)$ and dominates under **reverse bias**.

### 6.6.6 Diffusion capacitance

**Diffusion capacitance $C_d$** arises from the modulation of **stored excess minority carrier charge** $Q_{\text{diff}} = Q_p + Q_n$ in the quasi-neutral regions under small-signal AC forward voltage variations. Solving the small-signal AC diffusion equation for a long-base $p^+n$ diode ($W_n \gg L_p$) at low frequency ($\omega\tau_p \ll 1$) gives an admittance $Y(\omega) = g_d\sqrt{1 + j\omega\tau_p} \approx g_d\left(1 + j\omega\frac{\tau_p}{2}\right)$, yielding:

$$C_d = \frac{1}{2}\tau_p g_d = \frac{\tau_p I_D}{2\eta V_T} \qquad \text{(long-base } p^+n \text{ diode)}$$

For a short-base diode ($W \ll L_p$) with DC transit time $\tau_{tr} = W^2/(2D_p)$, the small-signal AC solution gives $C_d = \frac{2}{3}\tau_{tr} g_d$. In compact (SPICE) circuit models, this geometric factor is absorbed into an effective **transit-time parameter** $\tau_T$ (e.g., $\tau_T = \tau_p/2$ for a long $p^+n$ diode) so that $C_d = \tau_T g_d = \frac{\tau_T I_D}{\eta V_T}$. Under reverse bias ($I_D \approx -I_0 \approx 0$), $C_d \approx 0$; under forward bias, $C_d$ grows **exponentially** with $V_A$ (linearly with $I_D$) and far exceeds $C_j$.

### 6.6.7 Varactor behavior

A **varactor (varicap) diode** is operated exclusively in **reverse bias** ($C_d \approx 0$), exploiting the voltage-tunable depletion capacitance $C_j(V_R) = C_{j0}(1 + V_R / V_{\text{bi}})^{-m}$ as a solid-state electronically variable capacitor in voltage-controlled oscillators (VCOs), phase-locked loops (PLLs), and RF tuning filters. Hyperabrupt doping profiles achieve $m \approx 1\text{–}2$ for wide linear frequency tuning.

### 6.6.8 Small-signal equivalent circuit of the diode

For small AC signals superimposed on a DC bias point $(I_D, V_D)$, the $p\text{-}n$ diode is modeled by its dynamic conductance $g_d = 1/r_d$ in parallel with total capacitance $C_{\text{total}} = C_j + C_d$, in series with the bulk/contact series resistance $R_s$.

![Figure 6.7](./assets/Figure-6.7.png)
> *Figure 6.7: (a) Variation of depletion capacitance $C_j$ and diffusion capacitance $C_d$ across reverse and forward bias, and (b) small-signal AC equivalent circuit of a $p\text{-}n$ junction diode.*

---

## 6.7 Deviations from the Simple Theory

### 6.7.1 Effects of contact potential on carrier injection

In the simple derivation, all applied bias $V_A$ is assumed to drop across the depletion layer. At high forward bias approaching $V_{\text{bi}}$, the barrier height $V_{\text{bi}} - V_A$ becomes small enough that drift fields extend into the quasi-neutral bulk regions, invalidating the field-free diffusion assumption and capping current growth.

### 6.7.2 Recombination and generation in the depletion region

As analyzed in Section 6.4.5, SRH traps inside the space-charge layer cause reverse current to exceed $I_0$ and grow as $\sqrt{V_{\text{bi}} + V_R}$ (space-charge generation), and produce an $\exp(q V_F / 2 k_B T)$ current branch at low forward bias (space-charge recombination).

### 6.7.3 Ohmic losses

Voltage drops across the finite resistivity of the quasi-neutral $p$- and $n$-regions and metal-semiconductor contacts introduce series resistance $R_s$, reducing junction bias to $V_j = V_A - I R_s$ at high current densities.

### 6.7.4 Graded junctions

Real junctions fabricated by diffusion or ion implantation have smooth doping gradients rather than step discontinuities, modifying the capacitance grading exponent from $m = 0.5$ toward $m = 0.33$ and introducing built-in drift fields in the quasi-neutral regions.

### 6.7.5 Surface effects and passivation

Where the metallurgical junction intersects the semiconductor surface, dangling bonds, ionic contamination, and moisture create surface leakage channels and surface recombination. Modern devices passivate junction perimeters with thermally grown $\text{SiO}_2$ and $\text{Si}_3\text{N}_4$ overcoatings to stabilize surface potential and suppress surface leakage.

---


![Figure 6.8](./assets/Figure-6.8.png)
> *Figure 6.8: Deviations from the ideal Shockley diode equation on a semi-log $\ln I$ vs. $V$ plot: recombination current, high-level injection, and series resistance $R_s$ roll-off.*

## 6.8 Charge-Control Approach

### 6.8.1 Charge-control description of diodes

Instead of solving partial differential equations in space and time during large-signal switching transients, the **charge-control model** integrates the minority carrier continuity equation $\frac{\partial (\Delta p_n)}{\partial t} = -\frac{1}{q}\frac{\partial J_p}{\partial x} - \frac{\Delta p_n}{\tau_p}$ over the entire neutral $n$-region ($x_n \le x < \infty$) for a $p^+ n$ diode:

$$q A \int_{x_n}^{\infty} \frac{\partial (\Delta p_n)}{\partial t}\, dx = A\big[J_p(x_n) - J_p(\infty)\big] - q A \int_{x_n}^{\infty} \frac{\Delta p_n}{\tau_p}\, dx$$

Recognizing $Q_p(t) = q A \int_{x_n}^{\infty} \Delta p_n(x, t)\, dx$ as the total instantaneous excess minority hole charge, $i_D(t) = A J_p(x_n, t)$ as the instantaneous terminal current (neglecting displacement current $C_j \frac{dv_D}{dt}$), and $J_p(\infty) = 0$, we obtain the fundamental **diode charge-control equation**:

$$i_D(t) = \frac{Q_p(t)}{\tau_p} + \frac{dQ_p(t)}{dt}$$

### 6.8.2 Transit time

In a **short-base diode** ($W_n \ll L_p$), the stored triangular charge $Q_p = \frac{1}{2} q A W_n \Delta p_n(x_n)$ and diffusion current $I = q A D_p \frac{\Delta p_n(x_n)}{W_n}$ are related by the **mean minority-carrier transit time** $\tau_t$ across the neutral region:

$$\tau_t = \frac{Q_p}{I} = \frac{W_n^2}{2 D_p}$$

### 6.8.3 Relation between charge and current

The charge-control equation $i(t) = \frac{Q(t)}{\tau_T} + \frac{dQ(t)}{dt}$ (where $\tau_T = \tau_p$ for a long diode or $\tau_T = \tau_t$ for a short diode) provides an immediate physical accounting of diode current:
* **Steady State ($\frac{dQ}{dt} = 0$):** Terminal current $I = Q / \tau_T$ merely supplies new carriers at the exact rate needed to replace those lost to recombination (or contact extraction).
* **Transient Switching ($\frac{dQ}{dt} \ne 0$):** Any excess terminal current above $Q/\tau_T$ directly builds up or removes stored minority charge $Q(t)$ at rate $\frac{dQ}{dt}$.

---

![Figure 6.9](./assets/Figure-6.9.png)
> *Figure 6.9: Charge-control stored minority-carrier distribution triangle $Q_p$ in the quasi-neutral $n$-region of a forward-biased $p^+n$ diode.*


[[INDEX|← Syllabus]] | [[05-Excess-Carriers-in-Semiconductors|← Previous]] | [[07-Metal-Semiconductor-Junctions-and-Heterojunctions|Next →]]