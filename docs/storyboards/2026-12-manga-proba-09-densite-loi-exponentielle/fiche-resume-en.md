# Summary sheet · Probability path, video 9

**Continuous variables, densities and the exponential distribution**

Prerequisites: video 8 (Poisson distribution, memorylessness), videos 6 and 7 (mean, variance), integrals and usual antiderivatives. Actu-Basics Insurance is a fictional company.

## 1. Continuous variables and densities

- **Definition.** X is continuous with density f if **f(x) ≥ 0**, **∫ f(x) dx = 1** and **P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx**: a probability is an area under the curve.
- **Example 1.1.** Repair, f(x) = x/2 on [0, 2]: total area = triangle 2 × 1 / 2 = 1; P(0.5 ≤ X ≤ 1.5) = 1.5²/4 − 0.5²/4 = 0.5.
- **Properties.** **P(X = a) = 0**, so ≤ and < give the same probability. **E(X) = ∫ x f(x) dx**, **V(X) = ∫ x² f(x) dx − E(X)²**.
- **Example 1.2.** E(X) = [x³/6]₀² = 4/3 ≈ 1.333 h; E(X²) = [x⁴/8]₀² = 2; V(X) = 2 − 16/9 = 2/9 ≈ 0.222.

## 2. Exponential distribution

- **Definition.** λ > 0: X ~ **Exp(λ)** has density **f(x) = λ × e^(−λx)** for x ≥ 0 (0 otherwise). Distribution of the waiting time for the next event, at average rate λ.
- **Tail (proven).** **P(X > t) = e^(−λt)**, P(X ≤ t) = 1 − e^(−λt).
- **Theorem.** **E(X) = 1/λ**, **V(X) = 1/λ²** (standard deviation = mean).
- **Example 2.1.** Taxis, mean 5 min, λ = 0.2: P(X > 10) = e^(−2) ≈ 0.135.
- **Memorylessness (proven).** **P(X > s + t | X > s) = P(X > t)**: having waited does not bring the event closer.
- **Link with Poisson.** If N_t ~ P(λt), the wait T for the first event satisfies P(T > t) = P(N_t = 0) = e^(−λt): T ~ Exp(λ).

## Common mistakes

- Reading a probability off the curve: f(1) = 0.5 is not P(X = 1), which is 0; a density can exceed 1.
- Confusing the parameter and the mean: a mean of 5 min gives λ = 0.2, not 5.
- Thinking the mean is the median: for Exp(λ), the median is ln 2 / λ.

## Exercises (answers)

1. **1.1** f(x) = c x² on [0, 3]: 9c = 1, c = 1/9; P(X < 1) = 1/27 ≈ 0.037.
2. **1.2 (exam style)** f(x) = 3x² on [0, 1]: P(X > 0.5) = 0.875; E(X) = 3/4; V(X) = 3/5 − 9/16 = 3/80 = 0.0375.
3. **2.1 (MCQ)** Mean 10: P(X > 10) = e^(−1) ≈ 0.368 (answer B).
4. **2.2** λ = 0.5: P(T ≤ 1) ≈ 0.393; P(1 < T < 3) = e^(−0.5) − e^(−1.5) ≈ 0.383; E = σ = 2 h.
5. **2.3 (exam style)** Mean 1,000 h: P(> 1,500 h) = e^(−1.5) ≈ 0.223; given 1,000 h, same probability; median 1,000 ln 2 ≈ 693 h.
6. **Review** Mean 5 min: P(> 10 min) = e^(−2) ≈ 0.135; already 5 min: still 0.135; P(2 to 5 min) = e^(−0.4) − e^(−1) ≈ 0.302.
7. **Audience question** Median wait: 5 ln 2 ≈ 3.47 min.

**Key takeaway.** A continuous probability is an area under the density. Exponential: P(X > t) = e^(−λt), E = 1/λ, memoryless.
