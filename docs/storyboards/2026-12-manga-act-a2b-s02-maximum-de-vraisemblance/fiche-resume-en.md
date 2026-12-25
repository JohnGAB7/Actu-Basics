# Summary sheet · Actuarial path, video 15

**Maximum likelihood: log-likelihood, score, Pareto, Fisher information** (session A2b s02 of Actuarial Lab)

Prerequisites: logarithm, ln(a × b) = ln a + ln b and ln(a^k) = k × ln a (video 2); independence (video 8); Poisson distribution (video 9); exponential with mean θ, Pareto S(x) = (θ ÷ (θ + x))^α, f = −S' (video 10); E[ΣXᵢ] = n × E[X], Var(X̄) = σ² ÷ n (video 11); estimator, standard error, method of moments (video 14); derivative and maximum (Mathematics path, videos 5 and 6). Examples from Actu-Basics Insurance, a fictional company.

## 1. The likelihood

- **Definition.** For n independent observations with density (or probability) f(x; θ): **L(θ) = ∏ f(xᵢ; θ)** (product by independence), **ℓ(θ) = ln L(θ) = Σ ln f(xᵢ; θ)**. The maximum likelihood estimator θ̂ is the value that makes them largest (the logarithm is increasing: same maximum).
- **Fact (Fisher, 1922).** The data are fixed; their probability is seen as a function of the parameter.
- **Example 1.1.** Ten policies, two claims: L(p) = p² × (1 − p)⁸; L(0.1) = 0.00430; L(0.2) = 0.00671; L(0.3) = 0.00519: **p̂ = 0.2**.
- **Example 1.2 (animation).** Ten claims summing to €19,500: ℓ(θ) = −10 × ln θ − 19,500 ÷ θ; peak at **θ̂ = €1,950**, ℓ(θ̂) = −85.76; with 100 claims, same peak, sharper curve.

## 2. The score

- **Definition.** Score = ℓ'(θ); **ℓ'(θ̂) = 0** and **ℓ''(θ̂) < 0** (maximum).
- **Proof (exponential).** ln f = −ln θ − x ÷ θ; ℓ = −n × ln θ − Σxᵢ ÷ θ; ℓ' = −n ÷ θ + Σxᵢ ÷ θ² = 0 ⇒ **θ̂ = x̄**; ℓ''(θ̂) = −n ÷ θ̂² < 0.
- **Proof (Poisson).** ln P = −λ + x × ln λ − ln(x!); ℓ' = −n + Σxᵢ ÷ λ = 0 ⇒ **λ̂ = x̄**.
- Here, maximum likelihood agrees with the method of moments.

## 3. Pareto and choosing the distribution

- **Proof (Pareto, known θ).** f(x) = α × θ^α ÷ (θ + x)^(α+1); ℓ'(α) = n ÷ α − Σ ln(1 + xᵢ ÷ θ) ⇒ **α̂ = n ÷ Σ ln(1 + xᵢ ÷ θ)**; ℓ'' = −n ÷ α² < 0.
- **Example 3.1.** The ten claims, θ = €3,000: Σ = 4.7195; α̂ = **2.1188**; ℓ_Pareto = −87.27 < ℓ_exp = −85.76: with one parameter each, keep the larger, **the exponential**.

## 4. Precision and invariance

- **Definition.** Fisher information **I(θ) = −E[ℓ''(θ)]**; for a large sample, **Var(θ̂) ≈ 1 ÷ I(θ)** (property accepted, checked on the exponential).
- **Proof (exponential).** ℓ'' = n ÷ θ² − 2 × ΣXᵢ ÷ θ³; E[ΣXᵢ] = n × θ ⇒ I = n ÷ θ²; 1 ÷ I = θ² ÷ n = Var(X̄) (video 11); **se(θ̂) = θ̂ ÷ √n**.
- **Invariance.** A quantity g(θ) is estimated by g(θ̂).
- **Example 4.1.** se = 1,950 ÷ √10 = **€616.64**; P(X > 5,000) = e^(−5,000/1,950) = **7.70%** (exponential) versus (3,000/8,000)^2.1188 = **12.52%** (Pareto): in the tail, the model matters.

## Common mistakes

- Forgetting the −n × ln θ term (the factor 1 ÷ θ of the density): ℓ keeps increasing, no peak. Only drop terms that do not depend on the parameter.
- Taking se = √I (0.0016): more information must give a smaller error; se = 1 ÷ √I.

## Exercises (answers)

1. L(p) = p² × (1 − p)⁸: ℓ' = 2 ÷ p − 8 ÷ (1 − p) = 0 ⇒ 2 × (1 − p) = 8 × p ⇒ **p̂ = 0.2**.
2. Claims €500, 1,300, 2,700, 900, 1,600, 3,000, exponential: θ̂ = **€1,666.67**; ℓ(θ̂) = −44.51 − 6 = **−50.51**.
3. Deaths 11, 14, 9, 13, 16 (Poisson): λ̂ = **12.6**; I = n ÷ λ; se = √(12.6 ÷ 5) = **1.59** (rate 0.126%, give or take about 0.03 points).
4. *Exam style.* Claims €200, 500, 1,000, 3,000, Pareto θ = €1,000: Σ ln = ln 1.2 + ln 1.5 + ln 2 + ln 4 = 2.6672; α̂ = 4 ÷ 2.6672 = **1.4997**; P(X > 2,000) = (1,000/3,000)^1.4997 = **19.25%**.

**Key takeaway.** We keep the value of the parameter that makes the observed claims most likely, and its precision is read in the curvature.
