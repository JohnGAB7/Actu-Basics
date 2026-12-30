# Summary sheet · Probability path, video 11

**Joint distributions, covariance and sums of random variables**

Prerequisites: videos 6 and 7 (mean, linearity, variance, shortcut formula, V(aX + b)), video 4 (independence of two events). Actu-Basics Insurance is a fictional company.

## 1. Joint distribution, independence

- **Joint distribution.** p(x, y) = P(X = x and Y = y) for all pairs, summing to 1 (a table).
- **Marginal distributions.** **P(X = x) = Σ_y p(x, y)** (sum of a row), **P(Y = y) = Σ_x p(x, y)** (sum of a column).
- **Independence.** X and Y are independent if **p(x, y) = P(X = x) × P(Y = y) for every cell**. A single failing cell is enough: dependent.
- **Example 1.1.** X ∈ {0, 1, 2}, Y ∈ {0, 1}, rows (0.3, 0.2), (0.2, 0.1), (0.1, 0.1): margins X: 0.5, 0.3, 0.2 and Y: 0.6, 0.4. p(1, 0) = 0.2 ≠ 0.3 × 0.6 = 0.18: dependent.

## 2. Covariance and correlation

- **Covariance.** **Cov(X, Y) = E[(X − E(X))(Y − E(Y))] = E(XY) − E(X) × E(Y)**, with E(XY) = Σ x y p(x, y). Cov(X, X) = V(X).
- **Example 2.1.** E(X) = 0.7; E(Y) = 0.4; E(XY) = 0.1 + 2 × 0.1 = 0.3; Cov = 0.3 − 0.28 = 0.02.
- **Independence ⇒ Cov = 0**, but the converse is false: X ∈ {−1, 0, 1} (¼, ½, ¼) and Y = X² have zero covariance and are dependent.
- **Correlation.** **ρ = Cov(X, Y) / (σ(X) × σ(Y))**, no unit, between −1 and 1: measures the linear link.

## 3. Sums of random variables

- **Always.** **E(X + Y) = E(X) + E(Y)**.
- **Variance (proven).** **V(X + Y) = V(X) + V(Y) + 2 Cov(X, Y)**; independent: V(X + Y) = V(X) + V(Y).
- **Examples 3.1-3.2.** V(X) = 1.1 − 0.49 = 0.61; V(Y) = 0.24; V(X + Y) = 0.61 + 0.24 + 0.04 = 0.89; distribution of S = X + Y: 0.3, 0.4, 0.2, 0.1, E(S²) = 2.1, V(S) = 2.1 − 1.21 = 0.89.
- **Generalization.** **V(aX + bY) = a²V(X) + b²V(Y) + 2ab Cov(X, Y)**; n independent variables with variance σ²: **V(sum) = nσ²**, standard deviation σ√n (risk pooling).

## Common mistakes

- Testing independence on only one or two cells: every cell is needed.
- Believing that zero covariance proves independence.
- Subtracting variances: V(X − Y) = V(X) + V(Y) − 2 Cov(X, Y) (independent: 9 + 4 = 13, not 5).
- Dividing by the variances instead of the standard deviations in ρ.

## Exercises (answers)

1. **1.1** Independent, P(X = 1) = 0.4, P(Y = 1) = 0.3: p(1,1) = 0.12; p(1,0) = 0.28; p(0,1) = 0.18; p(0,0) = 0.42.
2. **2.1 (multiple choice)** Cov = 6, V(X) = 9, V(Y) = 16: ρ = 6 / (3 × 4) = 0.5 (answer B).
3. **3.1** 100 independent policies, mean 500, standard deviation 300: E(S) = 50,000; V(S) = 9,000,000; σ(S) = 3,000 (not 30,000).
4. **3.2 (exam style)** V(X) = 4, V(Y) = 9, Cov = −2: V(X + Y) = 9; V(2X − Y) = 16 + 9 + 8 = 33; ρ = −1/3.
5. **Review** Rows (0.4, 0.2, 0.1) and (0.1, 0.1, 0.1): E(X) = 0.3, V(X) = 0.21, E(Y) = 0.7, V(Y) = 0.61; Cov = 0.3 − 0.21 = 0.09; V(X + Y) = 1.
6. **Question for viewers** ρ = 0.09 / √(0.21 × 0.61) ≈ 0.251.

**Key takeaway.** Means always add up; V(X + Y) = V(X) + V(Y) + 2 Cov(X, Y).
