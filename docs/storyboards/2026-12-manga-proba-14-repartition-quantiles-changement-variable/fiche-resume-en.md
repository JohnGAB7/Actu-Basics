# Summary sheet · Probability path, video 14

**Distribution functions, percentiles and transformations**

Prerequisites: video 6 (discrete variables), video 9 (densities, exponential distribution), video 10 (uniform and Pareto distributions). Actu-Basics Insurance is a fictional company.

## 1. Distribution function

- **Definition.** **F(x) = P(X ≤ x)** for every real x. F is increasing, tends to 0 at −∞ and to 1 at +∞.
- **Interval.** For a < b: **P(a < X ≤ b) = F(b) − F(a)**.
- **Discrete case**: F is a staircase; each step has the height of a probability. E.g. P(N = 0) = 0.5, P(N = 1) = 0.3, P(N = 2) = 0.2 gives F = 0; 0.5; 0.8; 1; F(1.5) = 0.8.
- **Continuous case**: **F(x) = ∫ f(t) dt from −∞ to x** and **F′ = f**. Exponential λ = 0.2: F(t) = 1 − e^(−0.2t); P(2 < T ≤ 5) = e^(−0.4) − e^(−1) ≈ 0.3024.

## 2. Percentiles

- **Definition.** The percentile of order q (0 < q < 1) is **the smallest x_q such that F(x_q) ≥ q**; if F is continuous and strictly increasing, **F(x_q) = q**. Median: q = 0.5; 95th percentile: q = 0.95.
- **Pareto α = 3, θ = 2,000**: (2,000/(x + 2,000))³ = 0.1 gives x_0.9 = 2,000 (10^(1/3) − 1) ≈ 2,309.
- **Discrete case**: no interpolation. With F = 0.5; 0.8; 1: median 0, 90th percentile 2.

## 3. Transformations Y = g(X)

- **Distribution function method**: isolate X inside the event {g(X) ≤ y}. If g is strictly increasing: **F_Y(y) = F_X(g⁻¹(y))** and **y_q = g(x_q)**; if g is decreasing, the inequality flips: F_Y(y) = 1 − F_X(g⁻¹(y)).
- **Density**: **f_Y(y) = f_X(g⁻¹(y)) |d g⁻¹(y)/dy|**.
- **Example 3.1**: X uniform on [0, 1], Y = X²: F_Y(y) = √y, f_Y(y) = 1/(2√y), median of Y = 0.25.
- **Example 3.2**: X exponential with parameter 1, Y = e^(−X): F_Y(y) = y, Y uniform on [0, 1].

## Common mistakes

- Computing F(0.9) instead of solving F(x) = 0.9: a percentile is a value of X, not a probability.
- Forgetting the derivative of the inverse: for Y = 2X with X uniform on [0, 1], the density is 1/2 on [0, 2], not 1 (the area must be 1).

## Exercises (answers)

1. **1.1** F(x) = x²/9 on [0, 3]: P(1 < X ≤ 2) = 4/9 − 1/9 = 1/3; f(x) = 2x/9.
2. **2.1** Exponential with mean 1,000: 95th percentile = 1,000 ln 20 ≈ 2,996.
3. **2.2 (exam style)** Pareto α = 2, θ = 500: 99th percentile = 4,500.
4. **3.1 (MCQ)** X uniform on [0, 10], Y = 2X + 3: P(Y ≤ 13) = P(X ≤ 5) = 0.5 (answer C).
5. **3.2 (exam style)** X exponential with mean 2, Y = X²: P(Y > 9) = e^(−1.5) ≈ 0.2231; median (2 ln 2)² ≈ 1.922; f_Y(y) = e^(−√y/2)/(4√y).
6. **Review** Y = 1.1 X: exponential with mean 1,100; median 1,100 ln 2 ≈ 762; 95th percentile 1,100 ln 20 ≈ 3,295.

Question for the audience: with 20% inflation, median = 1,200 ln 2 ≈ 832.

*Actu-Basics · Enlightening through numbers.*
