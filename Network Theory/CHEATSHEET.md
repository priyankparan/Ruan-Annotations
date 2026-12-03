---
subject: "Network Theory"
status: complete
tags:
  - ec
  - network-theory
  - cheatsheet
---

[[INDEX|← Syllabus]] | [[01-Basic-Network-Concepts|Chapter 1]] | [[15-Network-Synthesis|Chapter 15]]

# Network Theory — Master Cheatsheet

## 1. Fundamental Laws, Elements & Star-Delta Transformations

* **Passive Element $v\text{-}i$ Laws & Stored Energy (Passive Sign Convention):**
  $$v_R = R i_R, \quad p_R = i_R^2 R = \frac{v_R^2}{R}; \qquad v_L = L\frac{di_L}{dt}, \quad w_L = \frac{1}{2} L i_L^2; \qquad i_C = C\frac{dv_C}{dt}, \quad w_C = \frac{1}{2} C v_C^2$$
* **Voltage & Current Division:**
  $$v_k = \left(\frac{R_k}{\sum_{j=1}^n R_j}\right) v_{\text{in}}, \qquad i_k = \left(\frac{G_k}{\sum_{j=1}^n G_j}\right) i_{\text{in}} \quad \left(\text{2 resistors: } i_1 = \frac{R_2}{R_1 + R_2} i_{\text{in}}\right)$$
* **Source Transformation & Millman's Theorem:**
  $$V_s = I_s R_s \iff I_s = \frac{V_s}{R_s}; \qquad V_M = \frac{\sum_{k=1}^n G_k V_k}{\sum_{k=1}^n G_k}, \quad R_M = \frac{1}{\sum_{k=1}^n G_k}$$
* **Star–Delta ($Y \leftrightarrow \Delta$) Conversion & Balanced Wheatstone Bridge:**
  $$R_1 = \frac{R_b R_c}{R_a + R_b + R_c} \quad (\text{adjacent product} / \text{sum}); \qquad R_a = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_1} \quad (\text{pair-product sum} / \text{opposite})$$
  $$\text{Balanced Bridge: } \frac{R_1}{R_2} = \frac{R_3}{R_4} \iff R_1 R_4 = R_2 R_3 \quad (I_{\text{detector}} = 0)$$

## 2. Network Theorems (DC & AC) & Maximum Power Transfer

* **Thévenin & Norton Equivalence:** $V_{\text{Th}} = V_{ab,\text{oc}}$, $\quad I_N = I_{ab,\text{sc}}$, $\quad Z_{\text{Th}} = Z_N = \dfrac{V_{\text{Th}}}{I_N} = \dfrac{V_{\text{test}}}{I_{\text{test}}}$ (with independent sources deactivated; dependent sources remain active).
* **Tellegen's & Miller's Theorems:**
  $$\sum_{k=1}^{b} v_k i_k = 0 \quad (\text{any KVL/KCL network}); \qquad K = \frac{V_2}{V_1} \implies Z_1 = \frac{Z}{1 - K}, \quad Z_2 = \frac{K Z}{K - 1}$$
* **Maximum Power Transfer Theorem:**

| Load Constraint | Condition for Maximum Active Power $P_L$ | Maximum Power $P_{\max}$ & Efficiency |
| :--- | :--- | :--- |
| **DC Resistive Load ($R_L$ variable)** | $R_L = R_{\text{Th}}$ | $P_{\max} = \dfrac{V_{\text{Th}}^2}{4 R_{\text{Th}}}, \quad \eta = 50\%$ |
| **AC Load ($R_L, X_L$ both variable)** | $\mathbf{Z}_L = \mathbf{Z}_{\text{Th}}^* = R_{\text{Th}} - j X_{\text{Th}}$ | $P_{\max} = \dfrac{V_{\text{Th,rms}}^2}{4 R_{\text{Th}}}, \quad \eta = 50\%$ |
| **AC Load ($R_L$ variable, $X_L$ fixed)** | $R_L = \sqrt{R_{\text{Th}}^2 + (X_{\text{Th}} + X_L)^2}$ | $P_{\max} = \dfrac{V_{\text{Th,rms}}^2}{2(R_{\text{Th}} + R_L)}$ |
| **AC Load ($|\mathbf{Z}_L|$ variable, $\theta_L$ fixed)** | $|\mathbf{Z}_L| = |\mathbf{Z}_{\text{Th}}| = \sqrt{R_{\text{Th}}^2 + X_{\text{Th}}^2}$ | $P_{\max} = \dfrac{V_{\text{Th,rms}}^2 \cos\theta_L}{2(|\mathbf{Z}_{\text{Th}}| + R_{\text{Th}}\cos\theta_L + X_{\text{Th}}\sin\theta_L)}$ |

## 3. Single-Phase AC, Resonance, Coupled Circuits & Three-Phase Systems

* **Phasors, Impedance & Complex Power:**
  $$\mathbf{Z} = R + j(X_L - X_C) = R + j\left(\omega L - \frac{1}{\omega C}\right), \qquad \mathbf{Y} = \frac{1}{\mathbf{Z}} = G + j B = \frac{R}{R^2 + X^2} - j\frac{X}{R^2 + X^2}$$
  $$\mathbf{S} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^* = P + j Q = S\angle\theta, \quad P = V_{\text{rms}}I_{\text{rms}}\cos\theta, \quad Q = V_{\text{rms}}I_{\text{rms}}\sin\theta, \quad C_{\text{PFC}} = \frac{P(\tan\theta_1 - \tan\theta_2)}{\omega V_{\text{rms}}^2}$$
* **Series & Parallel Resonance:**
  $$\omega_0 = \frac{1}{\sqrt{LC}}, \quad Q_{\text{series}} = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 R C}, \quad BW = \frac{\omega_0}{Q} = \omega_2 - \omega_1, \quad \omega_0 = \sqrt{\omega_1 \omega_2}, \quad V_{L0} = V_{C0} = Q V$$
  $$\text{Practical Parallel Tank } (R_L + j\omega L \parallel C): \quad \omega_r = \sqrt{\frac{1}{LC} - \frac{R_L^2}{L^2}}, \quad Z_d = \frac{L}{R_L C}, \quad \text{All-Freq Resonance: } R_L = R_C = \sqrt{\frac{L}{C}}$$
* **Coupled Circuits & Transformers ($k = M / \sqrt{L_1 L_2} \le 1$):**
  $$L_{\text{series}} = L_1 + L_2 \pm 2M, \qquad L_{\text{parallel}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}, \qquad Z_{\text{in}} = R_1 + j\omega L_1 + \frac{\omega^2 M^2}{R_2 + j\omega L_2 + \mathbf{Z}_L}$$
  $$\text{Ideal Transformer } (N_1 : N_2): \quad \frac{\mathbf{V}_1}{\mathbf{V}_2} = \frac{N_1}{N_2} = a, \quad \frac{\mathbf{I}_2}{\mathbf{I}_1} = a, \quad \mathbf{Z}_{\text{in}} = a^2 \mathbf{Z}_L; \qquad \text{Critical Coupling: } k_c = \frac{1}{\sqrt{Q_1 Q_2}}$$
* **Balanced Three-Phase Systems ($ABC$ Sequence) & Two-Wattmeter Method:**
  $$\text{Star } (Y): \ V_L = \sqrt{3}\,V_p,\ I_L = I_p \ (\mathbf{V}_{AB} = \sqrt{3}\,\mathbf{V}_{an}\angle +30^\circ); \qquad \text{Delta } (\Delta): \ V_L = V_p,\ I_L = \sqrt{3}\,I_p \ (\mathbf{I}_A = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ)$$
  $$P_{3\phi} = \sqrt{3}\,V_L I_L \cos\theta = W_1 + W_2, \qquad Q_{3\phi} = \sqrt{3}\,V_L I_L \sin\theta = \sqrt{3}\,(W_1 - W_2), \qquad \tan\theta = \sqrt{3}\left(\frac{W_1 - W_2}{W_1 + W_2}\right)$$

## 4. Network Topology, Transients & Laplace Transform

* **Graph Topology ($N$ nodes, $B$ branches, $P$ parts):**
  $$\text{Twigs (Rank)} = N - P, \quad \text{Links (Nullity)} = B - N + P, \quad \mathbf{A}\mathbf{B}_f^T = \mathbf{0}, \quad \mathbf{Q}_f\mathbf{B}_f^T = \mathbf{0} \ (\mathbf{Q}_{f\ell} = -\mathbf{B}_{ft}^T), \quad \text{Trees} = \det(\mathbf{A}\mathbf{A}^T)$$
* **First- & Second-Order DC Transients ($i_L(0^+) = i_L(0^-),\ v_C(0^+) = v_C(0^-)$):**
  $$x(t) = x(\infty) + \big[x(0^+) - x(\infty)\big]e^{-t/\tau}, \qquad \tau_{RL} = \frac{L_{\text{eq}}}{R_{\text{Th}}}, \quad \tau_{RC} = R_{\text{Th}} C_{\text{eq}}$$
  $$s^2 + 2\zeta\omega_n s + \omega_n^2 = 0, \quad \omega_n = \frac{1}{\sqrt{LC}}, \quad \zeta_{\text{series}} = \frac{R}{2}\sqrt{\frac{C}{L}}, \quad \zeta_{\text{parallel}} = \frac{1}{2R}\sqrt{\frac{L}{C}}, \quad \omega_d = \omega_n\sqrt{1 - \zeta^2}$$
  $$t_p = \frac{\pi}{\omega_d}, \qquad \%OS = 100\,\exp\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right), \qquad t_s \approx \frac{4}{\zeta\omega_n}\ (2\%)$$
* **Unilateral Laplace Transform & $s$-Domain Element Models:**
  $$\mathcal{L}\{f'(t)\} = s F(s) - f(0^-), \qquad f(0^+) = \lim_{s \to \infty} s F(s), \qquad f(\infty) = \lim_{s \to 0} s F(s) \ (\text{poles of } sF(s) \text{ in LHP})$$
  $$V_L(s) = s L I_L(s) - L i_L(0^-) \iff I_L(s) = \frac{V_L(s)}{sL} + \frac{i_L(0^-)}{s}; \qquad V_C(s) = \frac{I_C(s)}{sC} + \frac{v_C(0^-)}{s} \iff I_C(s) = s C V_C(s) - C v_C(0^-)$$

## 5. Two-Port Networks, Fourier Analysis, Filters & Synthesis

* **Two-Port Definitions, Reciprocity, Symmetry & Interconnection Rules:**

| Parameter | Defining Equations | Reciprocity Condition | Symmetry Condition | Interconnection Rule |
| :--- | :--- | :--- | :--- | :--- |
| **$\mathbf{Z}$** | $\mathbf{V} = \mathbf{Z}\mathbf{I}$ | $Z_{12} = Z_{21}$ | $Z_{11} = Z_{22}$ | **Series:** $\mathbf{Z} = \mathbf{Z}_a + \mathbf{Z}_b$ |
| **$\mathbf{Y}$** | $\mathbf{I} = \mathbf{Y}\mathbf{V}$ | $Y_{12} = Y_{21}$ | $Y_{11} = Y_{22}$ | **Parallel:** $\mathbf{Y} = \mathbf{Y}_a + \mathbf{Y}_b$ |
| **$\mathbf{ABCD}$** | $\begin{bmatrix} V_1 \\ I_1 \end{bmatrix} = \begin{bmatrix} A & B \\ C & D \end{bmatrix} \begin{bmatrix} V_2 \\ -I_2 \end{bmatrix}$ | $A D - B C = 1$ | $A = D$ | **Cascade:** $\mathbf{T} = \mathbf{T}_a \mathbf{T}_b$ |
| **$\mathbf{h}$** | $\begin{bmatrix} V_1 \\ I_2 \end{bmatrix} = \begin{bmatrix} h_{11} & h_{12} \\ h_{21} & h_{22} \end{bmatrix} \begin{bmatrix} I_1 \\ V_2 \end{bmatrix}$ | $h_{12} = -h_{21}$ | $\Delta_h = 1$ | **Series-Parallel:** $\mathbf{h} = \mathbf{h}_a + \mathbf{h}_b$ |

* **Fourier Series, Parseval's Theorem & THD:**
  $$f(t) = a_0 + \sum_{n=1}^{\infty}\big[a_n\cos(n\omega_0 t) + b_n\sin(n\omega_0 t)\big] = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}, \qquad P_{\text{avg}} = V_0 I_0 + \sum_{n=1}^{\infty} V_{n,\text{rms}}I_{n,\text{rms}}\cos(\theta_{vn} - \theta_{in})$$
  $$F_{\text{rms}} = \sqrt{A_0^2 + \sum_{n=1}^{\infty} F_{n,\text{rms}}^2}, \qquad \text{THD} = \frac{\sqrt{\sum_{n=2}^{\infty} F_{n,\text{rms}}^2}}{F_{1,\text{rms}}}, \qquad F(j\omega) = \int_{-\infty}^{\infty} f(t)e^{-j\omega t}\, dt$$
* **Image Filters, Attenuators & Network Synthesis:**
  $$Z_{0T} = \sqrt{Z_1 Z_2 + \frac{Z_1^2}{4}}, \quad Z_{0\Pi} = \frac{Z_1 Z_2}{Z_{0T}}, \quad \text{Constant-}k\text{ LPF: } f_c = \frac{1}{\pi\sqrt{LC}},\ R_0 = \sqrt{\frac{L}{C}}; \quad m\text{-Derived: } m = \sqrt{1 - \left(\frac{f_c}{f_\infty}\right)^2}$$
  $$\text{Symmetric T-Pad } (N = V_1/V_2): \quad R_1 = R_0\left(\frac{N - 1}{N + 1}\right), \quad R_2 = R_0\left(\frac{2N}{N^2 - 1}\right); \qquad \text{Butterworth: } |H(j\omega)|^2 = \frac{1}{1 + (\omega/\omega_c)^{2n}}$$
  $$\text{Positive Real } F(s): \ \text{No RHP poles}, \ \text{simple } j\omega\text{-poles with } k_i > 0, \ \operatorname{Re}\{F(j\omega)\} \ge 0\ \forall\omega, \ |m - n| \le 1$$

---

[[INDEX|← Syllabus]] | [[01-Basic-Network-Concepts|Chapter 1]] | [[15-Network-Synthesis|Chapter 15]]