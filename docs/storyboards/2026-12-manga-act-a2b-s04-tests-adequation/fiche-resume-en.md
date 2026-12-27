# Summary sheet · Actuarial path, video 17

**Goodness-of-fit tests: chi-square, Kolmogorov-Smirnov, Akaike and QQ-plot** (Actuarial Lab session A2b s04)

Prerequisites: binomial and Poisson distributions, Var(N) = E(N) = λ (video 9); exponential and Pareto distributions, distribution function (video 10); normal distribution and central limit theorem (video 11); method of moments (video 14); maximum likelihood and log-likelihood (video 15); reading a chi-square table (video 16 and Statistics path, video 34). Examples from Actu-Basics Insurance, a fictitious company.

## 1. The logic of a test

- **Definition.** H0: "the proposed distribution is right". We compute a statistic T, large when the data move away from H0. **Reject H0 ⇔ T > c ⇔ p-value < 5%**, where c is the 0.95 quantile of T under H0 and the p-value is P(T ≥ observed value), computed assuming H0 is true.
- **Proof (dispersion test).** Poisson: Var(N) = E(N) = λ; (xᵢ − x̄) ÷ √x̄ ≈ N(0; 1); **T = Σ(xᵢ − x̄)² ÷ x̄ ≈ chi-square with n − 1 degrees of freedom**; T too large ⇒ variance larger than the mean ⇒ reject.
- **Example 1.1.** Deaths 11, 14, 9, 13, 16: x̄ = 63 ÷ 5 = 12.6; Σ(xᵢ − x̄)² = 2.56 + 1.96 + 12.96 + 0.16 + 11.56 = 29.2; T = 29.2 ÷ 12.6 = **2.32**; 4 df, c = 9.488: not rejected.
- **Example 1.2 (animation).** On the chi-square with 4 df: threshold 9.488 read in the table, T = 2.32 far below, p-value ≈ 0.68.

## 2. The chi-square test

- **Definition.** n observations in k classes; Oⱼ observed, **Eⱼ = n × P(class j)** expected under H0, at least 5 (otherwise group classes). **χ² = Σ (Oⱼ − Eⱼ)² ÷ Eⱼ**, compared with the chi-square with **k − 1 − m degrees of freedom** (m parameters estimated from the data).
- **Proof.** Oⱼ ~ Binomial(n; pⱼ) (video 9) ⇒ E(Oⱼ) = n × pⱼ = Eⱼ; Var(Oⱼ) = n × pⱼ × (1 − pⱼ) ≈ Eⱼ; (Oⱼ − Eⱼ) ÷ √Eⱼ ≈ N(0; 1) (video 11); the sum of squares ≈ chi-square. Dividing by E scales each gap by its variance.
- **Example 2.1 (Bortkiewicz, deaths by horse kick, 200 years).** λ̂ = 122 ÷ 200 = 0.61; E₀ = 200 × e^(−0.61) = 108.67; E₁ = 200 × 0.61 × e^(−0.61) = 66.29; "3 or more" would expect 4.82 < 5, grouped: E₂₊ = 200 − 108.67 − 66.29 = 25.04; **3 classes, 1 df**.
- **Example 2.2 (animation).** Contributions 0.001 + 0.025 + 0.037: **χ² = 0.06 ≤ 3.841**: the Poisson distribution is not rejected.

## 3. The Kolmogorov-Smirnov test

- **Definition.** Fn(x) = share of the n observations less than or equal to x; F = distribution function of the tested distribution, fully given in advance. **D = maxₓ |Fn(x) − F(x)|**, the largest vertical gap between the staircase and the curve. Reject at 5% if D exceeds the table: 0.409 for n = 10, 0.563 for n = 5, about 1.36 ÷ √n for large n.
- **Example 3.1 (animation).** Ten claims against the market exponential with mean €2,000: at €600, F(600) = 1 − e^(−600/2,000) = 0.259 and Fn = 0 just before: **D = 0.259 ≤ 0.409**, not rejected.

## 4. Choosing a distribution: Akaike and QQ-plot

- **Definition.** For a distribution with k parameters estimated by maximum likelihood: **AIC = 2 × k − 2 × ln L̂**; keep the distribution with the smallest AIC.
- **Example 4.1.** Exponential: ln L̂ = −10 × ln 1,950 − 10 = −85.76; AIC = 2 × 1 + 2 × 85.76 = **173.51**. Pareto with scale €3,000: α̂ = 2.12, ln L̂ = −87.27, AIC = **176.55**. Keep the exponential.
- **Example 4.2 (animation, QQ-plot).** Model quantiles qᵢ = −θ × ln(1 − (i − 0.5) ÷ n) against sorted observed values; points near the diagonal support the distribution; gaps show where it breaks down (q = 5,842 against x = 4,800 for the largest claim).

## Common mistakes

- Reading the p-value as P(Poisson true): it is computed assuming the distribution is true; "not rejected" ≠ "proven".
- Forgetting estimated parameters: with λ estimated, df = 3 − 1 − 1 = 1 (c = 3.841), not 2 (c = 5.991).
- Using the Kolmogorov-Smirnov table with θ estimated from the same data: the table is then too lenient.

## Exercises (answers)

1. 800 contracts: 540, 210, 40, 10 (3 or more) against a given Poisson 0.4: E = 536.26; 214.50; 42.90; 6.34; χ² = 0.026 + 0.095 + 0.196 + 2.111 = **2.43 ≤ 7.815** (3 df): keep the distribution.
2. Five claims €200, 300, 800, 1,200, 1,500 against the exponential with mean €1,000: F = 0.181; 0.259; 0.551; 0.699; 0.777; **D = 1 − 0.777 = 0.223 ≤ 0.563**: not rejected.
3. *Exam style.* 500 contracts: 295, 135, 50, 20 (3 or more), fitted Poisson: λ̂ = (135 + 2 × 50 + 3 × 20) ÷ 500 = 0.59; E = 277.16; 163.53; 48.24; 11.07; χ² = 1.15 + 4.98 + 0.06 + 7.20 = **13.39 > 5.991** (2 df): reject, overdispersion.

**Key takeaway.** A goodness-of-fit test measures the gap between the data and the distribution, and each estimated parameter costs one degree of freedom.
