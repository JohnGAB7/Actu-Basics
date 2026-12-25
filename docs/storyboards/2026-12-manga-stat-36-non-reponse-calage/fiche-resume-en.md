# Nonresponse, calibration to margins and variance under a complex design

Statistics path, video 36 · Prerequisites: videos 33 (standard error) and 35 (sampling designs)

## 1. Nonresponse and weights

**Definitions.** **Unit nonresponse**: a person drawn in the sample gives no answer at all. **Item nonresponse**: the person skips some questions. Response rate: r ÷ n (respondents over people drawn).

**Bias.** With t the share of missing people, R the respondents and M the missing people: **bias = t × (μ<sub>R</sub> − μ<sub>M</sub>)**.

**Proof.** μ = (1 − t) × μ<sub>R</sub> + t × μ<sub>M</sub>. So μ<sub>R</sub> − μ = μ<sub>R</sub> − (1 − t) × μ<sub>R</sub> − t × μ<sub>M</sub> = t × μ<sub>R</sub> − t × μ<sub>M</sub> = t × (μ<sub>R</sub> − μ<sub>M</sub>).

**Weights of group h** (N<sub>h</sub> inhabitants, r<sub>h</sub> respondents):

- final weight: w<sub>h</sub> = N<sub>h</sub> ÷ r<sub>h</sub>, the number of inhabitants each respondent stands for;
- relative weight: g<sub>h</sub> = share of the group in the population ÷ share of the group among respondents.

**Why it works.** r<sub>h</sub> × (N<sub>h</sub> ÷ r<sub>h</sub>) = N<sub>h</sub>: each group weighs its true size, and the estimate is the mean of the groups with their true shares. It is unbiased if, within each group, the missing people are like the respondents.

| Marvette, 1,000 people drawn | Drawn | Respondents | Yes | Weight w | Weight g |
|---|---|---|---|---|---|
| Under 35 (5,000 inhabitants) | 500 | 200 | 160 | 25 | 1.5 |
| 35 and over (5,000 inhabitants) | 500 | 400 | 80 | 12.5 | 0.75 |

Raw: 240 ÷ 600 = 40%. Weighted: (160 × 1.5 + 80 × 0.75) ÷ 600 = 300 ÷ 600 = 50%.

## 2. Calibration to margins

**Definitions.** A **margin** is the known breakdown of a single variable. **Calibrating** means changing the starting weights as little as possible, so that the weighted sample recovers each known total: sum of w<sub>i</sub> × x<sub>i</sub> = T<sub>x</sub>.

**Method (raking).** Multiply each row by (target total ÷ current total), then each column, and start again until all the margins are right.

| Counts | Start | After the rows (80 and 120) | After the columns (110 and 90) | After 4 passes |
|---|---|---|---|---|
| Young, town | 25 | 40 | 55 | 52.2 |
| Young, villages | 25 | 40 | 30 | 28 |
| Others, town | 50 | 40 | 55 | 57.8 |
| Others, villages | 100 | 80 | 60 | 62 |

With 80%, 60%, 40% and 20% of yes: raw 75 ÷ 200 = 37.5%; calibrated 94 ÷ 200 = 47%.

**Why the error gets smaller.** If y = a + b × x + e, the weighted sum of y is a × N + b × T<sub>x</sub> + sum of w<sub>i</sub> × e<sub>i</sub>. The first two terms are exact after calibration: only the residuals e can mislead us.

## 3. Design effect and true precision

**Definitions.** **deff** = variance under the actual design ÷ variance of a simple random sample of the same size. **Effective size**: n<sub>eff</sub> = n ÷ deff. The standard error is multiplied by √deff.

- **Unequal weights (Kish)**: deff = n × (sum of w²) ÷ (sum of w)² = 1 + CV², where CV = standard deviation of the weights ÷ mean of the weights. Weights unrelated to y, answers with the same variance.
- **Clusters of m people, correlation ρ**: deff = 1 + (m − 1) × ρ. Example: m = 20 and ρ = 0.05 give 1.95; 1,000 answers are worth about 513.
- **Jackknife with k clusters**: compute again without each cluster; variance = (k − 1) ÷ k × sum of (result without cluster j − full result)².

**Jackknife example.** Four villages: 41, 50, 56, 53, mean 50. Without each one: 53, 50, 48, 49. Gaps: 3, 0, −2, −1; squares: 9 + 0 + 4 + 1 = 14. Variance: 3 ÷ 4 × 14 = 10.5; standard error: √10.5 ≈ 3.24 points.

## Common mistakes

- Believing that a weighted sample has no bias left: weights only correct what is related to the variables used.
- Calibrating on too many criteria: weights from 0.2 to 8 give one person as much room as 40 others.
- Taking the sum of the weights (10,000) for the sample size (600): the standard error looks four times too small.

## Exercises and answers

1. Villages: 40% of inhabitants, 25% of answers; yes 30% (villages) and 70% (town)? **Raw 60%; g = 1.6 and 0.8; weighted 12 + 42 = 54%.**
2. Response rate 70%, mean 50 for respondents, 30 for missing people? **Bias 0.3 × 20 = 6; true mean 44.**
3. A row with 30 and 10 answers, target total 60? **Factor 60 ÷ 40 = 1.5: 45 and 15.**
4. 1,360 answers, coefficient of variation of the weights 0.6? **deff = 1.36; n<sub>eff</sub> = 1,000.**
5. 60 classes of 31 students, ρ = 0.1, simple standard error 1.2? **deff = 4; n<sub>eff</sub> = 465; true standard error 2.4.**
6. Exam style. Young: 40% of the population, 100 answers, 70% yes; others: 60%, 400 answers, 30%? **g = 2 and 0.75; weighted 46%; deff = 500 × 625 ÷ 500² = 1.25; n<sub>eff</sub> = 400; standard error √(46 × 54 ÷ 400) ≈ 2.49; margin 1.96 × 2.49 ≈ 4.9 points.**

Made-up data, invented for the lesson.
