---
subject: "Control Systems"
topic: 7
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion|← Previous]] | [[08-Frequency-Domain-Analysis-and-Bode-Plots|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 7. Root Locus Techniques

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Root Locus Techniques))
    Mathematical Foundation
      Closed-Loop Pole Migration with Gain K
      Evans Characteristic Form
      Magnitude and Angle Conditions
      Vector Geometry in s-Plane
    Construction Rules K >= 0
      Branches Symmetry Start and End Points
      Real-Axis Segments
      Asymptotes Angles and Centroid
      Breakaway and Break-In Points
      Imaginary-Axis Crossings
      Angles of Departure and Arrival
      Gain Calibration
    Special Geometries and Extensions
      Complementary Root Locus K < 0
      Circular and Elliptical Loci
      Root Contours Non-Gain Parameter
      Transport Lag Root Locus
    Pole and Zero Addition Effects
      Adding Open-Loop Poles
      Adding Open-Loop Zeros
      Transient Spec Design on Root Locus
```

---

## 7.1 Motivation and Mathematical Foundation

Routh-Hurwitz (Chapter 6) tells you *whether* closed-loop poles sit in the Left-Half Plane, but it is blind to *where* they sit—so it cannot tell you overshoot, settling time, or how turning a single gain knob $K$ moves the poles around the $s$-plane. In 1948, Walter R. Evans invented the **Root Locus**: a single continuous geometric roadmap showing the exact trajectories traced by **all closed-loop poles** as loop gain $K$ sweeps from $0$ to $+\infty$—computed solely from the **open-loop poles and zeros** without ever factoring high-order polynomials!

### 7.1.1 Geometric intuition: tracking closed-loop poles as gain $K$ varies from $0$ to $\infty$

At $K = 0$ (open loop), the closed-loop poles sit directly on the open-loop poles. As you dial up the amplifier gain $K$, feedback pulls the poles away from their starting positions along smooth curves—often merging on the real axis, breaking away into complex conjugate pairs (creating underdamped ringing), and eventually migrating either toward finite open-loop zeros or toward infinity along straight asymptotes.

![Figure 7.1](./assets/Figure-7.1.png)
> *Figure 7.1: Day-1 intuition of Root Locus: tracking two closed-loop poles of $G(s)H(s) = \frac{K}{s(s+a)}$ as gain $K$ increases from $0$ (real open-loop poles at $0$ and $-a$), through critical damping at the breakaway point $s = -a/2$, into underdamped complex conjugate vertical branches.*

### 7.1.2 Characteristic equation in Evans form: $1 + K \frac{N(s)}{D(s)} = 0$

Any closed-loop characteristic equation linear in a real parameter $K$ can be rearranged into **Evans standard form**:

$$1 + K G_0(s) H_0(s) = 1 + K \frac{\prod_{i=1}^{m} (s - z_i)}{\prod_{j=1}^{n} (s - p_j)} = 0$$

where $z_1, \dots, z_m$ are the $m$ finite open-loop zeros, $p_1, \dots, p_n$ are the $n$ finite open-loop poles, and $n \ge m$ for physically proper systems.

### 7.1.3 Magnitude condition $|K G(s) H(s)| = 1$ and angle condition $\angle G(s) H(s) = \pm (2q + 1)180^\circ$

Rewriting Evans form as $K G_0(s) H_0(s) = -1 = 1\angle \pm(2q+1)180^\circ$ splits the single complex equation into two real conditions that every point $s$ on the root locus ($K \ge 0$) MUST satisfy simultaneously:

1. **Angle Condition (Determines the *Shape* of the Root Locus):**
   $$\angle G_0(s)H_0(s) = \sum_{i=1}^{m} \angle(s - z_i) - \sum_{j=1}^{n} \angle(s - p_j) = \pm (2q + 1)180^\circ \qquad (q = 0, 1, 2, \dots)$$
   Notice that the angle condition is **completely independent of $K$**! Every geometric rule for sketching the locus comes straight from this single angle identity.

2. **Magnitude Condition (Calibrates the *Gain $K$* at Any Point on the Locus):**
   $$|K G_0(s)H_0(s)| = 1 \implies K = \frac{\displaystyle\prod_{j=1}^{n} |s - p_j|}{\displaystyle\prod_{i=1}^{m} |s - z_i|} = \frac{\text{Product of vector lengths from all open-loop poles to } s}{\text{Product of vector lengths from all open-loop zeros to } s}$$

### 7.1.4 Graphical interpretation of pole and zero vectors from a test point $s_0$

Draw directed vectors in the $s$-plane from each open-loop pole $p_j$ to a test point $s_0$ (length $l_{pj} = |s_0 - p_j|$, angle $\phi_j = \angle(s_0 - p_j)$) and from each open-loop zero $z_i$ to $s_0$ (length $l_{zi} = |s_0 - z_i|$, angle $\theta_i = \angle(s_0 - z_i)$). Test point $s_0$ lies on the root locus if and only if $\sum \theta_i - \sum \phi_j$ is an odd multiple of $180^\circ$.

![Figure 7.2](./assets/Figure-7.2.png)
> *Figure 7.2: Vector geometry at a test point $s_0$ in the $s$-plane illustrating open-loop pole vectors $(s_0 - p_j)$ with angles $\phi_j$ and zero vectors $(s_0 - z_i)$ with angles $\theta_i$ used in the angle and magnitude conditions.*

---

## 7.2 Complete Rules for Constructing the Root Locus ($K \ge 0$)

### 7.2.1 Number of branches ($n$) and symmetry about the real axis

* **Number of Branches:** Because the characteristic polynomial $D(s) + K N(s) = 0$ has degree $n$ (assuming $n \ge m$), there are exactly **$n$ closed-loop poles** for every value of $K$, tracing **$n$ continuous branches** of the root locus.
* **Symmetry:** Because all coefficients of $D(s)$ and $N(s)$ are real, complex roots always occur in conjugate pairs—so the entire root locus is **strictly symmetric about the real axis**.

### 7.2.2 Starting points ($K = 0$ at open-loop poles) and ending points ($K \to \infty$ at finite open-loop zeros and zeros at infinity)

Rewrite $D(s) + K N(s) = 0$:
* As $K \to 0^+$, $D(s) \to 0$: all $n$ branches **start at the $n$ open-loop poles** ($p_1, \dots, p_n$).
* Dividing by $K$ gives $\frac{1}{K} D(s) + N(s) = 0$. As $K \to \infty$, either $N(s) \to 0$ or $|s| \to \infty$: **$m$ branches terminate at the $m$ finite open-loop zeros** ($z_1, \dots, z_m$), and the remaining **$(n - m)$ branches travel to infinity** (terminating at $n - m$ zeros at infinity).

### 7.2.3 Real-axis root locus segments (odd count of poles + zeros to the right)

For any test point $s_0$ on the real axis:
* Complex conjugate pole/zero pairs contribute net angle $0^\circ$ (their angles $+\phi$ and $-\phi$ cancel identically!).
* Every real pole or zero to the **left** of $s_0$ contributes $0^\circ$.
* Every real pole or zero to the **right** of $s_0$ contributes $\pm 180^\circ$.

Therefore, a segment of the real axis belongs to the root locus ($K \ge 0$) **if and only if the total number of real open-loop poles PLUS finite real open-loop zeros lying strictly to its right is ODD**.

### 7.2.4 Asymptotes of branches going to infinity: number ($n - m$), angles $\theta_a = \frac{(2q+1)180^\circ}{n-m}$, and centroid $\sigma_a$

For very large $|s| \gg |p_j|, |z_i|$, all finite poles and zeros cluster near the origin relative to $s$, so $G_0(s)H_0(s) \approx \frac{1}{(s - \sigma_a)^{n-m}}$. Applying the angle condition $\angle(s - \sigma_a)^{-(n-m)} = -(n-m)\theta_a = \pm(2q+1)180^\circ$:

1. **Number of Asymptotes:** $n - m$ (equal to the relative degree).
2. **Asymptote Angles ($\theta_a$):**
   $$\theta_a = \frac{(2q + 1)\, 180^\circ}{n - m}, \qquad q = 0, 1, 2, \dots, (n - m - 1)$$
   * $n - m = 1$: $180^\circ$
   * $n - m = 2$: $\pm 90^\circ$
   * $n - m = 3$: $\pm 60^\circ, 180^\circ$
   * $n - m = 4$: $\pm 45^\circ, \pm 135^\circ$
3. **Centroid ($\sigma_a$, exact real-axis intersection of all asymptotes):** Expanding $\frac{s^m - (\sum z_i)s^{m-1} + \dots}{s^n - (\sum p_j)s^{n-1} + \dots} = \frac{1}{s^{n-m} - (\sum p_j - \sum z_i)s^{n-m-1} + \dots}$ and matching the second term of $(s - \sigma_a)^{n-m} = s^{n-m} - (n - m)\sigma_a s^{n-m-1} + \dots$ yields:
   $$\sigma_a = \frac{\displaystyle\sum_{j=1}^{n} \operatorname{Re}(p_j) - \sum_{i=1}^{m} \operatorname{Re}(z_i)}{n - m} = \frac{\sum (\text{finite poles}) - \sum (\text{finite zeros})}{n - m}$$
   *(Imaginary parts of conjugate pairs cancel automatically, so $\sigma_a$ is always strictly real!)*

> [!important] Key Fact
> **Sum of Closed-Loop Poles Conservation:** Whenever $n - m \ge 2$, the coefficient of $s^{n-1}$ in $D(s) + K N(s) = 0$ is **completely independent of $K$**! Consequently, the **sum of all closed-loop poles stays strictly constant** for every gain $K$: as some branches move rightward toward the RHP, other branches must move leftward by an equal net real amount.

### 7.2.5 Breakaway and break-in points: derivation via $\frac{dK}{ds} = 0$ and validation via angle condition

Whenever two (or $r$) branches meet on the real axis and split into complex conjugates (**breakaway point**), or complex branches return and merge onto the real axis (**break-in point**), the characteristic equation has a **multiple root** at that value of $K$.

Writing $K(s) = -\dfrac{D(s)}{N(s)}$ along the real axis:
* Between two real poles on a real-axis locus segment, $K = 0$ at both poles and $K > 0$ in between, so $K(s)$ reaches a **local maximum** at the breakaway point.
* Between two real zeros on a real-axis locus segment, $K \to \infty$ at both zeros, so $K(s)$ reaches a **local minimum** at the break-in point.

In both cases, a necessary condition for a breakaway or break-in point is:

$$\frac{dK}{ds} = 0 \qquad \Longleftrightarrow \qquad N(s)D'(s) - D(s)N'(s) = 0 \qquad \Longleftrightarrow \qquad \sum_{j=1}^{n} \frac{1}{s - p_j} = \sum_{i=1}^{m} \frac{1}{s - z_i}$$

* **Validation:** Not every root of $\frac{dK}{ds} = 0$ is a valid breakaway/break-in point! A candidate root $s_b$ is valid for $K \ge 0$ **if and only if** $s_b$ actually lies on a valid root-locus segment (giving $K(s_b) = -D(s_b)/N(s_b) > 0$). Roots giving $K < 0$ belong to the complementary root locus!
* **Breakaway Angle:** When $r$ branches meet at a breakaway point, they depart symmetrically at angles spaced by $\pm \dfrac{180^\circ}{r}$ (so $r = 2$ branches always break away vertically at $\pm 90^\circ$!).

### 7.2.6 Imaginary-axis ($j\omega$) crossings via Routh-Hurwitz array or $s = j\omega$ substitution

To find exact points where branches cross into the RHP (determining marginal stability gain $K_{\text{cr}}$ and oscillation frequency $\omega_{\text{osc}}$):
1. **Routh-Hurwitz Method:** Build the Routh array of $D(s) + K N(s) = 0$, force the $s^1$ row to zero to find $K = K_{\text{cr}}$, and solve the $s^2$ auxiliary equation $A(s) = 0$ for $s = \pm j\omega_{\text{osc}}$.
2. **Direct $s = j\omega$ Substitution:** Substitute $s = j\omega$ into $D(j\omega) + K N(j\omega) = 0$, separate into Real part $= 0$ and Imaginary part $= 0$, and solve the two real equations simultaneously for $\omega$ and $K > 0$.

### 7.2.7 Angles of departure from complex poles and angles of arrival at complex zeros

Consider a test point $s_\epsilon$ lying an infinitesimal distance $\epsilon \to 0$ from a simple complex open-loop pole $p_k$ along its departure direction $\phi_{d,k} = \angle(s_\epsilon - p_k)$. Applying the angle condition at $s_\epsilon \to p_k$:

$$\sum_{i=1}^{m} \angle(p_k - z_i) - \phi_{d,k} - \sum_{\substack{j=1 \\ j \ne k}}^{n} \angle(p_k - p_j) = \pm 180^\circ$$

Solving for the **Angle of Departure ($\phi_{d,k}$)** from complex pole $p_k$:

$$\phi_{d,k} = 180^\circ - \sum_{\substack{j=1 \\ j \ne k}}^{n} \angle(p_k - p_j) + \sum_{i=1}^{m} \angle(p_k - z_i)$$

By the exact same limit around a simple complex open-loop zero $z_k$, the **Angle of Arrival ($\theta_{a,k}$)** is:

$$\theta_{a,k} = 180^\circ - \sum_{\substack{i=1 \\ i \ne k}}^{m} \angle(z_k - z_i) + \sum_{j=1}^{n} \angle(z_k - p_j)$$

*(For a repeated pole of multiplicity $r$ at $p_k$, divide the right-hand side with $(2q+1)180^\circ$ by $r$.)*

![Figure 7.3](./assets/Figure-7.3.png)
> *Figure 7.3: Complete annotated Root Locus geometry for a third-order plant with a complex pole pair illustrating real-axis segments, asymptotes radiating from centroid $\sigma_a$, angle of departure $\phi_d$, breakaway point $s_b$, and $j\omega$-axis crossing at $\pm j\omega_{\text{osc}}$ ($K = K_{\text{cr}}$).*

### 7.2.8 Exact gain calibration $K$ at any point on the locus using the magnitude condition

Once the root locus is sketched, pick any desired closed-loop pole location $s_d$ on the locus (for example, where a branch intersects a constant-$\zeta$ ray). The exact loop gain $K$ placing a closed-loop pole at $s_d$ is immediately:

$$K = \frac{1}{|G_0(s_d)H_0(s_d)|} = \frac{\prod_{j=1}^{n} |s_d - p_j|}{\prod_{i=1}^{m} |s_d - z_i|}$$

### 7.2.9 Summary checklist of all root locus construction rules

| Rule | Feature | Formula / Criterion ($K \ge 0$) |
| :---: | :--- | :--- |
| **1** | Branches & Symmetry | $n$ branches; strictly symmetric about the real axis |
| **2** | Start & End Points | Start ($K=0$) at $n$ open-loop poles; end ($K\to\infty$) at $m$ finite zeros and $(n-m)$ zeros at $\infty$ |
| **3** | Real-Axis Segments | Point is on locus iff count of real (poles + zeros) to its right is **odd** |
| **4** | Asymptotes | $n - m$ rays at $\theta_a = \frac{(2q+1)180^\circ}{n-m}$ intersecting at $\sigma_a = \frac{\sum p_j - \sum z_i}{n-m}$ |
| **5** | Breakaway / Break-In | Solve $\frac{dK}{ds} = 0$ where $K = -D(s)/N(s)$; keep roots giving $K > 0$ |
| **6** | $j\omega$-Axis Crossings | Routh array $s^1$ row $= 0$ (or $s = j\omega$ Real/Imag $= 0$) |
| **7** | Departure / Arrival Angles | $\phi_d = 180^\circ - \sum \phi_p + \sum \theta_z$; $\quad \theta_a = 180^\circ - \sum \theta_z + \sum \phi_p$ |
| **8** | Gain Calibration | $K = \dfrac{\prod |s - p_j|}{\prod |s - z_i|}$ |

---

## 7.3 Special Root Locus Geometries and Extensions

### 7.3.1 Complementary (inverse) root locus for negative gain ($K < 0$, angle condition $360^\circ q$)

When loop gain $K$ varies from $0$ to $-\infty$ (positive feedback or an inverting sign in the loop), $K G_0(s)H_0(s) = -1$ becomes $|K| G_0(s)H_0(s) = +1 = 1\angle 360^\circ q$. The **Complementary Root Locus (CRL)** uses the exact same rules as the standard root locus with **three angle-related flips**:

1. **Angle Condition:** $\angle G_0(s)H_0(s) = \pm 360^\circ q$ ($0^\circ$ condition instead of $180^\circ$).
2. **Real-Axis Segments:** Point is on the CRL iff the count of real (poles + zeros) to its right is **EVEN** (including $0$!). Together, the standard root locus and complementary root locus cover the **entire real axis**.
3. **Asymptote Angles & Departure/Arrival:** $\theta_a = \dfrac{360^\circ q}{n - m}$ (note: **centroid $\sigma_a$ and breakaway equation $\frac{dK}{ds}=0$ remain IDENTICAL**!), and replace $180^\circ$ with $0^\circ$ in departure/arrival angle formulas.

### 7.3.2 Circular and elliptical root locus configurations (two poles and one zero)

A famous GATE EC geometry occurs when $G_0(s)H_0(s)$ has **two poles** ($p_1, p_2$, real or complex conjugate) and **one finite real zero** ($z$) lying strictly to the left of both poles:

$$G_0(s)H_0(s) = \frac{s + z}{(s + p_1)(s + p_2)} \qquad (z > \operatorname{Re}(p_1), \operatorname{Re}(p_2))$$

The complex branches trace an **exact circle** in the $s$-plane:
* **Center of Circle:** Strictly at the **open-loop zero** $s = -z$!
* **Radius of Circle:** Geometric mean of distances from the zero to the two poles:
  $$R = \sqrt{(z - p_1)(z - p_2)} = \sqrt{|(-z) - p_1|\cdot|(-z) - p_2|}$$
  The circle intersects the real axis at the breakaway point $-z + R$ and break-in point $-z - R$.

![Figure 7.4](./assets/Figure-7.4.png)
> *Figure 7.4: Exact circular root locus for a two-pole, one-zero system ($z > p_1, p_2$) centered precisely at the open-loop zero $s = -z$ with radius $R = \sqrt{(z-p_1)(z-p_2)}$, showing breakaway and break-in points at $-z \pm R$.*

### 7.3.3 Root contours for varying a non-gain parameter ($\alpha, \tau, a$) by rewriting into Evans form

Root locus is not limited to forward gain $K$! To plot closed-loop poles as **any single parameter** $\alpha$ (a resistor, damper, or compensator zero location) varies from $0$ to $\infty$, isolate all terms containing $\alpha$ in the characteristic equation and divide by the $\alpha$-free terms:

$$P_1(s) + \alpha P_2(s) = 0 \implies 1 + \alpha \frac{P_2(s)}{P_1(s)} = 0$$

This puts the equation into exact Evans form with effective open-loop transfer function $G_{\text{eff}}(s) = P_2(s)/P_1(s)$. Plotting a family of such loci as two parameters vary sequentially generates **Root Contours**.

### 7.3.4 Root locus of systems with transport lag ($e^{-sT}$)

A pure time delay $e^{-sT}$ has unit magnitude $|e^{-j\omega T}| = 1$ on the $j\omega$-axis, magnitude $e^{-\sigma T}$ off the axis, and adds an unbounded linear phase lag $-\omega T$ (in radians). Modifying the angle condition gives:

$$\angle G_0(s)H_0(s) - \omega T = \pm(2q + 1)\pi$$

Because $\omega T$ sweeps through infinitely many multiples of $2\pi$, a system with transport lag possesses **infinitely many root locus branches**, bending existing branches sharply rightward toward the RHP and drastically lowering the critical gain $K_{\text{cr}}$.

---

## 7.4 Effect of Adding Open-Loop Poles and Zeros

Understanding how adding a single open-loop pole or zero warps the root locus is the direct conceptual bridge to compensator design (Chapter 10).

![Figure 7.5](./assets/Figure-7.5.png)
> *Figure 7.5: Visual deformation of the root locus of $G(s) = \frac{K}{s(s+a)}$ when: (a) an extra open-loop LHP pole is added (pulls branches rightward into the RHP, reducing stability), versus (b) an extra open-loop LHP zero is added (bends branches leftward deep into the LHP, increasing stability and speed).*

### 7.4.1 Effect of adding an open-loop pole (shifts centroid right, reduces stability margin, slows settling)

Adding a finite open-loop LHP pole at $s = -p_a$ contributes extra negative phase angle $-\angle(s + p_a)$, increases $(n - m)$ by $1$, and shifts the asymptote centroid $\sigma_a$ **to the right** (closer to or into the RHP):
* **Pulls root locus branches rightward** toward the unstable RHP.
* **Decreases relative stability** (lower damping ratio $\zeta$ and lower $K_{\text{cr}}$).
* **Increases settling time $t_s$** (slower decay rate $\sigma$).

### 7.4.2 Effect of adding an open-loop zero (shifts centroid left, increases stability margin, speeds transient response)

Adding a finite open-loop LHP zero at $s = -z_a$ contributes positive phase angle $+\angle(s + z_a)$, decreases $(n - m)$ by $1$, and shifts the asymptote centroid $\sigma_a$ **to the left** (deep into the stable LHP):
* **Pulls root locus branches leftward** away from the $j\omega$-axis (can even render an unconditionally unstable 3rd-order plant stable for *all* $K > 0$!).
* **Increases relative stability** and **reduces settling time $t_s$** (this is the exact physical mechanism behind PD and Phase-Lead compensators!).

### 7.4.3 Using root locus for transient design ($\zeta$ rays, constant-$\sigma$ lines, and closed-loop pole placement)

```mermaid
flowchart LR
    SPEC["Time-Domain Specs (M_p and t_s)"] --> REG["Map Desired Region in s-Plane (zeta ray and -sigma line)"]
    REG --> CHK{"Does Uncompensated Root Locus Pass Through Desired Pole s_d?"}
    CHK -- "Yes" --> GAIN["Tune Gain K via Magnitude Condition K = 1 / |G0(s_d)H0(s_d)|"]
    CHK -- "No" --> COMP["Compute Angle Deficiency and Insert Lead/Lag Compensator Poles and Zeros"]
```

Overlaying the Chapter 4 transient constraints ($\theta = \cos^{-1}\zeta$ ray for maximum $\%M_p$, vertical line $\sigma = 4/t_s$ for maximum $2\%$ settling time) directly onto the root locus immediately reveals whether simple gain tuning $K$ can satisfy all transient specifications—or whether an open-loop zero/pole compensator is required to bend the locus through the target pole $s_d$!

---

[[INDEX|← Syllabus]] | [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion|← Previous]] | [[08-Frequency-Domain-Analysis-and-Bode-Plots|Next →]] | [[CHEATSHEET|Cheat Sheet]]
