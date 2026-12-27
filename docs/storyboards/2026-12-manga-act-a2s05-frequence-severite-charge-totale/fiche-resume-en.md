# Summary sheet · Actuarial path, video 12

**Frequency, severity and aggregate loss: random sum, compound Poisson, normal approximation** (Actuarial Lab session A2 s05)

Prerequisites: law of total probability and independence (video 8), mean, variance, E[Y²] = Var(Y) + (E[Y])², binomial and Poisson distributions (video 9), exponential distribution (video 10), normal distribution (video 11). Fictional products of Actu-Basics Insurance, a fictional company.

## 1. The aggregate loss and its mean

- **Definition.** Frequency N: number of claims. Severity Xᵢ: amount of claim i, independent, with the same distribution as X, independent of N. Aggregate loss **S = X₁ + … + X_N** (S = 0 if N = 0).
- **Proof** (total probability, video 8; definition of expected value, video 9; expected value of a sum, video 11). E[S] = Σₛ s × P(S = s) = Σₙ P(N = n) × E[S | N = n], and E[S | N = n] = n × E[X] (amounts independent of N); so E[S] = E[X] × Σ n × P(N = n) = **E[N] × E[X]**.
- **Example 1.1.** 100 policies at 10%, €5,000 per claim: E[N] = 10; E[S] = 10 × 5,000 = **€50,000**.

## 2. The variance of the aggregate loss

- **Property.** **Var(S) = E[N] × Var(X) + Var(N) × (E[X])²**: severity term, then frequency term.
- **Proof** (E[Y²] = Var(Y) + (E[Y])², video 9; variance of an independent sum, video 11). E[S² | N = n] = n × Var(X) + n² × (E[X])²; E[S²] = E[N] × Var(X) + E[N²] × (E[X])²; Var(S) = E[S²] − (E[N] × E[X])² = E[N] × Var(X) + (E[N²] − E[N]²) × (E[X])².
- **Example 2.1.** Same portfolio: Var(N) = 9, Var(X) = 0; Var(S) = 9 × 5,000² = 225,000,000; σ_S = **€15,000**.

## 3. The compound Poisson model

- **Property.** N Poisson with parameter λ: E[N] = Var(N) = λ, so **E[S] = λ × E[X]** and **Var(S) = λ × E[X²]** (second moment). Exponential amounts with mean θ (variance θ², video 10): E[X²] = θ² + θ² = 2θ². If X > 0: P(S = 0) = P(N = 0) = e^(−λ).
- **Example 3.1.** λ = 50, θ = €2,000: E[S] = €100,000; E[X²] = 8,000,000; Var(S) = 400,000,000; σ_S = **€20,000**.

## 4. Very expensive years

- **Normal approximation** (central limit theorem): P(S > s) ≈ 1 − Φ((s − E[S]) / σ_S).
- **Example 4.1 (animation, 4,000 simulated years).** P(S > 130,000) ≈ 1 − Φ(1.5) = **6.68%** (simulation: 7.1%).
- **Example 4.2.** Same mean, Var(N) = 100 instead of 50: Var(S) = 50 × 2,000² + 100 × 2,000² = 600,000,000; σ_S = **€24,494.90** (22% more risk).

## Common mistakes

- Writing E[S] = N × E[X]: that is E[S | N], still random.
- Forgetting the frequency term Var(N) × (E[X])²: with a fixed amount, the variance would come out as zero.
- Computing λ × Var(X) instead of λ × E[X²]: €14,142 instead of €20,000.

## Exercises (answers)

1. N Poisson with mean 20, €3,000 per claim: E[S] = **€60,000**.
2. N binomial (50; 10%), exponential amounts with mean €1,000: E[S] = **€5,000**; Var(S) = 5 × 1,000,000 + 4.5 × 1,000² = **9,500,000**.
3. N Poisson with mean 10, amounts 1 or 2 (thousand euros) at 50%: E[X] = 1.5; E[X²] = 2.5; E[S] = **15**; Var(S) = **25**; P(S = 0) = e^(−10) = **0.0000454**.
4. *Exam style.* N Poisson with mean 40, claim of €1,000 (80%) or €6,000 (20%): E[X] = 2,000; E[X²] = 8,000,000; E[S] = €80,000; σ_S = €17,888.54; z = 1.68; P(S > 110,000) ≈ 1 − 0.9535 = **0.0465**.

**Key takeaway.** The mean loss is mean frequency times mean severity; its variance adds the risk of both.
