# Variance, standard deviation and z-scores

Statistics path, video 9 · Skills S2.08 and S2.10 · Prerequisites: videos 1 to 8

## 1. Variance and standard deviation

**Definition.** The variance is the mean of the squared deviations from the mean. The standard deviation is its square root; it has the unit of the data. It is a typical distance between a value and the mean.

| Situation | Variance | Standard deviation |
|---|---|---|
| All the data (n values) | σ² = (1/n) × Σ(xᵢ − x̄)² | σ = √σ² |
| A sample from a larger population | s² = (1/(n − 1)) × Σ(xᵢ − x̄)² | s = √s² |

**Why square?** The deviations always add up to 0. Their squares do not cancel out.

**Example.** Jars of 203, 199, 200, 197 and 201 g: mean 200, sum of squares 9 + 1 + 0 + 9 + 1 = 20, σ² = 20 ÷ 5 = 4, σ = 2 g. If these jars are a sample: s² = 20 ÷ 4 = 5, s ≈ 2.24 g.

## 2. Shortcut and change of units

- **Shortcut formula**: σ² = (mean of the squares) − (square of the mean) = (1/n) × Σxᵢ² − x̄².
- **Frequency table**: σ² = (1/n) × Σ(nⱼ × xⱼ²) − x̄².
- **If y = a × x + b**: ȳ = a × x̄ + b, σ(y) = |a| × σ(x), and the variance is multiplied by a². The number b has no effect.

## 3. z-score

**Definition.** z = (x − x̄) ÷ σ: the number of standard deviations between x and the mean. It has no unit. The other way round: x = x̄ + z × σ. The z-scores of a data set have mean 0 and standard deviation 1.

| z between | Any data set (Chebyshev) | Bell-shaped data |
|---|---|---|
| −2 and 2 | at least 75% of the values | about 95% |
| −3 and 3 | at least 88.9% | about 99.7% |

**Example.** Jump: (420 − 380) ÷ 25 = 1.6. Race: (9 − 10) ÷ 0.5 = −2, so 2 standard deviations faster than the mean: the race is more remarkable.

## Common mistakes

- Interpreting the variance (g²) instead of the standard deviation (g).
- Mixing up the mean of the squares and the square of the mean.
- Dividing by n when the question speaks of a sample.
- Believing that a negative z-score is always bad.

## Exercises and answers

1. Pages read: 8, 14, 16, 22. Mean, variance, standard deviation? **15; 25; 5.**
2. Claims 7, 10, 11, 13 and one unknown amount, mean 12? **19; standard deviation 4.**
3. Ten values, sum 50, sum of squares 290: standard deviation? **2.**
4. Mean 400, standard deviation 50, up 20% then −30? **450; 60; variance 3,600.**
5. Mean 60, standard deviation 8: value with z-score −0.5? **56.**
6. 48 in logic (40; 5) or 75 in memory (60; 12)? **1.6 against 1.25: logic.**
7. Exam style. Claims 40, 70, 50, 100, 40, 70, 40, 70? **Mean 60, standard deviation 20, z-score of 100: 2. After a 10% rise: 66, 22, and still 2.**
