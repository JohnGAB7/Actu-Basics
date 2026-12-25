# Summary sheet · Actuarial path, video 14

**Method of moments: estimating a claim distribution, bias, n − 1, gamma** (Actuarial Lab session A2b s01)

Prerequisites: expected value, variance, Var(Y) = E[Y²] − (E[Y])², Poisson distribution (video 9); exponential with mean θ and variance θ² (video 10); expected value and variance of an independent sum, E[X̄] = μ, Var(X̄) = σ² ÷ n (video 11); deductible and loss elimination ratio (video 13). Examples from Actu-Basics Insurance, a fictional company.

## 1. Sample and estimator

- **Definition.** An estimator θ̂ is a formula applied to the sample (n independent observations): it is random. **bias = E[θ̂] − θ**; **MSE = E[(θ̂ − θ)²]** (mean squared error).
- **Proof.** θ̂ − θ = (θ̂ − E[θ̂]) + b; expand the square; E[θ̂ − E[θ̂]] = 0 (linearity, video 11); so **MSE = Var(θ̂) + b²**.
- **Example 1.1.** Exponential with mean θ = €2,000, n = 10: MSE(X̄) = θ² ÷ n = **400,000**; MSE(X₁) = θ² = 4,000,000 (10 times more).

## 2. Sample mean, sample variance, standard error

- **Definition.** x̄ = (1/n) × Σ xᵢ; **s² = Σ (xᵢ − x̄)² ÷ (n − 1)**; standard error **se = s ÷ √n** (precision of the mean).
- **Proof.** Σ (Xᵢ − X̄)² = Σ (Xᵢ − μ)² − n × (X̄ − μ)²; expected values: n × σ² and n × σ² ÷ n = σ²; so E[Σ (Xᵢ − X̄)²] = (n − 1) × σ² and **E[s²] = σ²** (unbiased).
- **Example 2.1 (animation).** Population 1, 2, 6 (thousands of euros), σ² = 4.67; samples of two: average of variances ÷ n = 2.33 (too small), ÷ (n − 1) = **4.67**.
- **Example 2.2.** Ten claims (€900, 1,500, 2,300, 700, 4,800, 1,100, 3,200, 1,900, 600, 2,500): x̄ = €1,950; s² = 15,525,000 ÷ 9 = 1,725,000; s = €1,313.39; se = **€415.33**; mean known to about ± €830.

## 3. The method of moments

- **Definition.** Set the moments of the distribution equal to those of the sample, one equation per parameter: **E[X] = x̄**, then **Var(X) = σ̂² = Σ (xᵢ − x̄)² ÷ n**. Exponential: θ̂ = x̄. Poisson: λ̂ = x̄.
- **Real fact (Bortkiewicz, 1898).** Deaths from horse kicks, 200 corps-years: x̄ = 0.61; σ̂² = 196 ÷ 200 − 0.61² = 0.608 ≈ x̄: the Poisson holds, **λ̂ = 0.61**.
- **Definition.** Gamma distribution (α, θ): for a whole α, distribution of Y₁ + … + Y_α (independent exponentials with mean θ); extended to any α > 0; α = 1: exponential.
- **Proof.** E[X] = α × θ, Var(X) = α × θ² (videos 10 and 11); α × θ = x̄ and α × θ² = σ̂² ⇒ **θ̂ = σ̂² ÷ x̄** and **α̂ = x̄² ÷ σ̂²**.
- **Example 3.1 (animation).** The ten claims: σ̂² = 1,552,500; exponential θ̂ = 1,950 (std. dev. 1,950 ≠ 1,246, poor fit); gamma **θ̂ = €796.15**, **α̂ = 2.4493**.

## 4. Limits

- **Real fact** (Assuralia, motor liability 2025): average cost €4,865, but 842 claims above €125,000 (more than 25 times the mean): the variance depends on a few giant claims, and moment estimates become unstable.

## Common mistakes

- Announcing the mean ± 2 × s: s measures the spread of the claims; the precision of the mean is ± 2 × s ÷ √n.
- Writing θ̂ = x̄ ÷ σ̂² (0.00126): check the units, θ is in euros, so θ̂ = σ̂² ÷ x̄.

## Exercises (answers)

1. Deaths 11, 14, 9, 13, 16 (10,000 insureds): x̄ = **12.6** (rate 0.126%); s² = 29.2 ÷ 4 = **7.3**; se = 2.70 ÷ 2.24 = **1.21**.
2. Claims €500, 1,300, 2,700, 900, 1,600, 3,000: x̄ = 1,666.67; σ̂² = 822,222.22; **θ̂ = €493.33**; **α̂ = 3.3784**.
3. *Exam style.* Claims €200, 800, 1,500, 300, 1,200, exponential by moments: θ̂ = €800; deductible €400: E[(X − 400)+] = 800 × e^(−0.5) = €485.22; LER = **39.35%**; frequency 0.1: π̂ = **€48.52**.

**Key takeaway.** We tune the distribution so that it has the same mean and the same variance as the observed claims.
