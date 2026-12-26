# Summary sheet · Actuarial path, video 11

**Risk pooling and the law of large numbers: sum of risks, central limit theorem, correlation** (Actuarial Lab session A2 s04)

Prerequisites: independence (video 8), mean, variance and binomial distribution (video 9), density and distribution function (video 10). Fictional products of Actu-Basics Insurance, a fictional company.

## 1. Sum and average of independent risks

- **Properties.** X₁, …, Xₙ independent, with mean μ and variance σ². Sum Sₙ: E[Sₙ] = nμ; Var(Sₙ) = nσ². Average X̄ₙ = Sₙ / n: E[X̄ₙ] = μ; Var(X̄ₙ) = σ² / n; **σ(X̄ₙ) = σ / √n**.
- **One policy.** Claim of €10,000 with probability 1%: μ = €100; σ² = 10,000² × 0.01 × 0.99 = 990,000; σ = €994.99.
- **Example 1.1.** 10,000 policies: E[N] = 100; Var(N) = 99; E[S] = €1,000,000; σ(S) = 100 × 994.99 = €99,498.74; σ(X̄) = 994.99 / 100 = **€9.95**.

## 2. Law of large numbers

- **Theorem.** For independent variables with the same distribution, mean μ and finite variance: for every ε > 0, P(|X̄ₙ − μ| > ε) → 0 as n → ∞.
- **Coefficient of variation.** CV(Sₙ) = σ(Sₙ) / E[Sₙ] = σ / (μ √n): the relative risk falls with √n.
- **Example 2.1 (animation).** Standard deviation of the average cost: €99.50 (n = 100), €31.46 (n = 1,000), €9.95 (n = 10,000). A hundred times more policies, ten times less uncertainty.

## 3. Normal distribution and central limit theorem

- **Normal distribution N(μ, σ²).** Bell-shaped density f(x) = e^(−(x−μ)²/(2σ²)) / (σ√(2π)). Z = (X − μ)/σ follows N(0, 1), with distribution function Φ. P(X > x) = 1 − Φ((x − μ)/σ). Φ(1.645) = 0.95; Φ(1.96) = 0.975.
- **Central limit theorem.** For large n, (Sₙ − nμ)/(σ√n) ≈ N(0, 1), whatever the distribution of the Xᵢ. For a whole number: continuity correction (at least 120 → more than 119.5).
- **Example 3.1.** N with mean 100, standard deviation √99 = 9.9499: z = 19.5 / 9.9499 = 1.96; P(N ≥ 120) ≈ 1 − 0.975 = **2.50%**.

## 4. Correlation: the limit of pooling

- **Definition.** Correlation coefficient ρ ∈ [−1, 1]. For n risks with variance σ² and common correlation ρ (formula accepted): Var(X̄ₙ) = σ²/n + ((n − 1)/n) ρσ² → ρσ².
- **Example 4.1.** 1,000 risks, σ = €10,000: without correlation €316.23; with ρ = 5%: √5,095,000 = **€2,257.21** (about 7 times more); floor 10,000 √0.05 = €2,236.07.

## Common mistakes

- Dividing the standard deviation by n instead of √n: €0.0995 instead of €9.95.
- Believing the total risk falls: σ(S) = √n σ grows; it is the coefficient of variation that falls (99.5% for 100 policies, 9.95% for 10,000).
- Forgetting the continuity correction: 2.22% instead of 2.50%.
- Believing pooling removes all risk: with ρ > 0, σ(X̄ₙ) → σ√ρ; systematic risk is reinsured.

## Exercises (answers)

1. 100 policies, 2%, €5,000: E[N] = 2; Var(N) = 1.96; σ(N) = 1.4; average total cost **€10,000**, standard deviation **€7,000**.
2. μ = €100, σ² = 990,000: CV ≤ 5% ⇔ n ≥ 990,000 / (0.05² × 100²) = **39,600 policies**.
3. N with mean 100, standard deviation 9.9499: z = 14.5 / 9.9499 = 1.46; P(N ≥ 115) ≈ 1 − 0.9279 = **0.0721**.
4. 100 risks, σ = €5,000, ρ = 10%: **€500** without correlation, √2,725,000 = **€1,650.76** with.
5. *Exam style.* 10,000 policies at 1%, €10,000, premium €110: claims > €1,100,000 ⇔ N ≥ 111; z = 10.5 / 9.9499 = 1.06; P ≈ 1 − 0.8554 = **0.1446**.

**Key takeaway.** Pooling makes the average cost predictable, with √n, as long as the risks are independent.
