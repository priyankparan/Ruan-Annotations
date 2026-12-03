---
subject: "Solid State Electronic Devices"
topic: 2
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[01-Crystal-Properties-and-Growth-of-Semiconductors|← Previous]] | [[03-Energy-Bands-and-Charge-Carriers-in-Semiconductors|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 2. Atoms, Electrons, and Quantum Mechanics

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Atoms Electrons and Quantum Mechanics))
    Quantum Physics Foundations
      Classical Limitations
      Blackbody and Photoelectric Effect
      de Broglie Wave-Particle Duality
      Heisenberg Uncertainty Principle
    Atomic Models
      Bohr Hydrogen Model
      Quantized Levels and Spectra
      Quantum Numbers and Pauli Exclusion
      Periodic Table Configurations
    Wave Mechanics
      Time-Dependent Schrodinger Equation
      Probability Density and Normalization
      Boundary Conditions
      Time-Independent Equation
      Operators and Expectation Values
    Exact Potential Solutions
      Free Electron
      Infinite and Finite Potential Wells
      Potential Barrier and Tunneling
      Harmonic Oscillator and Hydrogen Atom
    Periodic Potentials
      Lattice Periodicity
      Bloch Theorem
      Kronig-Penney Model
      Reduced and Extended k-Space
      Brillouin Zones
    Origin of Energy Bands
      Coupled State Splitting
      Band Formation in Crystals
      sp3 Hybridization in Silicon
      Allowed and Forbidden Bands
```

---

## 2.1 Introduction to Quantum Physics

Understanding charge transport, energy bands, tunneling, and optical transitions in nanoscale semiconductor devices requires replacing Newtonian mechanics with quantum mechanics, because electron wavelengths in crystals are comparable to interatomic spacings ($\sim 0.2\text{–}0.5\text{ nm}$).

### 2.1.1 Limitations of classical mechanics

Classical Newtonian mechanics and Maxwellian electromagnetism accurately describe macroscopic objects, but fail catastrophically at atomic and solid-state length scales:

1. **Atomic Instability:** According to classical electrodynamics, an electron orbiting a positively charged nucleus undergoes continuous centripetal acceleration and must radiate electromagnetic energy continuously, causing it to spiral into the nucleus within $\sim 10^{-11}\text{ s}$ and emit a continuous spectrum rather than discrete atomic spectral lines.
2. **Blackbody Ultraviolet Catastrophe:** Classical equipartition of energy ($k_B T$ per electromagnetic mode) predicts that spectral radiance diverges as $\nu^2$ at high frequencies, contradicting experimental thermal radiation spectra.
3. **Photoelectric Emission Thresholds:** Classical wave theory predicts that increasing light intensity should always eject photoelectrons regardless of frequency, whereas experiments show zero emission below a material-specific cutoff frequency $\nu_0$.
4. **Electronic Specific Heat & Band Gaps:** Classical free-electron theory overestimates the electronic heat capacity of metals by two orders of magnitude and cannot explain why solids separate into conductors, semiconductors, and insulators.

### 2.1.2 Blackbody radiation and the photoelectric effect

* **Planck's Blackbody Quantization (1900):** Max Planck resolved the ultraviolet catastrophe by postulating that electromagnetic oscillators in a cavity wall exchange energy only in discrete quanta proportional to frequency $\nu$:

$$E = n h \nu = n \hbar \omega, \qquad n = 1, 2, 3, \dots$$

where $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$ is Planck's constant and $\hbar = \frac{h}{2\pi} = 1.055 \times 10^{-34}\text{ J}\cdot\text{s}$ is the reduced Planck constant. This yields Planck's spectral energy density distribution:

$$u(\nu, T) = \frac{8\pi h \nu^3}{c^3} \frac{1}{\exp\left(\frac{h\nu}{k_B T}\right) - 1}$$

* **Einstein's Photoelectric Effect (1905):** Albert Einstein extended quantization to light itself, proposing that electromagnetic radiation consists of discrete energy packets (**photons**) of energy $E_{\text{ph}} = h\nu$ and momentum $p_{\text{ph}} = h/\lambda$. When a photon strikes a metal surface of **work function** $q\Phi_m$ (the minimum energy required to liberate an electron from the Fermi level to vacuum), energy conservation dictates the maximum kinetic energy $K_{\max}$ of the emitted photoelectron:

$$K_{\max} = \frac{1}{2}m_0 v_{\max}^2 = h\nu - q\Phi_m$$

No electrons are emitted if $\nu < \nu_0 = q\Phi_m / h$, regardless of optical intensity.

### 2.1.3 Wave-particle duality and de Broglie wavelength

In 1924, Louis de Broglie hypothesized that wave-particle duality is universal: every particle with relativistic momentum $p$ exhibits a characteristic **de Broglie wavelength** $\lambda$:

$$\lambda = \frac{h}{p} = \frac{2\pi}{k}$$

where $k = \frac{2\pi}{\lambda}$ is the **wavenumber** (magnitude of the wavevector $\mathbf{k}$). Combining Planck's relation $E = \hbar\omega$ and de Broglie's relation $p = \hbar k$ links particle dynamics ($E, \mathbf{p}$) directly to wave propagation ($\omega, \mathbf{k}$). For a non-relativistic electron of mass $m_0$ accelerated through a potential difference $V$ (kinetic energy $E = qV = p^2 / 2m_0$):

$$\lambda = \frac{h}{\sqrt{2 m_0 E}} = \frac{h}{\sqrt{2 m_0 q V}}$$

### 2.1.4 Heisenberg uncertainty principle

Because a localized particle must be represented by a wave packet formed by superposing plane waves across a spread of wavenumbers $\Delta k$, spatial localization ($\Delta x$) and momentum precision ($\Delta p_x = \hbar \Delta k$) are Fourier-conjugate quantities that cannot both vanish simultaneously. Werner Heisenberg formalized this fundamental limit as the **Heisenberg uncertainty principle**:

$$\Delta x \, \Delta p_x \ge \frac{\hbar}{2}, \qquad \Delta y \, \Delta p_y \ge \frac{\hbar}{2}, \qquad \Delta z \, \Delta p_z \ge \frac{\hbar}{2}$$

Similarly, the spread in energy $\Delta E$ of a quantum state and its lifetime $\Delta t$ satisfy the energy-time uncertainty relation:

$$\Delta E \, \Delta t \ge \frac{\hbar}{2}$$

> [!important] Key Fact
> The uncertainty principle is an intrinsic property of quantum wave packets, not a limitation of measurement instruments. Confining an electron inside a nanoscale quantum well of width $\Delta x$ forces a minimum momentum uncertainty $\Delta p_x \ge \hbar/(2\Delta x)$, elevating its zero-point kinetic energy above the classical potential minimum.

---


![Figure 2.7](./assets/Figure-2.7.png)
> *Figure 2.7: Photoelectric threshold energy and Bohr atomic energy-level transitions ($E_n = -13.6/n^2\\text{ eV}$) emitting or absorbing discrete photons.*

## 2.2 Atomic Models

### 2.2.1 Bohr model of the hydrogen atom

In 1913, Niels Bohr combined Rutherford's nuclear atom with Planck's quantum hypothesis through four postulates for a single electron of mass $m_0$ and charge $-q$ orbiting a stationary proton of charge $+q$ in a circular orbit of radius $r$:

1. **Coulomb Centripetal Balance:** Electrostatic attraction provides the centripetal force:

$$\frac{q^2}{4\pi \varepsilon_0 r^2} = \frac{m_0 v^2}{r}$$

2. **Angular Momentum Quantization:** Only discrete stationary orbits whose orbital angular momentum $L = m_0 v r$ is an integer multiple of $\hbar$ are permitted:

$$L = m_0 v r = n \hbar, \qquad n = 1, 2, 3, \dots$$

3. **Radiationless Stationary States:** Electrons in allowed orbits do not radiate electromagnetic energy.
4. **Quantum Jumps:** Photons are emitted or absorbed only when an electron transitions between stationary states $E_i$ and $E_f$, with $h\nu = |E_i - E_f|$.

**Derivation of Allowed Radii and Energies:**
Solving the angular momentum condition for $v = \frac{n\hbar}{m_0 r}$ and substituting into the force balance gives:

$$\frac{q^2}{4\pi \varepsilon_0 r^2} = \frac{m_0}{r}\left(\frac{n\hbar}{m_0 r}\right)^2 = \frac{n^2 \hbar^2}{m_0 r^3}$$

Solving for the quantized orbit radius $r_n$:

$$r_n = \frac{4\pi \varepsilon_0 \hbar^2}{m_0 q^2} n^2 = a_0 n^2, \qquad a_0 = \frac{4\pi \varepsilon_0 \hbar^2}{m_0 q^2} \approx 0.529\text{ \AA}$$

where $a_0$ is the **Bohr radius**. The total mechanical energy $E_n = K_n + U_n$ is the sum of kinetic energy $K_n = \frac{1}{2}m_0 v_n^2 = \frac{q^2}{8\pi \varepsilon_0 r_n}$ and Coulomb potential energy $U_n = -\frac{q^2}{4\pi \varepsilon_0 r_n}$:

$$E_n = -\frac{q^2}{8\pi \varepsilon_0 r_n} = -\frac{m_0 q^4}{2 (4\pi \varepsilon_0)^2 \hbar^2} \frac{1}{n^2} = -\frac{13.6\text{ eV}}{n^2}, \qquad n = 1, 2, 3, \dots$$

### 2.2.2 Quantized energy levels and spectra

The negative sign in $E_n = -13.6\text{ eV}/n^2$ signifies a bound state relative to the zero-energy ionization threshold ($n \to \infty$, where the electron is free at rest). When an electron relaxes from an upper level $n_i$ to a lower level $n_f < n_i$, the emitted photon wavenumber $\tilde{\nu} = 1/\lambda$ follows the **Rydberg formula**:

$$\frac{1}{\lambda} = \frac{E_{n_i} - E_{n_f}}{hc} = R_\infty \left(\frac{1}{n_f^2} - \frac{1}{n_i^2}\right), \qquad R_\infty = \frac{m_0 q^4}{8\varepsilon_0^2 h^3 c} \approx 1.097 \times 10^7\text{ m}^{-1}$$

Transitions terminating on $n_f = 1, 2, 3$ produce the ultraviolet **Lyman**, visible **Balmer**, and infrared **Paschen** spectral series, respectively.

![Figure 2.1](./assets/Figure-2.1.png)
> *Figure 2.1: Quantized energy-level diagram of the hydrogen atom ($E_n = -13.6\text{ eV}/n^2$) showing the Lyman ($n_f = 1$), Balmer ($n_f = 2$), and Paschen ($n_f = 3$) optical emission transitions.*

### 2.2.3 Limitations of the Bohr model

Despite accurately predicting hydrogen's emission wavelengths, the Bohr model fails in several fundamental respects:
1. It cannot predict the spectra of multi-electron atoms (even neutral helium) where electron-electron Coulomb repulsion occurs.
2. It mixes classical circular trajectories ($r_n, v_n$ known simultaneously) with *ad hoc* quantization, violating the Heisenberg uncertainty principle.
3. It fails to explain fine structure splitting (spin-orbit coupling), Zeeman splitting in magnetic fields, relative spectral line intensities, or directional covalent bonding ($sp^3$ tetrahedra) in crystals.

### 2.2.4 Quantum numbers

Solving the full three-dimensional quantum wave equation for a central Coulomb potential naturally yields **four quantum numbers** that uniquely specify every electronic orbital state in an atom:

1. **Principal Quantum Number ($n = 1, 2, 3, \dots$):** Determines the primary energy shell ($K, L, M, N, \dots$) and radial extent of the orbital.
2. **Orbital Angular Momentum (Azimuthal) Quantum Number ($\ell = 0, 1, 2, \dots, n - 1$):** Determines the magnitude of orbital angular momentum $|\mathbf{L}| = \sqrt{\ell(\ell + 1)}\hbar$ and orbital subshell shape ($\ell = 0 \to s$, $\ell = 1 \to p$, $\ell = 2 \to d$, $\ell = 3 \to f$).
3. **Magnetic Quantum Number ($m_\ell = -\ell, -\ell + 1, \dots, 0, \dots, +\ell$):** Determines the spatial orientation of the orbital via its $z$-component of angular momentum $L_z = m_\ell \hbar$, giving $2\ell + 1$ degenerate sub-orbitals per subshell.
4. **Spin Quantum Number ($m_s = +\frac{1}{2}, -\frac{1}{2}$):** Represents the intrinsic spin angular momentum $S_z = m_s \hbar$ of the electron (spin-up $\uparrow$ or spin-down $\downarrow$).

### 2.2.5 Pauli exclusion principle

Formulated by Wolfgang Pauli in 1925, the **Pauli exclusion principle** states that **no two identical fermions (such as electrons) in a quantum system can simultaneously occupy the exact same quantum state**—that is, no two electrons in an atom can share an identical set of all four quantum numbers $(n, \ell, m_\ell, m_s)$.

Consequently:
* Each spatial orbital $(n, \ell, m_\ell)$ holds at most **2 electrons** with opposite spins ($m_s = \pm \frac{1}{2}$).
* Each subshell $\ell$ holds at most $2(2\ell + 1)$ electrons ($s: 2$, $p: 6$, $d: 10$, $f: 14$).
* Each principal shell $n$ holds at most $\sum_{\ell=0}^{n-1} 2(2\ell + 1) = 2n^2$ electrons.

### 2.2.6 Electron configuration of atoms and periodic table

Ground-state atoms fill orbitals in order of increasing energy according to the **Aufbau principle** ($1s \to 2s \to 2p \to 3s \to 3p \to 4s \to 3d \to 4p \dots$) and **Hund's rule** (degenerate orbitals within a subshell are singly occupied with parallel spins before pairing). Chemical and semiconductor properties are governed by the outermost **valence electrons**:

| Element | Atomic Number $Z$ | Electronic Configuration | Valence Shell | Semiconductor Role |
| :--- | :--- | :--- | :--- | :--- |
| **Boron ($\text{B}$)** | $5$ | $1s^2 2s^2 2p^1$ | $2s^2 2p^1$ ($3$ valence) | Group III acceptor in $\text{Si}$ |
| **Carbon ($\text{C}$)** | $6$ | $1s^2 2s^2 2p^2$ | $2s^2 2p^2$ ($4$ valence) | Diamond, $\text{SiC}$ constituent |
| **Nitrogen ($\text{N}$)** | $7$ | $1s^2 2s^2 2p^3$ | $2s^2 2p^3$ ($5$ valence) | $\text{GaN}$, $\text{AlN}$ Group V anion |
| **Aluminum ($\text{Al}$)** | $13$ | $[\text{Ne}] 3s^2 3p^1$ | $3s^2 3p^1$ ($3$ valence) | $\text{AlGaAs}$ cation, $\text{SiC}$ acceptor |
| **Silicon ($\text{Si}$)** | $14$ | $[\text{Ne}] 3s^2 3p^2$ | $3s^2 3p^2$ ($4$ valence) | Elemental Group IV semiconductor |
| **Phosphorus ($\text{P}$)** | $15$ | $[\text{Ne}] 3s^2 3p^3$ | $3s^2 3p^3$ ($5$ valence) | Group V donor in $\text{Si}$; $\text{InP}$ anion |
| **Gallium ($\text{Ga}$)** | $31$ | $[\text{Ar}] 3d^{10} 4s^2 4p^1$ | $4s^2 4p^1$ ($3$ valence) | $\text{GaAs}$, $\text{GaN}$ Group III cation |
| **Germanium ($\text{Ge}$)** | $32$ | $[\text{Ar}] 3d^{10} 4s^2 4p^2$ | $4s^2 4p^2$ ($4$ valence) | Elemental Group IV semiconductor |
| **Arsenic ($\text{As}$)** | $33$ | $[\text{Ar}] 3d^{10} 4s^2 4p^3$ | $4s^2 4p^3$ ($5$ valence) | Group V donor in $\text{Si}$; $\text{GaAs}$ anion |
| **Indium ($\text{In}$)** | $49$ | $[\text{Kr}] 4d^{10} 5s^2 5p^1$ | $5s^2 5p^1$ ($3$ valence) | $\text{InP}$, $\text{InGaAs}$ Group III cation |

---

## 2.3 Wave Mechanics

### 2.3.1 Schrodinger wave equation

In 1926, Erwin Schrödinger formulated the fundamental differential equation governing the non-relativistic evolution of a quantum particle of mass $m$ moving in a potential energy field $V(\mathbf{r}, t)$. Replacing classical energy $E \to i\hbar \frac{\partial}{\partial t}$ and momentum $\mathbf{p} \to -i\hbar \nabla$ in the classical Hamiltonian $H = \frac{p^2}{2m} + V(\mathbf{r}, t) = E$ yields the **time-dependent Schrödinger wave equation**:

$$i\hbar \frac{\partial \Psi(\mathbf{r}, t)}{\partial t} = -\frac{\hbar^2}{2m} \nabla^2 \Psi(\mathbf{r}, t) + V(\mathbf{r}, t)\Psi(\mathbf{r}, t)$$

In one spatial dimension ($x$), this simplifies to:

$$i\hbar \frac{\partial \Psi(x, t)}{\partial t} = -\frac{\hbar^2}{2m} \frac{\partial^2 \Psi(x, t)}{\partial x^2} + V(x, t)\Psi(x, t)$$

where $\Psi(\mathbf{r}, t)$ is the complex-valued **wave function** (or state function).

### 2.3.2 Physical meaning of the wave function

According to **Max Born's statistical interpretation**, $\Psi(\mathbf{r}, t)$ itself is not a direct physical observable, but its squared modulus $|\Psi(\mathbf{r}, t)|^2 = \Psi^*(\mathbf{r}, t)\Psi(\mathbf{r}, t)$ gives the **probability density** (probability per unit volume) of finding the particle at position $\mathbf{r}$ at time $t$:

$$P(\mathbf{r}, t)\, d^3r = |\Psi(\mathbf{r}, t)|^2 \, d^3r$$

Because the particle must exist somewhere in all of space with certainty, any physically valid bound-state wave function must satisfy the **normalization condition**:

$$\int_{-\infty}^{\infty} |\Psi(\mathbf{r}, t)|^2 \, d^3r = 1$$

### 2.3.3 Boundary conditions

For $|\Psi|^2$ to represent a well-defined physical probability density and probability current density $\mathbf{J} = \frac{\hbar}{2mi}(\Psi^* \nabla\Psi - \Psi \nabla\Psi^*)$, every valid wave function must obey four **boundary conditions**:
1. $\Psi(\mathbf{r}, t)$ must be **finite** everywhere (square-integrable for bound states, so $\Psi \to 0$ as $|\mathbf{r}| \to \infty$).
2. $\Psi(\mathbf{r}, t)$ must be **single-valued** at every point in space.
3. $\Psi(\mathbf{r}, t)$ must be **continuous** across all boundaries, even where the potential $V(\mathbf{r})$ has finite jump discontinuities.
4. The first spatial derivative $\nabla\Psi(\mathbf{r}, t)$ (or $\frac{d\psi}{dx}$ in 1D) must be **continuous** everywhere except at points where the potential energy $V(\mathbf{r})$ becomes infinite ($\pm\infty$).

### 2.3.4 Time-independent Schrodinger equation

When the potential energy $V(\mathbf{r})$ is independent of time $t$, we apply **separation of variables** by writing $\Psi(\mathbf{r}, t) = \psi(\mathbf{r})\phi(t)$. Substituting into the time-dependent Schrödinger equation and dividing by $\psi(\mathbf{r})\phi(t)$ separates time and space:

$$\frac{i\hbar}{\phi(t)}\frac{d\phi(t)}{dt} = \frac{1}{\psi(\mathbf{r})}\left[-\frac{\hbar^2}{2m}\nabla^2 \psi(\mathbf{r}) + V(\mathbf{r})\psi(\mathbf{r})\right] = E$$

Since the left-hand side depends only on $t$ and the right-hand side depends only on $\mathbf{r}$, both sides must equal a separation constant $E$ (the total energy of the stationary state):

1. **Temporal equation:** $\frac{d\phi}{dt} = -\frac{iE}{\hbar}\phi(t) \implies \phi(t) = e^{-iEt/\hbar}$.
2. **Time-independent Schrödinger equation (TISE):**

$$-\frac{\hbar^2}{2m}\nabla^2 \psi(\mathbf{r}) + V(\mathbf{r})\psi(\mathbf{r}) = E\psi(\mathbf{r}) \quad \Longleftrightarrow \quad \hat{H}\psi(\mathbf{r}) = E\psi(\mathbf{r})$$

In one dimension:

$$\frac{d^2\psi(x)}{dx^2} + \frac{2m}{\hbar^2}\big[E - V(x)\big]\psi(x) = 0$$

For stationary states $\Psi(\mathbf{r}, t) = \psi(\mathbf{r})e^{-iEt/\hbar}$, the probability density $|\Psi(\mathbf{r}, t)|^2 = |\psi(\mathbf{r})|^2$ is completely independent of time.

### 2.3.5 Operators and expectation values

In quantum mechanics, every physical observable $A$ is associated with a linear **Hermitian operator** $\hat{A}$ acting on $\psi(\mathbf{r})$:

| Physical Observable | Classical Quantity | Quantum Mechanical Operator $\hat{A}$ |
| :--- | :--- | :--- |
| **Position** | $x,\ \mathbf{r}$ | $\hat{x} = x,\ \hat{\mathbf{r}} = \mathbf{r}$ |
| **Linear Momentum** | $p_x,\ \mathbf{p}$ | $\hat{p}_x = -i\hbar \frac{\partial}{\partial x},\ \hat{\mathbf{p}} = -i\hbar \nabla$ |
| **Kinetic Energy** | $K = \frac{p^2}{2m}$ | $\hat{K} = -\frac{\hbar^2}{2m}\nabla^2$ |
| **Potential Energy** | $V(\mathbf{r})$ | $\hat{V} = V(\mathbf{r})$ |
| **Total Energy (Hamiltonian)** | $E = K + V$ | $\hat{H} = -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r})$ |

The **expectation value** $\langle A \rangle$—representing the statistical average of repeated measurements of observable $A$ on identically prepared systems in normalized state $\Psi$—is defined as:

$$\langle A \rangle = \int_{-\infty}^{\infty} \Psi^*(\mathbf{r}, t)\, \hat{A}\, \Psi(\mathbf{r}, t)\, d^3r$$

---


![Figure 2.8](./assets/Figure-2.8.png)
> *Figure 2.8: Quantum mechanical particle-in-a-1D-infinite-potential-well energy eigenstates $E_n$, wavefunctions $\\psi_n(x)$, and probability densities $|\\psi_n(x)|^2$.*

## 2.4 Solutions to the Schrodinger Equation

### 2.4.1 Free electron

Consider an electron moving in a region of constant zero potential $V(x) = 0$ with no spatial boundaries. The 1D TISE becomes:

$$\frac{d^2\psi(x)}{dx^2} + k^2 \psi(x) = 0, \qquad k = \sqrt{\frac{2mE}{\hbar^2}}$$

The general solution is a linear combination of forward- and backward-propagating plane waves:

$$\Psi(x, t) = A e^{i(kx - \omega t)} + B e^{-i(kx + \omega t)}, \qquad \omega = \frac{E}{\hbar}$$

* **Energy-Momentum Dispersion:** Because no boundary conditions restrict $k$, **any** continuous non-negative energy $E \ge 0$ is allowed, yielding a **parabolic dispersion relation**:

$$E(k) = \frac{\hbar^2 k^2}{2m} = \frac{p^2}{2m}$$

* **Phase Velocity vs. Group Velocity:** A single monochromatic plane wave has phase velocity $v_p = \omega / k = \hbar k / (2m)$, whereas a physical electron wave packet propagates at the **group velocity**:

$$v_g = \frac{d\omega}{dk} = \frac{1}{\hbar}\frac{dE}{dk} = \frac{\hbar k}{m} = \frac{p}{m}$$

### 2.4.2 Infinite potential well

Consider an electron confined within a 1D box of width $L$ bounded by impenetrable walls:

$$V(x) = \begin{cases} 0, & 0 < x < L \\ \infty, & x \le 0 \text{ or } x \ge L \end{cases}$$

Outside the well ($x \le 0$ and $x \ge L$), $\psi(x) = 0$. Inside ($0 < x < L$), $\frac{d^2\psi}{dx^2} + k^2\psi = 0$ has general solution $\psi(x) = A\sin(kx) + B\cos(kx)$. Applying continuity of $\psi$ at the walls:
1. At $x = 0$: $\psi(0) = B = 0 \implies \psi(x) = A\sin(kx)$.
2. At $x = L$: $\psi(L) = A\sin(kL) = 0 \implies k_n L = n\pi$, where $n = 1, 2, 3, \dots$ ($n = 0$ gives the trivial $\psi \equiv 0$).

Normalizing $\int_0^L |A|^2 \sin^2\left(\frac{n\pi x}{L}\right) dx = 1 \implies A = \sqrt{\frac{2}{L}}$, yielding the **quantized eigenfunctions** and **discrete energy eigenvalues**:

$$\psi_n(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{n\pi x}{L}\right), \qquad E_n = \frac{\hbar^2 k_n^2}{2m} = \frac{n^2 \pi^2 \hbar^2}{2 m L^2} = \frac{n^2 h^2}{8 m L^2}, \qquad n = 1, 2, 3, \dots$$

> [!important] Key Fact
> Spatial confinement quantizes energy into discrete levels scaling as $E_n \propto n^2 / L^2$. The lowest permitted state ($n = 1$) possesses a non-zero **zero-point energy** $E_1 = \frac{h^2}{8mL^2} > 0$, directly confirming the Heisenberg uncertainty principle.

### 2.4.3 Finite potential well

Consider a symmetric potential well of width $L$ ($-L/2 < x < L/2$) and finite barrier height $V_0$:

$$V(x) = \begin{cases} 0, & |x| < L/2 \\ V_0, & |x| \ge L/2 \end{cases}$$

For bound states ($0 < E < V_0$), the TISE takes two forms:
* **Inside the well ($|x| < L/2$):** $\frac{d^2\psi}{dx^2} + k^2\psi = 0$, with $k = \sqrt{\frac{2mE}{\hbar^2}}$ (oscillatory solutions $\cos(kx)$ for even parity and $\sin(kx)$ for odd parity).
* **Inside the barriers ($|x| \ge L/2$):** $\frac{d^2\psi}{dx^2} - \alpha^2\psi = 0$, with decay constant $\alpha = \sqrt{\frac{2m(V_0 - E)}{\hbar^2}}$, giving **evanescent exponential tails** $\psi(x) = C e^{-\alpha |x|}$ that decay into the classically forbidden barrier regions.

Matching both $\psi(x)$ and $\frac{d\psi}{dx}$ at $x = \pm L/2$ yields two transcendental eigenvalue equations (with dimensionless variables $\xi = kL/2$ and $\eta = \alpha L/2$ satisfying $\xi^2 + \eta^2 = \frac{m V_0 L^2}{2\hbar^2} = R_0^2$):

$$\eta = \xi \tan\xi \quad (\text{even states}), \qquad \eta = -\xi \cot\xi \quad (\text{odd states})$$

**Key Consequences of Finite Barrier Height:**
1. The wave function penetrates a characteristic **penetration depth** $\delta = 1/\alpha$ into the classically forbidden walls, increasing the effective wavelength and lowering every energy level $E_n$ below the corresponding infinite-well value.
2. Because $R_0^2 > 0$ always has at least one intersection with $\eta = \xi\tan\xi$ in $0 < \xi < \pi/2$, a symmetric 1D finite potential well always supports **at least one bound state** ($n = 1$), no matter how shallow or narrow the well is.

![Figure 2.2](./assets/Figure-2.2.png)
> *Figure 2.2: Comparison of energy levels $E_n$, wave functions $\psi_n(x)$, and probability densities $|\psi_n(x)|^2$ in (a) an infinite potential well and (b) a finite potential well showing evanescent wave-function penetration into the barriers.*

### 2.4.4 Potential barrier and tunneling

Consider a particle of energy $E < V_0$ incident from the left ($x < 0$) upon a rectangular potential barrier of height $V_0$ and width $W$ ($0 \le x \le W$):

$$V(x) = \begin{cases} 0, & x < 0 \\ V_0, & 0 \le x \le W \\ 0, & x > W \end{cases}$$

Classically, a particle with $E < V_0$ is $100\%$ reflected. Quantum mechanically, the wave function takes the form:
* **Region I ($x < 0$):** $\psi_1(x) = A e^{ikx} + B e^{-ikx}$, $k = \sqrt{2mE}/\hbar$ (incident + reflected waves).
* **Region II ($0 \le x \le W$):** $\psi_2(x) = C e^{-\alpha x} + D e^{\alpha x}$, $\alpha = \sqrt{2m(V_0 - E)}/\hbar$ (decaying + growing evanescent waves).
* **Region III ($x > W$):** $\psi_3(x) = F e^{ikx}$ (transmitted wave).

Enforcing continuity of $\psi$ and $d\psi/dx$ at $x = 0$ and $x = W$ yields the exact **transmission probability (tunneling coefficient)** $T = |F|^2 / |A|^2$:

$$T = \left[1 + \frac{V_0^2 \sinh^2(\alpha W)}{4 E (V_0 - E)}\right]^{-1}$$

For a wide or tall barrier ($\alpha W \gg 1$, so $\sinh(\alpha W) \approx \frac{1}{2}e^{\alpha W}$), this simplifies to the exponential **WKB tunneling expression**:

$$T \approx \frac{16 E (V_0 - E)}{V_0^2} \exp(-2\alpha W) = T_0 \exp\left(-2W\sqrt{\frac{2m(V_0 - E)}{\hbar^2}}\right)$$

> [!tip] Tip
> Quantum tunneling decays **exponentially** with barrier width $W$ and $\sqrt{V_0 - E}$. This single mechanism governs **Zener breakdown** in heavily doped PN junctions, **Esaki tunnel diodes**, **Ohmic contacts**, **Flash memory programming/erase**, and **gate-oxide leakage** in sub-$2\text{ nm}$ CMOS gate dielectrics.

![Figure 2.3](./assets/Figure-2.3.png)
> *Figure 2.3: Quantum mechanical tunneling of an electron wave packet ($E < V_0$) through a rectangular potential barrier of height $V_0$ and width $W$, illustrating incident, reflected, evanescent, and transmitted wave components.*

### 2.4.5 Harmonic oscillator

For a particle of mass $m$ subject to a parabolic restoring potential $V(x) = \frac{1}{2}m\omega_0^2 x^2$, solving the TISE yields equally spaced **quantized vibrational energy levels**:

$$E_n = \left(n + \frac{1}{2}\right)\hbar \omega_0, \qquad n = 0, 1, 2, \dots$$

The quantized energy packets $\hbar\omega_0$ of lattice vibrations in a semiconductor crystal are called **phonons**, which govern thermal conductivity and carrier scattering.

### 2.4.6 Hydrogen atom

For a three-dimensional Coulomb potential $V(r) = -\frac{q^2}{4\pi\varepsilon_0 r}$, solving the 3D TISE in spherical coordinates $(r, \theta, \phi)$ separates the wave function into radial and angular parts:

$$\psi_{n\ell m_\ell}(r, \theta, \phi) = R_{n\ell}(r) \, Y_\ell^{m_\ell}(\theta, \phi)$$

where $R_{n\ell}(r)$ involves associated Laguerre polynomials and $Y_\ell^{m_\ell}(\theta, \phi)$ are the **spherical harmonics** that produce the directional $s$ (spherical), $p$ (dumbbell along $x, y, z$), and $d$ orbitals. Crucially, the hydrogenic model scales directly to shallow donor and acceptor impurities in semiconductors by replacing $m_0 \to m^*$ (effective mass) and $\varepsilon_0 \to \varepsilon_0 \varepsilon_r$ (crystal permittivity).

---

## 2.5 Periodic Potentials

### 2.5.1 Electron in a periodic lattice

Inside a single-crystal semiconductor, an electron moves through a three-dimensional periodic electrostatic potential $V(\mathbf{r})$ generated by the periodic array of ion cores, satisfying:

$$V(\mathbf{r} + \mathbf{R}) = V(\mathbf{r})$$

for every direct lattice translation vector $\mathbf{R} = n_1\mathbf{a}_1 + n_2\mathbf{a}_2 + n_3\mathbf{a}_3$.

### 2.5.2 Bloch theorem

In 1928, Felix Bloch proved that the eigenstates $\psi_{\mathbf{k}}(\mathbf{r})$ of the Schrödinger equation in a periodic crystal potential take the form of a **plane wave modulated by a lattice-periodic function $u_{\mathbf{k}}(\mathbf{r})$**:

$$\psi_{\mathbf{k}}(\mathbf{r}) = u_{\mathbf{k}}(\mathbf{r}) e^{i\mathbf{k}\cdot\mathbf{r}}, \qquad \text{where } u_{\mathbf{k}}(\mathbf{r} + \mathbf{R}) = u_{\mathbf{k}}(\mathbf{r})$$

Equivalently, translating by a lattice vector $\mathbf{R}$ multiplies the **Bloch wave function** solely by a unimodular phase factor:

$$\psi_{\mathbf{k}}(\mathbf{r} + \mathbf{R}) = e^{i\mathbf{k}\cdot\mathbf{R}} \psi_{\mathbf{k}}(\mathbf{r})$$

Consequently, the probability density $|\psi_{\mathbf{k}}(\mathbf{r} + \mathbf{R})|^2 = |\psi_{\mathbf{k}}(\mathbf{r})|^2$ has the exact periodicity of the crystal lattice: an electron in an ideal periodic crystal propagates through the lattice without scattering, experiencing scattering only when lattice periodicity is broken by phonons, impurities, or defects. Here $\mathbf{k}$ is the **crystal wavevector** (and $\hbar\mathbf{k}$ is the **crystal momentum**).

### 2.5.3 Kronig-Penney model

To extract exact analytical band structures, the **Kronig-Penney model** approximates the 1D crystal potential as an infinite periodic array of rectangular potential barriers of height $V_0$, width $b$, and spacing $a$ (period $a + b$). In the **Dirac-comb limit** ($b \to 0$ and $V_0 \to \infty$ while keeping the barrier area $V_0 b$ constant):

$$V(x) = \frac{\hbar^2 P}{m a} \sum_{n=-\infty}^{\infty} \delta(x - na), \qquad P = \frac{m V_0 b a}{\hbar^2}$$

where $P$ is a dimensionless parameter measuring the barrier strength (binding tightness of electrons to ion cores).

Applying Bloch's theorem $\psi(x + a) = e^{ika}\psi(x)$ and matching $\psi$ and $d\psi/dx$ across the barriers yields the **Kronig-Penney dispersion condition**:

$$P \frac{\sin(\alpha a)}{\alpha a} + \cos(\alpha a) = \cos(ka), \qquad \alpha = \sqrt{\frac{2mE}{\hbar^2}}$$

**Physical Interpretation of the Dispersion Condition:**
* Because $k$ must be **real** for propagating Bloch waves, the right-hand side is strictly bounded by $-1 \le \cos(ka) \le +1$.
* The left-hand side $f(\alpha a) = P \frac{\sin(\alpha a)}{\alpha a} + \cos(\alpha a)$ oscillates with amplitude exceeding $\pm 1$ near $\alpha a = n\pi$.
* **Allowed Energy Bands:** Energy intervals where $|f(\alpha a)| \le 1$ yield real wavenumbers $k$ and delocalized propagating states.
* **Forbidden Energy Gaps (Band Gaps):** Energy intervals where $|f(\alpha a)| > 1$ require complex $k$, producing exponentially decaying evanescent states that cannot propagate in the bulk crystal.
* **Limiting Cases:**
  * As $P \to 0$ (zero barriers), $\cos(\alpha a) = \cos(ka) \implies E = \frac{\hbar^2 k^2}{2m}$, recovering the continuous parabolic **free-electron dispersion**.
  * As $P \to \infty$ (impenetrable barriers), $\sin(\alpha a) = 0 \implies \alpha a = n\pi \implies E_n = \frac{n^2 \pi^2 \hbar^2}{2 m a^2}$, recovering discrete isolated **infinite-well atomic levels**.

![Figure 2.4](./assets/Figure-2.4.png)
> *Figure 2.4: Graphical solution of the Kronig-Penney dispersion equation $f(\alpha a) = P\frac{\sin(\alpha a)}{\alpha a} + \cos(\alpha a) = \cos(ka)$, highlighting allowed energy bands ($|f(\alpha a)| \le 1$) separated by forbidden energy gaps ($|f(\alpha a)| > 1$).*

### 2.5.4 k-space diagrams

Because $\cos(ka)$ is periodic in $k$ with period $\frac{2\pi}{a}$, shifting $k \to k + \frac{2\pi n}{a}$ ($n \in \mathbb{Z}$) leaves the energy $E(k)$ and Bloch phase factor $e^{ika}$ unchanged. This gives rise to three equivalent representations of the $E\text{-}k$ band structure:
1. **Extended Zone Scheme:** Plots the $n$-th energy band continuously across the $n$-th Brillouin zone $\frac{(n-1)\pi}{a} < |k| \le \frac{n\pi}{a}$, showing Bragg reflection discontinuities $\Delta E_g$ at $k = \pm \frac{n\pi}{a}$.
2. **Reduced Zone Scheme:** Translates all higher bands back into the **first Brillouin zone** $-\frac{\pi}{a} < k \le \frac{\pi}{a}$ by integer multiples of the reciprocal lattice vector $G = \frac{2\pi}{a}$, yielding a multi-valued $E_n(k)$ plot (the standard representation used in semiconductor device physics).
3. **Periodic (Repeated) Zone Scheme:** Repeats every band $E_n(k)$ periodically across all reciprocal space with period $\frac{2\pi}{a}$.

### 2.5.5 Brillouin zones

In reciprocal space ($k$-space), **Brillouin zones** are primitive Wigner-Seitz cells of the reciprocal lattice bounded by **Bragg reflection planes** where electron waves undergo constructive Bragg diffraction ($2d\sin\theta = n\lambda \implies k = \pm \frac{n\pi}{a}$ in 1D):

* **First Brillouin Zone (1D):** $-\frac{\pi}{a} \le k \le +\frac{\pi}{a}$ (width $\frac{2\pi}{a}$).
* **Second Brillouin Zone (1D):** $-\frac{2\pi}{a} \le k < -\frac{\pi}{a}$ and $+\frac{\pi}{a} < k \le +\frac{2\pi}{a}$.
* **Number of States per Band:** For a 1D crystal of macroscopic length $L = N a$ (containing $N$ primitive unit cells) with periodic Born-von Karman boundary conditions $\psi(x + Na) = \psi(x)$, allowed wavenumbers are spaced by $\Delta k = \frac{2\pi}{L} = \frac{2\pi}{Na}$. Thus, the first Brillouin zone contains:

$$N_{\text{states}} = \frac{2\pi / a}{2\pi / (Na)} = N\text{ spatial } k\text{-states}$$

Including two electron spin orientations ($m_s = \pm \frac{1}{2}$), **each energy band in a crystal of $N$ primitive cells accommodates exactly $2N$ electronic states**.

![Figure 2.5](./assets/Figure-2.5.png)
> *Figure 2.5: Semiconductor $E\text{-}k$ band structure plotted in (a) the extended zone scheme with Bragg-reflection band gaps at $k = \pm n\pi/a$ and (b) the reduced zone scheme folded into the first Brillouin zone $[-\pi/a, +\pi/a]$.*

---

## 2.6 Origin of Energy Bands

While the Kronig-Penney model derives bands from nearly free electrons perturbed by a periodic lattice, the **tight-binding (LCAO)** perspective explains band formation intuitively from isolated atoms brought together into a solid.

### 2.6.1 Splitting of energy levels in coupled systems

When two identical isolated atoms are separated by a large distance $r \to \infty$, their identical atomic orbitals $\phi_A$ and $\phi_B$ share the exact same discrete energy $E_0$. As the atoms approach so their wave functions overlap, exchange interaction lifts the degeneracy and splits the single atomic level $E_0$ into **two distinct molecular states**:
* A lower-energy symmetric **bonding state** ($\psi_+ \propto \phi_A + \phi_B$) with high electron probability density between the nuclei.
* A higher-energy antisymmetric **antibonding state** ($\psi_- \propto \phi_A - \phi_B$) with a node between the nuclei.

By extension, bringing $N$ identical atoms together into a periodic crystal splits each discrete atomic energy level into a quasi-continuous **band of $N$ closely spaced sublevels** (separated by $\Delta E \sim 10^{-22}\text{ eV}$ for macroscopic $N \sim 10^{22}$).

### 2.6.2 Formation of bands from isolated atoms

As interatomic spacing $r$ decreases from infinity toward the equilibrium lattice constant $a_0$ of a crystal of $N$ atoms:
1. Inner core shells ($1s, 2s, 2p$ in $\text{Si}$) remain tightly bound to their nuclei with minimal wave-function overlap, remaining narrow, flat core bands.
2. Outer valence shells overlap strongly, broadening into wide energy bands whose width increases with decreasing interatomic spacing.

### 2.6.3 sp3 hybridization in silicon

Consider $N$ isolated silicon atoms ($[\text{Ne}]3s^2 3p^2$):
* The $3s$ atomic level provides $2N$ quantum states (completely filled by $2N$ electrons).
* The three degenerate $3p$ atomic levels ($3p_x, 3p_y, 3p_z$) provide $6N$ quantum states (partially filled by the remaining $2N$ valence electrons).

As the $N$ silicon atoms approach one another in the diamond lattice:
1. The $3s$ and $3p$ levels first broaden into overlapping bands and then **hybridize** into $4N$ equivalent tetrahedral **$sp^3$ hybrid states** (holding $8N$ total spin-orbital states).
2. At smaller interatomic spacing near the equilibrium lattice constant $a_0 = 5.431\text{ \AA}$, strong covalent bonding-antibonding interaction splits these $8N$ states into **two distinct bands separated by a forbidden energy gap $E_g = 1.12\text{ eV}$**:
   * **Lower Valence Band ($4N$ states):** Bonding $sp^3$ states. Since each silicon atom contributes $4$ valence electrons ($4N$ electrons total), **at $T = 0\text{ K}$ the valence band is $100\%$ filled**.
   * **Upper Conduction Band ($4N$ states):** Antibonding $sp^3$ states. **At $T = 0\text{ K}$ the conduction band is $100\%$ empty**.

![Figure 2.6](./assets/Figure-2.6.png)
> *Figure 2.6: Evolution of discrete $3s$ and $3p$ atomic energy levels of $N$ isolated silicon atoms into hybridized $sp^3$ states and finally into the filled valence band ($4N$ states) and empty conduction band ($4N$ states) separated by band gap $E_g$ at equilibrium spacing $a_0$.*

### 2.6.4 Allowed and forbidden bands

The resulting energy spectrum of a crystalline solid consists of alternating **allowed energy bands** (regions densely populated by delocalized Bloch eigenstates) separated by **forbidden energy gaps** (ranges of energy where no propagating bulk crystal eigenstates exist):

* **Valence Band ($E_v$):** The highest energy band that is completely occupied by valence electrons at $T = 0\text{ K}$; its top edge is denoted $E_v$.
* **Conduction Band ($E_c$):** The lowest energy band above the valence band that is empty at $T = 0\text{ K}$; its bottom edge is denoted $E_c$.
* **Forbidden Band Gap ($E_g = E_c - E_v$):** The minimum energy required to break a covalent bond—promoting an electron from the top of the valence band into the bottom of the conduction band and simultaneously creating a mobile positively charged **hole** in the valence band.

> [!warning] Common Pitfall
> A completely filled band carries **zero net electrical current** because for every electron moving with crystal momentum $+\hbar\mathbf{k}$, another electron occupies the symmetric state $-\hbar\mathbf{k}$. Electrical conduction in semiconductors occurs **only** when thermal, optical, or dopant excitation creates partially filled states—electrons in the conduction band and unoccupied states (holes) in the valence band.

---

[[INDEX|← Syllabus]] | [[01-Crystal-Properties-and-Growth-of-Semiconductors|← Previous]] | [[03-Energy-Bands-and-Charge-Carriers-in-Semiconductors|Next →]]