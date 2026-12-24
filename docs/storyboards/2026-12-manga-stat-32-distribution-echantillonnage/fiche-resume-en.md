# Parameters, statistics and sampling distributions

Statistics path, video 32 · Skills S6.01 and S6.02 · Prerequisites: mean, variance, sample, expected value

## 1. Parameter and statistic

| | Population (parameter) | Sample (statistic) |
|---|---|---|
| Size | N | n |
| Mean | μ = Σxᵢ ÷ N | x̄ = Σxᵢ ÷ n |
| Proportion | p = K ÷ N | p̂ = k ÷ n |
| Nature | fixed, most often unknown | known, changes from one sample to another |

**Sampling error**: statistic − parameter (x̄ − μ or p̂ − p). It is the effect of chance, not a computing mistake.

## 2. Sampling distribution

**Definition.** Before the draw, X₁, …, Xₙ are random, so a statistic T = f(X₁, …, Xₙ) is a random variable. Its distribution, over all possible samples of size n, is its **sampling distribution**.

**Method.** List the samples, compute the statistic of each one, group the equal values, check that the probabilities add up to 1.

**Example.** Population 2, 4, 6, 8 (μ = 5), two draws without replacement: 6 samples.

| x̄ | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| Probability | 1/6 | 1/6 | 2/6 | 1/6 | 1/6 |

**Proof.** E(X̄) = (E(X₁) + … + E(Xₙ)) ÷ n = n × μ ÷ n = **μ**, with or without replacement: the sample mean is unbiased. The maximum is biased: E(M) = 40 ÷ 6 ≈ 6.67 < 8.

## 3. Reading the distribution, effect of n

- Three distributions not to be confused: the population (one point = one individual), the sample (one point = one individual drawn), the distribution of X̄ (one point = one whole sample).
- The centre stays μ whatever n is; the width shrinks as n grows, and the shape gets close to a bell.
- Example (μ = 2 visits per year, independent draws): probability of being within 0.5 of μ: 20% (n = 1), 54% (n = 4), 87% (n = 25), 99.8% (n = 100).
- Motorcycles with replacement, n = 2: V(X) = 5 and V(X̄) = 40 ÷ 16 = 2.5 = 5 ÷ 2. General case in video 33.

## Common mistakes

- Writing p = 0.6 when it is p̂ = 0.6.
- Confusing the histogram of the data with the sampling distribution.
- Thinking that the centre moves closer to μ as n grows: it is already there, the width is what shrinks.
- Forgetting one of the two orders, (1, 3) and (3, 1), for independent draws.

## Exercises and answers

1. Mean age from a full census; mean mark of 30 papers drawn at random? **Parameter; statistic.**
2. 600 policies with a claim out of 4,000; an audit finds 9 out of 50: error? **0.18 − 0.15 = +0.03.**
3. Population 1, 3, 8, two draws without replacement: distribution of X̄? **2, 4.5, 5.5, each 1/3; expected value 4 = μ.**
4. Claim of 1, 2, 3 with 0.5, 0.3, 0.2; two independent claims: P(X̄ = 2)? **0.09 + 0.20 = 0.29.**
5. p = 0.2 and n = 3: P(p̂ = 0)? **0.8³ = 0.512.**
6. p = 0.5 and n = 4: P(0.25 ≤ p̂ ≤ 0.75)? **14/16 = 0.875.**
7. Exam style. Population 10, 20, 30, 40, 50, two draws without replacement: μ, distribution of X̄, P(25 ≤ X̄ ≤ 35)? **30; 1/10 for 15, 20, 40, 45 and 2/10 for 25, 30, 35; 0.6.**

Fictional data, made up for the lesson.
