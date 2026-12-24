# Summary sheet · Actuarial path, video 9

**Number of claims: binomial and Poisson** (Actuarial Lab session A2 s02)

Prerequisites: independence and the probability of at least one claim (video 8 "Conditional probability and Bayes' theorem"). Fictional portfolios of Actu-Basics Insurance, a fictional company.

## 1. Discrete distribution, mean and variance

- **Definitions.** Mass function p k = P(X = k), with p k ≥ 0 and Σ p k = 1. E[X] = Σ k × p k; Var(X) = E[X²] − (E[X])²; σ = √Var(X). Transformation: E[a × X + b] = a × E[X] + b; Var(a × X) = a² × E[X²] − a² × (E[X])² = a² × Var(X).
- **Example 1.1.**

| k | P(X = k) | k × P | k² × P |
|---|---|---|---|
| 0 | 0.7 | 0 | 0 |
| 1 | 0.2 | 0.2 | 0.2 |
| 2 | 0.1 | 0.2 | 0.4 |
| Total | 1 | **0.4** | **0.6** |

- **Example 1.2.** Var(X) = 0.6 − 0.16 = **0.44**; σ = 0.6633. Cost of €500 per claim: E = **€200**; Var = 500² × 0.44 = 110,000 squared euros; σ = **€331.66**.

## 2. The binomial distribution

- **Definition.** n independent trials, same probability p: P(X = k) = C(n, k) × p^k × (1 − p)^(n − k), where C(n, k) = n! / (k! × (n − k)!) counts the ways to pick the k successes. E[X] = n × p; Var(X) = n × p × (1 − p).
- **Proof: sum of independent variables** (independence, video 8: P(X = x and Y = y) = P(X = x) × P(Y = y)). E[X + Y] = E[X] + E[Y] (always, by total probability); E[X × Y] = E[X] × E[Y] (independence); Var(X + Y) = Var(X) + Var(Y) + 2 × (E[X × Y] − E[X] × E[Y]) = **Var(X) + Var(Y)**.
- **Proof: binomial.** One policy: Xᵢ = 1 (probability p) or 0. E[Xᵢ] = 0 × (1 − p) + 1 × p = p; E[Xᵢ²] = p; Var(Xᵢ) = p − p² = p × (1 − p). Sum of n independent policies: **E[X] = n × p, Var(X) = n × p × (1 − p)**.
- **Example 2.1.** 10 policies at 10%: P(X = 0) = 0.9¹⁰ = **0.3487**; P(X = 1) = 10 × 0.1 × 0.9⁹ = **0.3874**; P(X ≥ 1) = **0.6513**; E = 1; Var = 0.9.

## 3. The Poisson distribution

- **Definition.** P(N = k) = e^(−λ) × λ^k / k!, for k = 0, 1, 2…; E[N] = Var(N) = λ. λ is an average number, not a probability.
- **Proof.** Tools: the probabilities sum to 1, and k / k! = 1 / (k − 1)!. E[N] = λ × Σⱼ e^(−λ) × λ^j / j! = λ × 1 = **λ**; E[N × (N − 1)] = λ²; E[N²] = E[N × (N − 1)] + E[N] = λ² + λ; Var(N) = λ² + λ − λ² = **λ**.
- **Example 3.1.** λ = 0.3: P(N = 0) = 0.7408; P(N = 1) = 0.2222; P(N ≥ 2) = 1 − 0.7408 − 0.2222 = **0.0369**.

## 4. Binomial or Poisson?

- **Approximation.** Binomial(n, p) ≈ Poisson(λ = n × p) when n is large and p small.
- **Example 4.1.** 20 policies at 5% versus Poisson(1): P(0) = 0.3585 versus 0.3679; P(at least 1) = 0.6415 versus 0.6321 (less than one point apart).
- **Overdispersion.** The Poisson forces variance = mean. Observed mean 0.3 and variance 0.5: overdispersion, often due to risks that differ between policyholders.

## Common mistakes

- Taking E[X²] for the variance (0.6 instead of 0.44).
- Mixing up exactly one (0.3874) and at least one (0.6513).
- Forgetting a case in the complement: P(N ≥ 2) = 1 − P(0) − P(1), not 1 − P(0).
- Using the Poisson approximation without checking: 5 policies at 30%, e^(−1.5) = 0.2231 versus 0.7⁵ = 0.1681.

## Exercises (answers)

1. 0, 1, 2, 3 claims with 0.5, 0.3, 0.15, 0.05: E = **0.75**; E[X²] = 1.35; Var = 1.35 − 0.5625 = **0.7875**.
2. 5 policies at 20%: P(X = 2) = 10 × 0.04 × 0.512 = **0.2048**.
3. λ = 0.5: P(N = 0) = **0.6065**; P(N ≥ 1) = **0.3935**.
4. *Exam style.* λ = 2: P(N ≥ 3) = 1 − e^(−2) × (1 + 2 + 2) = 1 − 5 × 0.1353 = **0.3233**; E[N] = Var(N) = 2.

**Key takeaway.** The number of claims is described by a distribution: binomial for n policies, Poisson for an average rate λ.
