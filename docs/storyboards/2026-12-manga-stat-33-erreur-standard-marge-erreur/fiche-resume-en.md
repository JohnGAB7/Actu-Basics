# Standard error and margin of error of a poll

Statistics path, video 33 · Prerequisites: videos 9 (standard deviation) and 32 (sampling distribution)

## 1. The standard error

**Definition.** The **standard error** (SE) of a statistic is the standard deviation of its sampling distribution. In plain words: the typical distance between the result of a sample and the true value.

| Statistic | Standard error | Estimated from the sample |
|---|---|---|
| Mean x̄ of n independent observations | σ ÷ √n | s ÷ √n |
| Proportion p̂ | √(p × (1 − p) ÷ n) | √(p̂ × (1 − p̂) ÷ n) |

**Proof.** Var(X + Y) = Var(X) + Var(Y) + 2 × Cov(X, Y), and the covariance of independent variables is zero (video 13): Var(X₁ + … + Xₙ) = n × σ². Dividing by n divides the variance by n²: Var(X̄) = n × σ² ÷ n² = σ² ÷ n, so SE = σ ÷ √n. A proportion is the mean of ones (yes) and zeros (no): E(X) = p, E(X²) = p, so σ² = E(X²) − E(X)² = p − p² = p × (1 − p).

**Good to know.** Four times as many people: half the error. The standard deviation describes individuals; the standard error describes the statistic, from one sample to another.

## 2. The 95% margin of error

**Definition.** For a random draw of n people, with at least 10 yes and 10 no:

E = 1.96 × √(p̂ × (1 − p̂) ÷ n), and the interval goes from p̂ − E to p̂ + E.

The number 1.96 comes from the normal distribution: 95% of the values lie within 1.96 standard deviations of the centre.

**Quick rule.** p × (1 − p) = 1/4 − (p − 1/2)² ≤ 1/4, so E ≤ 0.98 ÷ √n, which is less than **1 ÷ √n**. For 1,000 people: about 3 points.

**Example.** 216 yes out of 400: p̂ = 0.54; SE ≈ 0.0249; E ≈ 0.049. Result: 54% ± 4.9 points, from 49.1% to 58.9%. The interval contains 50%: the majority is not proven.

**Reading 95% correctly.** The method works in about 95% of polls. The true value does not move, the intervals do.

## 3. Choosing n, comparing, knowing the limits

- **Sample size**: n ≥ (1.96 ÷ E)² × p × (1 − p), rounded up. With no information on p, use 1/4. Margin of 3 points: n = 1,068.
- **Lead between two candidates in the same poll**: SE = √((p_A + p_B − (p_A − p_B)²) ÷ n). With 46% to 42% among 1,000 people: margin of the lead ≈ 5.8 points, more than 4: lead not proven.
- **Draw without replacement**: multiply the standard error by √((N − n) ÷ (N − 1)), almost 1 when the population N is large.
- **Limit**: the margin measures only the luck of the draw, never the biases (badly chosen sample, leading question, refusal to answer).

## Common mistakes

- Thinking that doubling n halves the error: it is only divided by √2 ≈ 1.41.
- Reading "95% of the people" or "certainty" into the 95% level.
- Comparing a lead with the margin of a single candidate.
- Forgetting to square when looking for n.

## Exercises and answers

1. σ = 15; n = 25, then n = 100: standard error of the mean? **15 ÷ 5 = 3, then 15 ÷ 10 = 1.5.**
2. Exam style. σ = 3,000 euros, SE of at most 100 euros? **√n ≥ 30, so n ≥ 900 files.**
3. 80 yes out of 400 customers: margin and interval? **p̂ = 0.2; SE = 0.02; E ≈ 3.9 points; from 16.1% to 23.9%.**
4. Margin of 4 points, nothing known about p? **(1.96 ÷ 0.04)² ÷ 4 = 49² ÷ 4 = 600.25, so 601 people.**
5. Exam style. 2,500 people, A 48%, B 44%: is the lead proven? **SE = √(0.9184 ÷ 2,500) ≈ 0.0192; margin ≈ 3.8 points, less than 4: yes, just.**
6. Exam style. 640 yes out of 1,000, more than 60% needed: margin, conclusion, size for 2 points? **SE ≈ 0.0152; E ≈ 3 points; from 61% to 67%, we can conclude; n ≥ 98² × 0.2304 ≈ 2,212.8, so 2,213 people.**

Fictional data, invented for the lesson.
