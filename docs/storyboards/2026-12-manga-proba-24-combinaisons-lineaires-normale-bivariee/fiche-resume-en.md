# Summary sheet · Probability path, video 24

**Linear combinations and the bivariate normal distribution**

Prerequisites: videos 6 (linearity of the mean), 7 (variance shortcut formula), 10 (normal distribution, standardising, Φ table), 11 (covariance, correlation), 13 (conditional distributions) and 15 (generating functions, uniqueness). Actu-Basics Insurance is a fictional company.

## 1. Combining normals, and covariance

**Theorem.** X ~ N(μ1, σ1²) and Y ~ N(μ2, σ2²) independent, a and b not both zero:

aX + bY + c ~ N(a × μ1 + b × μ2 + c, a² × σ1² + b² × σ2²).

**Proof.** M(t) = e^(ct) × M_X(at) × M_Y(bt) (independence, video 11), with M(t) = exp(μ × t + σ² × t²/2) for the normal distribution (video 15). The exponents combine into the generating function of a normal distribution; uniqueness concludes.

**Example.** Assessment N(40, 3²), repair N(60, 4²), independent: S ~ N(100, 25), σ = 5, P(S > 110) = 1 − Φ(2) = 0.0228. D = Y − X ~ N(20, 25), P(D > 25) = 1 − Φ(1) = 0.1587.

**Bilinearity of covariance** (any variables, independent or not):

Cov(aX + bY, cX + dY) = ac × V(X) + (ad + bc) × Cov(X, Y) + bd × V(Y).

Proof: Cov(U, V) = E(U × V) − E(U) × E(V) (video 11), expansion and linearity (video 6), then the shortcut formula (video 7). With c = a and d = b: V(aX + bY) = a² × V(X) + 2ab × Cov(X, Y) + b² × V(Y).

## 2. The bivariate normal distribution

**Definition (by construction).** X ~ N(μX, σX²) and Z ~ N(0, 1) independent, −1 < ρ < 1:

Y = μY + σY × (ρ × (X − μX)/σX + √(1 − ρ²) × Z).

**Proven properties.**

| Property | Result |
|---|---|
| Distribution of Y | N(μY, σY²) (combination of X and Z, chapter 1) |
| Covariance, correlation | Cov(X, Y) = ρ × σX × σY; Corr(X, Y) = ρ |
| Distribution of Y given X = x | normal |
| Conditional mean (regression line) | E(Y \| X = x) = μY + ρ × (σY/σX) × (x − μX) |
| Conditional variance | V(Y \| X = x) = σY² × (1 − ρ²), does not depend on x |
| ρ = 0 | X and Y independent (true for this distribution only) |

**Example.** Car X: 100, σ 20; home Y: 50, σ 10; ρ = 0.6.
- Given X = 120: mean = 50 + 0.6 × (10/20) × 20 = 56; V = 100 × 0.64 = 64, σ = 8; P(Y > 60 | X = 120) = 1 − Φ(0.5) = 0.3085.
- With no information: P(Y > 60) = 1 − Φ(1) ≈ 0.159.
- Total: V(X + Y) = 400 + 100 + 2 × 0.6 × 20 × 10 = 740, σ ≈ 27.20; P(X + Y > 180) = 1 − Φ(1.10) ≈ 0.135.

## Common mistakes

- V(Y − X) = V(Y) − V(X): wrong, the coefficient −1 is squared; variances add up.
- Adding standard deviations (3 + 4 = 7) instead of variances (√25 = 5).
- Given X, moving the mean but keeping σY: the variance is multiplied by (1 − ρ²).
- Believing zero correlation always implies independence: true only for the bivariate normal distribution.

## Exercises (answers)

| No. | Question | Answers |
|---:|---|---|
| 1.1 | X ~ N(10, 4), Y ~ N(5, 1) independent, W = 2X − 3Y | W ~ N(5, 25); P(W < 0) = 0.1587 |
| 1.2 | V(X) = 4, V(Y) = 9, Cov = 2 | Cov(X + Y, X − 2Y) = −16; V(X − 2Y) = 32 |
| 2.1 | Bivariate normal, zero correlation | X and Y independent |
| 2.2 | Means 70 and 60, σ 10 and 15, ρ = 0.8, X = 80 | mean 72; σ = 9; P(Y > 81) = 0.1587 |
| Audience question | Claims of the video, E(Y \| X = 80) | 50 + 0.6 × 0.5 × (−20) = 44 |

*Actu-Basics · Enlightening through numbers.*
