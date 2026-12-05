---
subject: "Control Systems"
status: complete
tags:
  - ec
  - control-systems
  - cheatsheet
---

[[INDEX|← Syllabus]] | [[01-Introduction-to-Control-Systems|Chapter 1]] | [[14-Digital-Control-Systems-and-Nonlinear-Control-Fundamentals|Chapter 14]]

# Control Systems — Master Cheatsheet

## 1. Feedback Foundations, Modeling, Analogies & Mason's Gain Formula (Ch. 1–3)

* **Canonical Feedback, Sensitivity & Complementary Sensitivity ($L(s) = G(s)H(s)$):**
  $$T(s) = \frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}, \qquad S_G^T = \frac{\partial T/T}{\partial G/G} = \frac{1}{1 + G H}, \qquad S_H^T = -\frac{G H}{1 + G H}, \qquad S(s) + T(s) = 1$$
  $$\text{Disturbance } (D \text{ after } G_1): \quad \frac{C(s)}{D(s)} = \frac{G_2}{1 + G_1 G_2 H}; \qquad \text{Sensor Noise } (N \text{ in } H): \quad \frac{C(s)}{N(s)} = -\frac{G H}{1 + G H}$$
* **Electromechanical Analogies, Gears & Armature-Controlled DC Motor:**
  $$\text{Force-Voltage: } (F, x, v, M, B, K) \leftrightarrow (v, q, i, L, R, 1/C); \qquad \text{Force-Current: } (F, v, M, B, K) \leftrightarrow (i, v, C, 1/R, 1/L)$$
  $$\text{Gear Reflection } (n = N_1/N_2): \quad J_{\text{eq},1} = J_1 + n^2 J_2, \quad B_{\text{eq},1} = B_1 + n^2 B_2; \qquad \frac{\Theta(s)}{V_a(s)} = \frac{K_t}{s\big[(L_a s + R_a)(J s + B) + K_t K_b\big]}$$
* **Mason's Gain Formula (Signal Flow Graphs):**
  $$T = \frac{1}{\Delta}\sum_{k=1}^{N} P_k \Delta_k, \qquad \Delta = 1 - \sum L_i + \sum L_i L_j - \sum L_i L_j L_k + \dots$$
  ($P_k$ = $k$-th forward path gain; $\sum L_i L_j$ = sum of gain products of all pairs of **non-touching** loops; $\Delta_k$ = $\Delta$ with all loops touching $P_k$ removed.)

## 2. Time-Domain Transients & Steady-State Error (Ch. 4–5)

* **First-Order Prototype $T(s) = \dfrac{1}{\tau s + 1}$:** $c(t) = 1 - e^{-t/\tau}$, $\quad t_r\,(10\text{–}90\%) = 2.2\tau$, $\quad t_s\,(2\%) \approx 4\tau$, $\quad t_s\,(5\%) \approx 3\tau$.
* **Second-Order Prototype $T(s) = \dfrac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ ($0 < \zeta < 1$, $\sigma = \zeta\omega_n$, $\omega_d = \omega_n\sqrt{1-\zeta^2}$, $\theta = \arccos\zeta$):**
  $$c(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \theta), \qquad t_r = \frac{\pi - \theta}{\omega_d}, \qquad t_p = \frac{\pi}{\omega_d}, \qquad \%M_p = 100\,\exp\!\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right)$$
  $$t_d \approx \frac{1 + 0.7\zeta}{\omega_n}, \qquad t_s\,(2\%) \approx \frac{4}{\zeta\omega_n}, \qquad t_s\,(5\%) \approx \frac{3}{\zeta\omega_n}, \qquad \text{Tachometer } H(s)=1+K_t s \implies \zeta_{\text{new}} = \zeta + \frac{1}{2}K_t\omega_n$$
* **Unity-Feedback Static Error Constants & Steady-State Error $e_{ss}$ (System Type $N$ = poles of $G(s)$ at $s=0$):**

| Input $r(t)$ | Constant Definition | Type 0 ($N=0$) | Type 1 ($N=1$) | Type 2 ($N=2$) |
| :--- | :--- | :---: | :---: | :---: |
| **Unit Step** $u_s(t)$ | $K_p = \lim_{s\to 0} G(s)$ | $\dfrac{1}{1+K_p}$ | $0$ | $0$ |
| **Unit Ramp** $t\,u_s(t)$ | $K_v = \lim_{s\to 0} sG(s)$ | $\infty$ | $\dfrac{1}{K_v}$ | $0$ |
| **Unit Parabolic** $\frac{1}{2}t^2 u_s(t)$ | $K_a = \lim_{s\to 0} s^2 G(s)$ | $\infty$ | $\infty$ | $\dfrac{1}{K_a}$ |

* **Non-Unity Feedback Equivalent & Generalized Error Series:**
  $$G_{\text{eq}}(s) = \frac{G(s)}{1 + G(s)[H(s)-1]}; \qquad e_{ss}(t) = c_0 r(t) + c_1 \dot{r}(t) + \frac{c_2}{2!}\ddot{r}(t) + \dots, \quad c_k = \left.\frac{d^k}{ds^k}\!\left(\frac{1}{1+G(s)}\right)\right|_{s=0}$$

## 3. Routh-Hurwitz Stability & Root Locus Rules (Ch. 6–7)

* **Routh-Hurwitz Criterion ($a_n s^n + \dots + a_0 = 0$, $a_n > 0$):**
  * **Necessary:** All coefficients exist and share the same sign. **Sufficient:** Zero sign changes in column 1 of Routh array (sign changes = exact count of open-RHP poles).
  * **Zero in col 1 (nonzero row):** Replace with $\varepsilon \to 0^+$ (or reverse coefficients $s \to 1/z$). **All-zero row:** Form even auxiliary polynomial $A(s)$ from row above (indicates origin-symmetric roots $\pm j\omega_0$, $\pm\sigma_0$, or $\pm\sigma_0\pm j\omega_0$); replace zero row with $dA(s)/ds$.
  * **3rd-Order Shortcut ($s^3 + a_2 s^2 + a_1 s + a_0 = 0$):** Stable $\iff a_2, a_1, a_0 > 0$ and **$a_2 a_1 > a_0$**; marginal oscillation at $\omega_{\text{osc}} = \sqrt{a_1}$.
* **Root Locus ($1 + K G(s)H(s) = 0$, $n$ poles, $m$ finite zeros, $K \ge 0$):**
  $$\text{Angle Condition: } \angle G(s)H(s) = \pm(2q+1)180^\circ; \qquad \text{Magnitude Condition: } K = \frac{\prod |s - p_j|}{\prod |s - z_i|}$$
  $$\text{Asymptotes } (n-m): \quad \sigma_a = \frac{\sum p_j - \sum z_i}{n - m}, \qquad \theta_q = \frac{(2q+1)180^\circ}{n - m} \quad (q = 0, \dots, n-m-1)$$
  $$\text{Breakaway/In: } \frac{dK}{ds} = 0 \iff \sum\frac{1}{s-p_j} = \sum\frac{1}{s-z_i}; \qquad \phi_d = 180^\circ + \sum\theta_z - \sum\phi_p; \qquad \theta_a = 180^\circ - \sum\theta_z + \sum\phi_p$$
  * **Adding open-loop LHP pole:** Shifts centroid right, degrades stability. **Adding LHP zero:** Shifts centroid left, improves stability/damping.

## 4. Frequency Response, Bode, Nyquist & Compensators (Ch. 8–10)

* **Second-Order Closed-Loop Frequency Specs ($T(j\omega)$):**
  $$\omega_r = \omega_n\sqrt{1 - 2\zeta^2} \quad (\zeta < 1/\sqrt{2} \approx 0.707), \qquad M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}, \qquad \omega_{\text{BW}} = \omega_n\sqrt{(1-2\zeta^2) + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$$
* **Bode, Polar & Nyquist Criteria:**
  * **Bode Slopes & Phase:** Simple pole/zero $(1 + j\omega T)^{\mp 1} \to \mp 20\text{ dB/dec}$, max $\mp 3\text{ dB}$ error at $\omega_c = 1/T$. Pure delay $e^{-j\omega T} \to 0\text{ dB}$, $-\omega T\text{ rad}$.
  * **Polar Endpoints:** Start ($\omega \to 0^+$) at angle $-90^\circ N$ (System Type $N$); end ($\omega \to \infty$) at origin along $-90^\circ(n - m)$.
  * **Nyquist Criterion ($N$ = CCW encirclements of $-1 + j0$, $P$ = open-loop RHP poles, $Z$ = closed-loop RHP poles):**
    $$N = P - Z \iff Z = P - N = P + N_{\text{CW}}; \qquad \text{Stable} \iff Z = 0 \iff N = P$$
    $$\text{Origin Indentation (Type } N\text{): CW infinite arc of } N \cdot 180^\circ; \qquad T_{\max} = \frac{\text{PM}_0\text{ (rad)}}{\omega_{gc}}$$
  * **Stability Margins & $M$-Circles:**
    $$\text{GM} = \frac{1}{|G(j\omega_{pc})H(j\omega_{pc})|}, \qquad \text{PM} = 180^\circ + \angle G(j\omega_{gc})H(j\omega_{gc}) \approx 100\zeta\ (\zeta \le 0.6), \qquad s_m = \frac{1}{M_s} = \min_\omega |1 + L(j\omega)|$$
    $$\text{Constant-}M\text{ Circle: } C_M = \left(-\frac{M^2}{M^2-1},\; 0\right), \quad R_M = \left|\frac{M}{M^2-1}\right|; \qquad \text{Constant-}N: \ C_N = \left(-\frac{1}{2},\; \frac{1}{2N}\right)$$
* **Compensators & PID Tuning:**

| Compensator / Controller | Transfer Function | Key Formula / Design Rule |
| :--- | :--- | :--- |
| **Phase-Lead** ($0<\alpha<1$) | $\alpha\dfrac{1+s\tau}{1+s\alpha\tau}$ (zero closer to origin) | $\omega_m = \dfrac{1}{\tau\sqrt{\alpha}}$, $\;\sin\phi_m = \dfrac{1-\alpha}{1+\alpha}$, $\;|G_{c,\text{amp}}(j\omega_m)| = \dfrac{1}{\sqrt{\alpha}}$ |
| **Phase-Lag** ($\beta > 1$) | $\dfrac{1+s\tau}{1+s\beta\tau}$ (pole closer to origin) | High-$\omega$ atten. $-20\log_{10}\beta\text{ dB}$; place $z_c = 1/\tau \le 0.1\,\omega_{gc,\text{new}}$ |
| **Phase Lag-Lead** ($\beta > 1$) | $\dfrac{(1+s\tau_1)(1+s\tau_2)}{(1+s\tau_1/\beta)(1+s\beta\tau_2)}$ | Low-$\omega$ lag raises $K_v$; mid-$\omega$ lead raises PM & $\omega_{\text{BW}}$ |
| **Practical PID** | $K_p\!\left(1 + \dfrac{1}{sT_i} + \dfrac{sT_d}{1+sT_d/N}\right)$ | Anti-windup clamping/back-calc; derivative on $-c(t)$ stops kick |
| **Ziegler-Nichols PID** | Reaction $(L, T)$ / Ultimate $(K_u, P_u)$ | $K_p = 1.2T/L,\, T_i=2L,\, T_d=0.5L$ $\;\big|\;$ $K_p=0.6K_u,\, T_i=0.5P_u,\, T_d=0.125P_u$ |

## 5. Modern State-Space Analysis, Design, Digital & Nonlinear Control (Ch. 11–14)

* **State Equations, Transfer Function & Similarity Invariants ($\mathbf{x} = \mathbf{P}\mathbf{z}$):**
  $$\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}, \quad \mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{u} \implies \mathbf{G}(s) = \mathbf{C}(s\mathbf{I}-\mathbf{A})^{-1}\mathbf{B} + \mathbf{D}; \qquad (\bar{\mathbf{A}},\bar{\mathbf{B}},\bar{\mathbf{C}},\bar{\mathbf{D}}) = (\mathbf{P}^{-1}\mathbf{A}\mathbf{P},\; \mathbf{P}^{-1}\mathbf{B},\; \mathbf{C}\mathbf{P},\; \mathbf{D})$$
* **State Solution & State Transition Matrix $\mathbf{\Phi}(t) = e^{\mathbf{A}t} = \mathcal{L}^{-1}\{(s\mathbf{I}-\mathbf{A})^{-1}\}$:**
  $$\mathbf{x}(t) = \mathbf{\Phi}(t)\mathbf{x}(0) + \int_0^t \mathbf{\Phi}(t-\tau)\mathbf{B}\mathbf{u}(\tau)\,d\tau; \qquad \mathbf{\Phi}(0)=\mathbf{I}, \quad \dot{\mathbf{\Phi}}(0)=\mathbf{A}, \quad \mathbf{\Phi}^{-1}(t)=\mathbf{\Phi}(-t), \quad \det\mathbf{\Phi}(t)=e^{\operatorname{tr}(\mathbf{A})t}$$
* **Controllability, Observability, Pole Placement, Observer & Separation Principle:**
  $$\mathbf{Q}_c = [\mathbf{B}\;\;\mathbf{A}\mathbf{B}\;\;\cdots\;\;\mathbf{A}^{n-1}\mathbf{B}], \quad \operatorname{rank}\mathbf{Q}_c = n; \qquad \mathbf{Q}_o = [\mathbf{C}^T\;\;\mathbf{A}^T\mathbf{C}^T\;\;\cdots\;\;(\mathbf{A}^T)^{n-1}\mathbf{C}^T]^T, \quad \operatorname{rank}\mathbf{Q}_o = n$$
  $$\text{Ackermann Controller: } \mathbf{K} = [0\;\cdots\;0\;1]\mathbf{Q}_c^{-1}\Delta_{\text{des}}(\mathbf{A}); \qquad \text{Ackermann Observer: } \mathbf{L} = \Delta_{\text{obs}}(\mathbf{A})\mathbf{Q}_o^{-1}[0\;\cdots\;0\;1]^T$$
  $$\text{Separation Principle: } \Delta_{\text{total}}(s) = \det(s\mathbf{I}-\mathbf{A}+\mathbf{B}\mathbf{K})\det(s\mathbf{I}-\mathbf{A}+\mathbf{L}\mathbf{C}); \qquad \text{LQR: } \mathbf{K}^*=\mathbf{R}^{-1}\mathbf{B}^T\mathbf{P},\ \mathbf{A}^T\mathbf{P}+\mathbf{P}\mathbf{A}-\mathbf{P}\mathbf{B}\mathbf{R}^{-1}\mathbf{B}^T\mathbf{P}+\mathbf{Q}=\mathbf{0}$$
* **Digital Control ($z = e^{sT}$) & Nonlinear Control:**
  $$G_{\text{ZOH}}(s) = \frac{1-e^{-sT}}{s}, \quad G(z) = (1-z^{-1})\mathcal{Z}\!\left\{\frac{G_p(s)}{s}\right\}, \quad \mathbf{G} = e^{\mathbf{A}T}, \quad \mathbf{H} = \mathbf{A}^{-1}(\mathbf{G}-\mathbf{I})\mathbf{B}, \quad z = \frac{1+w}{1-w}$$
  $$\text{Jury Test } (a_n>0): \ P(1)>0,\ (-1)^n P(-1)>0,\ |a_0|<a_n,\ |b_0|>|b_{n-1}|,\ \dots \quad (\text{first 3 N\&S for } n=2)$$
  $$\text{Describing Function: } G(j\omega) = -\frac{1}{N(X)},\ N_{\text{relay}}(X)=\frac{4M}{\pi X}; \qquad \text{Lyapunov: } V(\mathbf{x})>0,\ \dot{V}(\mathbf{x})<0 \quad (\text{LTI: }\mathbf{A}^T\mathbf{P}+\mathbf{P}\mathbf{A}=-\mathbf{Q})$$

---

[[INDEX|← Syllabus]] | [[01-Introduction-to-Control-Systems|Chapter 1]] | [[14-Digital-Control-Systems-and-Nonlinear-Control-Fundamentals|Chapter 14]]
