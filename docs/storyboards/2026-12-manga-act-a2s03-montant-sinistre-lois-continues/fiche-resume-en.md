# Summary sheet · Actuarial path, video 10

**Claim size: density, survival, quantile, exponential and Pareto distributions** (Actuarial Lab session A2 s03)

Prerequisites: distribution, mean and variance (video 9), conditional probability (video 8), exponential and natural logarithm (high school). Fictional products of Actu-Basics Insurance, a fictional company.

## 1. Density, distribution function and survival

- **Definitions.** Continuous variable X with density f ≥ 0 and total area 1. P(a < X ≤ b) = ∫ₐᵇ f(t) dt = F(b) − F(a). Distribution function F(x) = P(X ≤ x); survival S(x) = P(X > x) = 1 − F(x). P(X = x) = 0.
- **Exponential distribution with parameter θ.** f(x) = (1/θ) e^(−x/θ); F(x) = 1 − e^(−x/θ); S(x) = e^(−x/θ), for x ≥ 0.
- **Proof (distribution function).** F(x) = ∫₀ˣ (1/θ) e^(−t/θ) dt = [−e^(−t/θ)]₀ˣ = 1 − e^(−x/θ), since −e^(−t/θ) has derivative (1/θ) e^(−t/θ); F(x) → 1: the total area is 1.
- **Example 1.1.** θ = €2,000: F(3,000) = 1 − e^(−1.5) = 0.7769; F(1,000) = 1 − e^(−0.5) = 0.3935; P(1,000 < X ≤ 3,000) = **0.3834**.

## 2. Quantile and value at risk

- **Definition.** Quantile q_p: F(q_p) = p; it is exceeded with probability 1 − p. Value at risk (VaR) at level p = q_p. Median = q_0.5.
- **Proof (exponential).** 1 − e^(−q/θ) = p ⇔ e^(−q/θ) = 1 − p ⇔ −q/θ = ln(1 − p) ⇔ **q = −θ × ln(1 − p)**.
- **Example 2.1.** θ = €2,000: q_0.99 = −2,000 × ln(0.01) = −2,000 × (−4.6052) = **€9,210.34**; P(X > 5,000) = e^(−2.5) = **0.0821**.

## 3. The exponential distribution

- **Properties.** E[X] = θ; Var(X) = θ²; σ = θ.
- **Proof (by parts; x × e^(−x/θ) and x² × e^(−x/θ) → 0 at +∞).** E[X] = ∫₀^∞ x × (1/θ) e^(−x/θ) dx = [−x × e^(−x/θ)]₀^∞ + ∫₀^∞ e^(−x/θ) dx = 0 + θ = θ. E[X²] = [−x² × e^(−x/θ)]₀^∞ + ∫₀^∞ 2x × e^(−x/θ) dx = 2θ × E[X] = 2θ². Var(X) = E[X²] − (E[X])² = 2θ² − θ² = θ² (formula from video 9).
- **Proof (memorylessness).** P(X > s + t | X > s) = S(s + t) / S(s) = e^(−(s+t)/θ) / e^(−s/θ) = e^(−t/θ) = P(X > t) (conditional probability, video 8). Memorylessness: P(X > s + t | X > s) = P(X > t).
- **Example 3.1.** θ = €2,000: P(X > 7,000 | X > 5,000) = e^(−3.5) / e^(−2.5) = e^(−1) = **0.3679** = P(X > 2,000).

## 4. Pareto (Lomax) distribution and heavy tail

- **Definition.** S(x) = (θ / (θ + x))^α, x ≥ 0. E[X] = θ / (α − 1) if α > 1; Var(X) = α × θ² / ((α − 1)² × (α − 2)) if α > 2; q_p = θ × ((1 − p)^(−1/α) − 1).
- **Proof (mean).** f = −S′, so by parts E[X] = [−x × S(x)]₀^∞ + ∫₀^∞ S(x) dx = ∫₀^∞ θ^α × (θ + x)^(−α) dx = θ^α × θ^(1−α) / (α − 1) = θ / (α − 1). The mean of a positive amount is the area under its survival curve. Variance: same method with ∫ 2x × S(x) dx, longer computation (accepted).
- **Example 4.1.** θ = €4,000, α = 3: S(5,000) = (4/9)³ = 64/729 = **0.0878**; E = **€2,000**; Var = 12,000,000; σ = **€3,464.10**.
- **Example 4.2.** Same mean as the €2,000 exponential; above €20,000: 0.0045% (exponential) against 0.46% (Pareto), about **102 times** more frequent.

## Common mistakes

- Reading the density as a probability: a density can equal 2; a continuous probability is an area.
- Believing the 99% VaR is exceeded 99 times in 100: it is exceeded with probability 1%.
- Comparing two distributions by their mean alone: q_0.99 = €9,210 (exponential) against €14,566 (Pareto).

## Exercises (answers)

1. θ = €3,000: P(X > 6,000) = e^(−2) = **0.1353**; P(3,000 < X ≤ 6,000) = e^(−1) − e^(−2) = **0.2325**.
2. θ = €3,000: median = 3,000 × ln 2 = **€2,079.44**, below the €3,000 mean.
3. θ = €4,000: P(X > 12,000 | X > 10,000) = e^(−0.5) = **0.6065**.
4. *Exam style.* Pareto θ = €1,000, α = 2.5: E = 1,000 / 1.5 = **€666.67**; q_0.99 = 1,000 × (0.01^(−0.4) − 1) = 1,000 × 5.3096 = **€5,309.57**.

**Key takeaway.** An amount is described by its density; the risk is read in the tail: survival and high quantiles.
