# Contingency tables, conditional percentages and Simpson's paradox

Statistics path, video 11 · Skills S3.02 and S3.03 · Prerequisites: videos 5 and 7

## 1. The contingency table

**Definition.** The same n individuals are sorted by two variables. Cell (i, j): count of row i and column j. Margins: row totals and column totals.

| Vehicle | Claim | No claim | Total |
|---|---|---|---|
| Motorbike | 24 | 56 | 80 |
| Car | 24 | 96 | 120 |
| Total | 48 | 152 | 200 |

**Three percentages for the same cell.** Always ask: among whom?

- By row: 24 ÷ 80 = 30% of motorbikes had a claim.
- By column: 24 ÷ 48 = 50% of claims come from motorbikes.
- Of the total: 24 ÷ 200 = 12% of customers have a motorbike and a claim.

## 2. Links and overall rates

- **No link**: the same row percentages on every row. Each cell then equals row total × column total ÷ n (expected count).
  Proof: if the same proportion p holds on every row, cell = p × row total; adding up, column total = p × n, so p = column total ÷ n; replace p.
- **Overall rate** = sum of (group share × group rate). Example: 0.4 × 30 + 0.6 × 20 = 12 + 12 = 24%.
  Proof: favourable cases in a group = group count × group rate; add up and divide by n; group count ÷ n = group share. The shares add up to n ÷ n = 1.
- **Mix effect**: the overall rate can change while no group rate changes, if the shares change.

## 3. Simpson's paradox

**Definition.** A has a better rate than B in every group, but a worse overall rate. The variable that forms the groups (confounding variable) is linked to the choice compared and to the outcome.

| Pass rate (fictional centres) | Baobab | Sunrise |
|---|---|---|
| Beginners | 40 of 80 = 50% | 8 of 20 = 40% |
| Advanced | 18 of 20 = 90% | 64 of 80 = 80% |
| Total | 58% | 72% |
| Standardised rate, half and half | 70% | 60% |

**Why straight lines?** With x = share of advanced students: Baobab = 50 × (1 − x) + 90 × x = 50 + 40 × x; Sunrise = 40 × (1 − x) + 80 × x = 40 + 40 × x. The gap is 10 points for every x.

**Proof.** With the same shares w and 1 − w, the difference of the totals is w × (difference in group 1) + (1 − w) × (difference in group 2). Both differences are strictly positive, the shares are never negative and at least one is not zero (they add up to 1): the difference of the totals is strictly positive. So a reversal always comes from different shares.

**Method.** Variable set before the choice and influencing the outcome: compare inside each group, or use a standardised rate. Variable that is a consequence of the choice: do not split by it.

**Real case.** Berkeley, 1973: 44% of the 8,442 men admitted, 35% of the 4,321 women. By department, the gap disappears (Bickel, Hammel and O'Connell, Science, 1975).

## Common mistakes

- Mixing up row and column: "50% of claims" is not "50% of motorbikes".
- Taking the simple mean of the rates when the groups have different sizes.
- Comparing two totals without looking at the mix of the groups.

## Exercises and answers

1. Canteen: 45 yes and 30 no in grade 10, 45 yes and 80 no in grade 12? **60%; 36%; total 45%.**
2. 180 customers in town with 45 claims, 120 in villages with 18: share of the town among claims? **45 ÷ 63 = 71.4%.**
3. Late arrivals: 30 of 120 in the morning, 20 of 80 in the evening? **25% and 25%: no link.**
4. Rates 12% (young) and 7% (seniors), young share from 60% to 50%? **10% then 9.5%.**
5. A better than B in every group, same shares: and overall? **A is better, for certain.**
6. Exam style. North 45 of 50 and 60 of 150, South 128 of 160 and 12 of 40? **North 90%, 40%, total 52.5%; South 80%, 30%, total 70%: Simpson's paradox. Standardised half and half: 65% against 55%.**
