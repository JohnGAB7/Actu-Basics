# Chi-square, Student and Fisher distributions

Statistics path, video 34 · Prerequisites: normal distribution, sample variance (video 9), standard error (video 33)

## 1. The three distributions

**Definitions.** Z, Z₁, …, Zₖ are independent standard normal variables. U and V follow chi-square distributions, and the variables in the same ratio are independent.

| Distribution | Construction | Mean | Variance |
|---|---|---|---|
| Chi-square with k degrees, χ²(k) | Z₁² + … + Zₖ² | k | 2k |
| Student with k degrees, t(k) | Z ÷ √(U/k), with U from χ²(k) | 0 (if k > 1) | k ÷ (k − 2) (if k > 2) |
| Fisher with k₁ and k₂ degrees, F(k₁, k₂) | (U/k₁) ÷ (V/k₂), with U from χ²(k₁) and V from χ²(k₂) | k₂ ÷ (k₂ − 2) (if k₂ > 2) | 2k₂² × (k₁ + k₂ − 2) ÷ [k₁ × (k₂ − 2)² × (k₂ − 4)] (if k₂ > 4) |

**Intuition.** The chi-square measures a spread. Student is a normal curve with heavier tails, because s brings extra randomness. Fisher compares two spreads: a ratio close to 1 means they are alike.

## 2. Which distribution?

The data are assumed normal: check it with a chart.

| Situation | Computed value | Distribution |
|---|---|---|
| One variance, σ claimed | (n − 1) × s² ÷ σ² | χ²(n − 1) |
| One mean, σ unknown | (x̄ − μ) ÷ (s/√n) | t(n − 1) |
| Two variances, same σ assumed | s₁² ÷ s₂² | F(n₁ − 1, n₂ − 1) |

**Degrees of freedom.** The n gaps to x̄ add up to zero: the last one is forced by the others. Only n − 1 gaps are free. Each parameter estimated from the data costs one degree.

## 3. Proofs

**Mean and variance of the chi-square.** V(Z) = E(Z²) − E(Z)² (video 9), so E(Z²) = 1 + 0 = 1 and E(X) = k. The density satisfies φ′(z) = −z × φ(z): integrating by parts, E(Z⁴) = 3 × E(Z²) = 3, so V(Z²) = 3 − 1 = 2. The squares are independent, so their variances add up: V(X) = 2k.

**Distribution of the variance.** Xᵢ − μ = (Xᵢ − X̄) + (X̄ − μ). We square and add up; the cross term is zero:

Σ(Xᵢ − μ)² = (n − 1) × S² + n × (X̄ − μ)²

We divide by σ²: χ²(n) on the left, one normal square χ²(1) on the right. What remains is χ²(n − 1) for (n − 1) × S²/σ². The independence of X̄ and S² is admitted (Cochran's theorem).

**Student.** T = [(X̄ − μ) ÷ (σ/√n)] × (σ/S) = (X̄ − μ) ÷ (S/√n): σ vanishes.

**Fisher.** (S₁²/σ²) ÷ (S₂²/σ²) = S₁²/S₂²: σ vanishes too.

**Two properties.** F₀.₀₅(k₂, k₁) = 1 ÷ F₀.₉₅(k₁, k₂), because F > q means 1/F < 1/q. If T follows t(k), then T² follows F(1, k).

## 4. The five jars

Weights: 502, 498, 505, 501, 504 g. x̄ = 2,510 ÷ 5 = 502; gaps 0, −4, 3, −1, 2; sum of squares 30; s² = 30 ÷ 4 = 7.5.

- **Is the machine steady (σ = 2.5)?** 4 × 7.5 ÷ 6.25 = 4.8, below the 0.95 limit 9.488 of χ²(4): compatible.
- **Can the true mean be 500 g?** s/√n = √(7.5 ÷ 5) ≈ 1.225; t ≈ 2 ÷ 1.225 ≈ 1.633, below the 0.975 limit 2.776 of t(4): the gap may be due to chance.

## Common mistakes

- Reading row n instead of row n − 1.
- Keeping 1.96 when σ is unknown and n is small: with 4 degrees, 1.96 is exceeded 12.2% of the time, not 5%.
- Swapping the Fisher degrees: F₀.₉₅(5, 10) = 3.326, but F₀.₉₅(10, 5) = 4.735. The numerator comes first.

## Exercises and answers

1. X follows χ²(8): mean, variance, standard deviation? **8; 16; 4.**
2. Exam style. X and Y independent normal, mean 0, standard deviation 3. Probability of being more than 6 from the center? **(X/3)² + (Y/3)² follows χ²(2) and must exceed 36/9 = 4: e⁻² ≈ 0.135.**
3. n = 9, x̄ = 54, s = 6, claimed value 50? **t = 4 ÷ 2 = 2 < t₀.₉₇₅(8) = 2.306: not surprising.**
4. Exam style. Z standard normal, U from χ²(4), independent. Find c such that P(Z > c × √U) = 0.05. **2Z/√U follows t(4), so 2c = 2.132 and c = 1.066.**
5. Quantile of order 0.05 of F(10, 5)? **1 ÷ F₀.₉₅(5, 10) = 1 ÷ 3.326 ≈ 0.301.**
6. Exam style. Distribution of W = 2 × (Z₁² + Z₂²) ÷ (Z₃² + Z₄² + Z₅² + Z₆²)? **F(2, 4).**
7. Final exercise. Site 1: n = 16, x̄ = 53, s = 8; site 2: n = 10, s = 5. a) Mean 50? b) σ = 6? c) Same σ? **a) t = 3 ÷ 2 = 1.5 < 2.131: plausible. b) 15 × 64 ÷ 36 ≈ 26.67 > 24.996: surprising. c) 64 ÷ 25 = 2.56 < 3.006: plausible.**

Made-up data, for the lesson.
