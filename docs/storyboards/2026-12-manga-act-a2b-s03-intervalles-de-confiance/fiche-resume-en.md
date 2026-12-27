# Summary sheet · Actuarial path, video 16

**Confidence intervals: claim frequency, Poisson, Student's t, sample size** (session A2b s03 of Actuarial Lab)

Prerequisites: binomial distribution, Var(N) = n × p × (1 − p) (video 9); normal distribution, Φ(1.96) = 0.975, standardisation, central limit theorem, Var(a × X) = a² × Var(X) (video 11); standard deviation s and standard error s ÷ √n (video 14); Poisson standard error √(λ̂ ÷ n), invariance (video 15). Examples from Actu-Basics Insurance, a fictional company.

## 1. The confidence level

- **Definition.** For an estimator θ̂ with standard error se, approximately normal: **95% interval = θ̂ ± 1.96 × se**; the half-width 1.96 × se is the **margin of error**. Over many samples, 95% of these intervals contain θ.
- **Proof.** Z = (θ̂ − θ) ÷ se ≈ N(0; 1) (video 11); P(−1.96 ≤ Z ≤ 1.96) = Φ(1.96) − Φ(−1.96) = 0.975 − (1 − 0.975) = 0.95 (symmetry); multiply by se > 0 and isolate θ: **θ̂ − 1.96 × se ≤ θ ≤ θ̂ + 1.96 × se**.
- **Example 1.1 (animation).** Twenty simulated portfolios of 500 policies, true frequency 7%: 19 intervals out of 20 contain it.
- **Example 1.2 (Kerrich, 10,000 tosses, 5,067 heads).** p̂ = 0.5067; se = 0.0050; margin 0.0098; [0.4969; 0.5165] contains 0.5.

## 2. Proportion and Poisson

- **Proof.** p̂ = N ÷ n; Var(p̂) = Var(N) ÷ n² = p × (1 − p) ÷ n; **se(p̂) = √(p̂ × (1 − p̂) ÷ n)**; Poisson: **se(λ̂) = √(λ̂ ÷ n)** (video 15).
- **Example 2.1.** 35 claims on 500: p̂ = 0.07; se = 0.0114; margin 0.0224; **[4.76%; 9.24%]**.
- **Example 2.2 (animation).** Rate at 5%: with 500 policies, the interval contains 5% (no conclusion); with 5,000 policies, margin 0.71 points, interval [6.29%; 7.71%]: the rate is too low.
- **Example 2.3.** Deaths 11, 14, 9, 13, 16: λ̂ = 12.6; se = 1.59; margin 3.11; **[9.49; 15.71]** deaths a year, i.e. 0.095% to 0.157% of 10,000 insured.

## 3. Mean: Student's t distribution

- **Definition.** Normal observations, estimated s: T = (X̄ − μ) ÷ (s ÷ √n) follows **Student's t with n − 1 degrees of freedom** (heavier tails than the normal; construction: Statistics path, video 34). **95% interval: x̄ ± t(n − 1) × s ÷ √n**, t read at order 0.975.
- **Example 3.1 (animation).** t(9) at order 0.975 = **2.262** (larger than 1.96).
- **Example 3.2.** Ten claims, x̄ = €1,950, s = €1,313.39: s ÷ √10 = 415.33; margin 2.262 × 415.33 = 939.48; **[€1,010.52; €2,889.48]**.

## 4. Sample size

- **Proof.** 1.96 × √(p × (1 − p) ÷ n) ≤ e ⇒ (squared) 1.96² × p × (1 − p) ÷ n ≤ e² ⇒ **n ≥ 1.96² × p × (1 − p) ÷ e²**; halving the margin takes 4 times the data.
- **Example 4.1.** p = 7%, e = 0.005: n ≥ 3.8416 × 0.0651 ÷ 0.000025 = 10,003.5: **10,004 policies**.
- **Example 4.2.** Death rate within 10% (e = 1.26): n ≥ 1.96² × 12.6 ÷ 1.26² = 30.5: **31 years**; hence credibility (blend own experience and a market table).
- **Real fact** (Assuralia, 2025): 6.1 million cars, liability frequency 4.56%: margin of about ± 0.017 points.

## Common mistakes

- Saying "a 95% chance that p is in [0.4969; 0.5165]": once computed, the interval contains p or not; the 95% is about the method.
- Using 1.96 for the mean of ten claims with estimated s: [1,135.95; 2,764.05], too narrow; use t(9) = 2.262.

## Exercises (answers)

1. 48 claims on 800 policies: p̂ = **0.06**; se = **0.0084**; margin 0.0165; **[4.35%; 7.65%]**.
2. *Exam style.* 150 claims on 3,000 policies: p̂ = 0.05; se = 0.00398; **[4.22%; 5.78%]**; margin 0.5 points: n ≥ 0.18248 ÷ 0.000025 = 7,299: **7,300 policies**.

**Key takeaway.** An estimate always comes with its margin of error, and the margin falls like one over the square root of n.
