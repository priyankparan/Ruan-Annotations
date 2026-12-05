---
subject: "Signals and Systems"
type: cheatsheet
tags:
  - ec
  - signals-and-systems
  - cheatsheet
---

[[EC-Concepts|← Back to Syllabus]]

# Signals and Systems — Master Formula Cheat Sheet

---

## 1. Signal Classification & Energy / Power

| Signal Type | Energy $E$ | Power $P$ |
|---|---|---|
| Continuous-Time ($x(t)$) | $E = \int_{-\infty}^{\infty} \|x(t)\|^2\,dt$ | $P = \lim_{T\to\infty}\frac{1}{T}\int_{-T/2}^{T/2} \|x(t)\|^2\,dt$ |
| Discrete-Time ($x[n]$) | $E = \sum_{n=-\infty}^{\infty} \|x[n]\|^2$ | $P = \lim_{N\to\infty}\frac{1}{2N+1}\sum_{n=-N}^{N} \|x[n]\|^2$ |

- **Energy signal:** $0 < E < \infty,\; P = 0$. **Power signal:** $E = \infty,\; 0 < P < \infty$.
- **Even / Odd decomposition:** $x_e(t) = \frac{1}{2}[x(t) + x(-t)]$, $x_o(t) = \frac{1}{2}[x(t) - x(-t)]$.

---

## 2. LTI System Criteria

| Property | Continuous-Time $h(t)$ | Discrete-Time $h[n]$ |
|---|---|---|
| Memoryless | $h(t) = k\,\delta(t)$ | $h[n] = k\,\delta[n]$ |
| Causal | $h(t) = 0 \;\forall\; t < 0$ | $h[n] = 0 \;\forall\; n < 0$ |
| BIBO Stable | $\int_{-\infty}^{\infty} \|h(t)\|\,dt < \infty$ | $\sum_{n=-\infty}^{\infty} \|h[n]\| < \infty$ |

---

## 3. Continuous-Time Fourier Series (CTFS) & Transform (CTFT)

- **CTFS:** $x(t) = \sum_{k=-\infty}^{\infty} c_k e^{jk\omega_0 t}$, $\quad c_k = \frac{1}{T_0}\int_{T_0} x(t) e^{-jk\omega_0 t}\,dt$, $\quad \omega_0 = \frac{2\pi}{T_0}$.
- **CTFT:** $X(\omega) = \int_{-\infty}^{\infty} x(t) e^{-j\omega t}\,dt$, $\quad x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(\omega) e^{j\omega t}\,d\omega$.

### Essential CTFT Pairs
| Signal $x(t)$ | Transform $X(\omega)$ |
|---|---|
| $\delta(t)$ | $1$ |
| $1$ | $2\pi\delta(\omega)$ |
| $u(t)$ | $\pi\delta(\omega) + \frac{1}{j\omega}$ |
| $\operatorname{sgn}(t)$ | $\frac{2}{j\omega}$ |
| $e^{-at}u(t),\; \operatorname{Re}\{a\}>0$ | $\frac{1}{a + j\omega}$ |
| $e^{-a\|t\|},\; a>0$ | $\frac{2a}{a^2 + \omega^2}$ |
| $\operatorname{rect}(t/\tau)$ | $\tau\,\operatorname{sinc}\!\left(\frac{\omega\tau}{2\pi}\right)$ |
| $\cos(\omega_0 t)$ | $\pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]$ |
| $\sin(\omega_0 t)$ | $\frac{\pi}{j}[\delta(\omega-\omega_0)-\delta(\omega+\omega_0)]$ |

---

## 4. Sampling & Reconstruction

- **Nyquist Rate:** $f_s \ge 2 f_m$ (lowpass), $\quad f_{s,\min} = \frac{2f_H}{\lfloor f_H / B \rfloor}$ (bandpass, $B = f_H - f_L$).
- **Zero-Order Hold:** $H_{\text{ZOH}}(\omega) = T_s\,\operatorname{sinc}\!\left(\frac{\omega T_s}{2\pi}\right)e^{-j\omega T_s/2}$.

---

## 5. Laplace & Z-Transform Essentials

| Transform | Definition | Inversion | Causal & Stable ROC |
|---|---|---|---|
| **Laplace (Bilateral)** | $X(s) = \int_{-\infty}^{\infty} x(t)e^{-st}\,dt$ | Partial fractions / Bromwich | Right of rightmost pole + includes $j\omega$-axis ($\operatorname{Re}\{p_k\} < 0$) |
| **Z-Transform (Bilateral)** | $X(z) = \sum_{n=-\infty}^{\infty} x[n]z^{-n}$ | Long division / PFE / Residue | $\|z\| > \max\|p_k\|$ + includes $\|z\|=1$ ($\|p_k\| < 1$) |

- **Initial Value Theorem:** $x(0^+) = \lim_{s\to\infty} sX(s)$ (Laplace) | $x[0] = \lim_{z\to\infty} X(z)$ (Z, causal).
- **Final Value Theorem:** $x(\infty) = \lim_{s\to 0} sX(s)$ (poles of $sX(s)$ in open LHP; simple pole of $X(s)$ at $s=0$ allowed) | $x[\infty] = \lim_{z\to 1} (1-z^{-1})X(z)$ (poles inside $\|z\|<1$, simple pole at $z=1$ allowed).

---

## 6. Discrete-Time Fourier Transform (DTFT)

- **Analysis:** $X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n]e^{-j\omega n}$ (periodic with period $2\pi$).
- **Synthesis:** $x[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi} X(e^{j\omega})e^{j\omega n}\,d\omega$.
- **Parseval's Theorem:** $\sum_{n=-\infty}^{\infty} \|x[n]\|^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi} \|X(e^{j\omega})\|^2\,d\omega$.
