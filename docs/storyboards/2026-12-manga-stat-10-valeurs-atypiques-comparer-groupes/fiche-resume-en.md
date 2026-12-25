# Outliers and comparing groups

Statistics path, video 10 · Skills S2.09 and S3.01 · Prerequisites: videos 8 and 9

## 1. Detecting an outlier

**Definition.** A value is an outlier if it lies abnormally far from the others. IQR = Q₃ − Q₁; z = (x − x̄) ÷ σ.

| Rule | x is an outlier if | Good to know |
|---|---|---|
| Fences | x < Q₁ − 1.5 × IQR or x > Q₃ + 1.5 × IQR | robust, suits small data sets |
| Z-score | \|z\| > 3 (sometimes 2 or 2.5: read the question) | only if n is large enough |

**Masking effect.** With the standard deviation divided by n, \|z\| ≤ √(n − 1). With 10 values, z never exceeds 3.
**Proof.** Let e be the gap between x and the mean. All the gaps add up to zero (video 7): the n − 1 others add up to −e and their mean is −e ÷ (n − 1). A mean of squares is at least the square of the mean, because a variance is never negative (video 9): the other squares total at least (n − 1) × e² ÷ (n − 1)² = e² ÷ (n − 1). So n × σ² ≥ e² + e² ÷ (n − 1) = n × e² ÷ (n − 1). Divide by n: σ² ≥ e² ÷ (n − 1), hence z² = e² ÷ σ² ≤ n − 1.

**Example.** 310, 320, 330, 340, 350, 350, 360, 370, 380, 3,500 g: Q₁ = 330, Q₃ = 370, fences 270 and 430, so 3,500 is an outlier. Yet z = 2,839 ÷ 946.6 ≈ 2.999 < 3.

## 2. What to do with an outlier?

1. **Proven mistake** (typing, unit, device): correct it, or remove it if it cannot be fixed.
2. **True value, same population**: keep it, and also give the median and the interquartile range.
3. **True value, other population**: analyse it separately.

Always write down what you did. When in doubt, give the results with and without the value.

**Updating the mean.** The sum is n × x̄. x replaced by y: (n × x̄ − x + y) ÷ n = x̄ + (y − x) ÷ n. x removed: (n × x̄ − x) ÷ (n − 1).
Example: 661 + (350 − 3,500) ÷ 10 = 346 g; the median stays at 350 g.

## 3. Comparing groups

Same variable, same measurement, same unit, same axis. Four questions: centre, spread, shape, outliers. Read the gap between the medians against the interquartile ranges.

| Delays (days) | Mean | Median | Q₁; Q₃ | IQR | Outlier |
|---|---|---|---|---|---|
| North | 15 | 12 | 10; 14 | 4 | 47 |
| South | 15 | 15 | 12; 18 | 6 | none |
| Central | 22 | 22 | 17; 27 | 10 | none |

## Common mistakes

- Applying “z > 3” to a small data set.
- Deleting a value because it is inconvenient: a true value is information.
- Jumping from the group to the individual: a smaller median does not mean everyone is faster.

## Exercises and answers

1. Calls 2, 3, 3, 4, 5, 6, 14: is 14 an outlier? **Upper fence 10.5: yes.**
2. Mean 50, standard deviation 8, threshold 3: 72 and 20? **z = 2.75: no; z = −3.75: yes.**
3. Smallest number of values for which z can exceed 3? **11.**
4. Eight values with mean 25, 18 typed as 98: true mean? **15.**
5. 20 claims with mean 60, the one of 440 set aside: mean of the others? **40.**
6. Quartiles 4, 6, 8 and 2, 6, 13: which canteen is more regular? **The first (4 against 11).**
7. A: Q₁ = 30, Q₃ = 54, maximum 95. B: Q₁ = 42, Q₃ = 58, maximum 84. Outliers? **Fences 90 and 82: both.**
8. Exam style. East: 20, 30, 35, 40, 45, 50, 55, 60, 65, 70, 190, mean 60. West: quartiles 45, 60, 75, mean 60. Is 190 an outlier? It was 80: which costs more? **Upper fence 110: yes. Corrected mean 50: the West costs 10 more, with the same spread (30).**
