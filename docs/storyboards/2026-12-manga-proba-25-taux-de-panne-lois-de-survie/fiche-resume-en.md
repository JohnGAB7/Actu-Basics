# Summary sheet · Probability path, video 25

**Hazard rates and survival distributions**

Prerequisites: videos 4 (conditional probability), 9 (exponential distribution, memoryless property), 14 (distribution function, survival, F' = f) and 19 (E(T) = area under the survival curve). High school rule: the derivative of ln(u) is u'/u. Actu-Basics Insurance is a fictional company.

## 1. The hazard rate

**Definition.** T a lifetime with density f and survival S(t) = P(T > t). Hazard rate (failure rate, force of mortality): h(t) = f(t) / S(t).

**Meaning (proven).** P(t < T ≤ t + D | T > t) = (F(t + D) − F(t)) / S(t). Divided by D, this tends to F'(t)/S(t) = f(t)/S(t) = h(t). So, for a short time D, P(failure within D | T > t) ≈ h(t) × D. The rate is a risk per unit of time, not a probability (it can exceed 1).

**Survival from the rate (proven).** S' = −f, so h = −S'/S = −(ln S)'. Integrate from 0 to t with S(0) = 1:

S(t) = e^(−H(t)), with H(t) = ∫₀ᵗ h(u) du (cumulative hazard).

And f(t) = h(t) × S(t).

**Constant rate λ = exponential distribution.** Example λ = 0.02: S(10) = e^(−0.2) ≈ 0.8187; E(T) = ∫ S = 1/0.02 = 50 years; median ln 2 / 0.02 ≈ 34.66 years.

## 2. Conditional survival and the Weibull distribution

**Theorem (proven).** P(T > t + s | T > t) = S(t + s) / S(t) = e^(−∫ₜ^(t+s) h(u) du).

Proof: {T > t + s} ⊂ {T > t}, then the ratio of exponentials. If h = λ is constant, we get e^(−λ × s) = S(s): memorylessness. As soon as the rate changes, age matters.

**Examples.**

| Rate | Computation | Result |
|---|---|---|
| Steps: 0.01 before 10 years, 0.03 after | S(10) = e^(−0.1); P(T > 20 \| T > 10) = e^(−0.3) | 0.9048; 0.7408 |
| Linear: 0.02 + 0.001 × t | H(10) = 0.2 + 0.05 = 0.25; area from 10 to 20 = 0.2 + 0.15 = 0.35 | S(10) ≈ 0.7788; P(T > 20 \| T > 10) ≈ 0.7047 |

**Weibull distribution** (shape τ > 0, scale θ > 0): S(t) = e^(−(t/θ)^τ), H(t) = (t/θ)^τ, h(t) = H'(t) = τ × t^(τ−1) / θ^τ. τ = 1: exponential; τ > 1: wear (the rate rises); τ < 1: burn-in (the rate falls).

## Common mistakes

- P(T ≤ 10) = 0.02 × 10 = 0.20: wrong, the rate only applies to survivors; P(T ≤ 10) = 1 − e^(−0.2) ≈ 0.1813.
- Using memorylessness with a changing rate: integrate h between the age reached and the target age.
- Confusing the rate h(t) with the density f(t): h = f / S.

## Exercises (answers)

| No. | Question | Answers |
|---:|---|---|
| 1.1 | Constant rate 0.05: S(4), E(T), median | ≈ 0.8187; 20; ≈ 13.86 |
| 1.2 | S(t) = 1 − t/100 on [0, 100] | h(t) = 1/(100 − t); h(50) = 0.02, h(90) = 0.1; E(T) = 50 |
| 2.1 | Memoryless rate | constant rate (h = 0.03) |
| 2.2 | Weibull τ = 2, θ = 10 | S(5) ≈ 0.7788; h(5) = 0.1; P(T > 10 \| T > 5) = e^(−0.75) ≈ 0.4724 |
| Audience question | Constant rate 0.04: mean lifetime | 1/0.04 = 25 years |

*Actu-Basics · Enlightening through numbers.*
