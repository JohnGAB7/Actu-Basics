# Summary sheet · Actuarial path, video 8

**Conditional probability and Bayes' theorem** (Actuarial Lab session A2 s01)

Prerequisites: events, complement, intersection and percentages (video 1 of the Probability path). Fictional portfolios of Actu-Basics Insurance, a fictional company.

## 1. Conditional probability

- **Definition.** For P(B) > 0: P(A | B) = P(A ∩ B) / P(B). Product rule: P(A ∩ B) = P(A | B) P(B). The denominator is always the condition.
- **Example 1.1.** 1,000 policies: 200 young drivers (30 claims), 800 others (40 claims), 70 claims in total.

| Drivers | Claim | No claim | Total |
|---|---|---|---|
| Young | 30 | 170 | 200 |
| Others | 40 | 760 | 800 |
| Total | 70 | 930 | 1,000 |

- **Example 1.2.** P(S | J) = 0.03 / 0.20 = **0.15**; P(J | S) = 0.03 / 0.07 = **0.4286**. Same cell, different denominator.

## 2. Independence and at least one claim

- **Definitions.** A and B independent: P(A ∩ B) = P(A) P(B), that is P(A | B) = P(A). Mutually exclusive: P(A ∩ B) = 0. Two mutually exclusive events with nonzero probabilities are never independent.
- **Example 2.1.** 10 independent policies at 5%: P(none) = 0.95¹⁰ = 0.598737; P(at least one) = **0.4013** (not 50%).

## 3. The law of total probability

- **Definition.** For a partition B 1, …, B k: P(A) = Σ P(A | B j) P(B j). The overall rate is an average of the class rates weighted by their sizes.
- **Example 3.1.** P(S) = 0.15 × 0.20 + 0.05 × 0.80 = 0.03 + 0.04 = **0.07**.

## 4. Bayes' theorem

- **Definition.** P(B j | A) = P(A | B j) P(B j) / Σ P(A | B l) P(B l). P(B j): prior probability; P(B j | A): posterior probability.
- **Proof.** P(A ∩ B j) = P(B j | A) P(A) = P(A | B j) P(B j), then divide by P(A).
- **Example 4.1 (tree).** Claim leaves: 0.20 × 0.15 = 0.03 and 0.80 × 0.05 = 0.04; P(S) = 0.07; P(J | S) = 0.03 / 0.07 = **0.4286**.

## Common mistakes

- Dividing by the wrong margin: P(J | S) is not 0.03 / 0.20.
- Adding probabilities for "at least one" (10 × 5% = 50%; with 30 policies, 150%!).
- Taking the simple average of class rates (10% instead of 7%).
- The prosecutor's fallacy: mixing up P(S | J) = 15% and P(J | S) = 42.86%.

## Exercises (answers)

1. P(A ∩ B) = 0.12 and P(B) = 0.30: P(A | B) = **0.40**.
2. 25 independent policies at 2%: 1 − 0.98²⁵ = 1 − 0.603465 = **0.3965** (25 × 2% = 50% is only a bound).
3. Class X: 10% of policies, rate 12%; others: 90%, rate 4%: P(S) = 0.012 + 0.036 = **0.048**.
4. Same portfolio: P(X | S) = 0.012 / 0.048 = **0.25**.
5. *Exam style.* Classes 50%, 30%, 20%; rates 4%, 10%, 20%: leaves 0.02, 0.03, 0.04; P(S) = 0.09; P(B3 | S) = 0.04 / 0.09 = **0.4444** (the other two: 22.22% and 33.33%).

**Key takeaway.** Reversing a condition takes Bayes: a class's rate and its size both count.
