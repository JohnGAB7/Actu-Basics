# Summary sheet · Statistics path, video 7

**Mean and median: computing and choosing the right measure of center**

Prerequisites: videos 1 to 6 (quantitative variable, Σ notation, proportional reasoning, counts, frequencies and cumulative frequencies, histogram, shape of a distribution). Actu-Basics Insurance is a fictional company.

## 1. The mean

| Notion | Definition and formula |
|---|---|
| Arithmetic mean | x̄ = (1/n) Σ xᵢ = (x₁ + … + xₙ)/n: the total shared out equally |
| Weighted mean (table) | x̄ = (1/n) Σ nⱼ xⱼ = Σ fⱼ xⱼ, with n = n₁ + … + n_k |
| Data grouped in classes | replace each class [a, b[ by its midpoint cⱼ = (a + b)/2: x̄ ≈ (1/n) Σ nⱼ cⱼ (estimate) |
| Balance point | Σ (xᵢ − x̄) = 0 |

- **Example (Marvette's sales, thousand CFA F).** 12, 15, 9, 20, 14: total 70, x̄ = 70/5 = 14. Deviations: −2, +1, −5, +6, 0; above 1 + 6 = 7, below 2 + 5 = 7.
- **Proof.** Σ (xᵢ − x̄) = Σ xᵢ − n x̄ = n x̄ − n x̄ = 0, for any data set.
- **Weighted example.** 100 policies: 0 claims (50), 1 (30), 2 (15), 3 (5). Σ nⱼ xⱼ = 0 + 30 + 30 + 15 = 75, x̄ = 0.75 claim per policy.
- **Grouped example.** Travel times of 40 students, 10-minute classes, counts 6, 14, 10, 6, 3, 1; midpoints 5 to 55: Σ nⱼ cⱼ = 30 + 210 + 250 + 210 + 135 + 55 = 890, x̄ ≈ 890/40 = 22.25 min.

## 2. The median

| Notion | Definition and formula |
|---|---|
| Ordered data | x₍₁₎ ≤ x₍₂₎ ≤ … ≤ x₍ₙ₎: x₍ᵢ₎ is the i-th smallest value |
| Median Me | splits the ordered data into two halves of equal size |
| Odd n | Me = the value of rank (n + 1)/2 |
| Even n | Me = (x₍ₙ/₂₎ + x₍ₙ/₂₊₁₎)/2 |
| Classes | median class [a, b[: the first one where the cumulative frequency reaches 0.5; Me ≈ a + (0.5 − Fⱼ₋₁)/fⱼ × (b − a) |

- **Odd n.** 8, 10, 12, 12, 15, 18, 30: rank (7 + 1)/2 = 4, Me = 12; x̄ = 105/7 = 15.
- **Even n.** 3, 7, 4, 9, 5, 12, 6, 8 → sorted 3, 4, 5, 6, 7, 8, 9, 12: Me = (6 + 7)/2 = 6.5.
- **Classes.** Travel times: F = 0.15 at 10 min, 0.50 at 20 min; median class [10, 20[, f = 0.35: Me ≈ 10 + (0.50 − 0.15)/0.35 × 10 = 20 min.

## 3. Choosing between mean and median

- **Robustness.** If one value goes from x to x', the mean moves by (x' − x)/n; the median only depends on the middle rank. **The median is robust, the mean is not.**
- **Example.** 7 stalls: 30, 40, 45, 45, 50, 55, 64: x̄ = 329/7 = 47, Me = 45. The largest becomes 155: x̄ = 47 + (155 − 64)/7 = 47 + 13 = 60, Me = 45.
- **Shape.** Symmetric: x̄ ≈ Me. Right-skewed: x̄ > Me. Left-skewed: x̄ < Me.
- **Exam question.** Travel times: x̄ ≈ 22.25 min > Me ≈ 20 min: right-skewed distribution (a few trips of 40 to 60 min). Typical student: the median.
- **Rule.** Skewed data or extreme values: the median for the typical value; the mean for a total (total cost of claims).

## Common mistakes

- Averaging two means without weighting: class A (20 students, 12) and B (30 students, 14) give (20 × 12 + 30 × 14)/50 = 660/50 = 13.2, not 13.
- Looking for the median without sorting (8, 12, 25, 10, 15: Me = 12, not 25).
- Believing the mean is the "typical" value of a skewed distribution.

## Exercises (answers)

1. **1.1** Marks 11, 14, 9, 16, 15: 65/5 = 13.
2. **1.2 (exam style)** 6 claims, mean 150; known 120, 90, 200, 130, 160 (total 700): sixth = 6 × 150 − 700 = 200.
3. **2.1** Goals 2, 0, 3, 1, 4, 1 → 0, 1, 1, 2, 3, 4: Me = (1 + 2)/2 = 1.5.
4. **2.2 (exam style)** 100 policies: x₍₅₀₎ = 0, x₍₅₁₎ = 1, Me = 0.5 < x̄ = 0.75.
5. **3.1** House prices with a few villas: the median.
6. **3.2 (exam style)** Stays of 50 policyholders, [0, 2[: 30, [2, 4[: 12, [4, 8[: 6, [8, 16[: 2. (a) x̄ ≈ (30 + 36 + 36 + 24)/50 = 126/50 = 2.52 days; (b) f₁ = 0.6 ≥ 0.5, Me ≈ 0.5/0.6 × 2 ≈ 1.67 days; (c) x̄ > Me: right-skewed.

**Key takeaway.** The mean is the balance point, the median the middle. Before giving a mean, look at the median: if they differ, the distribution is skewed.
