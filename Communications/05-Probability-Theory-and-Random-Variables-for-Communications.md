---
subject: "Communications"
topic: 5
status: figures-pending
tags:
  - ec
  - communications
---

[[INDEX|← Syllabus]] | [[04-Radio-Transmitters-Superheterodyne-Receivers-and-Multiplexing|← Previous]] | [[06-Random-Processes-PSD-and-AWGN|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 5. Probability Theory and Random Variables for Communications

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Probability and Random Variables))
    Axiomatic Probability
      Sample Space Events Kolmogorov Axioms
      Conditional Probability Independence Bayes Rule
      Binary Channel Error Intuition
    Random Variables and Moments
      CDF PDF and PMF Properties
      Mean Variance Moments
      Characteristic Function MGF Chebyshev Bound
    Canonical Comm Distributions
      Bernoulli Binomial Poisson Uniform
      Gaussian Q-Function erfc and Chernoff Bounds
      Exponential Rayleigh Rician Chi-Square
    Multiple RVs and Transformations
      Joint Marginal Conditional Correlation
      Jacobian Transformation and PDF Convolution
      Multivariate Gaussian and Central Limit Theorem
```

---

## 5.1 Axiomatic Probability and Conditional Inference

If you already knew with 100% certainty what message a transmitter was about to send, you wouldn't need to build a communication link at all! Both the **information source** (unpredictable messages) and the **channel noise** (unpredictable thermal fluctuations and fading) are inherently **random**. Probability theory is therefore the exact mathematical engine behind noise analysis (Chapter 7), optimal digital detection (Chapter 10–11), information theory (Chapter 13–14), and wireless fading (Chapter 17).

### 5.1.1 Sample space, events, Kolmogorov's axioms, and basic probability theorems

A **random experiment** (such as transmitting a bit through a noisy channel or measuring a thermal noise voltage at time $t_0$) is modeled by a probability triple $(\Omega, \mathcal{F}, P)$:
* **Sample Space ($\Omega$):** The set of all possible elementary outcomes $\omega$.
* **Event ($A \subseteq \Omega$):** Any subset of outcomes to which we assign a probability. The null set $\emptyset$ is the impossible event; $\Omega$ is the certain event.
* **Kolmogorov's Three Axioms:** Every valid probability measure $P(\cdot)$ satisfies:
  1. **Non-negativity:** $P(A) \ge 0$ for every event $A$.
  2. **Normalization:** $P(\Omega) = 1$.
  3. **Countable Additivity:** For mutually exclusive (disjoint) events $A_1, A_2, \dots$ ($A_i \cap A_j = \emptyset$ for $i \ne j$),
     $$P\!\left(\bigcup_{i=1}^{\infty} A_i\right) = \sum_{i=1}^{\infty} P(A_i)$$

From these three axioms follow every standard probability identity:
* **Complement rule:** $P(A^c) = 1 - P(A)$ and $P(\emptyset) = 0$.
* **Inclusion–Exclusion (Union rule):** $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
* **Union Bound (Boole's Inequality):** For *any* events $A_1, \dots, A_M$ (even overlapping!),
  $$P\!\left(\bigcup_{i=1}^{M} A_i\right) \le \sum_{i=1}^{M} P(A_i)$$
  *(We will rely heavily on this exact Union Bound in Chapters 10–11 to upper-bound the symbol error probability of $M$-ary QAM and PSK constellations!)*

### 5.1.2 Conditional probability, statistical independence, Total Probability Theorem, and Bayes' Rule

1. **Conditional Probability:** Given that event $B$ has already occurred (with $P(B) > 0$), the updated probability of event $A$ is:
   $$P(A \mid B) = \frac{P(A \cap B)}{P(B)} \implies P(A \cap B) = P(A \mid B)\,P(B) = P(B \mid A)\,P(A)$$
2. **Statistical Independence:** Events $A$ and $B$ are independent iff knowing $B$ gives zero information about $A$:
   $$P(A \mid B) = P(A) \iff P(A \cap B) = P(A)\,P(B)$$
   > [!warning] Never Confuse Mutually Exclusive with Independent!
   > If $A$ and $B$ are **mutually exclusive** ($P(A \cap B) = 0$) with $P(A) > 0, P(B) > 0$, they are **maximally dependent**: seeing $B$ guarantees $A$ did *not* occur ($P(A \mid B) = 0 \ne P(A)$)!
3. **Theorem of Total Probability:** Let $\{A_1, A_2, \dots, A_M\}$ partition $\Omega$ (mutually exclusive and collectively exhaustive: $\bigcup A_i = \Omega$). Then for *any* event $B$:
   $$P(B) = \sum_{i=1}^{M} P(B \mid A_i)\,P(A_i)$$
4. **Bayes' Rule (Inverting Cause and Effect):** Given observed effect $B$, the **a posteriori probability** that cause $A_k$ happened is:
   $$P(A_k \mid B) = \frac{P(B \mid A_k)\,P(A_k)}{P(B)} = \frac{P(B \mid A_k)\,P(A_k)}{\sum_{i=1}^{M} P(B \mid A_i)\,P(A_i)}$$
   In communication receiver language:
   * $P(A_k)$ is the **a priori** (prior) probability of transmitting symbol $A_k$.
   * $P(B \mid A_k)$ is the **likelihood** (channel transition probability of observing $B$ given $A_k$ was sent).
   * $P(A_k \mid B)$ is the **a posteriori** probability—maximizing it yields the **MAP optimal receiver** (Chapter 10)!

### 5.1.3 Binary channel error-probability intuition using Bayes' theorem

```mermaid
flowchart LR
    X0["Tx X = 0 (prior P_0)"] -->|"1 - p_0"| Y0["Rx Y = 0"]
    X0 -->|"p_0 (error)"| Y1["Rx Y = 1"]
    X1["Tx X = 1 (prior P_1)"] -->|"p_1 (error)"| Y0
    X1 -->|"1 - p_1"| Y1
```

Consider a **Binary Asymmetric Channel (BAC)** where transmitted bit $0$ flips to $1$ with crossover probability $p_0 = P(Y=1 \mid X=0)$ and transmitted bit $1$ flips to $0$ with probability $p_1 = P(Y=0 \mid X=1)$.

* **Average probability of bit error ($P_e$)** by Total Probability:
  $$P_e = P(Y=1 \mid X=0)P(X=0) + P(Y=0 \mid X=1)P(X=1) = p_0 P_0 + p_1 P_1$$
  For a **Binary Symmetric Channel (BSC)** ($p_0 = p_1 = p$), $P_e = p(P_0 + P_1) = p$, completely independent of prior bit probabilities!
* **Posterior reliability** when the receiver observes $Y = 1$:
  $$P(X=1 \mid Y=1) = \frac{(1 - p_1)P_1}{(1 - p_1)P_1 + p_0 P_0}$$

#### Worked Example 5.1: Binary Channel Posterior Inference

**Problem:** A digital link transmits bit `0` with probability $0.6$ and bit `1` with probability $0.4$. Because of asymmetric detector thresholds, $P(Y=1 \mid X=0) = 0.05$ and $P(Y=0 \mid X=1) = 0.10$. Find: (a) the probability that the receiver outputs `1`, (b) the average bit-error probability $P_e$, and (c) the probability that `1` was actually sent given that `1` was received.

**Solution:**
1. $P(Y=1) = P(Y=1 \mid X=0)P(X=0) + P(Y=1 \mid X=1)P(X=1) = (0.05)(0.6) + (0.90)(0.4) = 0.03 + 0.36 = \mathbf{0.39}$.
2. $P_e = (0.05)(0.6) + (0.10)(0.4) = 0.03 + 0.04 = \mathbf{0.07}$ ($7\%$).
3. By Bayes' Rule:
   $$P(X=1 \mid Y=1) = \frac{(0.90)(0.4)}{0.39} = \frac{0.36}{0.39} = \frac{12}{13} \approx \mathbf{0.9231}$$

---

## 5.2 Random Variables, Distributions, and Moments

A **random variable (RV)** $X(\omega)$ is a real-valued function mapping every abstract outcome $\omega \in \Omega$ to a real number $x \in \mathbb{R}$ (for example, mapping a physical thermal state to a measured noise voltage in volts).

### 5.2.1 Discrete and continuous random variables: CDF $F_X(x)$, PDF $f_X(x)$, and PMF properties

1. **Cumulative Distribution Function (CDF):** Universally defined for *all* random variables (discrete, continuous, or mixed):
   $$F_X(x) = P(X \le x)$$
   **Mandatory CDF Properties:**
   * $0 \le F_X(x) \le 1$, with $F_X(-\infty) = 0$ and $F_X(+\infty) = 1$.
   * Monotonically non-decreasing: $x_1 < x_2 \implies F_X(x_1) \le F_X(x_2)$.
   * Right-continuous: $\lim_{\epsilon \to 0^+} F_X(x + \epsilon) = F_X(x)$.
   * Interval probability: $P(a < X \le b) = F_X(b) - F_X(a)$.
2. **Probability Mass Function (PMF)** (for discrete RVs taking values $\{x_i\}$):
   $$p_X(x_i) = P(X = x_i), \qquad \sum_i p_X(x_i) = 1, \qquad F_X(x) = \sum_{x_i \le x} p_X(x_i)$$
3. **Probability Density Function (PDF)** (for continuous RVs):
   $$f_X(x) = \frac{dF_X(x)}{dx} \iff F_X(x) = \int_{-\infty}^{x} f_X(u)\,du$$
   **Mandatory PDF Properties:**
   * $f_X(x) \ge 0$ everywhere (note: $f_X(x)$ is a *density*, NOT a probability, so $f_X(x)$ **can exceed $1$** as long as total area equals $1$!).
   * Unit total area: $\int_{-\infty}^{\infty} f_X(x)\,dx = 1$.
   * Interval probability: $P(a \le X \le b) = \int_a^b f_X(x)\,dx$, and for a purely continuous RV $P(X = x_0) = 0$ at any single exact point.

![Figure 5.1](./assets/Figure-5.1.png)
> *Figure 5.1: Relationship between a continuous Probability Density Function $f_X(x)$ (shaded tail area giving $P(a \le X \le b)$) and its monotonically rising Cumulative Distribution Function $F_X(x) \in [0, 1]$.*

### 5.2.2 Statistical expectation, mean, variance, standard deviation, and $n$-th moments

The **expectation** (statistical average) of any function $g(X)$ is:

$$E[g(X)] = \int_{-\infty}^{\infty} g(x)\,f_X(x)\,dx \quad (\text{continuous}), \qquad E[g(X)] = \sum_i g(x_i)\,p_X(x_i) \quad (\text{discrete})$$

Expectation is strictly **linear**: $E[aX + bY + c] = aE[X] + bE[Y] + c$ (even if $X$ and $Y$ are dependent!).

Key moments used constantly in communications:
* **Mean (1st moment / DC component):** $\mu_X = m_1 = E[X]$
* **Mean-Square Value (2nd moment / Total Average Power across $1\,\Omega$):** $m_2 = E[X^2]$
* **$n$-th moment:** $m_n = E[X^n]$; **$n$-th central moment:** $\mu_n = E[(X - \mu_X)^n]$
* **Variance (2nd central moment / AC Fluctuation Power):**
  $$\sigma_X^2 = \operatorname{Var}(X) = E\big[(X - \mu_X)^2\big] = E[X^2] - \big(E[X]\big)^2$$
  Think of that identity physically: **Total Power ($E[X^2]$) = AC Variance Power ($\sigma_X^2$) + DC Power ($\mu_X^2$)!**
* **Scaling property of variance:** $\operatorname{Var}(aX + b) = a^2\operatorname{Var}(X)$ (adding a DC constant $b$ shifts the mean but never changes variance!).
* **Standard Deviation (RMS AC value):** $\sigma_X = \sqrt{\operatorname{Var}(X)}$.

### 5.2.3 Characteristic function $\Phi_X(\omega)$, moment-generating function, and Chebyshev/Markov inequalities

1. **Characteristic Function ($\Phi_X(\omega)$):** Defined as the expectation of $e^{j\omega X}$:
   $$\Phi_X(\omega) = E\big[e^{j\omega X}\big] = \int_{-\infty}^{\infty} f_X(x)\,e^{j\omega x}\,dx$$
   Observe that $\Phi_X(\omega)$ is simply the **inverse Fourier transform** of the PDF (up to $2\pi$)! It *always* exists for every RV ($|\Phi_X(\omega)| \le \Phi_X(0) = 1$) and gives two huge shortcuts:
   - **Moment Generation:** $E[X^n] = \dfrac{1}{j^n}\left.\dfrac{d^n \Phi_X(\omega)}{d\omega^n}\right|_{\omega=0}$.
   - **Sum of Independent RVs:** If $Z = X + Y$ with $X \perp Y$, then $\Phi_Z(\omega) = \Phi_X(\omega)\,\Phi_Y(\omega)$ (turning messy PDF convolutions into simple algebraic multiplication!).
2. **Moment-Generating Function (MGF):** $M_X(s) = E[e^{sX}] = \int_{-\infty}^{\infty} f_X(x)e^{sx}\,dx$, with $E[X^n] = M_X^{(n)}(0)$.
3. **Distribution-Free Tail Bounds:**
   * **Markov's Inequality** (for any non-negative RV $X \ge 0$ and $a > 0$):
     $$P(X \ge a) \le \frac{E[X]}{a}$$
   * **Chebyshev's Inequality** (for *any* RV with finite mean $\mu_X$ and variance $\sigma_X^2$, and any $\epsilon > 0$):
     $$P\big(|X - \mu_X| \ge \epsilon\big) \le \frac{\sigma_X^2}{\epsilon^2} \quad \Longleftrightarrow \quad P\big(|X - \mu_X| \ge k\sigma_X\big) \le \frac{1}{k^2}$$
   * **Chernoff Bound** (exponentially tighter via Markov applied to $e^{sX}$ for $s > 0$):
     $$P(X \ge a) = P(e^{sX} \ge e^{sa}) \le \min_{s > 0}\, e^{-sa} M_X(s)$$

---

## 5.3 Canonical Distributions in Communication Engineering

### 5.3.1 Bernoulli, Binomial, Poisson, and Uniform distributions

| Distribution | PMF / PDF | Mean $E[X]$ | Variance $\sigma_X^2$ | Communications Role |
| :--- | :--- | :--- | :--- | :--- |
| **Bernoulli($p$)** | $P(1)=p,\; P(0)=1-p$ | $p$ | $p(1-p)$ | Single transmitted bit or single bit-error indicator |
| **Binomial($n, p$)** | $\dbinom{n}{k}p^k(1-p)^{n-k}$, $k=0\dots n$ | $np$ | $np(1-p)$ | Number of bit errors in an $n$-bit FEC block over a BSC |
| **Poisson($\lambda$)** | $\dfrac{\lambda^k e^{-\lambda}}{k!}$, $k=0,1,\dots$ | $\lambda$ | $\lambda$ | Photon arrivals in optical receivers; packet arrivals in networks |
| **Uniform($a, b$)** | $\dfrac{1}{b-a}$ for $x \in [a, b]$ | $\dfrac{a+b}{2}$ | $\dfrac{(b-a)^2}{12}$ | **Quantization error** ($-\Delta/2$ to $+\Delta/2 \implies \sigma_q^2 = \Delta^2/12$!) and random carrier phase ($[0, 2\pi)$) |

### 5.3.2 Gaussian (Normal) distribution, standard normal tail $Q(x)$, error function $\operatorname{erfc}(x)$, and tight bounds on $Q(x)$

The **Gaussian (Normal) distribution** $X \sim \mathcal{N}(\mu, \sigma^2)$ is the single most important distribution in communications because thermal noise, shot noise, and interference sums are all Gaussian (by the Central Limit Theorem, §5.4.3):

$$f_X(x) = \frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\left(-\frac{(x - \mu)^2}{2\sigma^2}\right), \qquad -\infty < x < \infty$$

Its characteristic function is $\Phi_X(\omega) = \exp\!\left(j\omega\mu - \frac{1}{2}\sigma^2\omega^2\right)$. Crucially, **any linear combination of independent Gaussian RVs is still Gaussian!**

#### The Standard Normal Tail $Q(x)$ and Complementary Error Function $\operatorname{erfc}(x)$

Because the Gaussian PDF has no elementary closed-form antiderivative, every digital communication BER formula in Chapters 10–18 is written using the **$Q$-function**—the upper-tail probability of a standard normal RV $Z \sim \mathcal{N}(0, 1)$:

$$Q(x) = P(Z > x) = \frac{1}{\sqrt{2\pi}}\int_{x}^{\infty} e^{-u^2/2}\,du$$

For any general Gaussian $X \sim \mathcal{N}(\mu, \sigma^2)$, standardize via $Z = (X - \mu)/\sigma$:

$$P(X > a) = Q\!\left(\frac{a - \mu}{\sigma}\right), \qquad P(X \le a) = 1 - Q\!\left(\frac{a - \mu}{\sigma}\right) = Q\!\left(\frac{\mu - a}{\sigma}\right)$$

Some textbooks (like Haykin and Proakis) also use the **complementary error function** $\operatorname{erfc}(x)$:

$$\operatorname{erf}(x) = \frac{2}{\sqrt{\pi}}\int_{0}^{x} e^{-t^2}\,dt, \qquad \operatorname{erfc}(x) = 1 - \operatorname{erf}(x) = \frac{2}{\sqrt{\pi}}\int_{x}^{\infty} e^{-t^2}\,dt$$

Substituting $u = \sqrt{2}\,t$ gives the **mandatory conversion identity** (memorize cold!):

$$Q(x) = \frac{1}{2}\operatorname{erfc}\!\left(\frac{x}{\sqrt{2}}\right) \quad \Longleftrightarrow \quad \operatorname{erfc}(x) = 2\,Q\!\left(\sqrt{2}\,x\right)$$

**Key Properties & Benchmarks of $Q(x)$:**
* $Q(0) = \frac{1}{2}$, $Q(-\infty) = 1$, $Q(+\infty) = 0$, and symmetry $Q(-x) = 1 - Q(x)$.
* Useful benchmarks: $Q(1) \approx 0.1587$, $Q(2) \approx 0.0228$, $Q(3) \approx 1.35 \times 10^{-3}$, $Q(3.1) \approx 10^{-3}$, $Q(4.75) \approx 10^{-6}$.

#### Tight Analytical Bounds on $Q(x)$ (for $x > 0$)

1. **Chernoff Upper Bound** (simplest & cleanest for coding/BER asymptotic analysis):
   $$Q(x) \le \frac{1}{2}\,e^{-x^2/2} \quad (\text{exact factor } 1/2 \text{ holds for all } x \ge 0!)$$
2. **Tighter Rational Sandwich Bounds** (derived via integration by parts):
   $$\left(1 - \frac{1}{x^2}\right)\frac{1}{\sqrt{2\pi}\,x}\,e^{-x^2/2} < Q(x) < \frac{1}{\sqrt{2\pi}\,x}\,e^{-x^2/2} \qquad (x > 0)$$
   For $x \ge 3$ (standard digital comm operating SNR), the upper bound $\frac{1}{\sqrt{2\pi}x}e^{-x^2/2}$ is accurate within $10\%$!

![Figure 5.2](./assets/Figure-5.2.png)
> *Figure 5.2: Standard Gaussian PDF $\mathcal{N}(0, 1)$ illustrating the tail area $Q(x)$ (left), alongside a semi-log plot comparing exact $Q(x)$ against the Chernoff bound $\frac{1}{2}e^{-x^2/2}$ and tight asymptotic bound $\frac{1}{\sqrt{2\pi}x}e^{-x^2/2}$ (right).*

### 5.3.3 Exponential, Rayleigh, Rician, and Chi-square distributions (envelope and fading statistics)

These four distributions govern **narrowband bandpass noise** (Chapter 6), **non-coherent envelope detection** (Chapter 11), and **wireless multipath fading** (Chapter 17):

1. **Rayleigh Distribution (NLOS Envelope / Noise Envelope):** Let $X, Y \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \sigma^2)$ represent the independent in-phase and quadrature components of narrowband Gaussian noise or scattered multipath waves (with **no** line-of-sight). Then the envelope $R = \sqrt{X^2 + Y^2}$ is **Rayleigh-distributed** and the phase $\Theta = \operatorname{atan2}(Y, X)$ is independent $\operatorname{Uniform}(0, 2\pi)$:
   $$f_R(r) = \frac{r}{\sigma^2}\exp\!\left(-\frac{r^2}{2\sigma^2}\right)u(r)$$
   * Mean: $E[R] = \sigma\sqrt{\dfrac{\pi}{2}} \approx 1.253\sigma$; Mean-square: $E[R^2] = 2\sigma^2$; Variance: $\operatorname{Var}(R) = \left(2 - \dfrac{\pi}{2}\right)\sigma^2 \approx 0.429\sigma^2$.
2. **Exponential Distribution (Instantaneous Fading Power / SNR):** The squared Rayleigh envelope (instantaneous power) $P = R^2 = X^2 + Y^2$ follows an **Exponential distribution** with mean $\bar{P} = 2\sigma^2$:
   $$f_P(p) = \frac{1}{\bar{P}}\exp\!\left(-\frac{p}{\bar{P}}\right)u(p), \qquad E[P] = \bar{P}, \qquad \operatorname{Var}(P) = \bar{P}^2$$
3. **Rician (Rice) Distribution (LOS Signal + Narrowband Noise):** Add a deterministic carrier/LOS component of amplitude $A$ to $X$, so $X \sim \mathcal{N}(A, \sigma^2)$ and $Y \sim \mathcal{N}(0, \sigma^2)$. Then the envelope $R = \sqrt{X^2 + Y^2}$ follows the **Rician PDF**:
   $$f_R(r) = \frac{r}{\sigma^2}\exp\!\left(-\frac{r^2 + A^2}{2\sigma^2}\right) I_0\!\left(\frac{rA}{\sigma^2}\right) u(r)$$
   where $I_0(z) = \frac{1}{2\pi}\int_0^{2\pi} e^{z\cos\theta}\,d\theta$ is the modified Bessel function of the first kind, order zero.
   * When $A = 0$ (no LOS): $I_0(0) = 1 \implies$ collapses to **Rayleigh**!
   * When $A \gg \sigma$ (high SNR / strong LOS): $f_R(r)$ approaches a **Gaussian** $\mathcal{N}(A, \sigma^2)$!
4. **Chi-Square Distribution ($\chi_k^2$):** The sum of squares of $k$ independent $\mathcal{N}(0, \sigma^2)$ RVs, $Z = \sum_{i=1}^k X_i^2$, is **central Chi-square** with $k$ degrees of freedom ($E[Z] = k\sigma^2$, $\operatorname{Var}(Z) = 2k\sigma^4$). Note that for $k = 2$, $\chi_2^2$ is simply the **Exponential** distribution! In wireless communications, $\chi_{2L}^2$ gives the exact post-combining SNR of an $L$-branch Maximal-Ratio Combiner (Chapter 18).

![Figure 5.3](./assets/Figure-5.3.png)
> *Figure 5.3: Comparison of Rayleigh ($A = 0$) and Rician ($A/\sigma = 2, 4$) envelope PDFs demonstrating the smooth transition from skewed Rayleigh fading to a symmetric Gaussian bell centered at $A$ at high carrier-to-noise ratio.*

---

## 5.4 Multiple Random Variables and Transformations

### 5.4.1 Joint, marginal, and conditional PDFs; covariance, correlation coefficient $\rho$, and uncorrelatedness vs. independence

For two continuous RVs $(X, Y)$ described by a **joint PDF** $f_{X,Y}(x, y)$ (satisfying $\iint f_{X,Y}(x,y)\,dx\,dy = 1$):

1. **Marginal PDFs** (integrate out the unwanted variable):
   $$f_X(x) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dy, \qquad f_Y(y) = \int_{-\infty}^{\infty} f_{X,Y}(x, y)\,dx$$
2. **Conditional PDF:** $f_{Y|X}(y \mid x) = \dfrac{f_{X,Y}(x, y)}{f_X(x)}$ (for $f_X(x) > 0$).
3. **Statistical Independence:** $X$ and $Y$ are independent iff their joint PDF factors:
   $$f_{X,Y}(x, y) = f_X(x)\,f_Y(y) \quad \forall (x, y)$$
4. **Correlation, Covariance, and Correlation Coefficient ($\rho$):**
   * **Correlation:** $R_{XY} = E[XY]$. ($X$ and $Y$ are **orthogonal** if $E[XY] = 0$.)
   * **Covariance:** $C_{XY} = \operatorname{Cov}(X, Y) = E\big[(X - \mu_X)(Y - \mu_Y)\big] = E[XY] - \mu_X\mu_Y$.
   * **Normalized Correlation Coefficient:**
     $$\rho_{XY} = \frac{C_{XY}}{\sigma_X \sigma_Y}, \qquad -1 \le \rho_{XY} \le +1 \quad (\text{by Cauchy–Schwarz!})$$
   * **Uncorrelatedness:** $X$ and $Y$ are **uncorrelated** iff $C_{XY} = 0 \iff \rho_{XY} = 0 \iff E[XY] = E[X]E[Y]$.
   * **Variance of a Sum:** $\operatorname{Var}(X \pm Y) = \sigma_X^2 + \sigma_Y^2 \pm 2\operatorname{Cov}(X, Y)$. For uncorrelated RVs, variances simply add: $\operatorname{Var}(X \pm Y) = \sigma_X^2 + \sigma_Y^2$!

> [!warning] Crucial Hierarchy: Independence vs. Uncorrelatedness
> * **Independent $\implies$ Uncorrelated** (ALWAYS true!).
> * **Uncorrelated $\not\implies$ Independent** in general! (Counterexample: let $X \sim \mathcal{N}(0, 1)$ and $Y = X^2$. Clearly $Y$ is 100% determined by $X$, yet $C_{XY} = E[X^3] - 0 = 0$, so they are uncorrelated!)
> * **Golden Exception (Jointly Gaussian RVs):** If $(X, Y)$ are **jointly Gaussian**, then **uncorrelated ($\rho = 0$) $\iff$ statistically independent**! That single fact is why AWGN projections onto orthogonal basis functions are completely independent in Chapters 10–11!

### 5.4.2 Functions of a single random variable ($f_Y(y)$ via Jacobian) and sum of independent random variables (PDF convolution)

#### 1. Transformation of a Single Random Variable: $Y = g(X)$

To find the PDF $f_Y(y)$ of a transformed variable $Y = g(X)$:
1. Solve $y = g(x)$ for all real roots $x_1, x_2, \dots, x_k$.
2. Sum the probability density mapped from each root, scaled by the inverse magnitude of the slope $|g'(x_i)|$:

$$f_Y(y) = \sum_{i=1}^{k} \frac{f_X(x_i)}{\left|g'(x_i)\right|}$$

*(If $y = g(x)$ has no real solution for a given $y$, then $f_Y(y) = 0$.)*

**Example (Full-Wave Squarer / Energy Detector):** Let $X \sim \mathcal{N}(0, \sigma^2)$ and $Y = X^2$. For $y > 0$, there are two roots $x_{1,2} = \pm\sqrt{y}$, with $|g'(x)| = 2|x| = 2\sqrt{y}$. Thus:

$$f_Y(y) = \frac{f_X(\sqrt{y}) + f_X(-\sqrt{y})}{2\sqrt{y}} = \frac{1}{\sqrt{2\pi\sigma^2 y}}\exp\!\left(-\frac{y}{2\sigma^2}\right)u(y)$$

(This is the $\chi_1^2$ distribution!)

#### 2. Sum of Two Independent Random Variables: $Z = X + Y$

Let $X$ and $Y$ be independent with PDFs $f_X(x)$ and $f_Y(y)$. Computing $F_Z(z) = P(X + Y \le z) = \int_{-\infty}^{\infty}\int_{-\infty}^{z-x} f_X(x)f_Y(y)\,dy\,dx$ and differentiating with respect to $z$ proves one of the cleanest theorems in probability:

$$f_Z(z) = \int_{-\infty}^{\infty} f_X(x)\,f_Y(z - x)\,dx = (f_X * f_Y)(z)$$

**The PDF of a sum of independent RVs is the CONVOLUTION of their individual PDFs!** (For instance, the sum of two i.i.d. $\operatorname{Uniform}(0, 1)$ RVs has a **triangular** PDF on $[0, 2]$; adding more uniforms rapidly rounds into a Gaussian bell!)

#### Worked Example 5.2: Transforming a Random Phase Carrier & Rayleigh Derivation

**Problem:** A carrier with random phase is $Y = A\cos\Theta$, where $A > 0$ is constant and $\Theta \sim \operatorname{Uniform}(0, 2\pi)$. Find the PDF $f_Y(y)$, its mean, and its variance.

**Solution:**
1. Range of $Y$: $-A \le y \le A$. For any $y \in (-A, A)$, $y = A\cos\theta$ has **two** roots in $(0, 2\pi)$: $\theta_1 = \arccos(y/A)$ and $\theta_2 = 2\pi - \theta_1$.
2. Slope magnitude at both roots:
   $$|g'(\theta)| = |-A\sin\theta| = A\sqrt{1 - \cos^2\theta} = \sqrt{A^2 - y^2}$$
3. Applying the Jacobian formula with $f_\Theta(\theta) = \frac{1}{2\pi}$:
   $$f_Y(y) = \frac{1/(2\pi)}{\sqrt{A^2 - y^2}} + \frac{1/(2\pi)}{\sqrt{A^2 - y^2}} = \frac{1}{\pi\sqrt{A^2 - y^2}}, \qquad -A < y < A$$
   *(Notice the iconic U-shaped "bathtub" PDF peaking at $\pm A$, because a sinusoid spends most of its time lingering near its peaks and zips quickly through zero!)*
4. Mean & Variance: By even symmetry, $E[Y] = 0$; $E[Y^2] = \frac{1}{2\pi}\int_0^{2\pi} A^2\cos^2\theta\,d\theta = \dfrac{A^2}{2} = \operatorname{Var}(Y)$.

### 5.4.3 Bivariate/multivariate Gaussian distributions and the Central Limit Theorem (CLT)

#### 1. Bivariate & Multivariate Gaussian PDF

Two RVs $(X, Y)$ are **jointly (bivariate) Gaussian** with means $(\mu_X, \mu_Y)$, variances $(\sigma_X^2, \sigma_Y^2)$, and correlation coefficient $\rho \in (-1, 1)$ if their joint PDF is:

$$f_{X,Y}(x, y) = \frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1 - \rho^2}}\exp\!\left(-\frac{1}{2(1-\rho^2)}\left[\frac{(x-\mu_X)^2}{\sigma_X^2} - \frac{2\rho(x-\mu_X)(y-\mu_Y)}{\sigma_X\sigma_Y} + \frac{(y-\mu_Y)^2}{\sigma_Y^2}\right]\right)$$

Look immediately at what happens when $\rho = 0$: the cross-term vanishes and $f_{X,Y}(x, y)$ factors identically into $f_X(x) \cdot f_Y(y)$—**proving mathematically that uncorrelated jointly Gaussian RVs are always independent!**

In general $N$-dimensional matrix notation for a Gaussian random vector $\mathbf{X} \sim \mathcal{N}(\boldsymbol{\mu}, \boldsymbol{\Sigma})$ with mean vector $\boldsymbol{\mu} = E[\mathbf{X}]$ and symmetric positive-definite covariance matrix $\boldsymbol{\Sigma} = E[(\mathbf{X} - \boldsymbol{\mu})(\mathbf{X} - \boldsymbol{\mu})^T]$:

$$f_{\mathbf{X}}(\mathbf{x}) = \frac{1}{(2\pi)^{N/2}|\boldsymbol{\Sigma}|^{1/2}}\exp\!\left(-\frac{1}{2}(\mathbf{x} - \boldsymbol{\mu})^T \boldsymbol{\Sigma}^{-1} (\mathbf{x} - \boldsymbol{\mu})\right)$$

#### 2. The Central Limit Theorem (CLT)

Why do thermal noise in a resistor and scattered multipath waves in a city *both* obey the Gaussian PDF with astonishing precision, even though individual electron collisions and individual building reflections are NOT Gaussian?

> **Central Limit Theorem:** Let $X_1, X_2, \dots, X_n$ be independent, identically distributed (i.i.d.) random variables (from *almost any* distribution!) with finite mean $\mu$ and finite variance $\sigma^2 > 0$. Define the standardized sum:
> $$Z_n = \frac{\sum_{i=1}^{n} X_i - n\mu}{\sigma\sqrt{n}}$$
> Then as $n \to \infty$, the CDF of $Z_n$ converges everywhere to the **standard normal CDF** $\mathcal{N}(0, 1)$:
> $$\lim_{n \to \infty} P(Z_n \le z) = 1 - Q(z)$$

**Physical Significance for Communications:** A single resistor at room temperature contains $\sim 10^{22}$ free electrons undergoing independent random thermal collisions every picosecond; a mobile handset in downtown traffic receives dozens of independent scattered reflections. Summing vast numbers of small independent random disturbances inevitably produces a **Gaussian** voltage—explaining why **AWGN** (Chapter 6) and **Rayleigh/Rician fading** (Chapter 17) are universal models of nature!

![Figure 5.4](./assets/Figure-5.4.png)
> *Figure 5.4: Visual demonstration of the Central Limit Theorem via repeated PDF convolution of i.i.d. $\operatorname{Uniform}(-1, 1)$ random variables for $n = 1$ (box), $n = 2$ (triangle), $n = 3$ (piecewise quadratic), and $n = 12$ (virtually indistinguishable from a Gaussian bell curve).*

---

## Chapter 5 Summary & Key Formulas

| Concept | Key Formula | Core Communications Application |
| :--- | :--- | :--- |
| **Bayes' Rule & Total Prob.** | $P(A_k \mid B) = \dfrac{P(B \mid A_k)P(A_k)}{\sum_i P(B \mid A_i)P(A_i)}$ | Foundation of MAP optimal receivers and channel error analysis. |
| **Union Bound** | $P\!\left(\bigcup_{i=1}^M A_i\right) \le \sum_{i=1}^M P(A_i)$ | Upper-bounding $M$-ary constellation symbol error rates. |
| **Variance Identity** | $\sigma_X^2 = E[X^2] - (E[X])^2$; $\;\operatorname{Var}(aX+b) = a^2\sigma_X^2$ | Total power = AC variance power + DC power. |
| **Uniform Quantization Noise** | $X \sim U(-\Delta/2, \Delta/2) \implies \sigma_q^2 = \dfrac{\Delta^2}{12}$ | Exact quantization noise power in PCM (Chapter 8). |
| **$Q$-function & $\operatorname{erfc}$** | $Q(x) = \frac{1}{2}\operatorname{erfc}\!\left(\frac{x}{\sqrt{2}}\right) \le \frac{1}{2}e^{-x^2/2}$ | Universal expression for BER of BPSK, QPSK, QAM, FSK in AWGN. |
| **Rayleigh / Rician / Exp.** | $R = \sqrt{X^2 + Y^2}$ (Rayleigh if $A=0$, Rician if $A>0$); $R^2 \sim \text{Exp}$ | Bandpass noise envelope and wireless NLOS/LOS fading models. |
| **Uncorrelated vs. Indep.** | Indep. $\implies \rho = 0$; converse holds **iff jointly Gaussian** | Makes orthogonal AWGN noise coordinates independent in signal space. |
| **Transformations & Sums** | $f_Y(y) = \sum_i \dfrac{f_X(x_i)}{|g'(x_i)|}$; $\;f_{X+Y}(z) = (f_X * f_Y)(z)$ | Finding output PDFs of nonlinear detectors and signal + noise sums. |

---

[[INDEX|← Syllabus]] | [[04-Radio-Transmitters-Superheterodyne-Receivers-and-Multiplexing|← Previous]] | [[06-Random-Processes-PSD-and-AWGN|Next →]] | [[CHEATSHEET|Cheat Sheet]]
