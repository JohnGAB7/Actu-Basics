# Summary sheet · Probability path, video 15

**Moment generating functions**

Prerequisites: video 7 (variance, binomial distribution), video 8 (Poisson distribution), video 9 (exponential distribution), video 10 (normal distribution), video 11 (independence, E(XY) = E(X) × E(Y)). Actu-Basics Insurance is a fictional company.

## 1. Definition

- **M_X(t) = E(e^(tX))** for t near 0: **Σ e^(tx) × P(X = x)** (discrete) or **∫ e^(tx) × f(x) dx** (continuous). Always **M(0) = 1**.
- **Exponential series (admitted)**: 1 + u + u²/2! + u³/3! + … = e^u.
- **Common distributions**: Bernoulli 1 − p + p × e^t; Poisson **e^(λ(e^t − 1))**; exponential **λ/(λ − t)** for t < λ; normal N(μ, σ²) e^(μt + σ²t²/2); binomial (1 − p + p × e^t)^n.

## 2. Moments by differentiation

- **Theorem (proven)**: **M^(k)(0) = E(X^k)**; **M′(0) = E(X)**, **M″(0) = E(X²)**, **V(X) = M″(0) − M′(0)²**.
- **Poisson 2**: M′(0) = 2, M″(0) = 6, V = 6 − 4 = 2.
- **Exponential**: M′(0) = 1/λ, M″(0) = 2/λ², V = 1/λ².

## 3. Uniqueness and independent sums

- **Uniqueness (admitted)**: same generating function around 0, same distribution.
- **X, Y independent**: **M_{X+Y}(t) = M_X(t) × M_Y(t)** (proven with E(UV) = E(U) × E(V)).
- **Affine**: M_{aX+b}(t) = e^(bt) × M_X(at).
- **Binomial** = sum of n independent Bernoulli(p): (1 − p + p × e^t)^n.
- **Poisson**: independent Poisson(λ1) + Poisson(λ2) = Poisson(λ1 + λ2).

## Common mistakes

- Taking M″(0) for the variance: subtract M′(0)².
- Adding the generating functions of a sum: it is a product, and only for independent variables (test: M(0) must be 1).

## Exercises (answers)

1. **1.1** N = 0, 1, 2 with 0.5; 0.3; 0.2: M(t) = 0.5 + 0.3 × e^t + 0.2 × e^(2t), M(0) = 1.
2. **2.1** E(N) = 0.3 + 0.4 = 0.7; E(N²) = 0.3 + 0.8 = 1.1; V(N) = 1.1 − 0.49 = 0.61.
3. **2.2 (exam style)** M(t) = (1 − 3t)^(−2): M′(0) = 6, M″(0) = 54, V(X) = 54 − 36 = 18.
4. **3.1 (MCQ)** M(t) = e^(3t + 2t²): N(3, 4) (answer C).
5. **3.2 (exam style)** (0.6 + 0.4 × e^t)³ × (0.6 + 0.4 × e^t)² = (0.6 + 0.4 × e^t)⁵: X + Y follows B(5, 0.4); P(X + Y = 0) = 0.6⁵ ≈ 0.0778; mean 2.
6. **Review** independent Poisson(2) + Poisson(3) = Poisson(5); P(S = 2) = e^(−5) × 25/2 ≈ 0.0842.

Question for the audience: a third portfolio Poisson(1) gives Poisson(6); P(no claims) = e^(−6) ≈ 0.0025.

*Actu-Basics · Enlightening through numbers.*
