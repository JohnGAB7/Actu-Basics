# Summary sheet · Probability path, video 13

**Conditional expectation and the law of total expectation**

Prerequisites: video 5 (conditional probability, total probability, Bayes), video 6 (expected value), video 11 (joint distribution, margins). Actu-Basics Insurance is a fictional company.

## 1. Conditional expectation

- **Conditional distribution.** If P(X = x) ≠ 0: **P(Y = y | X = x) = p(x, y) / P(X = x)** (the row divided by its margin; sums to 1).
- **Conditional expectation.** **E(Y | X = x) = Σ y × P(Y = y | X = x)**.
- **Example 1.1.** Table of video 11: E(Y | X = 2) = 0.1/0.2 = 0.5; E(Y | X = 0) = 0.2/0.5 = 0.4; E(Y | X = 1) = 0.1/0.3 = 1/3.
- **E(Y | X) is a random variable**: values 0.4, 1/3, 0.5 with the probabilities of X, 0.5, 0.3, 0.2.

## 2. Law of total expectation

- **Theorem (proven).** Partition B1, …, Bk: **E(X) = Σ P(Bi) × E(X | Bi)**; two variables: **E(X) = E(E(X | Y))**.
- **Check.** E(E(Y | X)) = 0.5 × 0.4 + 0.3 × 1/3 + 0.2 × 0.5 = 0.4 = E(Y).
- **Example 2.1.** Careful 70% (0.2 claims a year), risky 30% (1.5): E(N) = 0.14 + 0.45 = 0.59.

## Common mistakes

- Forgetting to divide by the margin: the cells of a row are joint probabilities, not conditional ones.
- Taking the simple mean of the group means: (0.2 + 1.5)/2 = 0.85 is wrong; weight them (0.59).

## Exercises (answers)

1. **1.1** Row X = 1: 0.1, 0.2, 0.1: margin 0.4; distribution 0.25, 0.5, 0.25; E(Y | X = 1) = 1.
2. **2.1 (multiple choice)** A die then N coins: E(heads) = E(N/2) = 3.5/2 = 1.75 (answer D).
3. **2.2 (exam style)** 60% at 400, 30% at 2,000, 10% at 15,000: mean cost 240 + 600 + 1,500 = 2,340; share of severe claims 1,500/2,340 ≈ 0.641.
4. **Review** E(N) = 0.59 claims a year; share of claims due to risky drivers 0.45/0.59 ≈ 0.763.
5. **Question for viewers** 40% risky: 0.6 × 0.2 + 0.4 × 1.5 = 0.72.

**Key takeaway.** The overall mean is the weighted mean of the group means: E(X) = E(E(X | Y)).
