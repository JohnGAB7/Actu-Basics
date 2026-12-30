# Summary sheet · Probability path, video 12

**The law of large numbers and the central limit theorem**

Prerequisites: video 11 (variance of a sum of independent variables), video 10 (normal distribution, table of Φ, percentile 1.645), video 7 (variance, binomial distribution). Actu-Basics Insurance is a fictional company.

## 1. Law of large numbers

- **Sample mean.** X1, …, Xn independent, same distribution, mean μ and variance σ²: **X̄n = (X1 + … + Xn)/n**.
- **Proof.** **E(X̄n) = μ** (linearity); **V(X̄n) = nσ²/n² = σ²/n**; standard deviation **σ/√n**.
- **Chebyshev's inequality (proven).** **P(|X − μ| ≥ a) ≤ σ²/a²** for any a > 0.
- **Law of large numbers.** **P(|X̄n − μ| ≥ a) ≤ σ²/(n a²) → 0**: the observed mean gets close to the expected value.
- **Example 1.1.** 2,000 coin tosses: P(|frequency − 0.5| ≥ 0.05) ≤ 0.25/(2,000 × 0.0025) = 0.05.

## 2. Central limit theorem

- **Statement (accepted).** For large n (in practice n ≥ 30), whatever the starting distribution: **Sn ≈ N(nμ, nσ²)** and **X̄n ≈ N(μ, σ²/n)**.
- **Experiment.** Sum of 1, 2, 5 then 30 dice: flat, triangle, then bell N(105, 87.5).
- **Example 2.1.** 30 dice: P(S ≥ 120) ≈ 1 − Φ(15/√87.5) = 1 − Φ(1.60) = 0.0548; with the **continuity correction** (S is a whole number): P(S ≥ 119.5) ≈ 1 − Φ(1.55) = 0.0606; exact value 0.0607.
- **Binomial distribution.** If np ≥ 5 and n(1 − p) ≥ 5: **B(n, p) ≈ N(np, np(1 − p))**, with **P(X ≥ k) ≈ P(Y ≥ k − 0.5)**.

## Common mistakes

- Believing that chance compensates (gambler's fallacy): tosses stay independent; the law of large numbers dilutes deviations.
- Adding standard deviations: variances add up; sum: σ√n; mean: σ/√n.
- Forgetting the continuity correction for a whole-number sum, or applying it to continuous amounts.

## Exercises (answers)

1. **1.1** 100 dice: E(M) = 3.5; V(M) = (35/12)/100 ≈ 0.0292; P(|M − 3.5| ≥ 0.5) ≤ 0.0292/0.25 ≈ 0.117.
2. **2.1** 400 tosses: np = 200, σ = 10; P(X ≥ 220) ≈ 1 − Φ(1.95) = 0.0256 (exact 0.0255).
3. **2.2 (multiple choice)** σ = 20, n = 100: standard deviation of the mean 20/√100 = 2 (answer C).
4. **2.3 (exam style)** 64 policyholders, mean 200, standard deviation 80: σ(X̄) = 10; P(X̄ > 220) ≈ 1 − Φ(2) = 0.0228.
5. **Review** 100 policies, 500 and 300: E(S) = 50,000; σ(S) = 3,000; P(S > 55,000) ≈ 1 − Φ(1.67) = 0.0475; total premium 50,000 + 1.645 × 3,000 = 54,935.
6. **Question for viewers** 400 policies: (200,000 + 1.645 × 300 × 20)/400 ≈ 524.7 per policy (versus 549 with 100 policies).

**Key takeaway.** Many small independent random effects make a bell: Sn ≈ N(nμ, nσ²), X̄n ≈ N(μ, σ²/n).
